import java.math.BigDecimal;
import java.time.LocalDate;
import java.util.*;

/** CSV parsing (handles quoted commas), validation and money helpers. */
public class Csv {
    public static String[] parse(String line) {
        List<String> out = new ArrayList<>();
        StringBuilder sb = new StringBuilder();
        boolean quoted = false;
        for (int i = 0; i < line.length(); i++) {
            char c = line.charAt(i);
            if (c == '"') {
                if (quoted && i + 1 < line.length() && line.charAt(i + 1) == '"') { sb.append('"'); i++; }
                else quoted = !quoted;
            } else if (c == ',' && !quoted) { out.add(sb.toString().trim()); sb.setLength(0); }
            else sb.append(c);
        }
        out.add(sb.toString().trim());
        return out.toArray(new String[0]);
    }
    public static String quote(String s) {
        return s.contains(",") || s.contains("\"") ? "\"" + s.replace("\"", "\"\"") + "\"" : s;
    }
    /** Money is kept as whole cents so that sums are exact. Throws on bad input. */
    public static long cents(String s) { return new BigDecimal(s).movePointRight(2).longValueExact(); }
    public static String money(long cents) { return BigDecimal.valueOf(cents, 2).toPlainString(); }
    public static void date(String s) { LocalDate.parse(s); }
}
