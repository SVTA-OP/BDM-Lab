public class CustomerSpendingJob {
public static class SpendingMapper extends Mapper<LongWritable, Text, Text,FloatWritable> {
// Extract customer_id and total_amount
}
public static class SpendingReducer extends Reducer<Text, FloatWritable, Text,FloatWritable> {
// Sum spending per customer
}
public static void main(String[] args) throws Exception {
// Job configuration
}
}