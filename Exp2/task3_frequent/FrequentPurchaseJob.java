import java.io.IOException;
import org.apache.hadoop.fs.Path;
import org.apache.hadoop.io.*;
import org.apache.hadoop.mapreduce.*;
import org.apache.hadoop.mapreduce.lib.input.FileInputFormat;
import org.apache.hadoop.mapreduce.lib.output.FileOutputFormat;

/** Customers with more than one receipt on the same day. */
public class FrequentPurchaseJob {
    public static class PurchaseMapper extends Mapper<LongWritable, Text, CompositeWritable, IntWritable> {
        protected void map(LongWritable k, Text v, Context c) throws IOException, InterruptedException {
            String[] f = Csv.parse(v.toString());
            if (f[4].equals("1")) c.write(new CompositeWritable(f[1], f[2]), new IntWritable(1));
        }
    }
    /** All dates of one customer go to the same reducer. */
    public static class CustomerPartitioner extends Partitioner<CompositeWritable, IntWritable> {
        public int getPartition(CompositeWritable k, IntWritable v, int n) {
            return (k.getFirst().hashCode() & Integer.MAX_VALUE) % n;
        }
    }
    public static class PurchaseReducer extends Reducer<CompositeWritable, IntWritable, Text, NullWritable> {
        protected void setup(Context c) throws IOException, InterruptedException {
            c.write(new Text("customer_id,date,frequency"), NullWritable.get());
        }
        protected void reduce(CompositeWritable k, Iterable<IntWritable> values, Context c) throws IOException, InterruptedException {
            int n = 0;
            for (IntWritable v : values) n += v.get();
            if (n > 1) c.write(new Text(k.getFirst() + "," + k.getSecond() + "," + n), NullWritable.get());
        }
    }
    public static void main(String[] args) throws Exception {
        Job job = Job.getInstance();
        job.setJobName("frequent purchases");
        job.setJarByClass(FrequentPurchaseJob.class);
        job.setMapperClass(PurchaseMapper.class);
        job.setPartitionerClass(CustomerPartitioner.class);
        job.setReducerClass(PurchaseReducer.class);
        job.setMapOutputKeyClass(CompositeWritable.class);
        job.setMapOutputValueClass(IntWritable.class);
        job.setOutputKeyClass(Text.class);
        job.setOutputValueClass(NullWritable.class);
        FileInputFormat.addInputPath(job, new Path(args[0]));
        FileOutputFormat.setOutputPath(job, new Path(args[1]));
        System.exit(job.waitForCompletion(true) ? 0 : 1);
    }
}
