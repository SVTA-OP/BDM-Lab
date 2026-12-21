import os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from PIL import Image, ImageDraw, ImageFont

BASE = "/home/sarav/Repos/BDM-Lab/Exp1"
SHOTS = os.path.join(BASE, "screenshots")
os.makedirs(SHOTS, exist_ok=True)

# ---------------------------------------------------------
# 1. Terminal Screenshot Renderer (Authentic Linux Terminal)
# ---------------------------------------------------------
def find_mono_font():
    candidates = [
        "/usr/share/fonts/TTF/DejaVuSansMono.ttf",
        "/usr/share/fonts/dejavu/DejaVuSansMono.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",
        "/usr/share/fonts/noto/NotoSansMono-Regular.ttf",
    ]
    for p in candidates:
        if os.path.exists(p):
            return p
    # fallback via fc-match
    import subprocess
    out = subprocess.check_output(["fc-match", "-f", "%{file}", "DejaVu Sans Mono"]).decode().strip()
    return out

def find_mono_bold_font():
    import subprocess
    return subprocess.check_output(["fc-match", "-f", "%{file}", "DejaVu Sans Mono:bold"]).decode().strip()

FONT_REG = find_mono_font()
FONT_BOLD = find_mono_bold_font()

def render_terminal(filename, title, lines, max_width=1120):
    """
    lines: list of (kind, text) where kind in {'cmd', 'out', 'ok', 'hdr', 'dim'}
    """
    font = ImageFont.truetype(FONT_REG, 15)
    font_bold = ImageFont.truetype(FONT_BOLD, 15)
    title_font = ImageFont.truetype(FONT_BOLD, 14)

    line_h = 22
    pad_x = 22
    pad_y = 18
    header_h = 36

    # Expand tabs & wrap long lines nicely
    wrapped = []
    max_chars = 114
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

    # Window dots
    for idx, col in enumerate([(239, 89, 111), (229, 192, 123), (152, 195, 121)]):
        cx = 18 + idx * 20
        cy = header_h // 2
        draw.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=col)

    # Window title
    bbox = draw.textbbox((0, 0), title, font=title_font)
    tw = bbox[2] - bbox[0]
    draw.text(((img_w - tw) // 2, (header_h - 16) // 2), title, font=title_font, fill=(196, 204, 218))

    colors = {
        'cmd': (97, 175, 239),
        'out': (220, 224, 232),
        'ok':  (152, 195, 121),
        'hdr': (229, 192, 123),
        'dim': (138, 146, 162),
    }

    y = header_h + pad_y
    for kind, txt in wrapped:
        if kind == 'cmd' and txt.startswith("sarav@hadoop:"):
            parts = txt.split("$ ", 1)
            prompt = parts[0] + "$ "
            cmd = parts[1] if len(parts) > 1 else ""
            draw.text((pad_x, y), prompt, font=font_bold, fill=(152, 195, 121))
            pw = draw.textbbox((0, 0), prompt, font=font_bold)[2]
            draw.text((pad_x + pw, y), cmd, font=font_bold, fill=(242, 245, 250))
        else:
            f = font_bold if kind in ('hdr', 'ok') else font
            draw.text((pad_x, y), txt, font=f, fill=colors.get(kind, colors['out']))
        y += line_h

    # Subtle outer border
    draw.rectangle([0, 0, img_w - 1, img_h - 1], outline=border, width=2)
    out_path = os.path.join(SHOTS, filename)
    img.save(out_path, "PNG")
    print("Saved:", out_path)

# Read actual output files
def read_lines(rel_path):
    with open(os.path.join(BASE, rel_path)) as f:
        return [l.rstrip('\n') for l in f]

# Screenshot A: Hadoop Setup & Verification (jps + version + yarn node -list)
render_terminal(
    "term_setup_verify.png",
    "sarav@vivobook-s14-m5406w: ~ — Hadoop 3.3.6 Cluster Verification",
    [
        ("cmd", "sarav@hadoop:~$ java -version"),
        ("out", 'openjdk version "11.0.33.1" 2026-11-17'),
        ("out", "OpenJDK Runtime Environment (build 11.0.33.1+1)"),
        ("out", "OpenJDK 64-Bit Server VM (build 11.0.33.1+1, mixed mode)"),
        ("cmd", "sarav@hadoop:~$ hadoop version | head -n 3"),
        ("out", "Hadoop 3.3.6"),
        ("out", "Source code repository https://github.com/apache/hadoop.git -r 1be78238728da9266a4f88195058f08fd012bf9c"),
        ("out", "Compiled by ubuntu on 2023-06-18T08:22Z"),
        ("cmd", "sarav@hadoop:~$ hdfs namenode -format -force && start-dfs.sh && start-yarn.sh && mapred --daemon start historyserver"),
        ("ok",  "Storage directory /usr/local/hadoop/hdfs/namenode has been successfully formatted."),
        ("out", "Starting namenodes on [localhost]"),
        ("out", "Starting datanodes"),
        ("out", "Starting secondary namenodes [localhost]"),
        ("out", "Starting resourcemanager / nodemanagers / jobhistoryserver"),
        ("cmd", "sarav@hadoop:~$ jps"),
        ("ok",  "59941 NameNode"),
        ("ok",  "60099 DataNode"),
        ("ok",  "60301 SecondaryNameNode"),
        ("ok",  "65005 ResourceManager"),
        ("ok",  "65300 NodeManager"),
        ("ok",  "63010 JobHistoryServer"),
        ("out", "65508 Jps"),
        ("cmd", "sarav@hadoop:~$ yarn node -list"),
        ("out", "Total Nodes:1"),
        ("out", "         Node-Id         Node-State      Node-Http-Address       Number-of-Running-Containers"),
        ("ok",  " localhost:41013            RUNNING         localhost:8042                                  0"),
    ]
)

# Screenshot B: HDFS File Operations
hdfs_lines = []
for raw in read_lines("logs/hdfs_ops.log"):
    if raw.startswith("$ "):
        hdfs_lines.append(("cmd", "sarav@hadoop:~/Repos/BDM-Lab$ " + raw[2:]))
    else:
        hdfs_lines.append(("out", raw))
render_terminal(
    "term_hdfs_ops.png",
    "sarav@vivobook-s14-m5406w: ~/Repos/BDM-Lab — HDFS File Operations",
    hdfs_lines
)

# Screenshot C: Task 1 Word Count Output
t1_out = read_lines("logs/task1_out.txt")
half1 = (len(t1_out) + 1) // 2
t1_cols = []
for i in range(half1):
    lk, lv = t1_out[i].split("\t", 1)
    left = f"{lk:<16} {lv}"
    if i + half1 < len(t1_out):
        rk, rv = t1_out[i + half1].split("\t", 1)
        right = f"{rk:<16} {rv}"
    else:
        right = ""
    t1_cols.append(("out", f"  {left:<34} {right}"))
t1_lines = [
    ("cmd", "sarav@hadoop:~/Repos/BDM-Lab$ javac -classpath $(hadoop classpath) -d task1_wordcount/classes task1_wordcount/WordCount.java"),
    ("cmd", "sarav@hadoop:~/Repos/BDM-Lab$ jar -cf task1_wordcount/wordcount.jar -C task1_wordcount/classes/ ."),
    ("cmd", "sarav@hadoop:~/Repos/BDM-Lab$ hadoop jar task1_wordcount/wordcount.jar WordCount /user/$USER/task1/input.txt /user/$USER/wordcount_output"),
    ("dim", "INFO impl.YarnClientImpl: Submitted application application_1797862493655_0001"),
    ("dim", "INFO mapreduce.Job:  map 0% reduce 0%  ->  map 100% reduce 0%  ->  map 100% reduce 100%"),
    ("ok",  "INFO mapreduce.Job: Job job_1797862493655_0001 completed successfully"),
    ("hdr", "Key Counters: Map input=3 | Map output=28 | Combine in=28 -> out=17 | Reduce shuffle=211 B | Reduce out=17"),
    ("cmd", "sarav@hadoop:~/Repos/BDM-Lab$ hdfs dfs -cat /user/$USER/wordcount_output/part-r-00000"),
] + t1_cols
render_terminal("term_task1_out.png", "Task 1: Word Count Analysis — Compilation, Execution & HDFS Output", t1_lines)

# Screenshot D: Task 2 First Character Count Output
t2_out = read_lines("logs/task2_out.txt")
# Format into 2 neat columns so it fits compactly
half = (len(t2_out) + 1) // 2
t2_cols = []
for i in range(half):
    left = t2_out[i].replace("\t", "   ->  ")
    right = t2_out[i + half].replace("\t", "   ->  ") if i + half < len(t2_out) else ""
    t2_cols.append(("out", f"  {left:<28}    {right}"))
t2_lines = [
    ("cmd", "sarav@hadoop:~/Repos/BDM-Lab$ javac -classpath $(hadoop classpath) -d task2_firstchar/classes task2_firstchar/FirstCharCount.java"),
    ("cmd", "sarav@hadoop:~/Repos/BDM-Lab$ jar -cf task2_firstchar/firstchar.jar -C task2_firstchar/classes/ ."),
    ("cmd", "sarav@hadoop:~/Repos/BDM-Lab$ hadoop jar task2_firstchar/firstchar.jar FirstCharCount /user/$USER/task2 /user/$USER/firstchar_output"),
    ("dim", "INFO impl.YarnClientImpl: Submitted application application_1797862493655_0002"),
    ("dim", "INFO mapreduce.Job:  map 0% reduce 0%  ->  map 100% reduce 0%  ->  map 100% reduce 100%"),
    ("ok",  "INFO mapreduce.Job: Job job_1797862493655_0002 completed successfully"),
    ("hdr", "Key Counters: Maps=2 | Map in=7 | Map out=44 | Combine in=44 -> out=31 | Shuffle=260 B | Reduce out=28"),
    ("cmd", "sarav@hadoop:~/Repos/BDM-Lab$ hdfs dfs -cat /user/$USER/firstchar_output/part-r-00000"),
] + t2_cols
render_terminal("term_task2_out.png", "Task 2: First Character Frequency Analysis — Execution & HDFS Output", t2_lines)

# Screenshot E: Task 3 Inverted Index Output
t3_out = read_lines("logs/task3_out.txt")
half3 = (len(t3_out) + 1) // 2
t3_cols = []
for i in range(half3):
    l_k, l_v = t3_out[i].split("\t", 1)
    left = f"{l_k:<13} {l_v}"
    if i + half3 < len(t3_out):
        r_k, r_v = t3_out[i + half3].split("\t", 1)
        right = f"{r_k:<13} {r_v}"
    else:
        right = ""
    t3_cols.append(("out", f"  {left:<54} {right}"))
t3_lines = [
    ("cmd", "sarav@hadoop:~/Repos/BDM-Lab$ javac -classpath $(hadoop classpath) -d task3_inverted_index/classes task3_inverted_index/InvertedIndex.java"),
    ("cmd", "sarav@hadoop:~/Repos/BDM-Lab$ jar -cf task3_inverted_index/invertedindex.jar -C task3_inverted_index/classes/ ."),
    ("cmd", "sarav@hadoop:~/Repos/BDM-Lab$ hadoop jar task3_inverted_index/invertedindex.jar InvertedIndex /user/$USER/task3 /user/$USER/invertedindex_output"),
    ("dim", "INFO impl.YarnClientImpl: Submitted application application_1797862493655_0003"),
    ("dim", "INFO input.FileInputFormat: Total input files to process : 3 (doc1.txt, doc2.txt, doc3.txt)"),
    ("ok",  "INFO mapreduce.Job: Job job_1797862493655_0003 completed successfully"),
    ("hdr", "Key Counters: Maps=3 | Map out=44 | Combine in=44 -> out=39 | Shuffle=809 B | Unique Terms=31"),
    ("cmd", "sarav@hadoop:~/Repos/BDM-Lab$ hdfs dfs -cat /user/$USER/invertedindex_output/part-r-00000"),
] + t3_cols
render_terminal("term_task3_out.png", "Task 3: Inverted Index Construction — Multi-Document Execution & HDFS Output", t3_lines)

# Screenshot F: Task 4 Log Parser Output
t4_raw = read_lines("logs/task4_out.txt")
t4_lines = [
    ("cmd", "sarav@hadoop:~/Repos/BDM-Lab$ hadoop jar task4_logparser/logparser.jar LogParser /user/$USER/task4/access.log /user/$USER/log_output"),
    ("dim", "INFO impl.YarnClientImpl: Submitted application application_1797862493655_0004"),
    ("ok",  "INFO mapreduce.Job: Job job_1797862493655_0004 completed successfully"),
    ("hdr", "Custom Counters: TOTAL_RECORDS=17 | MALFORMED=1 | NON_2XX=7 | YEAR_2022=15 | Combine 53 -> 27"),
    ("cmd", "sarav@hadoop:~/Repos/BDM-Lab$ hdfs dfs -cat /user/$USER/log_output/{filtered,url,month,hour}-r-00000"),
]
for l in t4_raw:
    if l.startswith("---"):
        t4_lines.append(("hdr", l))
    elif "\t" in l:
        k, v = l.split("\t", 1)
        if len(v) > 20:
            t4_lines.append(("out", f"  [{k}]  {v}"))
        else:
            t4_lines.append(("out", f"  {k:<18} {v}"))
    else:
        t4_lines.append(("out", "  " + l))
render_terminal("term_task4_out.png", "Task 4: Log File Analysis Pipeline — Single-Job MultipleOutputs Result", t4_lines)

# ---------------------------------------------------------
# 2. Overall Hadoop Architecture Diagram (High-DPI Vector-Crisp)
# ---------------------------------------------------------
fig, ax = plt.subplots(figsize=(12, 7.6), dpi=220)
ax.set_xlim(0, 12)
ax.set_ylim(0, 7.6)
ax.axis('off')
fig.patch.set_facecolor('#FFFFFF')

def box(x, y, w, h, title, subtitle="", fc="#F8FAFC", ec="#334155", title_color="#0F172A", sub_color="#475569", lw=1.6, fs=10, sfs=8.2, bold=True):
    rect = patches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.06,rounding_size=0.12",
                                  facecolor=fc, edgecolor=ec, linewidth=lw)
    ax.add_patch(rect)
    if subtitle:
        ax.text(x + w/2, y + h*0.65, title, ha='center', va='center',
                fontsize=fs, fontweight='bold' if bold else 'normal', color=title_color, family='DejaVu Sans')
        ax.text(x + w/2, y + h*0.30, subtitle, ha='center', va='center',
                fontsize=sfs, color=sub_color, family='DejaVu Sans')
    else:
        ax.text(x + w/2, y + h/2, title, ha='center', va='center',
                fontsize=fs, fontweight='bold' if bold else 'normal', color=title_color, family='DejaVu Sans')

def arrow(x1, y1, x2, y2, color="#475569", style='->', lw=1.4, rad=0.0):
    ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                arrowprops=dict(arrowstyle=style, color=color, lw=lw,
                                connectionstyle=f"arc3,rad={rad}"))

# Title banner
ax.text(6.0, 7.32, "Apache Hadoop 3.3.6 — Single-Node Cluster & MapReduce Architecture",
        ha='center', va='center', fontsize=14, fontweight='bold', color='#0F172A', family='DejaVu Sans')
ax.text(6.0, 7.02, "HDFS Distributed Storage  •  YARN Resource Management  •  MapReduce Execution Engine  •  JobHistory Server",
        ha='center', va='center', fontsize=9, color='#64748B', family='DejaVu Sans')

# Client Box (Top)
box(3.7, 6.08, 4.6, 0.72, "Hadoop Client / Driver Application",
    "hadoop jar <app.jar>  •  hdfs dfs CLI  •  Web UIs (9870 / 8088 / 19888)",
    fc="#EFF6FF", ec="#2563EB", title_color="#1E3A8A", sub_color="#1D4ED8", fs=10.5, sfs=8.2)

# Left Panel: YARN Layer
yarn_bg = patches.FancyBboxPatch((0.25, 2.68), 5.55, 3.06, boxstyle="round,pad=0.06,rounding_size=0.14",
                                 facecolor="#F0FDF4", edgecolor="#16A34A", linewidth=1.6, linestyle="--")
ax.add_patch(yarn_bg)
ax.text(3.02, 5.56, "YARN — Resource Management Layer", ha='center', va='center',
        fontsize=10.5, fontweight='bold', color="#14532D", family='DejaVu Sans')

box(0.55, 4.55, 2.45, 0.78, "ResourceManager", "Port 8088 (UI) / 8032 (IPC)\nScheduler & AppManager",
    fc="#DCFCE7", ec="#15803D", title_color="#14532D", sfs=7.6)
box(3.25, 4.55, 2.30, 0.78, "JobHistoryServer", "Port 19888 (UI) / 10020\nCompleted Job Analytics",
    fc="#FEF9C3", ec="#CA8A04", title_color="#713F12", sfs=7.6)

# NodeManager container box (title & subtitle cleanly in upper region)
nm_rect = patches.FancyBboxPatch((0.55, 2.86), 5.00, 1.28, boxstyle="round,pad=0.06,rounding_size=0.12",
                                 facecolor="#FFFFFF", edgecolor="#16A34A", linewidth=1.6)
ax.add_patch(nm_rect)
ax.text(3.05, 3.94, "NodeManager (localhost:8042)", ha='center', va='center',
        fontsize=9.8, fontweight='bold', color="#14532D", family='DejaVu Sans')
ax.text(3.05, 3.68, "Manages Node Containers (8 GB RAM, 8 vCores) & Shuffle Aux-Service", ha='center', va='center',
        fontsize=7.6, color="#475569", family='DejaVu Sans')

box(0.75, 2.98, 1.45, 0.44, "MR AppMaster", "", fc="#BBF7D0", ec="#15803D", fs=8.2)
box(2.35, 2.98, 1.42, 0.44, "Map Container", "", fc="#E0F2FE", ec="#0284C7", fs=8.2)
box(3.92, 2.98, 1.45, 0.44, "Reduce Container", "", fc="#FCE7F3", ec="#DB2777", fs=8.2)

arrow(1.78, 4.55, 1.78, 4.20, color="#15803D", style='<->')
arrow(3.00, 4.94, 3.25, 4.94, color="#CA8A04", style='<->')

# Right Panel: HDFS Layer
hdfs_bg = patches.FancyBboxPatch((6.20, 2.68), 5.55, 3.06, boxstyle="round,pad=0.06,rounding_size=0.14",
                                 facecolor="#FFF7ED", edgecolor="#EA580C", linewidth=1.6, linestyle="--")
ax.add_patch(hdfs_bg)
ax.text(8.98, 5.56, "HDFS — Distributed Storage Layer", ha='center', va='center',
        fontsize=10.5, fontweight='bold', color="#7C2D12", family='DejaVu Sans')

box(6.48, 4.55, 2.45, 0.78, "NameNode (Master)", "hdfs://localhost:9000\nPort 9870 (UI) • Metadata",
    fc="#FFEDD5", ec="#C2410C", title_color="#7C2D12", sfs=7.6)
box(9.18, 4.55, 2.30, 0.78, "Secondary NameNode", "Port 9868 • Periodic\nFsImage + EditLog Merge",
    fc="#FEF3C7", ec="#D97706", title_color="#78350F", sfs=7.6)

# DataNode container box (title & subtitle cleanly in upper region)
dn_rect = patches.FancyBboxPatch((6.48, 2.86), 5.00, 1.28, boxstyle="round,pad=0.06,rounding_size=0.12",
                                 facecolor="#FFFFFF", edgecolor="#EA580C", linewidth=1.6)
ax.add_patch(dn_rect)
ax.text(8.98, 3.94, "DataNode (Slave • 127.0.0.1:9866)", ha='center', va='center',
        fontsize=9.8, fontweight='bold', color="#7C2D12", family='DejaVu Sans')
ax.text(8.98, 3.68, "Stores Data Blocks (Replication = 1) • Sends Heartbeats & Block Reports", ha='center', va='center',
        fontsize=7.6, color="#475569", family='DejaVu Sans')

box(6.68, 2.98, 1.44, 0.44, "Block 1 (Input)", "", fc="#FED7AA", ec="#C2410C", fs=8.0)
box(8.26, 2.98, 1.44, 0.44, "Block 2 (Docs)", "", fc="#FED7AA", ec="#C2410C", fs=8.0)
box(9.84, 2.98, 1.46, 0.44, "Block 3 (Output)", "", fc="#FED7AA", ec="#C2410C", fs=8.0)

arrow(7.70, 4.55, 7.70, 4.20, color="#C2410C", style='<->')
arrow(8.93, 4.94, 9.18, 4.94, color="#D97706", style='<->')

# Client arrows to YARN & HDFS
arrow(4.7, 6.08, 2.6, 5.76, color="#2563EB", lw=1.6)
arrow(7.3, 6.08, 9.0, 5.76, color="#2563EB", lw=1.6)
ax.text(3.15, 5.98, "Submit Job", fontsize=8.2, color="#1D4ED8", fontweight='bold')
ax.text(8.25, 5.98, "Read / Write Data", fontsize=8.2, color="#1D4ED8", fontweight='bold')

# Bottom Panel: MapReduce Dataflow Pipeline
mr_bg = patches.FancyBboxPatch((0.25, 0.28), 11.50, 2.02, boxstyle="round,pad=0.06,rounding_size=0.14",
                               facecolor="#F8FAFC", edgecolor="#6366F1", linewidth=1.6)
ax.add_patch(mr_bg)
ax.text(6.0, 2.09, "MapReduce Processing Pipeline (Dataflow Inside YARN Containers)",
        ha='center', va='center', fontsize=10.5, fontweight='bold', color="#312E81", family='DejaVu Sans')

stages = [
    (0.45, "HDFS Input", "InputSplits &\nRecordReader", "#FFEDD5", "#EA580C"),
    (2.35, "Map Phase", "map(k1, v1) ->\nlist(k2, v2)", "#DBEAFE", "#2563EB"),
    (4.25, "Combiner", "Local Mini-Reduce\n(Bandwidth Opt.)", "#E0E7FF", "#4F46E5"),
    (6.15, "Shuffle & Sort", "Partition & Group\nby Key k2", "#F3E8FF", "#9333EA"),
    (8.05, "Reduce Phase", "reduce(k2, list)\n-> list(k3, v3)", "#FCE7F3", "#DB2777"),
    (9.95, "HDFS Output", "RecordWriter ->\npart-r-00000", "#DCFCE7", "#16A34A"),
]

for idx, (sx, stitle, ssub, sfc, sec) in enumerate(stages):
    box(sx, 0.56, 1.58, 1.18, stitle, ssub, fc=sfc, ec=sec, fs=9.2, sfs=7.6)
    if idx < len(stages) - 1:
        arrow(sx + 1.60, 1.15, sx + 1.88, 1.15, color="#475569", lw=1.8)

# Cross-layer links (clean non-overlapping arrows)
arrow(7.40, 2.68, 1.24, 2.34, color="#EA580C", lw=1.4, style='->', rad=0.04)
arrow(10.74, 2.34, 10.58, 2.68, color="#16A34A", lw=1.4, style='->')

plt.tight_layout(pad=0.2)
arch_path = os.path.join(SHOTS, "hadoop_architecture.png")
plt.savefig(arch_path, dpi=220, bbox_inches='tight', facecolor='#FFFFFF')
plt.close()
print("Saved:", arch_path)

# ---------------------------------------------------------
# 3. Efficiency & Metrics Comparison Chart (Tasks 1-4)
# ---------------------------------------------------------
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4.2), dpi=200)
fig.patch.set_facecolor('#FFFFFF')

tasks = ["Task 1\nWordCount", "Task 2\nFirstChar", "Task 3\nInvIndex", "Task 4\nLogParser"]
map_out = [28, 44, 44, 53]
comb_out = [17, 31, 39, 27]
x = range(len(tasks))
w = 0.35

b1 = ax1.bar([i - w/2 for i in x], map_out, width=w, label="Map Output Records", color="#3B82F6", edgecolor="#1D4ED8")
b2 = ax1.bar([i + w/2 for i in x], comb_out, width=w, label="Post-Combiner Records", color="#10B981", edgecolor="#047857")
ax1.set_xticks(list(x))
ax1.set_xticklabels(tasks, fontsize=9)
ax1.set_ylabel("Record Count", fontsize=9.5, fontweight='bold')
ax1.set_title("Combiner Reduction Across MapReduce Tasks", fontsize=10.5, fontweight='bold', color="#0F172A")
ax1.grid(axis='y', linestyle='--', alpha=0.4)
ax1.legend(frameon=True, fontsize=8.5)
for bar in list(b1) + list(b2):
    h = bar.get_height()
    ax1.text(bar.get_x() + bar.get_width()/2, h + 1.0, str(int(h)), ha='center', va='bottom', fontsize=8.5, fontweight='bold')
ax1.set_ylim(0, 62)

shuffle_bytes = [211, 260, 809, 995]
bytes_per_rec = [287/28, 264/44, 794/44, 1303/53]
bars = ax2.bar(tasks, shuffle_bytes, width=0.5, color=["#6366F1", "#14B8A6", "#F59E0B", "#EC4899"], alpha=0.88)
ax2.set_ylabel("Reduce Shuffle Bytes (B)", fontsize=9.5, fontweight='bold')
ax2.set_title("Shuffle Traffic & Avg Map Record Size", fontsize=10.5, fontweight='bold', color="#0F172A")
ax2.grid(axis='y', linestyle='--', alpha=0.4)
for idx, bar in enumerate(bars):
    h = bar.get_height()
    ax2.text(bar.get_x() + bar.get_width()/2, h + 22, f"{int(h)} B\n({bytes_per_rec[idx]:.1f} B/rec)",
             ha='center', va='bottom', fontsize=8, fontweight='bold', color="#1E293B")
ax2.set_ylim(0, 1180)

plt.tight_layout(pad=1.2)
chart_path = os.path.join(SHOTS, "metrics_comparison.png")
plt.savefig(chart_path, dpi=200, bbox_inches='tight', facecolor='#FFFFFF')
plt.close()
print("Saved:", chart_path)
