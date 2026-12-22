import java.io.*;
import org.apache.hadoop.io.WritableComparable;

/** Composite key (customer_id, date), sorted by customer then date. */
public class CompositeWritable implements WritableComparable<CompositeWritable> {
    private String first = "", second = "";
    public CompositeWritable() {}
    public CompositeWritable(String first, String second) { this.first = first; this.second = second; }
    public String getFirst() { return first; }
    public String getSecond() { return second; }
    public void write(DataOutput out) throws IOException { out.writeUTF(first); out.writeUTF(second); }
    public void readFields(DataInput in) throws IOException { first = in.readUTF(); second = in.readUTF(); }
    public int compareTo(CompositeWritable o) {
        int c = first.compareTo(o.first);
        return c != 0 ? c : second.compareTo(o.second);
    }
    @Override public int hashCode() { return 31 * first.hashCode() + second.hashCode(); }
    @Override public boolean equals(Object o) {
        return o instanceof CompositeWritable && compareTo((CompositeWritable) o) == 0;
    }
}
