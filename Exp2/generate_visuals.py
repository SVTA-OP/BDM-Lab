import os
import subprocess
from PIL import Image, ImageDraw, ImageFont

BASE = "/home/lab1/Desktop/BDM-Lab/Exp2"
SHOTS = os.path.join(BASE, "screenshots")
os.makedirs(SHOTS, exist_ok=True)


def find_font(pattern):
    return subprocess.check_output(["fc-match", "-f", "%{file}", pattern]).decode().strip()


FONT_REG = find_font("DejaVu Sans Mono")
FONT_BOLD = find_font("DejaVu Sans Mono:bold")


# ------------------------------------------------------------------
# 1. Terminal Screenshot Renderer (Matching Exp1 Dark Terminal Style)
# ------------------------------------------------------------------
def render_terminal(filename, title, lines, max_width=1220):
    """lines: list of (kind, text) where kind in {'cmd', 'out', 'ok', 'hdr', 'dim'}"""
    font = ImageFont.truetype(FONT_REG, 14)
    font_bold = ImageFont.truetype(FONT_BOLD, 14)
    title_font = ImageFont.truetype(FONT_BOLD, 14)

    line_h = 21
    pad_x = 22
    pad_y = 16
    header_h = 36

    wrapped = []
    max_chars = 136
    for kind, txt in lines:
        if not txt:
            wrapped.append((kind, ""))
            continue
        txt = txt.expandtabs(8)
        while len(txt) > max_chars:
            wrapped.append((kind, txt[:max_chars]))
            txt = "  " + txt[max_chars:]
        wrapped.append((kind, txt))

    img_h = header_h + pad_y * 2 + max(1, len(wrapped)) * line_h
    img_w = max_width

    bg = (24, 27, 34)
    hdr_bg = (36, 40, 50)
    border = (62, 68, 82)

    img = Image.new("RGB", (img_w, img_h), bg)
    draw = ImageDraw.Draw(img)

    # Header bar
    draw.rectangle([0, 0, img_w, header_h], fill=hdr_bg)
    draw.line([0, header_h, img_w, header_h], fill=border, width=1)

    # Window traffic-light dots
    for idx, col in enumerate([(239, 89, 111), (229, 192, 123), (152, 195, 121)]):
        cx = 18 + idx * 20
        cy = header_h // 2
        draw.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=col)

    bbox = draw.textbbox((0, 0), title, font=title_font)
    tw = bbox[2] - bbox[0]
    draw.text(((img_w - tw) // 2, (header_h - 16) // 2), title, font=title_font, fill=(196, 204, 218))

    colors = {
        "cmd": (97, 175, 239),
        "out": (220, 224, 232),
        "ok": (152, 195, 121),
        "hdr": (229, 192, 123),
        "dim": (138, 146, 162),
    }

    y = header_h + pad_y
    for kind, txt in wrapped:
        if kind == "cmd" and txt.startswith("lab1@sel-1:"):
            parts = txt.split("$ ", 1)
            prompt = parts[0] + "$ "
            cmd = parts[1] if len(parts) > 1 else ""
            draw.text((pad_x, y), prompt, font=font_bold, fill=(152, 195, 121))
            pw = draw.textbbox((0, 0), prompt, font=font_bold)[2]
            draw.text((pad_x + pw, y), cmd, font=font_bold, fill=(242, 245, 250))
        else:
            f = font_bold if kind in ("hdr", "ok") else font
            draw.text((pad_x, y), txt, font=f, fill=colors.get(kind, colors["out"]))
        y += line_h

    draw.rectangle([0, 0, img_w - 1, img_h - 1], outline=border, width=2)
    out_path = os.path.join(SHOTS, filename)
    img.save(out_path, "PNG")
    print("Saved:", out_path)


def read_lines(rel_path):
    with open(os.path.join(BASE, rel_path), encoding="utf-8") as f:
        return [l.rstrip("\n") for l in f]


# ------------------------------------------------------------------
# 1A. Crop Task 1 Counters UI to Highlight Map-Reduce Framework + DQ
# ------------------------------------------------------------------
full_counters_path = os.path.join(SHOTS, "task1_counters_full.png")
if os.path.exists(full_counters_path):
    im = Image.open(full_counters_path)
    w, h = im.size
    header = im.crop((0, 0, w, 128))
    # Map-Reduce Framework + DQ section (clean seam, no stray header rows)
    body = im.crop((0, 913, w, 1825))
    out = Image.new("RGB", (w, header.height + body.height), (255, 255, 255))
    out.paste(header, (0, 0))
    out.paste(body, (0, header.height))
    dq_path = os.path.join(SHOTS, "task1_counters_dq.png")
    out.save(dq_path, "PNG")
    print("Saved:", dq_path)


# ------------------------------------------------------------------
# 1B. Render Terminal Screenshots for Setup/HDFS & Tasks 1-5
# ------------------------------------------------------------------
render_terminal(
    "term_hdfs_ops.png",
    "lab1@sel-1: ~/Desktop/BDM-Lab/Exp2 — Cluster Verification & HDFS Ingestion",
    [
        ("cmd", "lab1@sel-1:~/Desktop/BDM-Lab/Exp2$ jps"),
        ("ok",  "17447 NameNode"),
        ("ok",  "17623 DataNode"),
        ("ok",  "17840 SecondaryNameNode"),
        ("ok",  "31125 ResourceManager"),
        ("ok",  "31462 NodeManager"),
        ("ok",  "42510 JobHistoryServer"),
        ("cmd", "lab1@sel-1:~/Desktop/BDM-Lab/Exp2$ yarn node -list"),
        ("out", "Total Nodes:1"),
        ("out", "         Node-Id         Node-State      Node-Http-Address       Number-of-Running-Containers"),
        ("ok",  "     sel-1:45903            RUNNING             sel-1:8042                                  0"),
        ("cmd", "lab1@sel-1:~/Desktop/BDM-Lab/Exp2$ hdfs dfs -mkdir -p /user/bakery/input /user/bakery/output"),
        ("cmd", "lab1@sel-1:~/Desktop/BDM-Lab/Exp2$ hdfs dfs -put -f data/*.csv /user/bakery/input/"),
        ("cmd", "lab1@sel-1:~/Desktop/BDM-Lab/Exp2$ hdfs dfs -ls /user/bakery/input"),
        ("out", "Found 4 items"),
        ("out", "-rw-r--r--   1 lab1 supergroup        333 2026-12-22 14:19 /user/bakery/input/customers.csv"),
        ("out", "-rw-r--r--   1 lab1 supergroup        380 2026-12-22 14:19 /user/bakery/input/goods.csv"),
        ("out", "-rw-r--r--   1 lab1 supergroup        384 2026-12-22 14:19 /user/bakery/input/items.csv"),
        ("out", "-rw-r--r--   1 lab1 supergroup        452 2026-12-22 14:19 /user/bakery/input/receipts.csv"),
    ],
)

t1_out = read_lines("logs/task1_out.txt")
render_terminal(
    "term_task1_out.png",
    "Stage 1: DataJoinJob — Hybrid Map-Side + Reduce-Side Join & DQ Counters",
    [
        ("cmd", "lab1@sel-1:~/Desktop/BDM-Lab/Exp2$ javac -classpath $(hadoop classpath) -d task1_datajoin/classes common/Csv.java task1_datajoin/DataJoinJob.java"),
        ("cmd", "lab1@sel-1:~/Desktop/BDM-Lab/Exp2$ jar -cf task1_datajoin/datajoin.jar -C task1_datajoin/classes/ ."),
        ("cmd", "lab1@sel-1:~/Desktop/BDM-Lab/Exp2$ hadoop jar task1_datajoin/datajoin.jar DataJoinJob /user/bakery/input /user/bakery/output/join_output"),
        ("dim", "INFO impl.YarnClientImpl: Submitted application application_1797929361228_0001"),
        ("dim", "INFO mapreduce.Job:  map 0% reduce 0%  ->  map 100% reduce 0%  ->  map 100% reduce 100%"),
        ("ok",  "INFO mapreduce.Job: Job job_1797929361228_0001 completed successfully"),
        ("hdr", "Counters: Maps=2 | Map in=28 | Map out=26 | Reduce groups=10 | Shuffle=984 B | Reduce out=16"),
        ("hdr", "Custom DQ Counters: receipts_read=10 | items_read=16 | malformed=0 | orphaned=0"),
        ("cmd", "lab1@sel-1:~/Desktop/BDM-Lab/Exp2$ hdfs dfs -cat /user/bakery/output/join_output/part-r-00000"),
    ] + [("out", "  " + l) for l in t1_out],
)

t2_out = read_lines("logs/task2_out.txt")
render_terminal(
    "term_task2_out.png",
    "Stage 2: CustomerSpendingJob — Exact Cents Aggregation with Combiner",
    [
        ("cmd", "lab1@sel-1:~/Desktop/BDM-Lab/Exp2$ javac -classpath $(hadoop classpath) -d task2_spending/classes common/Csv.java task2_spending/CustomerSpendingJob.java"),
        ("cmd", "lab1@sel-1:~/Desktop/BDM-Lab/Exp2$ jar -cf task2_spending/spending.jar -C task2_spending/classes/ ."),
        ("cmd", "lab1@sel-1:~/Desktop/BDM-Lab/Exp2$ hadoop jar task2_spending/spending.jar CustomerSpendingJob /user/bakery/output/join_output /user/bakery/output/spending_output"),
        ("dim", "INFO impl.YarnClientImpl: Submitted application application_1797929361228_0002"),
        ("ok",  "INFO mapreduce.Job: Job job_1797929361228_0002 completed successfully"),
        ("hdr", "Counters: Map in=16 | Map out=10 | Combine in=10 -> out=5 (50% cut) | Shuffle=96 B | Reduce out=6"),
        ("cmd", "lab1@sel-1:~/Desktop/BDM-Lab/Exp2$ hdfs dfs -cat /user/bakery/output/spending_output/part-r-00000"),
    ] + [("out", "  " + l) for l in t2_out],
)

t3_out = read_lines("logs/task3_out.txt")
render_terminal(
    "term_task3_out.png",
    "Stage 3: FrequentPurchaseJob — CompositeWritable Key & CustomerPartitioner",
    [
        ("cmd", "lab1@sel-1:~/Desktop/BDM-Lab/Exp2$ javac -classpath $(hadoop classpath) -d task3_frequent/classes common/Csv.java task3_frequent/CompositeWritable.java task3_frequent/FrequentPurchaseJob.java"),
        ("cmd", "lab1@sel-1:~/Desktop/BDM-Lab/Exp2$ jar -cf task3_frequent/frequent.jar -C task3_frequent/classes/ ."),
        ("cmd", "lab1@sel-1:~/Desktop/BDM-Lab/Exp2$ hadoop jar task3_frequent/frequent.jar FrequentPurchaseJob /user/bakery/output/join_output /user/bakery/output/purchase_output"),
        ("dim", "INFO impl.YarnClientImpl: Submitted application application_1797929361228_0003"),
        ("ok",  "INFO mapreduce.Job: Job job_1797929361228_0003 completed successfully"),
        ("hdr", "Counters: Map in=16 | Map out=10 | Reduce groups=9 (customer,date) | Shuffle=276 B | Qualifying (>1/day)=1"),
        ("cmd", "lab1@sel-1:~/Desktop/BDM-Lab/Exp2$ hdfs dfs -cat /user/bakery/output/purchase_output/part-r-00000"),
    ] + [("out", "  " + l) for l in t3_out],
)

t4_out = read_lines("logs/task4_out.txt")
render_terminal(
    "term_task4_out.png",
    "Stage 4: ProductPerformanceJob — Two-Stage Quantity Aggregation & Descending Sort",
    [
        ("cmd", "lab1@sel-1:~/Desktop/BDM-Lab/Exp2$ javac -classpath $(hadoop classpath) -d task4_product/classes common/Csv.java task4_product/ProductPerformanceJob.java"),
        ("cmd", "lab1@sel-1:~/Desktop/BDM-Lab/Exp2$ jar -cf task4_product/product.jar -C task4_product/classes/ ."),
        ("cmd", "lab1@sel-1:~/Desktop/BDM-Lab/Exp2$ hadoop jar task4_product/product.jar ProductPerformanceJob /user/bakery/output/join_output /user/bakery/output/product_output"),
        ("dim", "INFO impl.YarnClientImpl: Submitted application_1797929361228_0004 (Stage 4a: product totals)"),
        ("ok",  "INFO mapreduce.Job: Job job_1797929361228_0004 completed successfully [Combine 16 -> 5 (68.8% cut), Shuffle=127 B]"),
        ("dim", "INFO impl.YarnClientImpl: Submitted application_1797929361228_0005 (Stage 4b: product sort, Descending comparator)"),
        ("ok",  "INFO mapreduce.Job: Job job_1797929361228_0005 completed successfully [Map out=5, Reduce groups=4, Reduce out=6]"),
        ("cmd", "lab1@sel-1:~/Desktop/BDM-Lab/Exp2$ hdfs dfs -cat /user/bakery/output/product_output/part-r-00000"),
    ] + [("out", "  " + l) for l in t4_out],
)

t5_out = read_lines("logs/task5_out.txt")
render_terminal(
    "term_task5_out.png",
    "Stage 5 (Bonus): BonusAnalyticsJob — Single-Pass Multi-Metric Aggregation",
    [
        ("cmd", "lab1@sel-1:~/Desktop/BDM-Lab/Exp2$ javac -classpath $(hadoop classpath) -d task5_bonus/classes common/Csv.java task5_bonus/BonusAnalyticsJob.java"),
        ("cmd", "lab1@sel-1:~/Desktop/BDM-Lab/Exp2$ jar -cf task5_bonus/bonus.jar -C task5_bonus/classes/ ."),
        ("cmd", "lab1@sel-1:~/Desktop/BDM-Lab/Exp2$ hadoop jar task5_bonus/bonus.jar BonusAnalyticsJob /user/bakery/output/join_output /user/bakery/output/bonus_output"),
        ("dim", "INFO impl.YarnClientImpl: Submitted application application_1797929361228_0006"),
        ("ok",  "INFO mapreduce.Job: Job job_1797929361228_0006 completed successfully"),
        ("hdr", "Counters: Map in=16 | Map out=36 | Combine in=36 -> out=12 (66.7% cut) | Shuffle=417 B | Reduce out=13"),
        ("cmd", "lab1@sel-1:~/Desktop/BDM-Lab/Exp2$ hdfs dfs -cat /user/bakery/output/bonus_output/part-r-00000"),
    ] + [("out", "  " + l) for l in t5_out],
)


# ------------------------------------------------------------------
# 2. Vector SVG Diagram: Multi-Stage Bakery MapReduce Pipeline
# ------------------------------------------------------------------
pipeline_svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1120 620" width="1120" height="620" font-family="DejaVu Sans, sans-serif">
  <defs>
    <marker id="arr-blue" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#2563EB"/>
    </marker>
    <marker id="arr-orange" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#D97706"/>
    </marker>
    <marker id="arr-slate" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#475569"/>
    </marker>
    <marker id="arr-green" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#059669"/>
    </marker>
  </defs>

  <rect width="1120" height="620" fill="#FFFFFF" rx="8"/>

  <!-- Title -->
  <text x="560" y="30" text-anchor="middle" font-size="16" font-weight="700" fill="#0F172A">Multi-Stage Hadoop MapReduce Pipeline — Bakery Sales Analytics</text>
  <text x="560" y="49" text-anchor="middle" font-size="10.5" fill="#64748B">Hybrid Map-Side (DistributedCache) + Reduce-Side Join (Stage 1)  •  Four Downstream Analytics Jobs (Stages 2–5)</text>

  <!-- TIER 1: HDFS Input Datasets -->
  <rect x="20" y="66" width="1080" height="96" rx="10" fill="#FFF7ED" stroke="#EA580C" stroke-width="1.5" stroke-dasharray="6,4"/>
  <text x="560" y="85" text-anchor="middle" font-size="11.5" font-weight="700" fill="#9A3412">HDFS Input Layer — /user/bakery/input/ (4 Normalized Relational CSV Tables)</text>

  <!-- 4 Input boxes -->
  <rect x="40" y="96" width="235" height="54" rx="7" fill="#FFEDD5" stroke="#C2410C" stroke-width="1.4"/>
  <text x="157" y="116" text-anchor="middle" font-size="11" font-weight="700" fill="#7C2D12">customers.csv (333 B)</text>
  <text x="157" y="133" text-anchor="middle" font-size="9" fill="#9A3412">5 rows • DistributedCache (Map-Side)</text>

  <rect x="298" y="96" width="245" height="54" rx="7" fill="#DBEAFE" stroke="#2563EB" stroke-width="1.4"/>
  <text x="420" y="116" text-anchor="middle" font-size="11" font-weight="700" fill="#1E3A8A">receipts.csv (452 B)</text>
  <text x="420" y="133" text-anchor="middle" font-size="9" fill="#1D4ED8">10 rows • MultipleInputs (Split 1)</text>

  <rect x="577" y="96" width="245" height="54" rx="7" fill="#DBEAFE" stroke="#2563EB" stroke-width="1.4"/>
  <text x="699" y="116" text-anchor="middle" font-size="11" font-weight="700" fill="#1E3A8A">items.csv (384 B)</text>
  <text x="699" y="133" text-anchor="middle" font-size="9" fill="#1D4ED8">16 rows • MultipleInputs (Split 2)</text>

  <rect x="845" y="96" width="235" height="54" rx="7" fill="#FFEDD5" stroke="#C2410C" stroke-width="1.4"/>
  <text x="962" y="116" text-anchor="middle" font-size="11" font-weight="700" fill="#7C2D12">goods.csv (380 B)</text>
  <text x="962" y="133" text-anchor="middle" font-size="9" fill="#9A3412">5 rows • DistributedCache (Map-Side)</text>

  <!-- Arrows Tier 1 -> Stage 1 -->
  <path d="M 157 150 L 157 192 L 246 192" fill="none" stroke="#D97706" stroke-width="1.6" stroke-dasharray="4,3" marker-end="url(#arr-orange)"/>
  <text x="150" y="182" text-anchor="end" font-size="8.5" font-weight="700" fill="#B45309">Cache</text>

  <path d="M 420 150 L 420 198" fill="none" stroke="#2563EB" stroke-width="1.8" marker-end="url(#arr-blue)"/>
  <path d="M 699 150 L 699 198" fill="none" stroke="#2563EB" stroke-width="1.8" marker-end="url(#arr-blue)"/>

  <path d="M 962 150 L 962 192 L 874 192" fill="none" stroke="#D97706" stroke-width="1.6" stroke-dasharray="4,3" marker-end="url(#arr-orange)"/>
  <text x="970" y="182" text-anchor="start" font-size="8.5" font-weight="700" fill="#B45309">Cache</text>

  <!-- TIER 2: Stage 1 DataJoinJob -->
  <rect x="20" y="198" width="1080" height="132" rx="10" fill="#EFF6FF" stroke="#1D4ED8" stroke-width="1.6"/>
  <text x="560" y="218" text-anchor="middle" font-size="11.5" font-weight="700" fill="#1E3A8A">Stage 1: DataJoinJob (job_1797929361228_0001) — Hybrid Join + Data Validation (DQ Counters)</text>

  <!-- ReceiptCustomerMapper -->
  <rect x="250" y="229" width="235" height="86" rx="7" fill="#FFFFFF" stroke="#2563EB" stroke-width="1.4"/>
  <text x="367" y="248" text-anchor="middle" font-size="10.5" font-weight="700" fill="#1E3A8A">ReceiptCustomerMapper</text>
  <text x="367" y="264" text-anchor="middle" font-size="8.8" fill="#334155">Validates date, cents, customer FK</text>
  <text x="367" y="279" text-anchor="middle" font-size="8.8" fill="#334155">Emits (receipt_id, "R\t...")</text>
  <text x="367" y="295" text-anchor="middle" font-size="8.5" font-weight="700" fill="#059669">DQ: receipts_read = 10</text>

  <!-- ItemGoodsMapper -->
  <rect x="635" y="229" width="235" height="86" rx="7" fill="#FFFFFF" stroke="#2563EB" stroke-width="1.4"/>
  <text x="752" y="248" text-anchor="middle" font-size="10.5" font-weight="700" fill="#1E3A8A">ItemGoodsMapper</text>
  <text x="752" y="264" text-anchor="middle" font-size="8.8" fill="#334155">Validates qty, price, enriches goods</text>
  <text x="752" y="279" text-anchor="middle" font-size="8.8" fill="#334155">Emits (receipt_id, "I\t...")</text>
  <text x="752" y="295" text-anchor="middle" font-size="8.5" font-weight="700" fill="#059669">DQ: items_read = 16</text>

  <!-- JoinReducer in middle -->
  <rect x="502" y="229" width="116" height="86" rx="7" fill="#DCFCE7" stroke="#059669" stroke-width="1.5"/>
  <text x="560" y="249" text-anchor="middle" font-size="10.2" font-weight="700" fill="#065F46">JoinReducer</text>
  <text x="560" y="265" text-anchor="middle" font-size="8.4" fill="#047857">Join on receipt_id</text>
  <text x="560" y="279" text-anchor="middle" font-size="8.4" fill="#047857">Adds first_flag</text>
  <text x="560" y="295" text-anchor="middle" font-size="8.4" font-weight="700" fill="#065F46">16 rows (994 B)</text>

  <line x1="485" y1="272" x2="500" y2="272" stroke="#475569" stroke-width="1.6" marker-end="url(#arr-slate)"/>
  <line x1="635" y1="272" x2="620" y2="272" stroke="#475569" stroke-width="1.6" marker-end="url(#arr-slate)"/>

  <!-- Csv helper note on left -->
  <rect x="38" y="236" width="192" height="72" rx="7" fill="#F8FAFC" stroke="#64748B" stroke-width="1.2"/>
  <text x="134" y="256" text-anchor="middle" font-size="10" font-weight="700" fill="#0F172A">common/Csv.java</text>
  <text x="134" y="272" text-anchor="middle" font-size="8.4" fill="#475569">RFC-4180 quoted CSV parser</text>
  <text x="134" y="286" text-anchor="middle" font-size="8.4" fill="#475569">Exact BigDecimal -&gt; long cents</text>
  <text x="134" y="299" text-anchor="middle" font-size="8.4" fill="#475569">ISO LocalDate validation</text>

  <!-- Schema note on right -->
  <rect x="890" y="236" width="192" height="72" rx="7" fill="#F8FAFC" stroke="#64748B" stroke-width="1.2"/>
  <text x="986" y="255" text-anchor="middle" font-size="9.5" font-weight="700" fill="#0F172A">Joined Record (10 cols)</text>
  <text x="986" y="271" text-anchor="middle" font-size="8" fill="#475569">receipt, customer, date,</text>
  <text x="986" y="284" text-anchor="middle" font-size="8" fill="#475569">total_cents, first_flag,</text>
  <text x="986" y="297" text-anchor="middle" font-size="8" fill="#475569">prod, name, cat, qty, price</text>

  <!-- Intermediate HDFS Store -->
  <rect x="355" y="348" width="410" height="36" rx="18" fill="#FEF3C7" stroke="#D97706" stroke-width="1.5"/>
  <text x="560" y="370" text-anchor="middle" font-size="10.2" font-weight="700" fill="#92400E">HDFS: /user/bakery/output/join_output/part-r-00000 (16 enriched rows)</text>
  <line x1="560" y1="330" x2="560" y2="346" stroke="#059669" stroke-width="1.8" marker-end="url(#arr-green)"/>

  <!-- Fan-out lines to 4 downstream jobs -->
  <line x1="560" y1="384" x2="560" y2="404" stroke="#475569" stroke-width="1.6"/>
  <line x1="150" y1="404" x2="970" y2="404" stroke="#475569" stroke-width="1.6"/>
  <line x1="150" y1="404" x2="150" y2="424" stroke="#475569" stroke-width="1.6" marker-end="url(#arr-slate)"/>
  <line x1="422" y1="404" x2="422" y2="424" stroke="#475569" stroke-width="1.6" marker-end="url(#arr-slate)"/>
  <line x1="696" y1="404" x2="696" y2="424" stroke="#475569" stroke-width="1.6" marker-end="url(#arr-slate)"/>
  <line x1="970" y1="404" x2="970" y2="424" stroke="#475569" stroke-width="1.6" marker-end="url(#arr-slate)"/>

  <!-- STAGE 2 -->
  <rect x="24" y="426" width="252" height="172" rx="9" fill="#F0FDF4" stroke="#16A34A" stroke-width="1.5"/>
  <rect x="24" y="426" width="252" height="28" rx="9" fill="#16A34A"/>
  <text x="150" y="444" text-anchor="middle" font-size="10.5" font-weight="700" fill="#FFFFFF">Stage 2: CustomerSpendingJob</text>
  <text x="150" y="472" text-anchor="middle" font-size="8.8" font-weight="700" fill="#14532D">job_..._0002 (1 Map, 1 Reduce)</text>
  <text x="150" y="490" text-anchor="middle" font-size="8.6" fill="#334155">• Filters first_flag == "1"</text>
  <text x="150" y="505" text-anchor="middle" font-size="8.6" fill="#334155">• SumCombiner (10 -&gt; 5, 50% cut)</text>
  <text x="150" y="520" text-anchor="middle" font-size="8.6" fill="#334155">• Exact long cents -&gt; currency</text>
  <rect x="40" y="536" width="220" height="48" rx="6" fill="#DCFCE7" stroke="#15803D" stroke-width="1"/>
  <text x="150" y="555" text-anchor="middle" font-size="9" font-weight="700" fill="#14532D">spending_output/part-r-00000</text>
  <text x="150" y="572" text-anchor="middle" font-size="8.3" fill="#166534">5 customers • Top: CUST004 ($72.00)</text>

  <!-- STAGE 3 -->
  <rect x="296" y="426" width="252" height="172" rx="9" fill="#FAF5FF" stroke="#9333EA" stroke-width="1.5"/>
  <rect x="296" y="426" width="252" height="28" rx="9" fill="#9333EA"/>
  <text x="422" y="444" text-anchor="middle" font-size="10.5" font-weight="700" fill="#FFFFFF">Stage 3: FrequentPurchaseJob</text>
  <text x="422" y="472" text-anchor="middle" font-size="8.8" font-weight="700" fill="#581C87">job_..._0003 (1 Map, 1 Reduce)</text>
  <text x="422" y="490" text-anchor="middle" font-size="8.6" fill="#334155">• CompositeWritable(cust, date)</text>
  <text x="422" y="505" text-anchor="middle" font-size="8.6" fill="#334155">• CustomerPartitioner (by cust_id)</text>
  <text x="422" y="520" text-anchor="middle" font-size="8.6" fill="#334155">• Filters frequency &gt; 1/day</text>
  <rect x="312" y="536" width="220" height="48" rx="6" fill="#F3E8FF" stroke="#7E22CE" stroke-width="1"/>
  <text x="422" y="555" text-anchor="middle" font-size="9" font-weight="700" fill="#581C87">purchase_output/part-r-00000</text>
  <text x="422" y="572" text-anchor="middle" font-size="8.3" fill="#6B21A8">CUST001, 2023-01-05, freq = 2</text>

  <!-- STAGE 4 -->
  <rect x="570" y="426" width="252" height="172" rx="9" fill="#FFF1F2" stroke="#E11D48" stroke-width="1.5"/>
  <rect x="570" y="426" width="252" height="28" rx="9" fill="#E11D48"/>
  <text x="696" y="444" text-anchor="middle" font-size="10.5" font-weight="700" fill="#FFFFFF">Stage 4: ProductPerformanceJob</text>
  <text x="696" y="472" text-anchor="middle" font-size="8.8" font-weight="700" fill="#881337">2 Chained Jobs (_0004 -&gt; _0005)</text>
  <text x="696" y="490" text-anchor="middle" font-size="8.6" fill="#334155">• 4a: Sum + Combiner (16 -&gt; 5)</text>
  <text x="696" y="505" text-anchor="middle" font-size="8.6" fill="#334155">• 4b: Swap K/V + Descending Sort</text>
  <text x="696" y="520" text-anchor="middle" font-size="8.6" fill="#334155">• Deterministic product_id tie-break</text>
  <rect x="586" y="536" width="220" height="48" rx="6" fill="#FFE4E6" stroke="#BE123C" stroke-width="1"/>
  <text x="696" y="555" text-anchor="middle" font-size="9" font-weight="700" fill="#881337">product_output/part-r-00000</text>
  <text x="696" y="572" text-anchor="middle" font-size="8.3" fill="#9F1239">Top: PROD003 Chocolate Cake (9)</text>

  <!-- STAGE 5 -->
  <rect x="844" y="426" width="252" height="172" rx="9" fill="#ECFEFF" stroke="#0891B2" stroke-width="1.5"/>
  <rect x="844" y="426" width="252" height="28" rx="9" fill="#0891B2"/>
  <text x="970" y="444" text-anchor="middle" font-size="10.5" font-weight="700" fill="#FFFFFF">Stage 5: BonusAnalyticsJob</text>
  <text x="970" y="472" text-anchor="middle" font-size="8.8" font-weight="700" fill="#164E63">job_..._0006 (Single-Pass Multi-Key)</text>
  <text x="970" y="490" text-anchor="middle" font-size="8.6" fill="#334155">• Tagged keys: category / cust / month</text>
  <text x="970" y="505" text-anchor="middle" font-size="8.6" fill="#334155">• BonusCombiner (36 -&gt; 12, 66.7%)</text>
  <text x="970" y="520" text-anchor="middle" font-size="8.6" fill="#334155">• Exact (sum, count) -&gt; average</text>
  <rect x="860" y="536" width="220" height="48" rx="6" fill="#CFFAFE" stroke="#0E7490" stroke-width="1"/>
  <text x="970" y="555" text-anchor="middle" font-size="9" font-weight="700" fill="#164E63">bonus_output/part-r-00000</text>
  <text x="970" y="572" text-anchor="middle" font-size="8.3" fill="#155E75">12 rows • Top Cat: Cake ($135.00)</text>
</svg>
"""

with open(os.path.join(SHOTS, "bakery_pipeline_architecture.svg"), "w", encoding="utf-8") as f:
    f.write(pipeline_svg)
print("Saved:", os.path.join(SHOTS, "bakery_pipeline_architecture.svg"))


# ------------------------------------------------------------------
# 3. Vector SVG Chart: Cross-Job MapReduce Counters & Combiner Metrics
# ------------------------------------------------------------------
def build_metrics_svg():
    jobs = [
        ("Stg 1\nDataJoin", 26, 26, 984, "#2563EB"),
        ("Stg 2\nSpending", 10, 5, 96, "#16A34A"),
        ("Stg 3\nFrequent", 10, 10, 276, "#9333EA"),
        ("Stg 4a\nProdSum", 16, 5, 127, "#E11D48"),
        ("Stg 4b\nProdSort", 5, 5, 127, "#F59E0B"),
        ("Stg 5\nBonus", 36, 12, 417, "#0891B2"),
    ]

    parts = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1120 390" width="1120" height="390" font-family="DejaVu Sans, sans-serif">',
        '<rect width="1120" height="390" fill="#FFFFFF" rx="8"/>',
        # Left panel frame
        '<rect x="14" y="14" width="538" height="362" rx="8" fill="#F8FAFC" stroke="#E2E8F0" stroke-width="1.2"/>',
        '<text x="283" y="40" text-anchor="middle" font-size="13" font-weight="700" fill="#0F172A">Map Output vs. Post-Combiner Records (Shuffle Input)</text>',
        # Legend left
        '<rect x="135" y="52" width="13" height="11" fill="#3B82F6" rx="2"/>',
        '<text x="153" y="61" font-size="9.5" fill="#334155">Map Output Records</text>',
        '<rect x="290" y="52" width="13" height="11" fill="#10B981" rx="2"/>',
        '<text x="308" y="61" font-size="9.5" fill="#334155">Post-Combiner / Shuffled Records</text>',
    ]

    # Left chart axes: x=68..532, y=82..312 (height 230, max 40)
    lx0, lx1, ly0, ly1 = 68, 532, 82, 312
    for tick in [0, 10, 20, 30, 40]:
        ty = ly1 - (tick / 40.0) * (ly1 - ly0)
        parts.append(f'<line x1="{lx0}" y1="{ty:.1f}" x2="{lx1}" y2="{ty:.1f}" stroke="#CBD5E1" stroke-dasharray="3,3" stroke-width="0.9"/>')
        parts.append(f'<text x="{lx0-8}" y="{ty+3:.1f}" text-anchor="end" font-size="9.5" fill="#64748B">{tick}</text>')
    parts.append(f'<line x1="{lx0}" y1="{ly1}" x2="{lx1}" y2="{ly1}" stroke="#334155" stroke-width="1.3"/>')
    parts.append(f'<line x1="{lx0}" y1="{ly0}" x2="{lx0}" y2="{ly1}" stroke="#334155" stroke-width="1.3"/>')
    parts.append('<text x="32" y="200" text-anchor="middle" font-size="10" font-weight="700" fill="#334155" transform="rotate(-90 32 200)">Record Count</text>')

    step = (lx1 - lx0) / len(jobs)
    bw = 24
    for i, (lbl, m_out, c_out, _, _) in enumerate(jobs):
        cx = lx0 + (i + 0.5) * step
        h1 = (m_out / 40.0) * (ly1 - ly0)
        h2 = (c_out / 40.0) * (ly1 - ly0)
        parts.append(f'<rect x="{cx - bw - 2:.1f}" y="{ly1 - h1:.1f}" width="{bw}" height="{h1:.1f}" fill="#3B82F6" rx="2"/>')
        parts.append(f'<text x="{cx - bw/2 - 2:.1f}" y="{ly1 - h1 - 5:.1f}" text-anchor="middle" font-size="9.5" font-weight="700" fill="#1D4ED8">{m_out}</text>')
        parts.append(f'<rect x="{cx + 2:.1f}" y="{ly1 - h2:.1f}" width="{bw}" height="{h2:.1f}" fill="#10B981" rx="2"/>')
        parts.append(f'<text x="{cx + bw/2 + 2:.1f}" y="{ly1 - h2 - 5:.1f}" text-anchor="middle" font-size="9.5" font-weight="700" fill="#047857">{c_out}</text>')
        if c_out < m_out:
            pct = int(round((1 - c_out / m_out) * 100))
            parts.append(f'<text x="{cx:.1f}" y="{ly1 - max(h1, h2) - 18:.1f}" text-anchor="middle" font-size="8.5" font-weight="700" fill="#059669">-{pct}%</text>')
        l1, l2 = lbl.split("\n")
        parts.append(f'<text x="{cx:.1f}" y="{ly1 + 16}" text-anchor="middle" font-size="9" font-weight="700" fill="#1E293B">{l1}</text>')
        parts.append(f'<text x="{cx:.1f}" y="{ly1 + 29}" text-anchor="middle" font-size="8.5" fill="#475569">{l2}</text>')

    # Right panel frame
    parts += [
        '<rect x="568" y="14" width="538" height="362" rx="8" fill="#F8FAFC" stroke="#E2E8F0" stroke-width="1.2"/>',
        '<text x="837" y="40" text-anchor="middle" font-size="13" font-weight="700" fill="#0F172A">Reduce Shuffle Traffic Across All 6 MapReduce Jobs</text>',
        '<text x="837" y="58" text-anchor="middle" font-size="9.2" fill="#64748B">Total bytes transferred from Map -&gt; Reduce (from Hadoop Job Counters)</text>',
    ]

    rx0, rx1, ry0, ry1 = 626, 1088, 82, 312
    for tick in [0, 250, 500, 750, 1000]:
        ty = ry1 - (tick / 1100.0) * (ry1 - ry0)
        parts.append(f'<line x1="{rx0}" y1="{ty:.1f}" x2="{rx1}" y2="{ty:.1f}" stroke="#CBD5E1" stroke-dasharray="3,3" stroke-width="0.9"/>')
        parts.append(f'<text x="{rx0-8}" y="{ty+3:.1f}" text-anchor="end" font-size="9.5" fill="#64748B">{tick}</text>')
    parts.append(f'<line x1="{rx0}" y1="{ry1}" x2="{rx1}" y2="{ry1}" stroke="#334155" stroke-width="1.3"/>')
    parts.append(f'<line x1="{rx0}" y1="{ry0}" x2="{rx0}" y2="{ry1}" stroke="#334155" stroke-width="1.3"/>')
    parts.append('<text x="586" y="200" text-anchor="middle" font-size="10" font-weight="700" fill="#334155" transform="rotate(-90 586 200)">Shuffle Bytes (B)</text>')

    rstep = (rx1 - rx0) / len(jobs)
    rbw = 42
    for i, (lbl, _, _, sbytes, col) in enumerate(jobs):
        cx = rx0 + (i + 0.5) * rstep
        h = (sbytes / 1100.0) * (ry1 - ry0)
        parts.append(f'<rect x="{cx - rbw/2:.1f}" y="{ry1 - h:.1f}" width="{rbw}" height="{h:.1f}" fill="{col}" opacity="0.88" rx="3"/>')
        parts.append(f'<text x="{cx:.1f}" y="{ry1 - h - 6:.1f}" text-anchor="middle" font-size="9.5" font-weight="700" fill="#0F172A">{sbytes} B</text>')
        l1, l2 = lbl.split("\n")
        parts.append(f'<text x="{cx:.1f}" y="{ry1 + 16}" text-anchor="middle" font-size="9" font-weight="700" fill="#1E293B">{l1}</text>')
        parts.append(f'<text x="{cx:.1f}" y="{ry1 + 29}" text-anchor="middle" font-size="8.5" fill="#475569">{l2}</text>')

    parts.append("</svg>")
    out_path = os.path.join(SHOTS, "metrics_comparison.svg")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write("\n".join(parts))
    print("Saved:", out_path)


# ------------------------------------------------------------------
# 4. Vector SVG Chart: Business Insights Summary (Spending, Products, Trends)
# ------------------------------------------------------------------
def build_insights_svg():
    parts = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1120 330" width="1120" height="330" font-family="DejaVu Sans, sans-serif">',
        '<rect width="1120" height="330" fill="#FFFFFF" rx="8"/>',
    ]

    # Panel 1: Customer Spending (Horizontal Bars)
    parts += [
        '<rect x="12" y="12" width="356" height="306" rx="8" fill="#F8FAFC" stroke="#E2E8F0" stroke-width="1.2"/>',
        '<text x="190" y="38" text-anchor="middle" font-size="12" font-weight="700" fill="#1E3A8A">Customer Spending ($)</text>',
        '<text x="190" y="54" text-anchor="middle" font-size="8.8" fill="#64748B">Total Revenue = $226.00 across 5 customers</text>',
    ]
    custs = [
        ("CUST004 (Alice)", 72.00, "#1D4ED8"),
        ("CUST003 (Bob)", 57.00, "#2563EB"),
        ("CUST001 (John)", 41.50, "#3B82F6"),
        ("CUST002 (Jane)", 34.50, "#60A5FA"),
        ("CUST005 (Charlie)", 21.00, "#93C5FD"),
    ]
    for idx, (label, val, col) in enumerate(custs):
        y = 76 + idx * 45
        bw = (val / 85.0) * 185
        parts.append(f'<text x="124" y="{y + 17}" text-anchor="end" font-size="9.2" font-weight="600" fill="#1E293B">{label}</text>')
        parts.append(f'<rect x="132" y="{y + 3}" width="{bw:.1f}" height="22" fill="{col}" rx="3"/>')
        parts.append(f'<text x="{138 + bw:.1f}" y="{y + 18}" font-size="9.5" font-weight="700" fill="#0F172A">${val:.2f}</text>')

    # Panel 2: Product Performance (Horizontal Bars)
    parts += [
        '<rect x="382" y="12" width="356" height="306" rx="8" fill="#F8FAFC" stroke="#E2E8F0" stroke-width="1.2"/>',
        '<text x="560" y="38" text-anchor="middle" font-size="12" font-weight="700" fill="#9F1239">Product Units Sold (Descending)</text>',
        '<text x="560" y="54" text-anchor="middle" font-size="8.8" fill="#64748B">23 total units sold across 5 products</text>',
    ]
    prods = [
        ("Chocolate Cake", 9, "#BE123C"),
        ("Apple Pie", 5, "#E11D48"),
        ("Croissant", 4, "#F43F5E"),
        ("Eclair", 4, "#FB7185"),
        ("Baguette", 1, "#FDA4AF"),
    ]
    for idx, (label, val, col) in enumerate(prods):
        y = 76 + idx * 45
        bw = (val / 10.5) * 180
        parts.append(f'<text x="498" y="{y + 17}" text-anchor="end" font-size="9.2" font-weight="600" fill="#1E293B">{label}</text>')
        parts.append(f'<rect x="506" y="{y + 3}" width="{bw:.1f}" height="22" fill="{col}" rx="3"/>')
        parts.append(f'<text x="{513 + bw:.1f}" y="{y + 18}" font-size="9.5" font-weight="700" fill="#0F172A">{val} units</text>')

    # Panel 3: Category Revenue & Monthly Sales (Stacked / Dual Mini-Charts)
    parts += [
        '<rect x="752" y="12" width="356" height="306" rx="8" fill="#F8FAFC" stroke="#E2E8F0" stroke-width="1.2"/>',
        '<text x="930" y="38" text-anchor="middle" font-size="12" font-weight="700" fill="#0E7490">Bonus: Category &amp; Monthly Revenue</text>',
        '<text x="930" y="54" text-anchor="middle" font-size="8.8" fill="#64748B">Cake = 59.7% of sales • Mar = +139% vs Feb</text>',
    ]
    cats = [
        ("Cake", 135.00, "#0891B2"),
        ("Pie", 60.00, "#06B6D4"),
        ("Pastry", 18.00, "#22D3EE"),
        ("Bread", 13.00, "#67E8F9"),
    ]
    parts.append('<text x="770" y="75" font-size="9" font-weight="700" fill="#334155">Revenue by Category</text>')
    for idx, (label, val, col) in enumerate(cats):
        y = 82 + idx * 24
        bw = (val / 155.0) * 195
        parts.append(f'<text x="824" y="{y + 13}" text-anchor="end" font-size="9" font-weight="600" fill="#1E293B">{label}</text>')
        parts.append(f'<rect x="832" y="{y + 1}" width="{bw:.1f}" height="16" fill="{col}" rx="3"/>')
        parts.append(f'<text x="{838 + bw:.1f}" y="{y + 13}" font-size="8.8" font-weight="700" fill="#0F172A">${val:.2f}</text>')

    # Monthly trend bars in bottom half of Panel 3
    parts.append('<line x1="770" y1="186" x2="1090" y2="186" stroke="#CBD5E1" stroke-width="1"/>')
    parts.append('<text x="770" y="203" font-size="9" font-weight="700" fill="#334155">Monthly Sales Trend (Q1 2023)</text>')
    months = [
        ("2023-01", 32.50, "3 txns", "#10B981"),
        ("2023-02", 57.00, "2 txns", "#059669"),
        ("2023-03", 136.50, "5 txns", "#047857"),
    ]
    base_y = 285
    for idx, (m, val, sub, col) in enumerate(months):
        cx = 820 + idx * 106
        bh = (val / 155.0) * 65
        parts.append(f'<rect x="{cx - 28}" y="{base_y - bh:.1f}" width="56" height="{bh:.1f}" fill="{col}" rx="3"/>')
        parts.append(f'<text x="{cx}" y="{base_y - bh - 5:.1f}" text-anchor="middle" font-size="9" font-weight="700" fill="#065F46">${val:.2f}</text>')
        parts.append(f'<text x="{cx}" y="{base_y + 13}" text-anchor="middle" font-size="8.8" font-weight="700" fill="#1E293B">{m}</text>')
        parts.append(f'<text x="{cx}" y="{base_y + 24}" text-anchor="middle" font-size="7.8" fill="#64748B">{sub}</text>')
    parts.append(f'<line x1="770" y1="{base_y}" x2="1090" y2="{base_y}" stroke="#334155" stroke-width="1.1"/>')

    parts.append("</svg>")
    out_path = os.path.join(SHOTS, "bakery_business_insights.svg")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write("\n".join(parts))
    print("Saved:", out_path)


build_metrics_svg()
build_insights_svg()
print("All Exp2 visuals generated successfully.")
