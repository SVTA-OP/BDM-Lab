import java.io.IOException;
import java.time.ZonedDateTime;
import java.time.format.DateTimeFormatter;
import java.time.format.DateTimeParseException;
import java.util.Locale;
import java.util.regex.Matcher;
import java.util.regex.Pattern;
import org.apache.hadoop.conf.Configuration;
import org.apache.hadoop.fs.Path;
import org.apache.hadoop.io.Text;
import org.apache.hadoop.mapreduce.Job;
import org.apache.hadoop.mapreduce.Mapper;
import org.apache.hadoop.mapreduce.Reducer;
import org.apache.hadoop.mapreduce.lib.input.FileInputFormat;
import org.apache.hadoop.mapreduce.lib.output.FileOutputFormat;
import org.apache.hadoop.mapreduce.lib.output.LazyOutputFormat;
import org.apache.hadoop.mapreduce.lib.output.MultipleOutputs;
import org.apache.hadoop.mapreduce.lib.output.TextOutputFormat;

/**
 * Task 4: Log File Analysis Pipeline (Single-Job Multi-Output Architecture)
 * Parses Common Log Format (CLF) web server logs to perform:
 *  1. Filtering: Isolates all log entries with non-2XX HTTP status codes.
 *  2. URL Analytics: Aggregates request counts per endpoint.
 *  3. Temporal Analytics (2022): Aggregates monthly and hourly request counts for year 2022.
 * Uses tagged composite keys + Combiner + MultipleOutputs to complete all 4 analytics in 1 job.
 */
public class LogParser {

    // Common Log Format (CLF) Regex:
    // IP - - [dd/MMM/yyyy:HH:mm:ss Z] "METHOD URL PROTOCOL" STATUS BYTES
    private static final Pattern CLF_PATTERN = Pattern.compile(
            "^(\\S+)\\s+\\S+\\s+\\S+\\s+\\[([^\\]]+)\\]\\s+\"(\\S+)\\s+(\\S+)\\s+[^\"]+\"\\s+(\\d{3})\\s+(\\S+).*$"
    );

    private static final DateTimeFormatter CLF_TIME_FMT =
            DateTimeFormatter.ofPattern("dd/MMM/yyyy:HH:mm:ss Z", Locale.ENGLISH);
    private static final DateTimeFormatter MONTH_FMT =
            DateTimeFormatter.ofPattern("MMM-yyyy", Locale.ENGLISH);
    private static final DateTimeFormatter HOUR_FMT =
            DateTimeFormatter.ofPattern("HH", Locale.ENGLISH);

    public enum LogCounters {
        TOTAL_RECORDS,
        MALFORMED_RECORDS,
        NON_2XX_RECORDS,
        YEAR_2022_RECORDS
    }

    public static class LogMapper extends Mapper<Object, Text, Text, Text> {
        private static final Text ONE = new Text("1");
        private final Text outKey = new Text();

        @Override
        public void map(Object key, Text value, Context context)
                throws IOException, InterruptedException {
            context.getCounter(LogCounters.TOTAL_RECORDS).increment(1);
            String line = value.toString().trim();
            if (line.isEmpty()) {
                return;
            }

            Matcher matcher = CLF_PATTERN.matcher(line);
            if (!matcher.matches()) {
                context.getCounter(LogCounters.MALFORMED_RECORDS).increment(1);
                return;
            }

            String timestampStr = matcher.group(2);
            String url = matcher.group(4);
            String statusCode = matcher.group(5);

            // 1. Filtering Stage: Isolate non-2XX status codes
            if (!statusCode.startsWith("2")) {
                context.getCounter(LogCounters.NON_2XX_RECORDS).increment(1);
                outKey.set("FILTERED\t" + statusCode);
                context.write(outKey, value);
            }

            // 2. URL Analytics: Count requests per endpoint
            outKey.set("URL\t" + url);
            context.write(outKey, ONE);

            // 3. Temporal Analytics: Parse timestamp and aggregate by month & hour for 2022
            try {
                ZonedDateTime zdt = ZonedDateTime.parse(timestampStr, CLF_TIME_FMT);
                if (zdt.getYear() == 2022) {
                    context.getCounter(LogCounters.YEAR_2022_RECORDS).increment(1);
                    outKey.set("MONTH\t" + zdt.format(MONTH_FMT));
                    context.write(outKey, ONE);

                    outKey.set("HOUR\t" + zdt.format(HOUR_FMT));
                    context.write(outKey, ONE);
                }
            } catch (DateTimeParseException e) {
                context.getCounter(LogCounters.MALFORMED_RECORDS).increment(1);
            }
        }
    }

    /**
     * Combiner locally sums counts for URL, MONTH, and HOUR keys while passing FILTERED logs through.
     */
    public static class LogCombiner extends Reducer<Text, Text, Text, Text> {
        private final Text sumText = new Text();

        @Override
        public void reduce(Text key, Iterable<Text> values, Context context)
                throws IOException, InterruptedException {
            String keyStr = key.toString();
            if (keyStr.startsWith("FILTERED\t")) {
                for (Text val : values) {
                    context.write(key, val);
                }
            } else {
                long sum = 0;
                for (Text val : values) {
                    sum += Long.parseLong(val.toString());
                }
                sumText.set(String.valueOf(sum));
                context.write(key, sumText);
            }
        }
    }

    /**
     * Reducer routes aggregated metrics and filtered error logs into separate named outputs.
     */
    public static class LogReducer extends Reducer<Text, Text, Text, Text> {
        private MultipleOutputs<Text, Text> mos;
        private final Text cleanKey = new Text();
        private final Text outVal = new Text();

        @Override
        protected void setup(Context context) {
            mos = new MultipleOutputs<>(context);
        }

        @Override
        public void reduce(Text key, Iterable<Text> values, Context context)
                throws IOException, InterruptedException {
            String[] parts = key.toString().split("\t", 2);
            if (parts.length < 2) {
                return;
            }
            String tag = parts[0];
            String actualKey = parts[1];
            cleanKey.set(actualKey);

            if ("FILTERED".equals(tag)) {
                for (Text logEntry : values) {
                    mos.write("filtered", cleanKey, logEntry);
                }
            } else {
                long sum = 0;
                for (Text val : values) {
                    sum += Long.parseLong(val.toString());
                }
                outVal.set(String.valueOf(sum));
                if ("URL".equals(tag)) {
                    mos.write("url", cleanKey, outVal);
                } else if ("MONTH".equals(tag)) {
                    mos.write("month", cleanKey, outVal);
                } else if ("HOUR".equals(tag)) {
                    mos.write("hour", cleanKey, outVal);
                }
            }
        }

        @Override
        protected void cleanup(Context context) throws IOException, InterruptedException {
            mos.close();
        }
    }

    public static void main(String[] args) throws Exception {
        if (args.length < 2) {
            System.err.println("Usage: LogParser <input_log_path> <output_dir>");
            System.exit(2);
        }
        Configuration conf = new Configuration();
        Job job = Job.getInstance(conf, "Task 4 - Log File Analysis Pipeline");
        job.setJarByClass(LogParser.class);
        job.setMapperClass(LogMapper.class);
        job.setCombinerClass(LogCombiner.class);
        job.setReducerClass(LogReducer.class);

        job.setMapOutputKeyClass(Text.class);
        job.setMapOutputValueClass(Text.class);
        job.setOutputKeyClass(Text.class);
        job.setOutputValueClass(Text.class);

        // Suppress empty default part-r-00000 file
        LazyOutputFormat.setOutputFormatClass(job, TextOutputFormat.class);

        MultipleOutputs.addNamedOutput(job, "filtered", TextOutputFormat.class, Text.class, Text.class);
        MultipleOutputs.addNamedOutput(job, "url", TextOutputFormat.class, Text.class, Text.class);
        MultipleOutputs.addNamedOutput(job, "month", TextOutputFormat.class, Text.class, Text.class);
        MultipleOutputs.addNamedOutput(job, "hour", TextOutputFormat.class, Text.class, Text.class);

        FileInputFormat.addInputPath(job, new Path(args[0]));
        FileOutputFormat.setOutputPath(job, new Path(args[1]));
        System.exit(job.waitForCompletion(true) ? 0 : 1);
    }
}
