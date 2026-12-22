import java.io.IOException;
import java.util.*;
import org.apache.hadoop.fs.Path;
import org.apache.hadoop.io.*;
import org.apache.hadoop.mapreduce.*;
import org.apache.hadoop.mapreduce.lib.input.FileInputFormat;
import org.apache.hadoop.mapreduce.lib.output.FileOutputFormat;

/** Two stages: (1) sum units per product, (2) sort by units, descending. */
public class ProductPerformanceJob {
    public static class ProductMapper extends Mapper<LongWritable, Text, Text, IntWritable> {
        protected void map(LongWritable k, Text v, Context c) throws IOException, InterruptedException {
            String[] f = Csv.parse(v.toString());
            if (!f[5].isEmpty()) c.write(new Text(f[5] + "," + Csv.quote(f[6])), new IntWritable(Integer.parseInt(f[8])));
        }
    }
    public static class ProductReducer extends Reducer<Text, IntWritable, Text, IntWritable> {
        protected void reduce(Text key, Iterable<IntWritable> values, Context c) throws IOException, InterruptedException {
            int sum = 0;
            for (IntWritable v : values) sum += v.get();
            c.write(key, new IntWritable(sum));
        }
    }
    public static class ProductSortMapper extends Mapper<LongWritable, Text, IntWritable, Text> {
        protected void map(LongWritable k, Text v, Context c) throws IOException, InterruptedException {
            String[] p = v.toString().split("\t");
            c.write(new IntWritable(Integer.parseInt(p[1])), new Text(p[0]));
        }
    }
    public static class Descending extends WritableComparator {
        public Descending() { super(IntWritable.class, true); }
        @SuppressWarnings({"rawtypes", "unchecked"})
        @Override public int compare(WritableComparable a, WritableComparable b) { return b.compareTo(a); }
    }
    public static class ProductSortReducer extends Reducer<IntWritable, Text, Text, NullWritable> {
        protected void setup(Context c) throws IOException, InterruptedException {
            c.write(new Text("product_id,product_name,total_units_sold"), NullWritable.get());
        }
        protected void reduce(IntWritable units, Iterable<Text> values, Context c) throws IOException, InterruptedException {
            List<String> products = new ArrayList<>();
            for (Text v : values) products.add(v.toString());
            Collections.sort(products);   // ties ordered by product_id
            for (String p : products) c.write(new Text(p + "," + units.get()), NullWritable.get());
        }
    }
    public static void main(String[] args) throws Exception {
        Path tmp = new Path(args[1] + "_tmp");
        Job sum = Job.getInstance();
        sum.setJobName("product totals");
        sum.setJarByClass(ProductPerformanceJob.class);
        sum.setMapperClass(ProductMapper.class);
        sum.setCombinerClass(ProductReducer.class);
        sum.setReducerClass(ProductReducer.class);
        sum.setOutputKeyClass(Text.class);
        sum.setOutputValueClass(IntWritable.class);
        FileInputFormat.addInputPath(sum, new Path(args[0]));
        FileOutputFormat.setOutputPath(sum, tmp);
        if (!sum.waitForCompletion(true)) System.exit(1);

        Job sort = Job.getInstance();
        sort.setJobName("product sort");
        sort.setJarByClass(ProductPerformanceJob.class);
        sort.setMapperClass(ProductSortMapper.class);
        sort.setSortComparatorClass(Descending.class);
        sort.setReducerClass(ProductSortReducer.class);
        sort.setNumReduceTasks(1);
        sort.setMapOutputKeyClass(IntWritable.class);
        sort.setMapOutputValueClass(Text.class);
        sort.setOutputKeyClass(Text.class);
        sort.setOutputValueClass(NullWritable.class);
        FileInputFormat.addInputPath(sort, tmp);
        FileOutputFormat.setOutputPath(sort, new Path(args[1]));
        System.exit(sort.waitForCompletion(true) ? 0 : 1);
    }
}
