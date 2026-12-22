import java.io.IOException;
import org.apache.hadoop.fs.Path;
import org.apache.hadoop.io.*;
import org.apache.hadoop.mapreduce.*;
import org.apache.hadoop.mapreduce.lib.input.FileInputFormat;
import org.apache.hadoop.mapreduce.lib.output.FileOutputFormat;

/** Total spent per customer (in cents), with a combiner. */
public class CustomerSpendingJob {
    public static class SpendingMapper extends Mapper<LongWritable, Text, Text, LongWritable> {
        protected void map(LongWritable k, Text v, Context c) throws IOException, InterruptedException {
            String[] f = Csv.parse(v.toString());
            if (f[4].equals("1")) c.write(new Text(f[1]), new LongWritable(Long.parseLong(f[3])));
        }
    }
    public static class SumCombiner extends Reducer<Text, LongWritable, Text, LongWritable> {
        protected void reduce(Text key, Iterable<LongWritable> values, Context c) throws IOException, InterruptedException {
            long sum = 0;
            for (LongWritable v : values) sum += v.get();
            c.write(key, new LongWritable(sum));
        }
    }
    public static class SpendingReducer extends Reducer<Text, LongWritable, Text, NullWritable> {
        protected void setup(Context c) throws IOException, InterruptedException {
            c.write(new Text("customer_id,total_spent"), NullWritable.get());
        }
        protected void reduce(Text key, Iterable<LongWritable> values, Context c) throws IOException, InterruptedException {
            long sum = 0;
            for (LongWritable v : values) sum += v.get();
            c.write(new Text(key + "," + Csv.money(sum)), NullWritable.get());
        }
    }
    public static void main(String[] args) throws Exception {
        Job job = Job.getInstance();
        job.setJobName("customer spending");
        job.setJarByClass(CustomerSpendingJob.class);
        job.setMapperClass(SpendingMapper.class);
        job.setCombinerClass(SumCombiner.class);
        job.setReducerClass(SpendingReducer.class);
        job.setMapOutputKeyClass(Text.class);
        job.setMapOutputValueClass(LongWritable.class);
        job.setOutputKeyClass(Text.class);
        job.setOutputValueClass(NullWritable.class);
        FileInputFormat.addInputPath(job, new Path(args[0]));
        FileOutputFormat.setOutputPath(job, new Path(args[1]));
        System.exit(job.waitForCompletion(true) ? 0 : 1);
    }
}
