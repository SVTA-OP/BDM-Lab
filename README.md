# BDM-Lab — Big Data Management Laboratory

**Course:** ICS1612 Big Data Management Laboratory  
**Program:** M.Tech 5-Year Integrated in CSE – III Year (VI Semester, R2023)  
**Institution:** Sri Sivasubramaniya Nadar (SSN) College of Engineering, Kalavakkam  

This repository organizes all Big Data Management Laboratory experiments into dedicated experiment directories (`Exp1/`, `Exp2/`, ...), containing source code, sample datasets, execution logs, Web UI/terminal screenshots, and lab reports.

---

## Repository Structure

```text
BDM-Lab/
├── README.md                              # Hadoop quick reference & lab documentation
├── .gitignore
└── Exp1/                                  # Ex. 1: Hadoop MapReduce on Single-Node Cluster
    ├── Ex1_Hadoop_MapReduce_Report.pdf    # Complete 21-page lab report
    ├── task1_wordcount/                   # Word Count Analysis (WordCount.java, input.txt)
    ├── task2_firstchar/                   # First Character Frequency Analysis
    ├── task3_inverted_index/              # Multi-Document Inverted Index Construction
    ├── task4_logparser/                   # Single-Job CLF Web Log Analysis Pipeline
    ├── screenshots/                       # HDFS, YARN, JobHistory UI & terminal captures
    ├── logs/                              # Execution logs & HDFS output snapshots
    ├── generate_visuals.py                # Architecture diagram & terminal visual generator
    └── build_report.py                    # HTML/WeasyPrint PDF report builder
```

---

## Environment & Configuration

The single-node pseudo-distributed Hadoop cluster is configured under `/usr/local/hadoop` with **OpenJDK 11** and **Apache Hadoop 3.3.6**.

To load the Hadoop environment variables in any shell session:

```bash
source ~/.hadoop-env.sh
```

Key environment variables configured in `~/.hadoop-env.sh`:
- `JAVA_HOME=/usr/lib/jvm/java-11-openjdk`
- `HADOOP_HOME=/usr/local/hadoop`
- `HADOOP_CONF_DIR=$HADOOP_HOME/etc/hadoop`

XML configuration files live in `$HADOOP_HOME/etc/hadoop/`:
- `core-site.xml` — Default filesystem (`hdfs://localhost:9000`)
- `hdfs-site.xml` — Replication factor (`1`), NameNode & DataNode storage directories
- `mapred-site.xml` — MapReduce framework (`yarn`) and JobHistory Server (`localhost:19888`)
- `yarn-site.xml` — NodeManager shuffle service (`mapreduce_shuffle`), localhost bindings, and log aggregation

---

## Essential Hadoop Commands

### 1. Cluster Lifecycle (Start / Stop / Verify)

```bash
# Format HDFS NameNode (ONLY on first-time setup — erases existing HDFS data)
hdfs namenode -format

# Start HDFS (NameNode, DataNode, SecondaryNameNode)
start-dfs.sh

# Start YARN (ResourceManager, NodeManager)
start-yarn.sh

# Start MapReduce JobHistory Server (for completed job UI & counters)
mapred --daemon start historyserver

# Verify all running Hadoop JVM daemons
jps
# Expected: NameNode, DataNode, SecondaryNameNode, ResourceManager, NodeManager, JobHistoryServer

# Check active YARN NodeManagers
yarn node -list

# Stop all services cleanly
mapred --daemon stop historyserver
stop-yarn.sh
stop-dfs.sh
```

### 2. Web UIs

| Service | URL | Purpose |
| :--- | :--- | :--- |
| **HDFS NameNode & Explorer** | `http://localhost:9870` | Cluster storage health, DataNodes, browse HDFS files |
| **YARN ResourceManager** | `http://localhost:8088` | Running & completed applications, queue/node metrics |
| **MapReduce JobHistory** | `http://localhost:19888` | Detailed task timings, Map/Reduce counters, and logs |

---

### 3. HDFS File Operations (`hdfs dfs`)

> **Note:** HDFS paths always start with `/` (e.g., `/user/$USER/input.txt`), separate from local Linux paths.

```bash
# Create directories
hdfs dfs -mkdir -p /user/$USER/input

# Upload files from local filesystem to HDFS (-f overwrites if exists)
hdfs dfs -put -f localfile.txt /user/$USER/input/
hdfs dfs -copyFromLocal local_dir/* /user/$USER/input/

# List files (recursively)
hdfs dfs -ls /user/$USER
hdfs dfs -ls -R /user/$USER

# View file contents in HDFS
hdfs dfs -cat /user/$USER/output/part-r-00000
hdfs dfs -tail /user/$USER/output/part-r-00000

# Download files from HDFS to local filesystem
hdfs dfs -get /user/$USER/output/part-r-00000 ./output.txt
hdfs dfs -getmerge /user/$USER/output/part-* ./merged_output.txt

# Copy / Move / Rename within HDFS
hdfs dfs -cp /user/$USER/src.txt /user/$USER/dst.txt
hdfs dfs -mv /user/$USER/old.txt /user/$USER/new.txt

# Check disk usage & available HDFS space
hdfs dfs -du -h /user/$USER
hdfs dfs -df -h

# Delete files or directories
hdfs dfs -rm /user/$USER/file.txt
hdfs dfs -rm -r -f /user/$USER/output_dir

# Check HDFS block health & configuration
hdfs fsck / -files -blocks -locations
hdfs getconf -confKey dfs.replication
```

---

### 4. Compiling, Packaging & Running MapReduce Jobs

```bash
# 1. Create output directory for compiled .class files
mkdir -p classes

# 2. Compile Java MapReduce source against Hadoop's classpath
javac -classpath "$(hadoop classpath)" -d classes MyJob.java

# 3. Package compiled classes into a JAR archive
jar -cvf myjob.jar -C classes/ .

# 4. Remove previous HDFS output directory (Hadoop fails if output path exists)
hdfs dfs -rm -r -f /user/$USER/my_output

# 5. Submit the job to YARN
hadoop jar myjob.jar MyJob /user/$USER/my_input /user/$USER/my_output

# 6. Inspect the results
hdfs dfs -cat /user/$USER/my_output/part-r-00000
```

### 5. Monitoring & Debugging YARN Applications

```bash
# List all YARN applications (running & finished)
yarn application -list -appStates ALL

# Kill a stuck or unwanted application
yarn application -kill <application_id>

# View aggregated container logs for a completed application
yarn logs -applicationId <application_id>
```

---

## Experiments Index

- **[Exp1 — Hadoop MapReduce Jobs for Text Processing & Log Analysis](Exp1/Ex1_Hadoop_MapReduce_Report.pdf)**
  - **Task 1:** Word Count Analysis (`WordCount.java`)
  - **Task 2:** First Character Frequency Analysis (`FirstCharCount.java`)
  - **Task 3:** Multi-Document Inverted Index Construction (`InvertedIndex.java`)
  - **Task 4:** Single-Job CLF Web Log Analysis Pipeline using `MultipleOutputs` (`LogParser.java`)
