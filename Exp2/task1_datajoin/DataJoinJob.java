import java.io.*;
import java.net.URI;
import java.util.*;
import org.apache.hadoop.fs.Path;
import org.apache.hadoop.io.*;
import org.apache.hadoop.mapreduce.*;
import org.apache.hadoop.mapreduce.lib.input.*;
import org.apache.hadoop.mapreduce.lib.output.FileOutputFormat;

/**
 * Map-side join for the small tables (customers, goods) via the distributed cache,
 * reduce-side join of receipts with items on receipt_id.
 * Output: receipt,customer,date,total_cents,first_flag,product,name,category,qty,price_cents
 */
public class DataJoinJob {
    static Map<String, String[]> load(String file) throws IOException {
        Map<String, String[]> m = new HashMap<>();
        try (BufferedReader r = new BufferedReader(new FileReader(file))) {
            String line;
            while ((line = r.readLine()) != null) {
                String[] f = Csv.parse(line);
                if (f.length >= 3 && !f[0].isEmpty()) m.put(f[0], f);
            }
        }
        return m;
    }

    public static class ReceiptCustomerMapper extends Mapper<LongWritable, Text, Text, Text> {
        private Map<String, String[]> customers;
        protected void setup(Context c) throws IOException { customers = load("customers.csv"); }
        protected void map(LongWritable k, Text v, Context c) throws IOException, InterruptedException {
            String[] f = Csv.parse(v.toString());
            if (f[0].equals("receipt_id") || v.toString().trim().isEmpty()) return;
            c.getCounter("DQ", "receipts_read").increment(1);
            try {
                if (f.length < 4 || f[0].isEmpty()) throw new IllegalArgumentException();
                Csv.date(f[2]);
                long total = Csv.cents(f[3]);
                if (!customers.containsKey(f[1])) { c.getCounter("DQ", "receipts_unknown_customer").increment(1); return; }
                c.write(new Text(f[0]), new Text("R\t" + f[1] + "," + f[2] + "," + total));
            } catch (RuntimeException e) { c.getCounter("DQ", "receipts_malformed").increment(1); }
        }
    }

    public static class ItemGoodsMapper extends Mapper<LongWritable, Text, Text, Text> {
        private Map<String, String[]> goods;
        protected void setup(Context c) throws IOException { goods = load("goods.csv"); }
        protected void map(LongWritable k, Text v, Context c) throws IOException, InterruptedException {
            String[] f = Csv.parse(v.toString());
            if (f[0].equals("receipt_id") || v.toString().trim().isEmpty()) return;
            c.getCounter("DQ", "items_read").increment(1);
            try {
                int qty = Integer.parseInt(f[2]);
                long price = Csv.cents(f[3]);
                if (qty <= 0) throw new IllegalArgumentException();
                String[] g = goods.get(f[1]);
                if (g == null) { c.getCounter("DQ", "items_unknown_product").increment(1); return; }
                c.write(new Text(f[0]), new Text("I\t" + f[1] + "," + Csv.quote(g[1]) + ","
                        + Csv.quote(g[2]) + "," + qty + "," + price));
            } catch (RuntimeException e) { c.getCounter("DQ", "items_malformed").increment(1); }
        }
    }

    public static class JoinReducer extends Reducer<Text, Text, Text, NullWritable> {
        protected void reduce(Text key, Iterable<Text> values, Context c) throws IOException, InterruptedException {
            String receipt = null;
            List<String> items = new ArrayList<>();
            for (Text t : values) {
                String[] p = t.toString().split("\t", 2);
                if (p[0].equals("R")) receipt = p[1]; else items.add(p[1]);
            }
            if (receipt == null) { c.getCounter("DQ", "items_without_receipt").increment(items.size()); return; }
            if (items.isEmpty()) { c.getCounter("DQ", "receipts_without_items").increment(1); items.add(",,,0,0"); }
            int first = 1;   // lets later jobs count each receipt total exactly once
            for (String item : items) {
                c.write(new Text(key + "," + receipt + "," + first + "," + item), NullWritable.get());
                first = 0;
            }
        }
    }

    public static void main(String[] args) throws Exception {
        Job job = Job.getInstance();
        job.setJobName("bakery data join");
        job.setJarByClass(DataJoinJob.class);
        String in = args[0];
        job.addCacheFile(new URI(in + "/customers.csv#customers.csv"));
        job.addCacheFile(new URI(in + "/goods.csv#goods.csv"));
        MultipleInputs.addInputPath(job, new Path(in, "receipts.csv"), TextInputFormat.class, ReceiptCustomerMapper.class);
        MultipleInputs.addInputPath(job, new Path(in, "items.csv"), TextInputFormat.class, ItemGoodsMapper.class);
        job.setReducerClass(JoinReducer.class);
        job.setMapOutputKeyClass(Text.class);
        job.setMapOutputValueClass(Text.class);
        job.setOutputKeyClass(Text.class);
        job.setOutputValueClass(NullWritable.class);
        FileOutputFormat.setOutputPath(job, new Path(args[1]));
        System.exit(job.waitForCompletion(true) ? 0 : 1);
    }
}
