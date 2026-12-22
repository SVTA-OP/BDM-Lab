import html
import os
import subprocess

BASE = "/home/lab1/Desktop/BDM-Lab/Exp2"
SHOTS = os.path.join(BASE, "screenshots")


def read_text(rel_path):
    with open(os.path.join(BASE, rel_path), "r", encoding="utf-8") as f:
        return f.read().strip()


def esc(text):
    return html.escape(text)


def img_uri(filename):
    return "file://" + os.path.join(SHOTS, filename)


# Load actual datasets, Java source files, and verified HDFS outputs
csv_customers = esc(read_text("data/customers.csv"))
csv_goods = esc(read_text("data/goods.csv"))
csv_receipts = esc(read_text("data/receipts.csv"))
csv_items = esc(read_text("data/items.csv"))

code_csv = esc(read_text("common/Csv.java"))
code_t1 = esc(read_text("task1_datajoin/DataJoinJob.java"))
code_t2 = esc(read_text("task2_spending/CustomerSpendingJob.java"))
code_comp = esc(read_text("task3_frequent/CompositeWritable.java"))
code_t3 = esc(read_text("task3_frequent/FrequentPurchaseJob.java"))
code_t4 = esc(read_text("task4_product/ProductPerformanceJob.java"))
code_t5 = esc(read_text("task5_bonus/BonusAnalyticsJob.java"))

out_t1 = esc(read_text("logs/task1_out.txt"))
out_t2 = esc(read_text("logs/task2_out.txt"))
out_t3 = esc(read_text("logs/task3_out.txt"))
out_t4 = esc(read_text("logs/task4_out.txt"))
out_t5 = esc(read_text("logs/task5_out.txt"))

html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Ex. 2 — Hadoop MapReduce for Comprehensive Bakery Sales Analytics</title>
<style>
  @page {{
    size: A4;
    margin: 14mm 12mm 15mm 12mm;
    @top-left {{
      content: "ICS1612 Big Data Management Laboratory — Ex. 2";
      font-family: "DejaVu Sans", sans-serif;
      font-size: 7.5pt;
      color: #64748B;
    }}
    @top-right {{
      content: "Hadoop MapReduce for Bakery Sales Analytics";
      font-family: "DejaVu Sans", sans-serif;
      font-size: 7.5pt;
      color: #64748B;
    }}
    @bottom-left {{
      content: "SSN College of Engineering | M.Tech CSE (5-Yr Int.)";
      font-family: "DejaVu Sans", sans-serif;
      font-size: 7.5pt;
      color: #64748B;
    }}
    @bottom-right {{
      content: "Page " counter(page) " of " counter(pages);
      font-family: "DejaVu Sans", sans-serif;
      font-size: 7.5pt;
      font-weight: 600;
      color: #334155;
    }}
  }}
  @page :first {{
    @top-left {{ content: none; }}
    @top-right {{ content: none; }}
  }}

  * {{ box-sizing: border-box; }}
  body {{
    font-family: "DejaVu Sans", sans-serif;
    font-size: 8.6pt;
    line-height: 1.40;
    color: #1E293B;
    margin: 0;
    padding: 0;
    -webkit-print-color-adjust: exact;
    print-color-adjust: exact;
  }}

  /* Institutional Header Banner */
  .header-banner {{
    border: 1.5px solid #1E3A8A;
    border-top: 5px solid #1E3A8A;
    border-radius: 6px;
    padding: 10px 16px 9px 16px;
    background: linear-gradient(180deg, #F8FAFC 0%, #FFFFFF 100%);
    text-align: center;
    margin-bottom: 10px;
  }}
  .inst-name {{
    font-size: 11.8pt;
    font-weight: 800;
    color: #0F172A;
    letter-spacing: 0.2px;
  }}
  .inst-sub {{
    font-size: 8.5pt;
    color: #475569;
    margin-top: 2px;
  }}
  .course-line {{
    font-size: 9.8pt;
    font-weight: 700;
    color: #1E3A8A;
    margin-top: 6px;
  }}
  .meta-grid {{
    display: table;
    width: 100%;
    margin-top: 8px;
    padding-top: 7px;
    border-top: 1px solid #CBD5E1;
    font-size: 8.1pt;
    color: #334155;
  }}
  .meta-row {{ display: table-row; }}
  .meta-cell-l {{ display: table-cell; text-align: left; padding: 1.5px 0; }}
  .meta-cell-r {{ display: table-cell; text-align: right; padding: 1.5px 0; }}

  .exp-title {{
    background: #1E3A8A;
    color: #FFFFFF;
    padding: 10px 14px;
    border-radius: 5px;
    margin-bottom: 12px;
    text-align: center;
  }}
  .exp-title h1 {{
    font-size: 12pt;
    margin: 0;
    font-weight: 700;
  }}
  .exp-title p {{
    font-size: 8.2pt;
    margin: 4px 0 0 0;
    color: #DBEAFE;
    text-align: center;
  }}

  h2 {{
    font-size: 11pt;
    font-weight: 700;
    color: #1E3A8A;
    border-bottom: 2px solid #2563EB;
    padding-bottom: 3px;
    margin: 14px 0 7px 0;
    page-break-after: avoid;
    break-after: avoid;
  }}
  h3 {{
    font-size: 9.5pt;
    font-weight: 700;
    color: #0F172A;
    margin: 10px 0 5px 0;
    page-break-after: avoid;
    break-after: avoid;
  }}
  p {{ margin: 4px 0 6px 0; text-align: justify; }}
  ul, ol {{ margin: 4px 0 7px 0; padding-left: 18px; }}
  li {{ margin-bottom: 2.5px; }}

  /* Callouts */
  .callout {{
    background: #F8FAFC;
    border-left: 3.5px solid #2563EB;
    border-top: 1px solid #E2E8F0;
    border-right: 1px solid #E2E8F0;
    border-bottom: 1px solid #E2E8F0;
    border-radius: 0 4px 4px 0;
    padding: 7px 10px;
    margin: 6px 0 9px 0;
    break-inside: avoid;
  }}
  .callout.warn {{
    border-left-color: #D97706;
    background: #FFFBEB;
  }}
  .callout-title {{
    font-weight: 700;
    color: #1E3A8A;
    margin-bottom: 2px;
    font-size: 8.6pt;
  }}
  .callout.warn .callout-title {{ color: #92400E; }}

  /* Two-column grids */
  .mr-grid {{
    display: table;
    width: 100%;
    border-spacing: 6px 0;
    margin: 5px -6px 9px -6px;
    break-inside: avoid;
  }}
  .mr-col {{
    display: table-cell;
    width: 50%;
    vertical-align: top;
    background: #F8FAFC;
    border: 1px solid #CBD5E1;
    border-radius: 5px;
    padding: 6px 8px;
  }}
  .mr-col.map {{ border-top: 3px solid #2563EB; }}
  .mr-col.red {{ border-top: 3px solid #059669; }}
  .mr-col.amber {{ border-top: 3px solid #D97706; }}
  .mr-col.purple {{ border-top: 3px solid #7C3AED; }}
  .mr-col h4 {{
    margin: 0 0 3.5px 0;
    font-size: 8.8pt;
    color: #0F172A;
  }}
  .mr-col p, .mr-col li {{ font-size: 8.0pt; line-height: 1.34; text-align: left; margin: 3px 0 4px 0; }}

  /* Tables */
  table {{
    width: 100%;
    border-collapse: collapse;
    margin: 6px 0 9px 0;
    font-size: 8pt;
    break-inside: avoid;
  }}
  th {{
    background: #1E293B;
    color: #FFFFFF;
    text-align: left;
    padding: 5px 7px;
    font-weight: 600;
    border: 1px solid #1E293B;
  }}
  td {{
    padding: 4px 7px;
    border: 1px solid #CBD5E1;
    vertical-align: top;
  }}
  tr:nth-child(even) td {{ background: #F8FAFC; }}
  td.num, th.num {{ text-align: right; }}

  /* Code blocks */
  code {{
    font-family: "DejaVu Sans Mono", monospace;
    font-size: 7.7pt;
    background: #F1F5F9;
    padding: 1px 3.5px;
    border-radius: 3px;
    color: #0F172A;
  }}
  pre {{
    font-family: "DejaVu Sans Mono", monospace;
    font-size: 7.1pt;
    line-height: 1.33;
    background: #0F172A;
    color: #E2E8F0;
    padding: 8px 10px;
    border-radius: 5px;
    overflow-wrap: break-word;
    white-space: pre-wrap;
    margin: 4px 0 8px 0;
    border: 1px solid #334155;
  }}
  pre.light {{
    background: #F8FAFC;
    color: #1E293B;
    border: 1px solid #CBD5E1;
    font-size: 7.1pt;
    line-height: 1.30;
    padding: 6px 8px;
  }}
  pre.code-sm {{
    font-size: 6.3pt;
    line-height: 1.24;
    padding: 6px 8px;
  }}
  pre.code-xs {{
    font-size: 5.5pt;
    line-height: 1.13;
    padding: 5px 8px;
  }}
  pre.code-xxs {{
    font-size: 5.35pt;
    line-height: 1.14;
    padding: 5px 8px;
  }}

  /* Figures & Screenshots */
  .fig {{
    margin: 5px 0 8px 0;
    text-align: center;
    break-inside: avoid;
    page-break-inside: avoid;
  }}
  .fig img {{
    max-width: 100%;
    height: auto;
    border: 1px solid #CBD5E1;
    border-radius: 4px;
    box-shadow: 0 1px 3px rgba(15, 23, 42, 0.08);
  }}
  .fig.compact img {{
    max-height: 74mm;
    width: auto;
    max-width: 100%;
  }}
  .fig.medium img {{
    max-height: 92mm;
    width: auto;
    max-width: 100%;
  }}
  .fig.arch img {{
    max-height: 112mm;
    width: auto;
    max-width: 100%;
  }}
  .fig-caption {{
    font-size: 7.8pt;
    color: #475569;
    margin-top: 3.5px;
    font-style: italic;
  }}

  .two-up {{
    display: table;
    width: 100%;
    border-spacing: 6px 0;
    margin: 5px -6px 8px -6px;
    break-inside: avoid;
  }}
  .two-up .cell {{
    display: table-cell;
    width: 50%;
    vertical-align: top;
    text-align: center;
  }}
  .two-up img {{
    width: 100%;
    height: auto;
    border: 1px solid #CBD5E1;
    border-radius: 4px;
  }}

  .page-break {{ page-break-before: always; break-before: page; }}

  .task-banner {{
    background: #EFF6FF;
    border: 1px solid #BFDBFE;
    border-left: 5px solid #1D4ED8;
    border-radius: 4px;
    padding: 7px 11px;
    margin: 2px 0 8px 0;
    page-break-after: avoid;
    break-after: avoid;
  }}
  .task-banner h2 {{
    border: none;
    margin: 0;
    padding: 0;
    color: #1E3A8A;
    font-size: 11pt;
  }}
  .task-banner .obj {{
    font-size: 8.3pt;
    color: #334155;
    margin-top: 2.5px;
  }}

  .qa-item {{
    background: #F8FAFC;
    border: 1px solid #E2E8F0;
    border-left: 3.5px solid #0284C7;
    border-radius: 4px;
    padding: 6px 9px;
    margin-bottom: 6px;
    break-inside: avoid;
  }}
  .qa-q {{
    font-weight: 700;
    color: #0F172A;
    margin-bottom: 2.5px;
    font-size: 8.4pt;
  }}
  .qa-a {{
    font-size: 8pt;
    line-height: 1.36;
    color: #334155;
    margin: 0;
  }}
</style>
</head>
<body>

<!-- ==================== PAGE 1: HEADER, OBJECTIVES, ARCHITECTURE ==================== -->
<div class="header-banner">
  <div class="inst-name">Sri Sivasubramaniya Nadar College of Engineering, Kalavakkam – 603 110</div>
  <div class="inst-sub">(An Autonomous Institution, Affiliated to Anna University, Chennai)</div>
  <div class="course-line">M. Tech 5 Year Integrated in CSE – III Year &nbsp;|&nbsp; ICS1612 Big Data Management Laboratory</div>
  <div class="meta-grid">
    <div class="meta-row">
      <div class="meta-cell-l"><strong>Academic Year:</strong> 2026–2027 Even &nbsp;|&nbsp; <strong>Regulation:</strong> R2023</div>
      <div class="meta-cell-r"><strong>Batch:</strong> 2024–2029, VI Semester</div>
    </div>
    <div class="meta-row">
      <div class="meta-cell-l"><strong>Environment:</strong> Apache Hadoop 3.3.6 (Pseudo-Distributed), OpenJDK 8/11 on <code>sel-1</code></div>
      <div class="meta-cell-r"><strong>Faculty In-charge:</strong> Dr. Y.V. Lokeswari</div>
    </div>
  </div>
</div>

<div class="exp-title">
  <h1>Ex. 2. Hadoop MapReduce for Comprehensive Bakery Sales Analytics</h1>
  <p>Multi-Stage Hybrid Joins • Customer Spending Analysis • Frequent Purchase Pattern Detection • Product Performance Ranking • Bonus Analytics</p>
</div>

<h2>1. Learning Objectives</h2>
<ul>
  <li>Design and execute a <strong>multi-stage Hadoop MapReduce pipeline</strong> over four interrelated relational CSV datasets (<code>customers.csv</code>, <code>goods.csv</code>, <code>receipts.csv</code>, and <code>items.csv</code>) stored in HDFS.</li>
  <li>Combine <strong>map-side joins</strong> (via Hadoop's Distributed Cache for small lookup tables) with <strong>reduce-side joins</strong> (via <code>MultipleInputs</code> and tagged records for transactional tables) while enforcing foreign-key integrity and data quality counters.</li>
  <li>Implement custom Hadoop primitives — a <code>CompositeWritable</code> key (<code>WritableComparable</code>), a custom <code>CustomerPartitioner</code>, a <code>Descending</code> <code>WritableComparator</code>, and Combiners — to optimize shuffle traffic and secondary ordering.</li>
  <li>Prevent floating-point currency rounding drift using exact integer-cent arithmetic (<code>BigDecimal</code> → <code>long</code>), handle RFC-4180 quoted CSV fields, and verify execution telemetry across the HDFS, YARN, and JobHistory Web UIs.</li>
</ul>

<h2>2. Multi-Stage Pipeline Architecture</h2>
<p>Rather than repeatedly re-joining the four normalized source tables for each business question, our architecture adopts a <strong>5-stage fan-out pipeline</strong> (6 YARN jobs total). <strong>Stage 1</strong> (<code>DataJoinJob</code>) ingests all four CSV tables once, enriches receipts with customer validation and line items with product metadata on the map side, joins receipts with items on <code>receipt_id</code> on the reduce side, and tags the first line item of every receipt with <code>first_flag = 1</code> so downstream receipt-level aggregations never double-count <code>total_amount</code>. <strong>Stages 2–5</strong> then read this clean intermediate dataset to compute customer spending, same-day repeat purchases, descending product rankings, and bonus category/customer/monthly analytics.</p>

<div class="fig arch">
  <img src="{img_uri('bakery_pipeline_architecture.svg')}" alt="Multi-Stage Bakery MapReduce Pipeline Architecture">
  <div class="fig-caption">Figure 1: End-to-End 5-Stage Hadoop MapReduce Architecture showing DistributedCache Map-Side Joins, Reduce-Side Join, and Downstream Fan-Out Jobs.</div>
</div>

<!-- ==================== PAGE 2: SHARED UTILITY & DATASETS ==================== -->
<div class="page-break"></div>

<h2>3. Shared Utility Class (<code>common/Csv.java</code>)</h2>
<p>Because <code>goods.csv</code> embeds quoted comma-separated ingredient lists (e.g., <code>"Flour, butter, yeast, salt"</code>), naive <code>line.split(",")</code> breaks column alignment. All five MapReduce jobs share <code>common/Csv.java</code> for RFC-4180 CSV parsing, CSV escaping, ISO-8601 date validation, and exact integer-cent currency conversion.</p>
<pre class="code-sm">{code_csv}</pre>

<h2>4. Input Datasets &amp; Data Validation</h2>
<p>All four relational datasets were uploaded to <code>/user/bakery/input/</code> in HDFS. Every foreign key (<code>customer_id</code>, <code>product_id</code>, <code>receipt_id</code>) and receipt line-item sum was validated during Stage 1 ingestion.</p>

<div class="mr-grid">
  <div class="mr-col amber">
    <h4><code>customers.csv</code> (5 records, 333 B — Cached)</h4>
    <pre class="light">{csv_customers}</pre>
  </div>
  <div class="mr-col amber">
    <h4><code>goods.csv</code> (5 records, 380 B — Cached)</h4>
    <pre class="light">{csv_goods}</pre>
  </div>
</div>

<div class="mr-grid">
  <div class="mr-col map">
    <h4><code>receipts.csv</code> (10 records, 452 B — MultipleInputs)</h4>
    <pre class="light">{csv_receipts}</pre>
  </div>
  <div class="mr-col map">
    <h4><code>items.csv</code> (16 records, 384 B — MultipleInputs)</h4>
    <pre class="light">{csv_items}</pre>
  </div>
</div>

<div class="callout warn">
  <div class="callout-title">Data Verification Note — Product Quantity Audit (<code>PROD003</code>)</div>
  Summing <code>quantity</code> for <code>PROD003</code> (Chocolate Cake) directly across <code>items.csv</code> yields <code>R002(1) + R004(1) + R005(2) + R008(1) + R009(2) + R010(2) = <strong>9 units</strong></code> (exact total revenue = <code>9 × $15.00 = $135.00</code>, matching the Cake category total and overall receipt total of <code>$226.00</code>). The sample output table in the handout contains an arithmetic typo listing <code>7</code>; our MapReduce output accurately reports <strong>9</strong>.
</div>

<div class="page-break"></div>

<h2>5. Cluster &amp; HDFS Ingestion Verification (CLI &amp; Web UIs)</h2>
<p>All six Apache Hadoop 3.3.6 daemons (<code>NameNode</code>, <code>DataNode</code>, <code>SecondaryNameNode</code>, <code>ResourceManager</code>, <code>NodeManager</code>, and <code>JobHistoryServer</code>) were verified active on host <code>sel-1</code> before ingesting the four CSV datasets into <code>/user/bakery/input/</code>.</p>
<table>
  <thead><tr><th style="width:24%">Service</th><th style="width:28%">Endpoint / Web UI</th><th style="width:48%">Verified Role in Ex. 2 Pipeline</th></tr></thead>
  <tbody>
    <tr><td><strong>HDFS NameNode</strong></td><td><code>http://localhost:9870</code></td><td>Stores <code>/user/bakery/input</code> (4 CSVs) &amp; 6 output directories (26 blocks, Active)</td></tr>
    <tr><td><strong>YARN ResourceManager</strong></td><td><code>http://localhost:8088</code></td><td>Scheduled &amp; completed all 6 MapReduce applications (<code>_0001</code>–<code>_0006</code>)</td></tr>
    <tr><td><strong>MapReduce JobHistory</strong></td><td><code>http://localhost:19888</code></td><td>Archives per-task timings, shuffle bytes, and custom <code>DQ</code> job counters</td></tr>
  </tbody>
</table>

<div class="fig compact">
  <img src="{img_uri('term_hdfs_ops.png')}" alt="Cluster Verification and HDFS Ingestion">
  <div class="fig-caption">Figure 2: Verification of all 6 Hadoop daemons via <code>jps</code>, active YARN NodeManager (<code>sel-1:8042</code>), and HDFS dataset ingestion into <code>/user/bakery/input/</code>.</div>
</div>

<div class="two-up">
  <div class="cell">
    <img src="{img_uri('hdfs_overview.png')}" alt="HDFS NameNode Overview">
    <div class="fig-caption">Figure 3a: HDFS NameNode Overview (<code>localhost:9870</code>) — Active state, 198.72 GB capacity, 26 blocks.</div>
  </div>
  <div class="cell">
    <img src="{img_uri('hdfs_datanode.png')}" alt="HDFS DataNode Status">
    <div class="fig-caption">Figure 3b: HDFS DataNode Status showing 1 healthy DataNode (<code>sel-1:9866</code>, Hadoop 3.3.6).</div>
  </div>
</div>

<div class="page-break"></div>

<h3>5.1 Live HDFS Directory Explorer &amp; YARN ResourceManager Verification</h3>
<div class="two-up">
  <div class="cell">
    <img src="{img_uri('hdfs_input_browser.png')}" alt="HDFS Input Directory Browser">
    <div class="fig-caption">Figure 3c: HDFS Explorer — <code>/user/bakery/input</code> displaying all 4 uploaded CSV datasets.</div>
  </div>
  <div class="cell">
    <img src="{img_uri('hdfs_browser.png')}" alt="HDFS Output Directory Browser">
    <div class="fig-caption">Figure 3d: HDFS Explorer — <code>/user/bakery/output</code> showing all 6 generated output directories.</div>
  </div>
</div>

<div class="fig medium">
  <img src="{img_uri('yarn_cluster.png')}" alt="YARN ResourceManager UI">
  <div class="fig-caption">Figure 3e: YARN ResourceManager Web UI (<code>localhost:8088/cluster</code>) showing all 6 Submitted / 6 Completed MapReduce applications (<code>application_1797929361228_0001</code> to <code>0006</code>) with 100% SUCCEEDED status.</div>
</div>

<!-- ==================== STAGE 1: DATA JOIN JOB ==================== -->
<div class="page-break"></div>

<div class="task-banner">
  <h2>6. Stage 1 (Task 1): Multi-Dataset Hybrid Join &amp; Validation (<code>DataJoinJob</code>)</h2>
  <div class="obj"><strong>Objective:</strong> Combine all four bakery CSV files into a clean, denormalized transaction-line dataset using Distributed Cache map-side joins for small lookup tables and a reduce-side join on <code>receipt_id</code>, while tracking malformed and orphaned records with custom Data Quality (<code>DQ</code>) counters.</div>
</div>

<div class="mr-grid">
  <div class="mr-col map">
    <h4>Map Tasks (<code>ReceiptCustomerMapper</code> &amp; <code>ItemGoodsMapper</code>)</h4>
    <p><strong>What Mappers do:</strong> Both mappers run simultaneously via <code>MultipleInputs</code>. <code>ReceiptCustomerMapper</code> loads <code>customers.csv</code> from the Distributed Cache in <code>setup()</code>, validates ISO date, converts <code>total_amount</code> to exact cents, verifies customer foreign-key existence, and emits <code>(receipt_id, "R\tcustomer,date,total_cents")</code>. <code>ItemGoodsMapper</code> loads <code>goods.csv</code>, validates positive quantity &amp; price, attaches <code>product_name</code> &amp; <code>category</code>, and emits <code>(receipt_id, "I\tprod,name,cat,qty,price_cents")</code>.</p>
    <p><strong>Input to Map Tasks:</strong> <code>receipts.csv</code> (11 lines) + <code>items.csv</code> (17 lines) = 28 input records (2 splits / 2 Map tasks).</p>
    <p><strong>Output from Map Tasks:</strong> 26 tagged <code>&lt;Text receipt_id, Text "R|I\tpayload"&gt;</code> records (headers skipped).</p>
  </div>
  <div class="mr-col red">
    <h4>Reduce Task (<code>JoinReducer</code>)</h4>
    <p><strong>What Reducer does:</strong> Receives one receipt record (<code>R</code>) and all matching line-item records (<code>I</code>) grouped by <code>receipt_id</code>. Flags orphaned items (<code>items_without_receipt</code>) or empty receipts (<code>receipts_without_items</code>) via custom <code>DQ</code> counters. Emits one enriched 10-column CSV row per line item, setting <code>first_flag = 1</code> on only the first line item per receipt so downstream jobs never double-count receipt totals.</p>
    <p><strong>Input to Reduce Task:</strong> 10 receipt groups (<code>R001</code>..<code>R010</code>), 26 total records (984 shuffle bytes).</p>
    <p><strong>Output from Reduce Task:</strong> 16 enriched CSV rows written to <code>/user/bakery/output/join_output/part-r-00000</code> (994 B).</p>
  </div>
</div>

<h3>Sample Final Output (<code>/user/bakery/output/join_output/part-r-00000</code> — 16 Joined Rows)</h3>
<pre class="light" style="font-size:6.4pt; line-height:1.18;">{out_t1}</pre>

<h3>Implementation Code (<code>DataJoinJob.java</code>)</h3>
<pre class="code-xs">{code_t1}</pre>

<h3>Stage 1: Execution Output &amp; JobHistory UI Analytics (With Custom <code>DQ</code> Counters)</h3>
<div class="fig compact">
  <img src="{img_uri('term_task1_out.png')}" alt="Stage 1 Terminal Output">
  <div class="fig-caption">Figure 4a: Stage 1 compilation, JAR packaging, YARN job execution (<code>job_1797929361228_0001</code>), DQ counters, and joined HDFS output.</div>
</div>

<div class="fig medium">
  <img src="{img_uri('task1_ui.png')}" alt="Stage 1 JobHistory UI">
  <div class="fig-caption">Figure 4b: JobHistory Overview for <code>DataJoinJob</code> — SUCCEEDED in 7s (2 parallel Map tasks + 1 Reduce task).</div>
</div>
<div class="fig medium">
  <img src="{img_uri('task1_counters_dq.png')}" alt="Stage 1 JobHistory DQ Counters">
  <div class="fig-caption">Figure 4c: JobHistory Counters showing Map-Reduce Framework metrics &amp; custom <code>DQ</code> group (<code>items_read=16</code>, <code>receipts_read=10</code>).</div>
</div>

<!-- ==================== STAGE 2: CUSTOMER SPENDING ==================== -->
<div class="page-break"></div>

<div class="task-banner">
  <h2>7. Stage 2 (Task 2): Customer Spending Analysis (<code>CustomerSpendingJob</code>)</h2>
  <div class="obj"><strong>Objective:</strong> Compute the exact total monetary value spent by each customer across all transactions, avoiding receipt double-counting and IEEE-754 floating-point drift, while using a Combiner to cut shuffle traffic by 50%.</div>
</div>

<div class="mr-grid">
  <div class="mr-col map">
    <h4>Map Task (<code>SpendingMapper</code>)</h4>
    <p><strong>What Mapper does:</strong> Reads each row from <code>join_output</code>, parses columns via <code>Csv.parse()</code>, checks <code>first_flag == "1"</code> (so multi-item receipts like <code>R001</code> are counted exactly once), and emits <code>(customer_id, total_cents)</code> as <code>&lt;Text, LongWritable&gt;</code>.</p>
    <p><strong>Input to Map Task:</strong> 16 joined lines from <code>/user/bakery/output/join_output</code> (994 B).</p>
    <p><strong>Output from Map Task:</strong> 10 <code>&lt;Text customer_id, LongWritable cents&gt;</code> records (1 per unique receipt, e.g., <code>("CUST001", 1250)</code>, <code>("CUST001", 500)</code>, <code>("CUST001", 2400)</code>).</p>
  </div>
  <div class="mr-col red">
    <h4>Combiner &amp; Reduce Task (<code>SumCombiner</code> + <code>SpendingReducer</code>)</h4>
    <p><strong>What Combiner &amp; Reducer do:</strong> <code>SumCombiner</code> sums partial cent totals locally per customer, compressing 10 map outputs down to 5 records (<strong>50% shuffle reduction</strong>, 96 shuffle bytes). <code>SpendingReducer</code> writes the CSV header in <code>setup()</code>, sums exact integer cents per customer, and formats to 2 decimal places via <code>Csv.money()</code>.</p>
    <p><strong>Input to Reduce Task:</strong> 5 grouped <code>&lt;Text customer_id, Iterable&lt;LongWritable&gt;&gt;</code> pairs (sorted by <code>customer_id</code>).</p>
    <p><strong>Output from Reduce Task:</strong> 6 lines (header + 5 customers) in <code>/user/bakery/output/spending_output/part-r-00000</code>.</p>
  </div>
</div>

<div class="mr-grid">
  <div class="mr-col map">
    <h4>Sample Input (Filtered <code>first_flag = 1</code> Rows)</h4>
    <pre class="light">R001,CUST001,2023-01-05,1250,1,PROD001,...
R002,CUST002,2023-01-20,1500,1,PROD003,...
R003,CUST001,2023-01-05,500,1,PROD001,...
R004,CUST003,2023-02-10,2700,1,PROD003,...
R005,CUST004,2023-02-20,3000,1,PROD003,...
... (10 receipts total across 5 customers)</pre>
  </div>
  <div class="mr-col red">
    <h4>Sample Final Output (<code>customer_spending.csv</code>)</h4>
    <pre class="light">{out_t2}</pre>
  </div>
</div>

<h3>Implementation Code (<code>CustomerSpendingJob.java</code>)</h3>
<pre class="code-sm">{code_t2}</pre>

<h3>Stage 2: Execution Output &amp; JobHistory UI Analytics</h3>
<div class="fig compact">
  <img src="{img_uri('term_task2_out.png')}" alt="Stage 2 Terminal Output">
  <div class="fig-caption">Figure 5a: Stage 2 execution (<code>job_1797929361228_0002</code>) demonstrating 50% Combiner compression (10 → 5 records) and exact currency output.</div>
</div>
<div class="fig compact">
  <img src="{img_uri('task2_ui.png')}" alt="Stage 2 JobHistory UI">
  <div class="fig-caption">Figure 5b: JobHistory Web UI for <code>CustomerSpendingJob</code> — SUCCEEDED in 7s (1 Map, 1 Reduce, 96 B shuffle).</div>
</div>

<!-- ==================== STAGE 3: FREQUENT PURCHASE PATTERNS ==================== -->
<div class="page-break"></div>

<div class="task-banner">
  <h2>8. Stage 3 (Task 3): Frequent Purchase Pattern Detection (<code>FrequentPurchaseJob</code>)</h2>
  <div class="obj"><strong>Objective:</strong> Detect all instances where a customer completed more than one transaction on the same calendar date using a custom <code>CompositeWritable</code> key and a <code>CustomerPartitioner</code> that routes all dates for a customer to the same reducer.</div>
</div>

<div class="mr-grid">
  <div class="mr-col map">
    <h4>Map Task (<code>PurchaseMapper</code>) &amp; Partitioner</h4>
    <p><strong>What Mapper &amp; Partitioner do:</strong> <code>PurchaseMapper</code> filters <code>first_flag == "1"</code> to count receipts (not line items) and emits a custom <code>CompositeWritable(customer_id, transaction_date)</code> paired with <code>IntWritable(1)</code>. <code>CustomerPartitioner</code> hashes exclusively on <code>customer_id</code> so every date for a given customer lands in the same reducer partition in sorted <code>(customer_id, date)</code> order.</p>
    <p><strong>Input to Map Task:</strong> 16 joined lines from <code>/user/bakery/output/join_output</code>.</p>
    <p><strong>Output from Map Task:</strong> 10 <code>&lt;CompositeWritable(cust, date), IntWritable 1&gt;</code> pairs (276 shuffle bytes).</p>
  </div>
  <div class="mr-col red">
    <h4>Reduce Task (<code>PurchaseReducer</code>)</h4>
    <p><strong>What Reducer does:</strong> Writes header <code>customer_id,date,frequency</code> in <code>setup()</code>. For each unique <code>(customer_id, date)</code> composite key, sums the transaction counts and emits only qualifying pairs with <code>frequency &gt; 1</code>.</p>
    <p><strong>Input to Reduce Task:</strong> 9 distinct <code>(customer_id, date)</code> groups across 10 receipt records (e.g., <code>("CUST001", "2023-01-05") → [1, 1]</code>).</p>
    <p><strong>Output from Reduce Task:</strong> 2 lines (header + qualifying pattern <code>CUST001,2023-01-05,2</code>) in <code>/user/bakery/output/purchase_output/part-r-00000</code>.</p>
  </div>
</div>

<div class="mr-grid">
  <div class="mr-col map">
    <h4>Sample Input (Qualifying Same-Day Receipts)</h4>
    <pre class="light">R001,CUST001,2023-01-05,1250,1,PROD001,...
R003,CUST001,2023-01-05,500,1,PROD001,...
(CUST001 made 2 separate Cash purchases on 2023-01-05;
 all other 8 customer-date pairs have frequency = 1)</pre>
  </div>
  <div class="mr-col red">
    <h4>Sample Final Output (<code>frequent_purchases.csv</code>)</h4>
    <pre class="light">{out_t3}</pre>
  </div>
</div>

<h3>Implementation Code (<code>CompositeWritable.java</code> &amp; <code>FrequentPurchaseJob.java</code>)</h3>
<pre class="code-xs">// --- CompositeWritable.java ---
{code_comp}

// --- FrequentPurchaseJob.java ---
{code_t3}</pre>

<h3>Stage 3: Execution Output &amp; JobHistory UI Analytics</h3>
<div class="fig compact">
  <img src="{img_uri('term_task3_out.png')}" alt="Stage 3 Terminal Output">
  <div class="fig-caption">Figure 6a: Stage 3 execution (<code>job_1797929361228_0003</code>) isolating <code>CUST001</code>'s repeat purchase on <code>2023-01-05</code> (frequency = 2).</div>
</div>
<div class="fig compact">
  <img src="{img_uri('task3_ui.png')}" alt="Stage 3 JobHistory UI">
  <div class="fig-caption">Figure 6b: JobHistory Web UI for <code>FrequentPurchaseJob</code> — SUCCEEDED in 7s (1 Map, 1 Reduce, 9 reduce groups).</div>
</div>

<!-- ==================== STAGE 4: PRODUCT PERFORMANCE ==================== -->
<div class="page-break"></div>

<div class="task-banner">
  <h2>9. Stage 4 (Task 4): Product Performance Analysis (<code>ProductPerformanceJob</code>)</h2>
  <div class="obj"><strong>Objective:</strong> Aggregate total units sold per product across all transaction line items and globally rank products in <strong>descending order of units sold</strong> (with deterministic <code>product_id</code> tie-breaking) via a two-stage chained MapReduce job.</div>
</div>

<div class="mr-grid">
  <div class="mr-col map">
    <h4>Sub-Job 4a: Product Quantity Aggregation (<code>_0004</code>)</h4>
    <p><strong>Map (<code>ProductMapper</code>):</strong> Reads all 16 joined line items and emits <code>("product_id,product_name", quantity)</code>. Input: 16 records → Output: 16 records.</p>
    <p><strong>Combiner &amp; Reduce (<code>ProductReducer</code>):</strong> Acts as both Combiner (cutting 16 records down to 5 — <strong>68.8% shuffle reduction</strong>!) and Reducer, outputting 5 <code>product_id,product_name\ttotal_units</code> pairs to temporary directory <code>product_output_tmp</code> (101 B).</p>
  </div>
  <div class="mr-col red">
    <h4>Sub-Job 4b: Global Descending Sort (<code>_0005</code>)</h4>
    <p><strong>Map (<code>ProductSortMapper</code>):</strong> Swaps key and value to emit <code>(IntWritable total_units, Text "product_id,product_name")</code> (5 records).</p>
    <p><strong>Sort &amp; Reduce (<code>Descending</code> + <code>ProductSortReducer</code>):</strong> A custom <code>WritableComparator</code> reverses <code>IntWritable</code> ordering; a single reducer (<code>setNumReduceTasks(1)</code>) guarantees global descending rank, sorts ties alphabetically by <code>product_id</code> (<code>PROD001</code> before <code>PROD005</code> at 4 units), and prepends the CSV header.</p>
  </div>
</div>

<div class="mr-grid">
  <div class="mr-col map">
    <h4>Intermediate Output (<code>product_output_tmp/part-r-00000</code>)</h4>
    <pre class="light">PROD001,Croissant	4
PROD002,Baguette	1
PROD003,Chocolate Cake	9
PROD004,Apple Pie	5
PROD005,Eclair	4</pre>
  </div>
  <div class="mr-col red">
    <h4>Final Ranked Output (<code>product_performance.csv</code>)</h4>
    <pre class="light">{out_t4}</pre>
  </div>
</div>

<h3>Implementation Code (<code>ProductPerformanceJob.java</code>)</h3>
<pre class="code-xs">{code_t4}</pre>

<h3>Stage 4: Execution Output &amp; Two-Stage JobHistory UI Analytics</h3>
<div class="fig compact">
  <img src="{img_uri('term_task4_out.png')}" alt="Stage 4 Terminal Output">
  <div class="fig-caption">Figure 7a: Two-stage execution (<code>_0004</code> totals + <code>_0005</code> descending sort) outputting globally ranked product sales.</div>
</div>

<div class="two-up">
  <div class="cell">
    <img src="{img_uri('task4_stage1_ui.png')}" alt="Stage 4a JobHistory UI">
    <div class="fig-caption">Figure 7b: Sub-Job 4a (<code>product totals</code>, <code>_0004</code>) — SUCCEEDED in 7s, 68.8% Combiner reduction.</div>
  </div>
  <div class="cell">
    <img src="{img_uri('task4_stage2_ui.png')}" alt="Stage 4b JobHistory UI">
    <div class="fig-caption">Figure 7c: Sub-Job 4b (<code>product sort</code>, <code>_0005</code>) — SUCCEEDED in 7s, Descending comparator &amp; 1 reducer.</div>
  </div>
</div>

<!-- ==================== STAGE 5 (BONUS): ADDITIONAL ANALYTICS ==================== -->
<div class="page-break"></div>

<div class="task-banner">
  <h2>10. Stage 5 (Bonus Task): Multi-Metric Business Analytics (<code>BonusAnalyticsJob</code>)</h2>
  <div class="obj"><strong>Objective:</strong> Compute all three bonus analytics in a <strong>single optimized MapReduce pass</strong> using composite tagged keys and an associative <code>(sum_cents, count)</code> Combiner: (1) Most Profitable Product Category, (2) Average Transaction Value per Customer, and (3) Monthly Seasonal Sales Patterns.</div>
</div>

<div class="mr-grid">
  <div class="mr-col map">
    <h4>Map Task (<code>BonusMapper</code>)</h4>
    <p><strong>What Mapper does:</strong> Reads each joined record once and emits tagged keys paired with <code>"cents,1"</code>: for every line item, emits <code>("category_revenue,&lt;cat&gt;", "qty*price,1")</code>; for every receipt header row (<code>first_flag == "1"</code>), emits both <code>("customer_transaction,&lt;cust&gt;", "total,1")</code> and <code>("monthly_sales,&lt;yyyy-MM&gt;", "total,1")</code>.</p>
    <p><strong>Input to Map Task:</strong> 16 joined lines from <code>join_output</code>.</p>
    <p><strong>Output from Map Task:</strong> 36 tagged <code>&lt;Text "metric,key", Text "cents,1"&gt;</code> records (16 category + 10 customer + 10 monthly).</p>
  </div>
  <div class="mr-col red">
    <h4>Combiner &amp; Reduce Task (<code>BonusCombiner</code> + <code>BonusReducer</code>)</h4>
    <p><strong>What Combiner &amp; Reducer do:</strong> <code>BonusCombiner</code> performs associative pair addition <code>(sum += c, count += n)</code> — avoiding the mathematically invalid "average of averages" trap — shrinking 36 map outputs down to 12 shuffled records (<strong>66.7% cut</strong>, 417 B). <code>BonusReducer</code> computes the exact rounded mean <code>Math.round((double) sum / count)</code> and formats totals/averages in currency.</p>
    <p><strong>Input to Reduce Task:</strong> 12 grouped <code>(metric, key)</code> entries.</p>
    <p><strong>Output from Reduce Task:</strong> 13 lines (header + 4 categories + 5 customers + 3 months) in <code>/user/bakery/output/bonus_output/part-r-00000</code>.</p>
  </div>
</div>

<h3>Sample Final Output (<code>/user/bakery/output/bonus_output/part-r-00000</code>)</h3>
<pre class="light">{out_t5}</pre>

<h3>Implementation Code (<code>BonusAnalyticsJob.java</code>)</h3>
<pre class="code-xs">{code_t5}</pre>

<h3>Stage 5 (Bonus): Execution Output &amp; JobHistory UI Analytics</h3>
<div class="fig compact">
  <img src="{img_uri('term_task5_out.png')}" alt="Stage 5 Terminal Output">
  <div class="fig-caption">Figure 8a: Stage 5 execution (<code>job_1797929361228_0006</code>) showing 66.7% Combiner reduction (36 → 12) and all three bonus analytical dimensions.</div>
</div>
<div class="fig compact">
  <img src="{img_uri('task5_ui.png')}" alt="Stage 5 JobHistory UI">
  <div class="fig-caption">Figure 8b: JobHistory Web UI for <code>BonusAnalyticsJob</code> — SUCCEEDED in 7s (1 Map, 1 Reduce, 417 B shuffle).</div>
</div>

<!-- ==================== ANALYTICS SUMMARY, QA, BEST PRACTICES, OUTCOMES ==================== -->
<div class="page-break"></div>

<h2>11. Cross-Job Telemetry &amp; Business Insights Summary</h2>
<p>Table 1 summarizes exact Hadoop execution counters across all six MapReduce jobs executed on YARN, followed by visual comparisons of Combiner effectiveness, shuffle traffic, and extracted business insights.</p>

<table>
  <thead>
    <tr>
      <th>Stage / Job Name</th>
      <th>Hadoop Job ID</th>
      <th class="num">Maps / Reds</th>
      <th class="num">Map In → Out</th>
      <th class="num">Combine In → Out</th>
      <th class="num">Shuffle (B)</th>
      <th class="num">Red Out</th>
      <th class="num">Elapsed</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>1. DataJoinJob</strong> (Hybrid Join)</td>
      <td><code>job_..._0001</code></td>
      <td class="num">2 / 1</td>
      <td class="num">28 → 26</td>
      <td class="num">N/A (Join)</td>
      <td class="num">984 B</td>
      <td class="num">16</td>
      <td class="num">7 s</td>
    </tr>
    <tr>
      <td><strong>2. CustomerSpendingJob</strong></td>
      <td><code>job_..._0002</code></td>
      <td class="num">1 / 1</td>
      <td class="num">16 → 10</td>
      <td class="num">10 → 5 (<strong>-50%</strong>)</td>
      <td class="num">96 B</td>
      <td class="num">6</td>
      <td class="num">7 s</td>
    </tr>
    <tr>
      <td><strong>3. FrequentPurchaseJob</strong></td>
      <td><code>job_..._0003</code></td>
      <td class="num">1 / 1</td>
      <td class="num">16 → 10</td>
      <td class="num">N/A (Partitioned)</td>
      <td class="num">276 B</td>
      <td class="num">2</td>
      <td class="num">7 s</td>
    </tr>
    <tr>
      <td><strong>4a. ProductPerformance (Sum)</strong></td>
      <td><code>job_..._0004</code></td>
      <td class="num">1 / 1</td>
      <td class="num">16 → 16</td>
      <td class="num">16 → 5 (<strong>-68.8%</strong>)</td>
      <td class="num">127 B</td>
      <td class="num">5</td>
      <td class="num">7 s</td>
    </tr>
    <tr>
      <td><strong>4b. ProductPerformance (Sort)</strong></td>
      <td><code>job_..._0005</code></td>
      <td class="num">1 / 1</td>
      <td class="num">5 → 5</td>
      <td class="num">N/A (Sort)</td>
      <td class="num">127 B</td>
      <td class="num">6</td>
      <td class="num">7 s</td>
    </tr>
    <tr>
      <td><strong>5. BonusAnalyticsJob</strong></td>
      <td><code>job_..._0006</code></td>
      <td class="num">1 / 1</td>
      <td class="num">16 → 36</td>
      <td class="num">36 → 12 (<strong>-66.7%</strong>)</td>
      <td class="num">417 B</td>
      <td class="num">13</td>
      <td class="num">7 s</td>
    </tr>
  </tbody>
</table>

<div class="fig medium">
  <img src="{img_uri('metrics_comparison.svg')}" alt="Cross-Job MapReduce Counters Comparison">
  <div class="fig-caption">Figure 9: Combiner record reduction (50%–68.8% across aggregation stages) and Reduce shuffle bytes across all 6 jobs.</div>
</div>

<div class="fig medium">
  <img src="{img_uri('bakery_business_insights.svg')}" alt="Bakery Business Insights Summary">
  <div class="fig-caption">Figure 10: Derived bakery business insights — top customer (<code>CUST004</code>, $72.00), best-selling item (Chocolate Cake, 9 units), dominant category (Cake, $135.00 / 59.7%), and strong Q1 monthly revenue growth ($32.50 → $57.00 → $136.50).</div>
</div>

<!-- ==================== FINAL PAGE: ADDITIONAL QUESTIONS, BEST PRACTICES, OUTCOMES ==================== -->
<div class="page-break"></div>

<h2>12. Answers to Additional Questions for Further Exploration</h2>

<div class="qa-item">
  <div class="qa-q">Q1. Data Integration Challenge: How would you incorporate <code>feedback.csv</code> (<code>customer_id, rating, comments</code>) to analyze spending vs. satisfaction?</div>
  <p class="qa-a">Add a downstream reduce-side join job using <code>MultipleInputs</code> over Stage 2's <code>spending_output</code> and <code>feedback.csv</code> keyed by <code>customer_id</code>. Tag spending records as <code>"S\ttotal_spent"</code> and feedback rows as <code>"F\trating"</code>. The reducer aggregates average rating and review count alongside total spending per customer (emitting <code>customer_id,total_spent,avg_rating,review_count</code>), and an optional second job can bucket customers by spending tier (Low / Medium / High) to compute Pearson correlation or mean satisfaction per tier.</p>
</div>

<div class="qa-item">
  <div class="qa-q">Q2. Temporal Analysis: How would you extend the solution to identify seasonal trends in product sales and customer purchasing patterns?</div>
  <p class="qa-a">Extend the composite key design to include temporal granularities derived from <code>transaction_date</code> via <code>LocalDate</code>: (1) a <em>Product Seasonality Job</em> emitting <code>CompositeWritable(quarter_or_month, product_id)</code> with <code>(units, revenue_cents)</code> to detect peak seasonal items; (2) a <em>Day-of-Week / Weekend Pattern Job</em> grouping receipts by <code>DayOfWeek</code> and payment method; and (3) a <em>Cohort Retention Job</em> joining <code>customers.registration_date</code> with monthly purchase timestamps to track repeat-purchase decay over time.</p>
</div>

<div class="qa-item">
  <div class="qa-q">Q3. Real-Time Processing: How would you transition this batch MapReduce pipeline to a streaming architecture (Apache Spark Streaming / Apache Flink)?</div>
  <p class="qa-a">Ingest POS receipt and line-item events into <strong>Apache Kafka</strong> topics (<code>receipts-events</code>, <code>items-events</code>) while keeping slowly changing dimension tables (<code>customers</code>, <code>goods</code>) in a broadcast state or Redis/RocksDB lookup store. In <strong>Apache Flink</strong> or <strong>Spark Structured Streaming</strong>, replace Stage 1's reduce-side join with an event-time interval join with watermarks (handling late-arriving POS records), replace Stage 2/5 sums with incremental keyed state aggregations over tumbling/sliding windows (e.g., hourly revenue, 24-hour repeat-buyer alerts), and sink results to ClickHouse, Elasticsearch, or Delta Lake.</p>
</div>

<div class="qa-item">
  <div class="qa-q">Q4. Data Privacy (GDPR): What modifications are required to anonymize customer data in analytical outputs?</div>
  <p class="qa-a">(1) Strip all direct PII (<code>name</code>, <code>email</code>, <code>phone</code>) at ingestion so Stage 1 never writes PII to HDFS intermediate outputs (already partially satisfied by our schema); (2) replace raw <code>customer_id</code> with a salted cryptographic hash (HMAC-SHA256 using a securely managed KMS key stored outside HDFS) inside <code>ReceiptCustomerMapper</code> for pseudonymization; (3) apply <em>k-anonymity</em> / suppression thresholds in reducers so cohorts with fewer than <em>k</em> customers are not exposed; and (4) enable HDFS Transparent Data Encryption (TDE) and Ranger ACLs to enforce right-to-erasure workflows.</p>
</div>

<div class="qa-item">
  <div class="qa-q">Q5. Scalability Evaluation: How would you test scalability, what metrics would you collect, and how would you determine the cluster's capacity limit?</div>
  <p class="qa-a">Generate synthetic scale-up datasets (100 MB, 1 GB, 10 GB, 100 GB) preserving realistic skew distributions (Zipfian hot products and high-frequency VIP customers). Collect YARN &amp; JobHistory metrics per run: wall-clock latency, <code>Spilled Records</code>, <code>Reduce Shuffle Bytes</code>, <code>GC time elapsed</code>, <code>Peak Physical Memory</code>, HDFS read/write throughput, and task straggler variance across reducers. Plot throughput (MB/s) vs. data size to locate the knee where disk spills, GC overhead (&gt;10% CPU), or DistributedCache heap usage for lookup tables saturate container memory — identifying when to switch map-side joins to reduce-side joins or add worker nodes.</p>
</div>

<h2>13. Best Practices Followed</h2>
<ul>
  <li><strong>Exact Financial Arithmetic:</strong> Converted all currency amounts via <code>BigDecimal.movePointRight(2).longValueExact()</code> into integer cents inside <code>Csv.java</code>, eliminating binary floating-point rounding drift across arbitrarily large aggregations.</li>
  <li><strong>Hybrid Join &amp; Zero Double-Counting:</strong> Used Hadoop's Distributed Cache for small lookup tables (<code>customers.csv</code>, <code>goods.csv</code>) to avoid shuffling dimension data, paired with a reduce-side join and a <code>first_flag</code> indicator to prevent multi-item receipts from inflating receipt-level totals.</li>
  <li><strong>RFC-4180 CSV &amp; Defensive Data Quality Telemetry:</strong> Handled quoted fields containing commas properly and instrumented Stage 1 with custom <code>DQ</code> counters for malformed rows, unknown customers/products, and orphaned receipts/items.</li>
  <li><strong>Shuffle &amp; Ordering Optimization:</strong> Deployed Combiners in Stages 2, 4a, and 5 (cutting shuffle records by <strong>50%–68.8%</strong>), associative <code>(sum, count)</code> partial aggregation for averages, a custom <code>CompositeWritable</code> + <code>CustomerPartitioner</code> for co-located secondary ordering, and a <code>Descending</code> comparator with deterministic tie-breaking.</li>
</ul>

<h2>14. Learning Outcomes</h2>
<ul>
  <li>Mastered <strong>multi-stage MapReduce job orchestration</strong> on Apache Hadoop 3.3.6, chaining a hybrid join stage into four specialized analytical jobs over a shared intermediate HDFS dataset.</li>
  <li>Applied <strong>real-world data engineering practices</strong> including quoted-CSV parsing, exact cent-based currency computation, referential integrity checks, and Hadoop custom counters for data quality auditing.</li>
  <li>Implemented core Hadoop customization interfaces — <code>WritableComparable</code> (<code>CompositeWritable</code>), <code>Partitioner</code> (<code>CustomerPartitioner</code>), <code>WritableComparator</code> (<code>Descending</code>), and <code>MultipleInputs</code> — to solve join, filtering, and global ranking problems.</li>
  <li>Validated end-to-end distributed execution through live HDFS NameNode/Explorer, YARN ResourceManager, and MapReduce JobHistory Web UIs, translating raw job counters into actionable performance and business analytics.</li>
</ul>

</body>
</html>
"""

html_path = os.path.join(BASE, "report.html")
pdf_path = os.path.join(BASE, "Ex2_Hadoop_Bakery_Analytics_Report.pdf")

with open(html_path, "w", encoding="utf-8") as f:
    f.write(html_content)
print("Successfully generated HTML:", html_path)

chrome_cmd = [
    "google-chrome",
    "--headless=new",
    "--no-sandbox",
    "--disable-gpu",
    "--no-pdf-header-footer",
    f"--print-to-pdf={pdf_path}",
    "file://" + html_path,
]
res = subprocess.run(chrome_cmd, capture_output=True, text=True)
if res.returncode != 0:
    print("Chrome stderr:", res.stderr)
    raise SystemExit(res.returncode)
print("Successfully generated PDF:", pdf_path)
