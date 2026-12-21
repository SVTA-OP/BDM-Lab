import html
import os
import weasyprint

BASE = "/home/sarav/Repos/BDM-Lab/Exp1"
SHOTS = os.path.join(BASE, "screenshots")

def read_text(rel_path):
    with open(os.path.join(BASE, rel_path), "r", encoding="utf-8") as f:
        return f.read().strip()

def esc(text):
    return html.escape(text)

def img_uri(filename):
    return "file://" + os.path.join(SHOTS, filename)

def format_tsv(text, col_width=18):
    out = []
    for line in text.splitlines():
        if "\t" in line:
            k, v = line.split("\t", 1)
            if len(v) > 28:
                out.append(f"[{k}]  {v}")
            else:
                out.append(f"{k:<{col_width}} {v}")
        else:
            out.append(line)
    return "\n".join(out)

# Load actual Java source files and outputs
t1_code = esc(read_text("task1_wordcount/WordCount.java"))
t1_in = esc(read_text("task1_wordcount/input.txt"))
t1_out = esc(format_tsv(read_text("logs/task1_out.txt"), 14))

t2_code = esc(read_text("task2_firstchar/FirstCharCount.java"))
t2_in1 = esc(read_text("task2_firstchar/input_files/sample1.txt"))
t2_in2 = esc(read_text("task2_firstchar/input_files/sample2.txt"))
t2_raw_lines = [l for l in read_text("logs/task2_out.txt").splitlines() if l.strip()]
h2 = (len(t2_raw_lines) + 1) // 2
t2_paired = []
for i in range(h2):
    lk, lv = t2_raw_lines[i].split("\t", 1)
    left = f"{lk:<4} -> {lv:<3}"
    right = ""
    if i + h2 < len(t2_raw_lines):
        rk, rv = t2_raw_lines[i + h2].split("\t", 1)
        right = f"{rk:<4} -> {rv:<3}"
    t2_paired.append(f"{left:<18} {right}")
t2_out = esc("\n".join(t2_paired))

t3_code = esc(read_text("task3_inverted_index/InvertedIndex.java"))
t3_d1 = esc(read_text("task3_inverted_index/docs/doc1.txt"))
t3_d2 = esc(read_text("task3_inverted_index/docs/doc2.txt"))
t3_d3 = esc(read_text("task3_inverted_index/docs/doc3.txt"))
t3_out = esc(format_tsv(read_text("logs/task3_out.txt"), 14))

t4_code = esc(read_text("task4_logparser/LogParser.java"))
t4_in = esc(read_text("task4_logparser/access.log"))
t4_out = esc(format_tsv(read_text("logs/task4_out.txt"), 16))

html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Ex. 1 — Hadoop MapReduce Jobs Lab Report</title>
<style>
  @page {{
    size: A4;
    margin: 13mm 13mm 14mm 13mm;
    @top-left {{
      content: "ICS1612 Big Data Management Laboratory — Ex. 1";
      font-family: "Inter Variable", "DejaVu Sans", sans-serif;
      font-size: 7.5pt;
      color: #64748B;
    }}
    @top-right {{
      content: "Hadoop MapReduce on Single-Node Cluster";
      font-family: "Inter Variable", "DejaVu Sans", sans-serif;
      font-size: 7.5pt;
      color: #64748B;
    }}
    @bottom-left {{
      content: "SSN College of Engineering | M.Tech CSE (5-Yr Int.)";
      font-family: "Inter Variable", "DejaVu Sans", sans-serif;
      font-size: 7.5pt;
      color: #64748B;
    }}
    @bottom-right {{
      content: "Page " counter(page) " of " counter(pages);
      font-family: "Inter Variable", "DejaVu Sans", sans-serif;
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
    font-family: "Inter Variable", "DejaVu Sans", sans-serif;
    font-size: 8.8pt;
    line-height: 1.40;
    color: #1E293B;
    margin: 0;
    padding: 0;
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
    font-size: 12pt;
    font-weight: 800;
    color: #0F172A;
    letter-spacing: 0.2px;
  }}
  .inst-sub {{
    font-size: 8.6pt;
    color: #475569;
    margin-top: 2px;
  }}
  .course-line {{
    font-size: 10pt;
    font-weight: 700;
    color: #1E3A8A;
    margin-top: 7px;
  }}
  .meta-grid {{
    display: table;
    width: 100%;
    margin-top: 9px;
    padding-top: 8px;
    border-top: 1px solid #CBD5E1;
    font-size: 8.3pt;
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
    margin-bottom: 14px;
    text-align: center;
  }}
  .exp-title h1 {{
    font-size: 12.2pt;
    margin: 0;
    font-weight: 700;
  }}
  .exp-title p {{
    font-size: 8.4pt;
    margin: 4px 0 0 0;
    color: #DBEAFE;
  }}

  h2 {{
    font-size: 11.4pt;
    font-weight: 700;
    color: #1E3A8A;
    border-bottom: 2px solid #2563EB;
    padding-bottom: 3px;
    margin: 16px 0 8px 0;
    page-break-after: avoid;
    break-after: avoid;
  }}
  h3 {{
    font-size: 9.8pt;
    font-weight: 700;
    color: #0F172A;
    margin: 11px 0 5px 0;
    page-break-after: avoid;
    break-after: avoid;
  }}
  p {{ margin: 4px 0 7px 0; text-align: justify; }}
  ul, ol {{ margin: 4px 0 8px 0; padding-left: 18px; }}
  li {{ margin-bottom: 3px; }}

  /* Cards and callouts */
  .callout {{
    background: #F8FAFC;
    border-left: 3.5px solid #2563EB;
    border-top: 1px solid #E2E8F0;
    border-right: 1px solid #E2E8F0;
    border-bottom: 1px solid #E2E8F0;
    border-radius: 0 4px 4px 0;
    padding: 8px 11px;
    margin: 7px 0 10px 0;
    break-inside: avoid;
  }}
  .callout-title {{
    font-weight: 700;
    color: #1E3A8A;
    margin-bottom: 3px;
    font-size: 9pt;
  }}

  /* Map/Reduce two-column breakdown */
  .mr-grid {{
    display: table;
    width: 100%;
    border-spacing: 6px 0;
    margin: 6px -6px 10px -6px;
    break-inside: avoid;
  }}
  .mr-col {{
    display: table-cell;
    width: 50%;
    vertical-align: top;
    background: #F8FAFC;
    border: 1px solid #CBD5E1;
    border-radius: 5px;
    padding: 8px 10px;
  }}
  .mr-col.map {{ border-top: 3px solid #2563EB; }}
  .mr-col.red {{ border-top: 3px solid #059669; }}
  .mr-col h4 {{
    margin: 0 0 5px 0;
    font-size: 9.2pt;
    color: #0F172A;
  }}
  .mr-col p, .mr-col li {{ font-size: 8.5pt; line-height: 1.4; }}

  /* Tables */
  table {{
    width: 100%;
    border-collapse: collapse;
    margin: 7px 0 10px 0;
    font-size: 8.3pt;
    break-inside: avoid;
  }}
  th {{
    background: #1E293B;
    color: #FFFFFF;
    text-align: left;
    padding: 5.5px 8px;
    font-weight: 600;
    border: 1px solid #1E293B;
  }}
  td {{
    padding: 4.5px 8px;
    border: 1px solid #CBD5E1;
    vertical-align: top;
  }}
  tr:nth-child(even) td {{ background: #F8FAFC; }}

  /* Code blocks */
  code {{
    font-family: "DejaVu Sans Mono", monospace;
    font-size: 8pt;
    background: #F1F5F9;
    padding: 1px 4px;
    border-radius: 3px;
    color: #0F172A;
  }}
  pre {{
    font-family: "DejaVu Sans Mono", monospace;
    font-size: 7.4pt;
    line-height: 1.36;
    background: #0F172A;
    color: #E2E8F0;
    padding: 9px 11px;
    border-radius: 5px;
    overflow-wrap: break-word;
    white-space: pre-wrap;
    margin: 5px 0 10px 0;
    border: 1px solid #334155;
  }}
  pre.light {{
    background: #F8FAFC;
    color: #1E293B;
    border: 1px solid #CBD5E1;
    font-size: 7.6pt;
  }}
  pre.code-sm {{
    font-size: 6.7pt;
    line-height: 1.28;
    padding: 7px 10px;
  }}

  /* Figures & Screenshots */
  .fig {{
    margin: 6px 0 9px 0;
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
    max-height: 76mm;
    width: auto;
    max-width: 100%;
  }}
  .fig.arch img {{
    max-height: 80mm;
    width: auto;
    max-width: 100%;
  }}
  .fig-caption {{
    font-size: 8pt;
    color: #475569;
    margin-top: 4px;
    font-style: italic;
  }}

  .two-up {{
    display: table;
    width: 100%;
    border-spacing: 6px 0;
    margin: 6px -6px 10px -6px;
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
    padding: 8px 12px;
    margin: 4px 0 10px 0;
    page-break-after: avoid;
    break-after: avoid;
  }}
  .task-banner h2 {{
    border: none;
    margin: 0;
    padding: 0;
    color: #1E3A8A;
    font-size: 11.5pt;
  }}
  .task-banner .obj {{
    font-size: 8.6pt;
    color: #334155;
    margin-top: 3px;
  }}

  .qa-item {{
    background: #F8FAFC;
    border: 1px solid #E2E8F0;
    border-left: 3.5px solid #0284C7;
    border-radius: 4px;
    padding: 5.5px 9px;
    margin-bottom: 5.5px;
    break-inside: avoid;
  }}
  .qa-q {{
    font-weight: 700;
    color: #0F172A;
    margin-bottom: 2px;
    font-size: 8.6pt;
  }}
  .qa-a {{
    font-size: 8.2pt;
    line-height: 1.35;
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
      <div class="meta-cell-l"><strong>Environment:</strong> Apache Hadoop 3.3.6 (Pseudo-Distributed), OpenJDK 11</div>
      <div class="meta-cell-r"><strong>Faculty In-charge:</strong> Dr. Y.V. Lokeswari</div>
    </div>
  </div>
</div>

<div class="exp-title">
  <h1>Ex. 1. Hadoop MapReduce Jobs for Text Processing and Log Analysis on a Single-Node Cluster</h1>
  <p>Word Counting • First-Character Frequency Analysis • Multi-Document Inverted Index • Single-Job CLF Log Analysis Pipeline</p>
</div>

<h2>1. Learning Objectives</h2>
<ul>
  <li>Configure and operate a pseudo-distributed single-node <strong>Apache Hadoop 3.3.6</strong> cluster with HDFS, YARN, and the MapReduce JobHistory Server.</li>
  <li>Master <strong>HDFS file operations</strong> for ingesting, inspecting, managing, and retrieving distributed datasets via the <code>hdfs dfs</code> CLI and NameNode Web UI.</li>
  <li>Design, compile, package (<code>.jar</code>), and execute Java <strong>MapReduce</strong> jobs for text processing (Word Count, First-Character Frequency, Multi-Document Inverted Index) and web server log analytics.</li>
  <li>Apply MapReduce optimization patterns including <strong>Combiners</strong>, composite key tagging, <code>MultipleOutputs</code>, custom counters, and proper edge-case/error handling, and analyze job telemetry via the YARN and JobHistory Web UIs.</li>
</ul>

<h2>2. Overall Hadoop Architecture</h2>
<p>Apache Hadoop follows a layered master–worker architecture separating distributed storage (<strong>HDFS</strong>), cluster resource management (<strong>YARN</strong>), and parallel computation (<strong>MapReduce</strong>). In a single-node pseudo-distributed cluster, each daemon runs as an independent Java Virtual Machine (JVM) communicating over localhost RPC/HTTP ports:</p>
<ul>
  <li><strong>HDFS Layer:</strong> The <em>NameNode</em> maintains filesystem metadata (namespace tree and block mappings), the <em>Secondary NameNode</em> periodically checkpoints FsImage and EditLogs, and the <em>DataNode</em> stores actual data blocks and reports health via heartbeats.</li>
  <li><strong>YARN Layer:</strong> The <em>ResourceManager</em> arbitrates cluster CPU/RAM allocations via the Capacity Scheduler, while the <em>NodeManager</em> launches isolated containers for the MapReduce <em>ApplicationMaster</em>, Map tasks, and Reduce tasks, providing the <code>mapreduce_shuffle</code> auxiliary service.</li>
  <li><strong>MapReduce &amp; History Layer:</strong> Input files are split into logical <em>InputSplits</em>, processed by parallel <em>Mappers</em>, locally aggregated by <em>Combiners</em>, partitioned/sorted during <em>Shuffle &amp; Sort</em>, aggregated by <em>Reducers</em>, and written back to HDFS, with execution counters archived by the <em>JobHistoryServer</em>.</li>
</ul>

<div class="fig arch">
  <img src="{img_uri('hadoop_architecture.png')}" alt="Overall Hadoop Architecture">
  <div class="fig-caption">Figure 1: Overall Apache Hadoop 3.3.6 Single-Node Cluster Architecture and MapReduce Dataflow Pipeline.</div>
</div>

<h2>3. HDFS Operation Commands Reference</h2>
<p>HDFS uses full paths beginning with <code>/</code> (distinct from local POSIX paths). Below is the complete reference of HDFS commands organized by category.</p>

<h3>3.1 Upload and Download Files (Local ↔ HDFS)</h3>
<table>
  <thead><tr><th style="width:28%">Operation</th><th style="width:48%">Command</th><th style="width:24%">Notes</th></tr></thead>
  <tbody>
    <tr><td>Upload single file</td><td><code>hdfs dfs -put /local/file.txt /user/$USER/</code></td><td>Use <code>-f</code> to overwrite</td></tr>
    <tr><td>Upload multiple files / dir</td><td><code>hdfs dfs -put /local/dir/* /user/$USER/dest/</code></td><td>Uploads entire directory</td></tr>
    <tr><td>Copy from local</td><td><code>hdfs dfs -copyFromLocal /local/file.txt /hdfs/dest/</code></td><td>Preferred for large files</td></tr>
    <tr><td>Move from local</td><td><code>hdfs dfs -moveFromLocal /local/file.txt /hdfs/dest/</code></td><td>Deletes local source file</td></tr>
    <tr><td>Download single file / dir</td><td><code>hdfs dfs -get /hdfs/path/file.txt /local/dest/</code></td><td>Copies HDFS file to local</td></tr>
    <tr><td>Copy to local</td><td><code>hdfs dfs -copyToLocal /hdfs/path/file.txt /local/</code></td><td>Alias for <code>-get</code></td></tr>
    <tr><td>Merge &amp; download files</td><td><code>hdfs dfs -getmerge /hdfs/out/part-* /local/merged.txt</code></td><td>Combines output shards</td></tr>
  </tbody>
</table>

<h3>3.2 Essential &amp; Advanced HDFS File Operations</h3>
<table>
  <thead><tr><th style="width:28%">Operation</th><th style="width:48%">Command</th><th style="width:24%">Purpose</th></tr></thead>
  <tbody>
    <tr><td>Create directory</td><td><code>hdfs dfs -mkdir -p /user/$USER/task1</code></td><td>Creates parent dirs too</td></tr>
    <tr><td>List contents (recursive)</td><td><code>hdfs dfs -ls -R /user/$USER</code></td><td>Inspect files &amp; sizes</td></tr>
    <tr><td>View file / last KB</td><td><code>hdfs dfs -cat /path/file</code> &nbsp;/&nbsp; <code>hdfs dfs -tail /path/file</code></td><td>Display HDFS file data</td></tr>
    <tr><td>Copy / Move inside HDFS</td><td><code>hdfs dfs -cp /src /dst</code> &nbsp;/&nbsp; <code>hdfs dfs -mv /old /new</code></td><td>In-cluster copy/rename</td></tr>
    <tr><td>Delete file / directory</td><td><code>hdfs dfs -rm /file</code> &nbsp;/&nbsp; <code>hdfs dfs -rm -r -skipTrash /dir</code></td><td>Remove files/dirs</td></tr>
    <tr><td>Disk &amp; HDFS space usage</td><td><code>hdfs dfs -du -h /user/$USER</code> &nbsp;/&nbsp; <code>hdfs dfs -df -h</code></td><td>Human-readable storage</td></tr>
    <tr><td>Permissions &amp; ownership</td><td><code>hdfs dfs -chmod 755 /file</code> &nbsp;/&nbsp; <code>hdfs dfs -chown u:g /file</code></td><td>Access control</td></tr>
    <tr><td>Empty file / Stat / Count</td><td><code>-touchz</code>, <code>-stat</code>, <code>-count</code>, <code>-test -e</code>, <code>-appendToFile</code></td><td>Metadata &amp; checks</td></tr>
    <tr><td>Replication &amp; Config</td><td><code>hdfs dfs -setrep -w 1 /file</code> &nbsp;/&nbsp; <code>hdfs getconf -confKey dfs.replication</code></td><td>Cluster config check</td></tr>
    <tr><td>Health, Find &amp; Snapshots</td><td><code>hdfs fsck / -files -blocks</code> &nbsp;/&nbsp; <code>-find</code> &nbsp;/&nbsp; <code>-createSnapshot</code></td><td>Block health &amp; backup</td></tr>
  </tbody>
</table>

<h2>4. Creating and Executing a JAR File in Hadoop MapReduce</h2>
<p>Every Java MapReduce application is compiled against Hadoop's runtime classpath, packaged into a standard JAR archive, and submitted to YARN via <code>hadoop jar</code>:</p>
<pre># 1. Create a directory for compiled .class bytecode files
mkdir -p &lt;task_dir&gt;/classes

# 2. Compile Java source using Hadoop's full classpath
javac -classpath "$(hadoop classpath)" -d &lt;task_dir&gt;/classes &lt;TaskClass&gt;.java

# 3. Package compiled classes (including inner Mapper/Combiner/Reducer classes) into a JAR
jar -cvf &lt;task_dir&gt;/&lt;job_name&gt;.jar -C &lt;task_dir&gt;/classes/ .

# 4. Submit and execute the MapReduce job on YARN (output path must not pre-exist)
hdfs dfs -rm -r -f /user/$USER/&lt;output_dir&gt;
hadoop jar &lt;task_dir&gt;/&lt;job_name&gt;.jar &lt;MainClassName&gt; /user/$USER/&lt;input_path&gt; /user/$USER/&lt;output_dir&gt;

# 5. Inspect the final output stored in HDFS
hdfs dfs -cat /user/$USER/&lt;output_dir&gt;/part-r-00000</pre>

<div class="fig compact">
  <img src="{img_uri('term_hdfs_ops.png')}" alt="HDFS Operations Terminal Output">
  <div class="fig-caption">Figure 2: Live execution of HDFS directory creation, file upload, recursive listing, disk usage, download, and replication verification.</div>
</div>

<!-- ==================== PAGE 3: SINGLE-NODE HADOOP INSTALLATION ==================== -->
<div class="page-break"></div>

<h2>5. Single-Node Hadoop Setup &amp; Configuration</h2>
<p>The single-node Hadoop 3.3.6 cluster was configured in pseudo-distributed mode following the Ubuntu/Linux installation guide (adapted for the active Linux environment with OpenJDK 11, which provides full compatibility with Hadoop 3.3.6, and password-less SSH over localhost).</p>

<h3>Step 1: Install Java (OpenJDK 8 / 11) &amp; Configure Environment Variables</h3>
<pre class="light"># Ubuntu package installation (reference):
sudo apt update &amp;&amp; sudo apt install openjdk-8-jdk -y

# Active environment configuration (~/.hadoop-env.sh sourced by ~/.bashrc and ~/.zshrc):
export JAVA_HOME=/usr/lib/jvm/java-11-openjdk
export HADOOP_HOME=/usr/local/hadoop
export HADOOP_CONF_DIR=$HADOOP_HOME/etc/hadoop
export PATH=$JAVA_HOME/bin:$HADOOP_HOME/bin:$HADOOP_HOME/sbin:$PATH</pre>

<h3>Step 2: Download &amp; Extract Hadoop 3.3.6</h3>
<pre class="light">wget https://downloads.apache.org/hadoop/common/hadoop-3.3.6/hadoop-3.3.6.tar.gz
sudo tar -xzf hadoop-3.3.6.tar.gz -C /usr/local/
sudo mv /usr/local/hadoop-3.3.6 /usr/local/hadoop</pre>

<h3>Step 3: Configure Hadoop XML Files (<code>$HADOOP_HOME/etc/hadoop/</code>)</h3>
<div class="mr-grid">
  <div class="mr-col map">
    <h4>core-site.xml &amp; hdfs-site.xml</h4>
    <pre class="light">&lt;!-- core-site.xml --&gt;
&lt;configuration&gt;
  &lt;property&gt;
    &lt;name&gt;fs.defaultFS&lt;/name&gt;
    &lt;value&gt;hdfs://localhost:9000&lt;/value&gt;
  &lt;/property&gt;
&lt;/configuration&gt;

&lt;!-- hdfs-site.xml --&gt;
&lt;configuration&gt;
  &lt;property&gt;&lt;name&gt;dfs.replication&lt;/name&gt;&lt;value&gt;1&lt;/value&gt;&lt;/property&gt;
  &lt;property&gt;
    &lt;name&gt;dfs.namenode.name.dir&lt;/name&gt;
    &lt;value&gt;file:///usr/local/hadoop/hdfs/namenode&lt;/value&gt;
  &lt;/property&gt;
  &lt;property&gt;
    &lt;name&gt;dfs.datanode.data.dir&lt;/name&gt;
    &lt;value&gt;file:///usr/local/hadoop/hdfs/datanode&lt;/value&gt;
  &lt;/property&gt;
&lt;/configuration&gt;</pre>
  </div>
  <div class="mr-col red">
    <h4>mapred-site.xml &amp; yarn-site.xml</h4>
    <pre class="light">&lt;!-- mapred-site.xml --&gt;
&lt;configuration&gt;
  &lt;property&gt;&lt;name&gt;mapreduce.framework.name&lt;/name&gt;&lt;value&gt;yarn&lt;/value&gt;&lt;/property&gt;
  &lt;property&gt;&lt;name&gt;mapreduce.jobhistory.address&lt;/name&gt;&lt;value&gt;localhost:10020&lt;/value&gt;&lt;/property&gt;
  &lt;property&gt;&lt;name&gt;mapreduce.jobhistory.webapp.address&lt;/name&gt;&lt;value&gt;localhost:19888&lt;/value&gt;&lt;/property&gt;
&lt;/configuration&gt;

&lt;!-- yarn-site.xml --&gt;
&lt;configuration&gt;
  &lt;property&gt;&lt;name&gt;yarn.nodemanager.aux-services&lt;/name&gt;&lt;value&gt;mapreduce_shuffle&lt;/value&gt;&lt;/property&gt;
  &lt;property&gt;&lt;name&gt;yarn.resourcemanager.hostname&lt;/name&gt;&lt;value&gt;localhost&lt;/value&gt;&lt;/property&gt;
  &lt;property&gt;&lt;name&gt;yarn.nodemanager.hostname&lt;/name&gt;&lt;value&gt;localhost&lt;/value&gt;&lt;/property&gt;
  &lt;property&gt;&lt;name&gt;yarn.log-aggregation-enable&lt;/name&gt;&lt;value&gt;true&lt;/value&gt;&lt;/property&gt;
&lt;/configuration&gt;</pre>
  </div>
</div>

<h3>Step 4: Enable Password-less SSH, Format HDFS, Start Daemons &amp; Verify</h3>
<pre class="light">ssh-keygen -t rsa -P '' -f ~/.ssh/id_rsa &amp;&amp; cat ~/.ssh/id_rsa.pub &gt;&gt; ~/.ssh/authorized_keys &amp;&amp; chmod 0600 ~/.ssh/authorized_keys
hdfs namenode -format -force
start-dfs.sh &amp;&amp; start-yarn.sh &amp;&amp; mapred --daemon start historyserver
jps   # Verifies NameNode, DataNode, SecondaryNameNode, ResourceManager, NodeManager, JobHistoryServer</pre>

<div class="fig compact">
  <img src="{img_uri('term_setup_verify.png')}" alt="Hadoop Cluster Verification">
  <div class="fig-caption">Figure 3: Cluster verification showing OpenJDK 11, Hadoop 3.3.6, successful NameNode format, all 6 live daemons via <code>jps</code>, and 1 RUNNING YARN node.</div>
</div>

<h3>5.1 Live Hadoop Web UI Verification (HDFS &amp; YARN)</h3>
<p>After starting the daemons and executing the jobs, all cluster web interfaces were verified live in the browser at <code>http://localhost:9870</code> (HDFS NameNode &amp; DataNode), <code>http://localhost:8088</code> (YARN ResourceManager), and <code>http://localhost:19888</code> (JobHistory Server).</p>

<div class="two-up">
  <div class="cell">
    <img src="{img_uri('hdfs_overview.png')}" alt="HDFS NameNode Overview">
    <div class="fig-caption">Figure 4a: HDFS NameNode Overview (<code>localhost:9870</code>) — Active state, 371.46 GB capacity, 1 Live Node.</div>
  </div>
  <div class="cell">
    <img src="{img_uri('hdfs_datanode.png')}" alt="HDFS DataNode Status">
    <div class="fig-caption">Figure 4b: HDFS DataNode Information tab showing the active DataNode histogram and block status.</div>
  </div>
</div>

<div class="fig compact">
  <img src="{img_uri('hdfs_browser.png')}" alt="HDFS Directory Browser">
  <div class="fig-caption">Figure 4c: HDFS File Explorer (<code>localhost:9870/explorer.html#/user/sarav</code>) displaying all input and MapReduce output directories.</div>
</div>

<div class="fig compact">
  <img src="{img_uri('yarn_cluster.png')}" alt="YARN ResourceManager UI">
  <div class="fig-caption">Figure 4d: YARN ResourceManager UI (<code>localhost:8088/cluster</code>) showing 4 Submitted / 4 Completed MapReduce applications (Tasks 1–4).</div>
</div>

<!-- ==================== TASK 1: WORD COUNT ==================== -->
<div class="page-break"></div>

<div class="task-banner">
  <h2>6. Task 1: Word Count Analysis</h2>
  <div class="obj"><strong>Objective:</strong> Quantify the frequency of each unique word in a text corpus with case-insensitivity, punctuation normalization, and Combiner optimization.</div>
</div>

<div class="mr-grid">
  <div class="mr-col map">
    <h4>Map Task (<code>TokenizerMapper</code>)</h4>
    <p><strong>What Mapper does:</strong> Reads each text line, converts characters to lowercase so <code>"Hello"</code> and <code>"hello"</code> map to the same token, strips punctuation/special characters via regex <code>[^a-z0-9\\s]</code>, splits on whitespace, and emits <code>(word, 1)</code> for every non-empty token.</p>
    <p><strong>Input to Map Task:</strong> <code>&lt;LongWritable byteOffset, Text line&gt;</code><br>
       <em>e.g.</em> <code>(0, "Hello world! Hello Hadoop, hello MapReduce.")</code></p>
    <p><strong>Output from Map Task:</strong> <code>&lt;Text word, IntWritable 1&gt;</code><br>
       <em>e.g.</em> <code>("hello", 1), ("world", 1), ("hello", 1), ("hadoop", 1), ...</code></p>
  </div>
  <div class="mr-col red">
    <h4>Combiner &amp; Reduce Task (<code>IntSumReducer</code>)</h4>
    <p><strong>What Reducer does:</strong> First runs locally as a <em>Combiner</em> to pre-sum map outputs (reducing 28 records to 17 before shuffle). The Reducer then iterates over all partial counts for each unique word key and writes the total corpus frequency.</p>
    <p><strong>Input to Reduce Task:</strong> <code>&lt;Text word, Iterable&lt;IntWritable&gt; counts&gt;</code><br>
       <em>e.g.</em> <code>("hadoop", [4])</code>, <code>("hello", [3])</code></p>
    <p><strong>Output from Reduce Task:</strong> <code>&lt;Text word, IntWritable totalCount&gt;</code><br>
       <em>e.g.</em> <code>hadoop 4</code>, <code>hello 3</code>, <code>mapreduce 3</code>, <code>world 2</code></p>
  </div>
</div>

<div class="mr-grid">
  <div class="mr-col map">
    <h4>Sample Input (<code>/user/sarav/task1/input.txt</code>)</h4>
    <pre class="light">{t1_in}</pre>
  </div>
  <div class="mr-col red">
    <h4>Sample Final Output (<code>wordcount_output/part-r-00000</code>)</h4>
    <pre class="light">{t1_out}</pre>
  </div>
</div>

<h3>Implementation Code (<code>WordCount.java</code>)</h3>
<pre class="code-sm">{t1_code}</pre>

<h3>Task 1: Execution Output &amp; JobHistory UI Analytics</h3>
<div class="fig compact">
  <img src="{img_uri('term_task1_out.png')}" alt="Task 1 Terminal Output">
  <div class="fig-caption">Figure 5a: Task 1 compilation, JAR creation, YARN job execution (<code>job_1797862493655_0001</code>), and verified word count output.</div>
</div>
<div class="fig compact">
  <img src="{img_uri('task1_ui.png')}" alt="Task 1 JobHistory UI">
  <div class="fig-caption">Figure 5b: JobHistory Web UI for Task 1 showing SUCCEEDED status, 8s elapsed time, 1 Map &amp; 1 Reduce task, and per-phase timing.</div>
</div>

<!-- ==================== TASK 2: FIRST CHARACTER COUNT ==================== -->
<div class="page-break"></div>

<div class="task-banner">
  <h2>7. Task 2: First Character Frequency Analysis</h2>
  <div class="obj"><strong>Objective:</strong> Analyze the frequency distribution of initial characters (<code>a-z</code>, <code>A-Z</code>, digits, special characters) across multiple text documents while handling blank lines and single-character words, and compare efficiency against Word Count.</div>
</div>

<div class="mr-grid">
  <div class="mr-col map">
    <h4>Map Task (<code>FirstCharMapper</code>)</h4>
    <p><strong>What Mapper does:</strong> Trims each line, skips empty lines safely, tokenizes by whitespace, guards against empty tokens, extracts <code>str.substring(0, 1)</code> (preserving case, digits, and special characters and safely handling 1-character words like <code>A</code>, <code>I</code>, <code>a</code>, <code>7</code>), and emits <code>(char, 1)</code>.</p>
    <p><strong>Input to Map Task:</strong> <code>&lt;LongWritable byteOffset, Text line&gt;</code> across 2 HDFS input files (2 splits / 2 mappers).</p>
    <p><strong>Output from Map Task:</strong> <code>&lt;Text firstChar, IntWritable 1&gt;</code><br>
       <em>e.g.</em> <code>("#", 1), ("@", 1), ("2", 1), ("H", 1), ("a", 1)</code></p>
  </div>
  <div class="mr-col red">
    <h4>Combiner &amp; Reduce Task (<code>IntSumReducer</code>)</h4>
    <p><strong>What Reducer does:</strong> The Combiner aggregates per-split character frequencies (cutting 44 map records down to 31 before shuffle). The Reducer sums counts across all splits to output the global frequency per initial character in lexicographical ASCII order.</p>
    <p><strong>Input to Reduce Task:</strong> <code>&lt;Text firstChar, Iterable&lt;IntWritable&gt; counts&gt;</code><br>
       <em>e.g.</em> <code>("a", [3, 1])</code>, <code>("w", [2, 2])</code></p>
    <p><strong>Output from Reduce Task:</strong> <code>&lt;Text firstChar, IntWritable totalCount&gt;</code><br>
       <em>e.g.</em> <code># 2</code>, <code>@ 2</code>, <code>B 2</code>, <code>a 4</code>, <code>c 4</code>, <code>h 3</code>, <code>w 4</code></p>
  </div>
</div>

<div class="mr-grid">
  <div class="mr-col map">
    <h4>Sample Inputs (<code>/user/sarav/task2/</code>)</h4>
    <pre class="light">--- sample1.txt ---
{t2_in1}

--- sample2.txt ---
{t2_in2}</pre>
  </div>
  <div class="mr-col red">
    <h4>Sample Final Output (<code>firstchar_output/part-r-00000</code>)</h4>
    <pre class="light">{t2_out}</pre>
  </div>
</div>

<h3>Implementation Code (<code>FirstCharCount.java</code>)</h3>
<pre class="code-sm">{t2_code}</pre>

<h3>Task 2: Execution Output, JobHistory UI &amp; Efficiency Comparison</h3>

<div class="fig compact">
  <img src="{img_uri('term_task2_out.png')}" alt="Task 2 Terminal Output">
  <div class="fig-caption">Figure 6a: Task 2 compilation, execution across 2 input splits (<code>job_1797862493655_0002</code>), and initial-character counts.</div>
</div>

<div class="fig compact">
  <img src="{img_uri('task2_ui.png')}" alt="Task 2 JobHistory UI">
  <div class="fig-caption">Figure 6b: JobHistory Web UI for Task 2 displaying 2 parallel Map tasks and 1 Reduce task completed in 8 seconds.</div>
</div>

<h3>Efficiency Comparison: Word Count (Task 1) vs. First Character Count (Task 2)</h3>
<table>
  <thead>
    <tr><th>Metric (From Hadoop Job Counters)</th><th>Task 1: Word Count</th><th>Task 2: First Char Count</th><th>Analytical Observation</th></tr>
  </thead>
  <tbody>
    <tr><td>Input Files / Launched Map Tasks</td><td>1 file / 1 Map</td><td>2 files / 2 Maps</td><td>Hadoop spawns 1 mapper per file split</td></tr>
    <tr><td>Map Output Records → Post-Combiner</td><td>28 → 17 (39.3% cut)</td><td>44 → 31 (29.5% cut)</td><td>Combiner significantly trims shuffle volume</td></tr>
    <tr><td>Map Output Bytes (Avg Bytes/Record)</td><td>287 B (<strong>10.25 B/rec</strong>)</td><td>264 B (<strong>6.00 B/rec</strong>)</td><td>1-byte keys cut serialization cost by <strong>41.5%</strong></td></tr>
    <tr><td>Key Cardinality Upper Bound (Large Scale)</td><td>Unbounded (<code>O(V)</code> vocab)</td><td>Bounded (≤ 95 printable ASCII)</td><td>At GB/TB scale, FirstChar Combiner compresses near <code>O(1)</code></td></tr>
    <tr><td>HDFS Output Size / Elapsed Time</td><td>137 B / 8 sec</td><td>112 B / 8 sec</td><td>Lower reducer memory footprint &amp; faster sort</td></tr>
  </tbody>
</table>

<!-- ==================== TASK 3: INVERTED INDEX ==================== -->
<div class="page-break"></div>

<div class="task-banner">
  <h2>8. Task 3: Inverted Index Construction (With Document Frequencies)</h2>
  <div class="obj"><strong>Objective:</strong> Build a search-engine-style inverted index across multiple HDFS documents (<code>doc1.txt</code>, <code>doc2.txt</code>, <code>doc3.txt</code>) eliminating duplicate document entries and recording per-document term frequencies.</div>
</div>

<div class="mr-grid">
  <div class="mr-col map">
    <h4>Map Task (<code>IndexMapper</code>)</h4>
    <p><strong>What Mapper does:</strong> Extracts the current input filename via <code>((FileSplit) context.getInputSplit()).getPath().getName()</code>, normalizes words (lowercase, punctuation stripped), and emits composite values <code>(word, "docName:1")</code>.</p>
    <p><strong>Input to Map Task:</strong> <code>&lt;LongWritable offset, Text line&gt;</code> from 3 simultaneous HDFS files (<code>doc1.txt</code>, <code>doc2.txt</code>, <code>doc3.txt</code> — 3 Map tasks).</p>
    <p><strong>Output from Map Task:</strong> <code>&lt;Text word, Text "filename:1"&gt;</code><br>
       <em>e.g.</em> <code>("hadoop", "doc1.txt:1")</code>, <code>("hadoop", "doc1.txt:1")</code></p>
  </div>
  <div class="mr-col red">
    <h4>Combiner &amp; Reduce Task (<code>IndexCombiner</code> + <code>IndexReducer</code>)</h4>
    <p><strong>What Combiner &amp; Reducer do:</strong> <code>IndexCombiner</code> merges duplicate occurrences of a word within each split into <code>"doc1.txt:2"</code> to cut shuffle traffic and memory use. <code>IndexReducer</code> accumulates counts in a sorted <code>TreeMap&lt;String, Integer&gt;</code>, eliminating duplicates and formatting <code>(doc, freq)</code> postings lists.</p>
    <p><strong>Input to Reduce Task:</strong> <code>&lt;Text word, Iterable&lt;Text&gt; docFreqs&gt;</code><br>
       <em>e.g.</em> <code>("hadoop", ["doc1.txt:2", "doc2.txt:1", "doc3.txt:1"])</code></p>
    <p><strong>Output from Reduce Task:</strong> <code>&lt;Text word, Text postingsList&gt;</code><br>
       <em>e.g.</em> <code>hadoop &nbsp; (doc1.txt, 2), (doc2.txt, 1), (doc3.txt, 1)</code></p>
  </div>
</div>

<div class="mr-grid">
  <div class="mr-col map">
    <h4>Sample Inputs (<code>/user/sarav/task3/doc[1-3].txt</code>)</h4>
    <pre class="light">--- doc1.txt ---
{t3_d1}

--- doc2.txt ---
{t3_d2}

--- doc3.txt ---
{t3_d3}</pre>
  </div>
  <div class="mr-col red">
    <h4>Sample Final Output (Excerpt of 31 Terms)</h4>
    <pre class="light">big          (doc1.txt, 2), (doc3.txt, 1)
data         (doc1.txt, 2), (doc3.txt, 2)
distributed  (doc1.txt, 1), (doc3.txt, 1)
hadoop       (doc1.txt, 2), (doc2.txt, 1), (doc3.txt, 1)
hdfs         (doc1.txt, 1), (doc3.txt, 1)
mapreduce    (doc1.txt, 1), (doc2.txt, 1)
yarn         (doc2.txt, 2), (doc3.txt, 1)
... (31 unique terms total; full listing in Figure 7a)</pre>
  </div>
</div>

<h3>Implementation Code (<code>InvertedIndex.java</code>)</h3>
<pre class="code-sm">{t3_code}</pre>

<h3>Task 3: Execution Output &amp; JobHistory UI Analytics</h3>
<div class="fig compact">
  <img src="{img_uri('term_task3_out.png')}" alt="Task 3 Terminal Output">
  <div class="fig-caption">Figure 7a: Task 3 multi-document execution (<code>job_1797862493655_0003</code>) showing deduplicated postings lists with document frequencies.</div>
</div>
<div class="fig compact">
  <img src="{img_uri('task3_ui.png')}" alt="Task 3 JobHistory UI">
  <div class="fig-caption">Figure 7b: JobHistory Web UI for Task 3 confirming 3 parallel Map tasks (1 per document) and 1 Reduce task completed in 8 seconds.</div>
</div>

<!-- ==================== TASK 4: LOG FILE ANALYSIS PIPELINE ==================== -->
<div class="page-break"></div>

<div class="task-banner">
  <h2>9. Task 4: Log File Analysis Pipeline (Single-Job Multi-Output)</h2>
  <div class="obj"><strong>Objective:</strong> Parse Common Log Format (CLF) web server logs to (1) isolate non-2XX HTTP status code entries, (2) aggregate URL request counts, (3) compute monthly request counts for 2022, and (4) compute hourly request distribution for 2022 — all in a single optimized MapReduce job.</div>
</div>

<div class="mr-grid">
  <div class="mr-col map">
    <h4>Map Task (<code>LogMapper</code>)</h4>
    <p><strong>What Mapper does:</strong> Validates each log entry with a compiled CLF regex (incrementing custom <code>MALFORMED_RECORDS</code> counter for invalid lines). Extracts HTTP status, endpoint URL, and timestamp (parsed via <code>ZonedDateTime</code> with <code>Locale.ENGLISH</code> to preserve log timezone). Emits tagged keys: <code>FILTERED\\t&lt;status&gt;</code> for non-2XX rows, <code>URL\\t&lt;path&gt;</code> for all valid rows, and <code>MONTH\\t&lt;MMM-yyyy&gt;</code> / <code>HOUR\\t&lt;HH&gt;</code> exclusively when <code>year == 2022</code>.</p>
    <p><strong>Input to Map Task:</strong> <code>&lt;LongWritable offset, Text clfLogLine&gt;</code> (17 lines: 15 from 2022, 1 from 2023, 1 malformed).</p>
    <p><strong>Output from Map Task:</strong> Tagged <code>&lt;Text "TAG\\tkey", Text val&gt;</code> pairs (53 records total).</p>
  </div>
  <div class="mr-col red">
    <h4>Combiner &amp; Reduce Task (<code>LogCombiner</code> + <code>LogReducer</code>)</h4>
    <p><strong>What Combiner &amp; Reducer do:</strong> <code>LogCombiner</code> locally sums numeric <code>URL</code>, <code>MONTH</code>, and <code>HOUR</code> counts (cutting 53 map outputs down to 27 shuffle records — 49% reduction!) while passing <code>FILTERED</code> error lines through. <code>LogReducer</code> splits the tag prefix and routes outputs via <code>MultipleOutputs</code> into 4 dedicated HDFS result files, while <code>LazyOutputFormat</code> suppresses empty default part files.</p>
    <p><strong>Input to Reduce Task:</strong> Grouped <code>&lt;Text "TAG\\tkey", Iterable&lt;Text&gt; vals&gt;</code> (26 groups).</p>
    <p><strong>Output from Reduce Task:</strong> 4 clean named files in <code>/user/sarav/log_output/</code>: <code>filtered-r-00000</code>, <code>url-r-00000</code>, <code>month-r-00000</code>, and <code>hour-r-00000</code>.</p>
  </div>
</div>

<h3>Sample Input (<code>/user/sarav/task4/access.log</code> — 17 Lines)</h3>
<pre class="light" style="font-size:6.8pt; line-height:1.28;">{t4_in}</pre>

<h3>Sample Final Output (4 Named Outputs from Single MapReduce Job)</h3>
<pre class="light" style="font-size:6.8pt; line-height:1.28;">{t4_out}</pre>

<h3>Implementation Code (<code>LogParser.java</code>)</h3>
<pre class="code-sm">{t4_code}</pre>

<h3>Task 4: Execution Output, JobHistory UI &amp; Custom Counters</h3>

<div class="fig compact">
  <img src="{img_uri('term_task4_out.png')}" alt="Task 4 Terminal Output">
  <div class="fig-caption">Figure 8a: Task 4 execution (<code>job_1797862493655_0004</code>) verifying filtered non-2XX logs, URL totals, and 2022 monthly/hourly counts.</div>
</div>

<div class="two-up">
  <div class="cell">
    <img src="{img_uri('task4_ui.png')}" alt="Task 4 JobHistory Overview">
    <div class="fig-caption">Figure 8b: JobHistory Overview for Task 4 (SUCCEEDED, 8 sec, 1 Map, 1 Reduce).</div>
  </div>
  <div class="cell">
    <img src="{img_uri('task4_counters_ui.png')}" alt="Task 4 JobHistory Counters">
    <div class="fig-caption">Figure 8c: JobHistory Counters showing custom <code>LogParser$LogCounters</code> (17 Total, 1 Malformed, 7 Non-2XX, 15 Year-2022).</div>
  </div>
</div>

<div class="fig compact">
  <img src="{img_uri('metrics_comparison.png')}" alt="Cross-Task Metrics Comparison">
  <div class="fig-caption">Figure 9: Cross-task MapReduce analytics comparing Combiner record reduction and shuffle traffic across all four jobs.</div>
</div>

<!-- ==================== ADDITIONAL QUESTIONS, BEST PRACTICES, OUTCOMES ==================== -->
<div class="page-break"></div>

<h2>10. Answers to Additional Questions</h2>

<div class="qa-item">
  <div class="qa-q">Q1. How would you modify the Word Count program to ignore common stop words (e.g., "the", "and")?</div>
  <p class="qa-a">Upload a <code>stopwords.txt</code> file to HDFS and distribute it to every mapper node using Hadoop's <strong>Distributed Cache</strong> (<code>job.addCacheFile(new URI("/user/sarav/stopwords.txt"))</code>). Override <code>Mapper.setup(Context)</code> to load the cached file once per map task into a <code>HashSet&lt;String&gt;</code> (providing <code>O(1)</code> lookups). Inside <code>map()</code>, after lowercasing and stripping punctuation, skip emitting any token where <code>stopWords.contains(token)</code> is true.</p>
</div>

<div class="qa-item">
  <div class="qa-q">Q2. What changes are needed in the Inverted Index implementation to handle multiple input files?</div>
  <p class="qa-a">(1) Pass an HDFS directory (or comma-separated paths) to <code>FileInputFormat.addInputPath()</code> so Hadoop creates an <code>InputSplit</code> per file; (2) inside <code>IndexMapper.map()</code>, cast <code>context.getInputSplit()</code> to <code>FileSplit</code> and call <code>fileSplit.getPath().getName()</code> to tag every emitted token with its source document ID; (3) use an <code>IndexCombiner</code> and a <code>TreeMap&lt;String, Integer&gt;</code> (or <code>Set</code>) in <code>IndexReducer</code> to deduplicate repeated document filenames per term and aggregate per-document term frequencies.</p>
</div>

<div class="qa-item">
  <div class="qa-q">Q3. How can you optimize the Log Parser to count URLs, months, and hours in a single MapReduce job instead of four separate jobs?</div>
  <p class="qa-a">Use <strong>composite tagged keys + MultipleOutputs</strong> (as implemented in Task 4 above). A single Mapper reads the log file once and emits prefixed keys: <code>"FILTERED\\t" + status</code>, <code>"URL\\t" + endpoint</code>, <code>"MONTH\\t" + mmmYyyy</code>, and <code>"HOUR\\t" + hh</code>. A Combiner aggregates counts locally for the three metric prefixes, and a single Reducer inspects the prefix and writes each result stream to its own named file via <code>MultipleOutputs.write(namedOutput, key, value)</code>. This reduces HDFS input scans by 4× and eliminates three extra YARN container startup overheads.</p>
</div>

<div class="qa-item">
  <div class="qa-q">Q4. Explain the impact of data skew in the reducer phase during log parsing. How would you mitigate it?</div>
  <p class="qa-a"><strong>Impact:</strong> In real web traffic, a few "hot" keys (e.g., <code>/</code>, <code>/index.html</code>, or peak traffic hours) receive a disproportionate fraction of requests. Since MapReduce hashes identical keys to the same reducer, one straggler reducer receives massive shuffle input, causing JVM heap pressure, disk spills, and prolonged job tail latency while other reducers sit idle.<br>
  <strong>Mitigation:</strong> (1) Enable a <strong>Combiner</strong> (reduces hot-key values to one partial sum per mapper); (2) apply <strong>Key Salting</strong> (append a random bucket <code>0..k-1</code> to hot keys in Job 1 and merge in a lightweight Job 2); (3) write a <strong>Custom Partitioner</strong> to isolate heavy key namespaces onto dedicated reducers; and (4) tune <code>mapreduce.job.reduces</code> and enable speculative execution.</p>
</div>

<div class="qa-item">
  <div class="qa-q">Q5. How would you extend the Log Parser to calculate the average response size for each URL?</div>
  <p class="qa-a">Extract the response byte-size field (<code>matcher.group(6)</code>, skipping <code>"-"</code> entries) and emit a composite value carrying both byte sum and request count — e.g., a custom <code>SumCountWritable(long bytes, long count)</code> (or <code>bytes + "," + 1</code>). The <strong>Combiner</strong> sums both fields locally (<code>totalBytes += b; totalCount += c</code>) — avoiding the non-associative trap of averaging averages — and emits <code>(totalBytes, totalCount)</code>. Finally, the <strong>Reducer</strong> sums all partial pairs and computes <code>avgSize = (double) grandTotalBytes / grandTotalCount</code> per URL.</p>
</div>

<h2>11. Best Practices Followed</h2>
<ul>
  <li><strong>Clean Environment &amp; Loopback Isolation:</strong> Bound Hadoop services cleanly to localhost with Java 11 compatibility and enabled the <code>JobHistoryServer</code> plus YARN log aggregation for full post-mortem observability.</li>
  <li><strong>Combiner &amp; Bandwidth Optimization:</strong> Implemented Combiners across all four MapReduce jobs, reducing shuffle record counts by 29%–49% before network transfer.</li>
  <li><strong>Defensive Input Parsing &amp; Custom Telemetry:</strong> Validated CLI arguments, guarded against empty lines/tokens, used timezone-preserving <code>java.time.ZonedDateTime</code> with <code>Locale.ENGLISH</code>, and tracked malformed/filtered records with Hadoop Enum Counters.</li>
  <li><strong>Single-Pass Multi-Output Design:</strong> Replaced redundant multi-job log scans with composite key tagging, <code>MultipleOutputs</code>, and <code>LazyOutputFormat</code> to suppress zero-byte default part files.</li>
</ul>

<h2>12. Learning Outcomes</h2>
<ul>
  <li>Successfully deployed, configured, and verified a single-node Apache Hadoop 3.3.6 cluster (HDFS, YARN, and JobHistoryServer) and operated it via both CLI and Web UIs.</li>
  <li>Gained hands-on proficiency in HDFS data lifecycle commands (upload, inspection, replication verification, and retrieval) and Java MapReduce JAR packaging/execution.</li>
  <li>Designed and verified four production-structured MapReduce pipelines covering text normalization, character-distribution efficiency analysis, multi-document inverted indexing with frequencies, and single-job CLF web log analytics.</li>
  <li>Interpreted YARN ResourceManager and MapReduce JobHistory counters to evaluate Combiner effectiveness, serialization overhead, and shuffle performance.</li>
</ul>

</body>
</html>
"""

html_path = os.path.join(BASE, "report.html")
pdf_path = os.path.join(BASE, "Ex1_Hadoop_MapReduce_Report.pdf")

with open(html_path, "w", encoding="utf-8") as f:
    f.write(html_content)

weasyprint.HTML(html_path).write_pdf(pdf_path)
print("Successfully generated PDF:", pdf_path)
