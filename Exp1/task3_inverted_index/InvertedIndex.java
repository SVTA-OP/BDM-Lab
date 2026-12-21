import java.io.IOException;
import java.util.Map;
import java.util.TreeMap;
import org.apache.hadoop.conf.Configuration;
import org.apache.hadoop.fs.Path;
import org.apache.hadoop.io.Text;
import org.apache.hadoop.mapreduce.Job;
import org.apache.hadoop.mapreduce.Mapper;
import org.apache.hadoop.mapreduce.Reducer;
import org.apache.hadoop.mapreduce.lib.input.FileInputFormat;
import org.apache.hadoop.mapreduce.lib.input.FileSplit;
import org.apache.hadoop.mapreduce.lib.output.FileOutputFormat;

/**
 * Task 3: Inverted Index Construction (with Document Frequencies)
 * Processes multiple documents in HDFS simultaneously, eliminates duplicate document
 * entries per term, uses a Combiner for memory/network optimization, and outputs:
 *   word -> (doc1.txt, freq1), (doc2.txt, freq2), ...
 */
public class InvertedIndex {

    public static class IndexMapper extends Mapper<Object, Text, Text, Text> {
        private final Text wordKey = new Text();
        private final Text docCountVal = new Text();

        @Override
        public void map(Object key, Text value, Context context)
                throws IOException, InterruptedException {
            FileSplit fileSplit = (FileSplit) context.getInputSplit();
            String fileName = fileSplit.getPath().getName();

            String cleaned = value.toString().toLowerCase().replaceAll("[^a-z0-9\\s]", " ");
            String[] words = cleaned.trim().split("\\s+");
            for (String str : words) {
                if (!str.isEmpty()) {
                    wordKey.set(str);
                    docCountVal.set(fileName + ":1");
                    context.write(wordKey, docCountVal);
                }
            }
        }
    }

    /**
     * Local Combiner aggregates per-document term frequencies on each mapper node
     * to minimize shuffle traffic and reducer memory usage.
     */
    public static class IndexCombiner extends Reducer<Text, Text, Text, Text> {
        private final Text combinedVal = new Text();

        @Override
        public void reduce(Text key, Iterable<Text> values, Context context)
                throws IOException, InterruptedException {
            Map<String, Integer> docFreq = new TreeMap<>();
            for (Text val : values) {
                String[] parts = val.toString().split(":");
                if (parts.length == 2) {
                    String doc = parts[0];
                    int count = Integer.parseInt(parts[1]);
                    docFreq.put(doc, docFreq.getOrDefault(doc, 0) + count);
                }
            }
            for (Map.Entry<String, Integer> entry : docFreq.entrySet()) {
                combinedVal.set(entry.getKey() + ":" + entry.getValue());
                context.write(key, combinedVal);
            }
        }
    }

    /**
     * Reducer aggregates unique document identifiers with total frequency per document.
     */
    public static class IndexReducer extends Reducer<Text, Text, Text, Text> {
        private final Text result = new Text();

        @Override
        public void reduce(Text key, Iterable<Text> values, Context context)
                throws IOException, InterruptedException {
            Map<String, Integer> docFreq = new TreeMap<>();
            for (Text val : values) {
                String[] parts = val.toString().split(":");
                if (parts.length == 2) {
                    String doc = parts[0];
                    int count = Integer.parseInt(parts[1]);
                    docFreq.put(doc, docFreq.getOrDefault(doc, 0) + count);
                }
            }
            StringBuilder sb = new StringBuilder();
            boolean first = true;
            for (Map.Entry<String, Integer> entry : docFreq.entrySet()) {
                if (!first) {
                    sb.append(", ");
                }
                sb.append("(").append(entry.getKey()).append(", ").append(entry.getValue()).append(")");
                first = false;
            }
            result.set(sb.toString());
            context.write(key, result);
        }
    }

    public static void main(String[] args) throws Exception {
        if (args.length < 2) {
            System.err.println("Usage: InvertedIndex <input_dir> <output_dir>");
            System.exit(2);
        }
        Configuration conf = new Configuration();
        Job job = Job.getInstance(conf, "Task 3 - Inverted Index Construction");
        job.setJarByClass(InvertedIndex.class);
        job.setMapperClass(IndexMapper.class);
        job.setCombinerClass(IndexCombiner.class);
        job.setReducerClass(IndexReducer.class);
        job.setOutputKeyClass(Text.class);
        job.setOutputValueClass(Text.class);
        FileInputFormat.addInputPath(job, new Path(args[0]));
        FileOutputFormat.setOutputPath(job, new Path(args[1]));
        System.exit(job.waitForCompletion(true) ? 0 : 1);
    }
}
