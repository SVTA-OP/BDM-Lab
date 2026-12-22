import java.io.IOException;
import org.apache.hadoop.fs.Path;
import org.apache.hadoop.io.*;
import org.apache.hadoop.mapreduce.*;
import org.apache.hadoop.mapreduce.lib.input.FileInputFormat;
import org.apache.hadoop.mapreduce.lib.output.FileOutputFormat;

/** Revenue per category, average transaction per customer, monthly sales. */
public class BonusAnalyticsJob {
    public static class BonusMapper extends Mapper<LongWritable, Text, Text, Text> {
        private void emit(Context c, String key, long cents) throws IOException, InterruptedException {
            c.write(new Text(key), new Text(cents + ",1"));
        }
        protected void map(LongWritable k, Text v, Context c) throws IOException, InterruptedException {
            String[] f = Csv.parse(v.toString());
            if (!f[5].isEmpty()) emit(c, "category_revenue," + Csv.quote(f[7]), Long.parseLong(f[8]) * Long.parseLong(f[9]));
            if (f[4].equals("1")) {
                emit(c, "customer_transaction," + f[1], Long.parseLong(f[3]));
                emit(c, "monthly_sales," + f[2].substring(0, 7), Long.parseLong(f[3]));
            }
        }
    }
    static long[] add(Iterable<Text> values) {
        long[] t = new long[2];
        for (Text v : values) {
            String[] p = v.toString().split(",");
            t[0] += Long.parseLong(p[0]);
            t[1] += Long.parseLong(p[1]);
        }
        return t;
    }
    public static class BonusCombiner extends Reducer<Text, Text, Text, Text> {
        protected void reduce(Text key, Iterable<Text> values, Context c) throws IOException, InterruptedException {
            long[] t = add(values);
            c.write(key, new Text(t[0] + "," + t[1]));
        }
    }
    public static class BonusReducer extends Reducer<Text, Text, Text, NullWritable> {
        protected void setup(Context c) throws IOException, InterruptedException {
            c.write(new Text("metric,key,total,count,average"), NullWritable.get());
        }
        protected void reduce(Text key, Iterable<Text> values, Context c) throws IOException, InterruptedException {
            long[] t = add(values);
            c.write(new Text(key + "," + Csv.money(t[0]) + "," + t[1] + "," + Csv.money(Math.round((double) t[0] / t[1]))), NullWritable.get());
        }
    }
    public static void main(String[] args) throws Exception {
        Job job = Job.getInstance();
        job.setJobName("bonus analytics");
        job.setJarByClass(BonusAnalyticsJob.class);
        job.setMapperClass(BonusMapper.class);
        job.setCombinerClass(BonusCombiner.class);
        job.setReducerClass(BonusReducer.class);
        job.setMapOutputKeyClass(Text.class);
        job.setMapOutputValueClass(Text.class);
        job.setOutputKeyClass(Text.class);
        job.setOutputValueClass(NullWritable.class);
        FileInputFormat.addInputPath(job, new Path(args[0]));
        FileOutputFormat.setOutputPath(job, new Path(args[1]));
        System.exit(job.waitForCompletion(true) ? 0 : 1);
    }
}
