# Domain 1: Data Preparation for ML and AI (28%) — AWS MLA-C02 Study Guide

**Exam:** AWS Certified Machine Learning Engineer – Associate (`MLA-C02`)  
**Domain Weighting:** **28%** of scored exam content  
**Scope:** Data ingestion, storage architectures, streaming, `[NEW MLA-C02]` vector databases and multimodal/RAG pipelines, data transformation, feature engineering, `[NEW MLA-C02]` GenAI text/embedding prep, SageMaker AI data services, AWS Glue, Amazon Athena, data quality validation, `[NEW MLA-C02]` AI training-data integrity, and pre-training bias metrics & explainability.

### Key `MLA-C02` Shifts in Domain 1
- **Generative AI, RAG & Vector Databases `[NEW MLA-C02]`:** Expanded focus on Amazon Bedrock Knowledge Bases, vector stores (**Amazon OpenSearch Service**, **Amazon S3 Vectors**, **Amazon Aurora `pgvector`**), dense vs. sparse embeddings, metadata filtering, pre-retrieval chunking strategies (Standard, Hierarchical, Semantic), re-ranker models, and multimodal embedding preparation (e.g., base64 encoding for Titan Multimodal Embeddings G1) (PDF1 p.560–587).
- **AI Training-Data Integrity & Text Pre-Processing `[NEW MLA-C02]`:** Validating JSONL `prompt`–`completion` pairs, deduplication, safety/PII screening prior to fine-tuning (distinct from runtime Amazon Bedrock Guardrails), word vs. subword tokenization, domain-specific augmentation, and PII masking/anonymization (PDF1 p.195–199, 244).
- **Labeling Strategy Shift:** `MLA-C02` emphasizes the *skill* of labeling and annotating data (existing business data, human annotation, model-assisted active learning, quality control) and GenAI human-in-the-loop workflows (evaluating/red-teaming, ranking responses, FM training data), while noting that SageMaker Ground Truth and Amazon Mechanical Turk are in maintenance mode / deprecated as legacy labeling services (PDF1 p.214–215; PDF2 p.36–40).
- **Data Preparation Tooling:** Focus on conceptual data preparation (SageMaker Processing, SageMaker Canvas, AWS Glue, Glue DataBrew, EMR/EMR Serverless, Athena) rather than legacy SageMaker Studio Classic Data Wrangler UI steps (PDF1 p.195, 208, 216, 235).

---

## Task Statement 1.1: Collect and Store Data

### 1.1.1 Data Types, Properties (3 V's), and Storage Architectures

#### Data Types
| Data Type | Definition & Characteristics | Examples | Slide Ref |
| :--- | :--- | :--- | :--- |
| **Structured** | Organized in a predefined schema (rows & columns); consistent structure; easily queryable | Relational DB tables, CSV files with consistent columns, Excel spreadsheets | (PDF1 p.19) |
| **Semi-Structured** | Not rigidly tabular, but uses tags, hierarchies, or key-value patterns; more flexible than structured data | XML, JSON files, email headers (structured fields + unstructured body), varied log files | (PDF1 p.21) |
| **Unstructured** | No predefined structure or schema; not easily queryable without preprocessing | Free-form text files, images, video, audio, emails, word documents | (PDF1 p.20) |

#### The 3 V's of Data
- **Volume:** Amount/size of data (gigabytes to petabytes+), driving distributed storage and processing challenges (PDF1 p.23).
- **Velocity:** Speed at which data is generated, collected, and processed; high velocity (e.g., IoT sensors, high-frequency trading) requires real-time or near-real-time streaming ingestion (PDF1 p.24).
- **Variety:** Diversity of types (structured, semi-structured, unstructured) and sources (relational DBs, emails, JSON logs, wearable sensors) (PDF1 p.25).

#### Data Warehouse vs. Data Lake vs. Data Lakehouse vs. Data Mesh

| Dimension | Data Warehouse | Data Lake | Data Lakehouse | Slide Ref |
| :--- | :--- | :--- | :--- | :--- |
| **Schema** | **Schema-on-write** (predefined schema before writing) | **Schema-on-read** (schema defined when reading) | Supports both **schema-on-write and schema-on-read** | (PDF1 p.30, 32) |
| **Pipeline Pattern** | **ETL** (Extract – Transform – Load); star or snowflake schema | **ELT** (Extract – Load – Transform) or raw Load | Unified analytics + ML over shared storage | (PDF1 p.27, 30, 32) |
| **Data Types** | Primarily **structured** data | **Structured, semi-structured, and unstructured** raw data | **Structured and unstructured** data | (PDF1 p.29–32) |
| **Agility & Cost** | Less agile; higher cost (optimized for complex BI queries, read-heavy) | Highly agile; low-cost raw storage (compute costs rise on large scans) | Combines warehouse reliability/ACID with lake scale & low cost | (PDF1 p.27, 30–32) |
| **AWS / Tech Examples** | **Amazon Redshift** | **Amazon S3** (+ Athena, AWS Glue), HDFS | **AWS Lake Formation** (with S3 & Redshift Spectrum), Delta Lake (ACID on Spark) | (PDF1 p.27, 29, 32) |

- **Data Mesh:** An **organizational and governance paradigm** (coined 2019), *not* a specific technology. Individual domain teams own **"data products"** serving various use cases, backed by **domain-based data management**, **federated governance with central standards**, and **self-service tooling/infrastructure** (which may use data lakes or warehouses underneath) (PDF1 p.33).

#### ETL Pipelines & Data Sources
- **Extract:** Retrieve raw data from DBs, CRMs, flat files, APIs, streams in batch or real time while preserving integrity (PDF1 p.34).
  - **JDBC (Java Database Connectivity):** Platform-independent, language-dependent (Java) (PDF1 p.38).
  - **ODBC (Open Database Connectivity):** Platform-dependent (requires OS drivers), language-independent (PDF1 p.38).
- **Transform:** Cleansing (deduplication, error fixing), enrichment, date/string formatting, aggregations, encoding/decoding, missing value handling (PDF1 p.35).
- **Load:** Batch or streaming load into target warehouse/lake (PDF1 p.36).
- **Automation / Orchestration:** AWS Glue, Glue Workflows, Amazon EventBridge, Amazon MWAA (Managed Workflows for Apache Airflow), AWS Lambda (PDF1 p.37).

#### Data Formats Comparison

| Format | Structure / Type | Key Characteristics & Best Use Cases | Typical Systems | Slide Ref |
| :--- | :--- | :--- | :--- | :--- |
| **CSV** | Text-based, row-oriented | Human-readable/editable tabular format; best for small-to-medium datasets and simple interchange | SQL DBs, Excel, Pandas, R, ETL tools | (PDF1 p.39) |
| **JSON** | Text-based, key-value | Human-readable; supports flexible schemas and nested structures; web/REST APIs, configs | Browsers, REST APIs, NoSQL (MongoDB), Bedrock multimodal requests | (PDF1 p.40, 572) |
| **Avro** | Binary, row-based | Stores **both data and schema** together; **splittable**; ideal for **schema evolution** and fast serialization in streaming | Apache Kafka, Spark, Flink, Hadoop, Athena | (PDF1 p.41; PDF2 p.246) |
| **Parquet** | Binary, **columnar** | Highly efficient compression/encoding; **splittable**; ideal for analytics queries reading **specific columns** (saves **30–90%** cost in Athena) | Spark, Hive, Impala, Redshift Spectrum, Athena, Glue | (PDF1 p.42, 250; PDF2 p.246) |
| **ORC** | Binary, **columnar** | Splittable columnar format optimized for big data / Athena analytics & compression | Hive, Presto/Athena, Data Firehose conversion | (PDF1 p.113, 246, 250) |
| **RecordIO / Protobuf** | Binary | Often the **ideal format for SageMaker AI built-in algorithms** for efficient training data ingestion | Amazon SageMaker AI | (PDF1 p.207) |

---

### 1.1.2 Amazon S3

#### Buckets, Objects, and Naming
- **Buckets:** Created at the **Region level** (though console looks global) (PDF1 p.46).
  - **Shared Global Namespace:** Must be globally unique across all regions and accounts (PDF1 p.46).
  - **Account Regional Namespace:** Allows reuse of the same bucket name across regions (PDF1 p.46).
  - **Naming Constraints:** No uppercase, no underscores, not an IP address, must start with lowercase letter or number, must **not** start with `xn--` or end with `-s3alias` (PDF1 p.46).
- **Objects & Keys:** No true directories—keys are the full path (`prefix + object name`) containing `/` slashes (PDF1 p.47).
  - **Max Object Size:** **50 TB** (50,000 GB). Uploads **> 5 GB MUST use Multi-Part Upload** (recommended > 100 MB) (PDF1 p.48, 76).
  - **Metadata & Tags:** System/user key-value metadata; up to **10 Unicode tags** per object (useful for security/lifecycle); Version ID if versioning is enabled (PDF1 p.48).

#### Security, Bucket Policies, Block Public Access, and Access Points
- **Evaluation Rule:** An IAM principal can access an S3 object if **IAM permissions ALLOW it OR the resource policy ALLOWS it, AND there is no explicit DENY** (PDF1 p.49).
- **User-Based (IAM Policies):** Attached to IAM users/roles (e.g., EC2 Instance Role) (PDF1 p.49, 52–53).
- **Resource-Based (Bucket Policies & ACLs):** JSON Bucket Policies control bucket/object actions, grant public access, force encryption at upload, or allow **Cross-Account access**; Object/Bucket ACLs can be disabled (PDF1 p.49–50, 54).
- **Block Public Access:** Account-level or bucket-level guardrails preventing accidental data leaks (PDF1 p.55).
- **S3 Access Points:** Simplify security at scale by giving different teams/apps dedicated DNS names (**Internet Origin** or **VPC Origin**) and dedicated **Access Point Policies** (e.g., `/finance` R/W vs. `/sales` R/W) (PDF1 p.88).
  - **VPC Origin:** Restricts access to within a VPC via a **VPC Endpoint** (Gateway or Interface Endpoint); the VPC Endpoint Policy, Access Point Policy, and Bucket Policy must all allow access (PDF1 p.89).
- **S3 Object Lambda:** Uses an AWS Lambda function on top of an S3 Access Point and S3 Object Lambda Access Point to dynamically transform objects on read from a single S3 bucket (e.g., **redacting PII** for analytics/non-prod, converting XML to JSON, resizing/watermarking images per caller) (PDF1 p.90).

#### Versioning & Replication (CRR / SRR)
- **Versioning:** Enabled at the bucket level; overwrites create new versions (`1, 2, 3...`). Pre-versioning objects have version `null`. Suspending versioning preserves existing versions. Deletions place a **delete marker** allowing easy recovery (PDF1 p.56, 70).
- **Replication (CRR & SRR):**
  - Requires **Versioning enabled on both source and destination** buckets and proper IAM role permissions; replication is **asynchronous** across same or different AWS accounts (PDF1 p.57).
  - **CRR (Cross-Region Replication):** Compliance, lower-latency regional access, cross-account replication (PDF1 p.57).
  - **SRR (Same-Region Replication):** Log aggregation, live replication between production and test accounts (PDF1 p.57).
  - **Key Rules:** Only replicates **new** objects by default (use **S3 Batch Replication** for existing or failed objects). Delete markers can optionally be replicated, but **deletions with a specific Version ID are NOT replicated** (protects against malicious deletes). **No chaining** (Bucket 1 → Bucket 2 → Bucket 3 does *not* replicate Bucket 1 objects to Bucket 3) (PDF1 p.58).

#### S3 Storage Classes Comparison
All S3 storage classes provide **99.999999999% (11 9's) durability** (PDF1 p.60, 65).

| Storage Class | Availability (SLA) | AZs | Min Duration | Min Billable Size | Retrieval Fee & Latency | Typical Use Cases | Slide Ref |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **S3 Standard** | 99.99% (99.9%) | ≥ 3 | None | None | No retrieval fee; instantaneous | Frequent access, Big Data analytics, ML training | (PDF1 p.61, 65–66) |
| **S3 Intelligent-Tiering** | 99.9% (99%) | ≥ 3 | None | None | **No retrieval charges**; small monthly monitoring fee ($\$0.0025$/1k objects) | Unknown/changing access patterns (auto-tiers: Frequent → IA 30d → Archive Instant 90d; optional Archive 90–700+d & Deep Archive 180–700+d) | (PDF1 p.64–66) |
| **S3 Standard-IA** | 99.9% (99%) | ≥ 3 | **30 days** | **128 KB** | Per GB retrieved; instantaneous | Infrequent access requiring rapid retrieval, DR, backups | (PDF1 p.62, 65–66) |
| **S3 One Zone-IA** | 99.5% (99%) | **1** | **30 days** | **128 KB** | Per GB retrieved; instantaneous (lost if AZ destroyed) | Recreable data, secondary backups, generated thumbnails | (PDF1 p.62, 65–66, 69) |
| **S3 Glacier Instant Retrieval** | 99.9% (99%) | ≥ 3 | **90 days** | **128 KB** | Per GB retrieved; **millisecond** retrieval | Data accessed ~once per quarter | (PDF1 p.63, 65–66) |
| **S3 Glacier Flexible Retrieval** | 99.99% (99.9%) | ≥ 3 | **90 days** | **40 KB** | Per GB retrieved; **Expedited (1–5 min)**, **Standard (3–5 hr)**, **Bulk (5–12 hr, free)** | Archives tolerating minutes-to-hours retrieval | (PDF1 p.63, 65–66) |
| **S3 Glacier Deep Archive** | 99.99% (99.9%) | ≥ 3 | **180 days** | **40 KB** | Per GB retrieved; **Standard (12 hr)**, **Bulk (48 hr)** | Long-term compliance archives (cheapest: $\$0.00099$/GB/mo in `us-east-1`) | (PDF1 p.63, 65–66) |

#### Lifecycle Rules, Storage Class Analysis, and Event Notifications
- **Lifecycle Rules:** Automate **Transition Actions** (e.g., Standard → Standard-IA → Glacier) and **Expiration Actions** (delete logs after 365 days, expire noncurrent versions, clean up **incomplete Multi-Part uploads**). Can filter by **prefix** or **object tags** (PDF1 p.68–70).
- **S3 Analytics – Storage Class Analysis:** Generates daily `.csv` reports (24–48 hours to start) recommending lifecycle transitions for **S3 Standard and Standard-IA** (does **NOT** work for One Zone-IA or Glacier) (PDF1 p.71).
- **S3 Event Notifications:** Trigger on `S3:ObjectCreated`, `S3:ObjectRemoved`, `S3:ObjectRestore`, `S3:Replication` (with prefix/suffix filters like `*.jpg`) to **Lambda**, **SQS**, or **SNS** (requires resource/access policies on target). Typically delivers in seconds (sometimes ≥ 1 min) (PDF1 p.72–73).
- **S3 Events with Amazon EventBridge:** Sends **all events** to EventBridge for advanced JSON rule filtering (metadata, size, name), **18+ AWS destinations** (e.g., Kinesis Data Streams, Data Firehose), plus event **archiving and replay** (PDF1 p.74).

#### S3 Performance Optimization
- **Baseline Scaling:** **100–200 ms** latency; at least **3,500 PUT/COPY/POST/DELETE** and **5,500 GET/HEAD requests/sec per prefix** (no limit on number of prefixes—spreading across 4 prefixes yields 22,000 GET/HEAD req/s) (PDF1 p.75).
- **Multi-Part Upload:** Recommended for files **> 100 MB**, **mandatory for files > 5 GB**; parallelizes part uploads (PDF1 p.76).
- **S3 Transfer Acceleration:** Uploads to nearest AWS Edge Location over public internet, then routes over fast private AWS backbone to target bucket; compatible with Multi-Part Upload (PDF1 p.76).
- **S3 Byte-Range Fetches:** Parallelize GETs by requesting specific byte ranges (resilience + speed) or fetch only partial data (e.g., file header) (PDF1 p.77).

#### S3 Encryption (At Rest & In Transit)

| Encryption Mode | Key Management | HTTP Header / Mechanism | Key Exam Notes | Slide Ref |
| :--- | :--- | :--- | :--- | :--- |
| **SSE-S3** | AWS S3-managed keys | `"x-amz-server-side-encryption": "AES256"` | **Enabled by default** on new buckets & objects; AES-256 | (PDF1 p.78–79, 87) |
| **SSE-KMS** | AWS KMS keys | `"x-amz-server-side-encryption": "aws:kms"` | User control + **CloudTrail audit** of key usage; calls `GenerateDataKey` (upload) & `Decrypt` (download), counting against **KMS regional quota (5,500 / 10,000 / 30,000 req/s)** | (PDF1 p.80–81) |
| **DSSE-KMS** | AWS KMS (1st layer) + S3 key (2nd layer) | `"x-amz-server-side-encryption": "aws:kms:dsse"` | Dual-layer server-side encryption for strict compliance; higher cost & latency than SSE-KMS | (PDF1 p.82) |
| **SSE-C** | Customer-provided keys outside AWS | Key sent in HTTP header on every request | S3 does **not** store the key; **HTTPS is mandatory** | (PDF1 p.83, 85) |
| **Client-Side Encryption** | Customer-managed keys & client library | Encrypted before upload, decrypted after download | Customer manages entire encryption cycle & keys | (PDF1 p.84) |

- **Encryption in Transit (SSL/TLS):** S3 exposes HTTP and HTTPS endpoints; enforce HTTPS via Bucket Policy condition **`aws:SecureTransport`** (`false` → Deny) (PDF1 p.85–86).
- **Evaluation Order Trap:** **Bucket Policies are evaluated BEFORE Default Encryption**—if a bucket policy denies PUTs lacking an encryption header, requests without the header fail even though SSE-S3 Default Encryption is on (PDF1 p.87).

---

### 1.1.3 Block & File Storage (EBS, EFS, FSx)

#### Amazon EBS (Elastic Block Store)
- Network-attached block storage ("network USB stick") locked to a **single AZ** and attached to **one EC2 instance at a time** (except multi-attach `io1`/`io2`) (PDF1 p.92–93, 101).
- To move across AZs: **take a snapshot and restore in the target AZ**. Billed for provisioned capacity (GB & IOPS). Backups consume I/O (avoid during peak traffic) (PDF1 p.93, 101).
- **Delete on Termination:** Enabled by default for **root** EBS volumes; disabled by default for **non-root** attached volumes (PDF1 p.95).
- **Elastic Volumes:** Modify size (**increase only**, never decrease), volume type (e.g., `gp2` → `gp3`), or IOPS/throughput (**increase or decrease**) without detaching/restarting (`gp2` I/O scales with disk size; `gp3` & `io1` scale I/O independently) (PDF1 p.96, 101).

#### Amazon EFS vs. Amazon FSx Family

| Service | Protocol / OS | Key Performance & Storage Features | Best ML / Compute Use Cases | Slide Ref |
| :--- | :--- | :--- | :--- | :--- |
| **Amazon EFS** | **NFSv4.1** (Linux POSIX only; *not* Windows) | Multi-AZ (100s/1000s of EC2s, 10+ GB/s, PB scale); pay-per-use (~3x `gp2` cost). **Performance Modes** (set at creation): **General Purpose** (default, low latency) vs. **Max I/O** (highly parallel big data/media). **Throughput Modes:** **Bursting**, **Provisioned**, **Elastic** (unpredictable, up to 3 GiB/s read, 1 GiB/s write). **Tiers:** Standard, IA, Archive (50% cheaper), One Zone / One Zone-IA | Shared SageMaker Domain home directories, multi-AZ Linux training/CMS/data sharing | (PDF1 p.97–102, 205) |
| **FSx for Lustre** | Lustre parallel distributed FS (Linux + cluster) | **100s GB/s, millions of IOPS, sub-ms latency**. **SSD** (small random IOPS) vs. **HDD** (large sequential throughput). **Seamless S3 integration** (read S3 as FS, write outputs back to S3). **Scratch** (temp, 6x burst 200 MB/s/TiB, no replication) vs. **Persistent** (replicated in same AZ) | **Machine Learning, HPC**, video processing, financial modeling | (PDF1 p.105–106) |
| **FSx for Windows File Server** | **SMB & NTFS** (AD integration, ACLs, DFS) | Mountable on Windows & Linux EC2; SSD or HDD; Multi-AZ HA; daily S3 backups; 10s GB/s, 100s PB | Enterprise Windows shared drives, media/analytics needing AD/SMB | (PDF1 p.104) |
| **FSx for NetApp ONTAP** | **NFS, SMB, iSCSI** | Works with Linux, Windows, macOS, VMware, ECS, EKS; auto-shrinking/growing storage; compression, deduplication, point-in-time instantaneous cloning | Migrating ONTAP/NAS workloads; cloning datasets for testing | (PDF1 p.107) |
| **FSx for OpenZFS** | **NFS (v3, v4, v4.1, v4.2)** | Up to **1,000,000 IOPS (< 0.5 ms latency)**; snapshots, compression, point-in-time instantaneous cloning | Migrating ZFS workloads; fast dataset cloning for ML experiments | (PDF1 p.108) |

---

### 1.1.4 Streaming Ingestion & Replayability

#### Replayability
- **Definition:** Ability to reprocess or re-ingest previously handled data for error recovery, consistency, schema/logic updates, or safe testing/backfilling (PDF2 p.252).
- **Strategies:** **Idempotent operations**, **logging & auditing**, **checkpointing** (resumption markers), and **backfilling mechanisms** (PDF2 p.253).

#### Amazon Kinesis Data Streams (KDS)
- **Characteristics:** Real-time, **stateful** ingestion; data is **immutable** and replicated across multiple AZs; retention **24 hours (default) up to 365 days**; supports **replay**; records up to **1 MB** (PDF2 p.259–260) / up to **10 MiB** (PDF1 p.110, 136); ordering guaranteed per **Partition Key** (determines shard); KMS at-rest & HTTPS/TLS in-flight encryption (PDF1 p.110, 136; PDF2 p.259–260).
- **Capacity Modes:**
  - **Provisioned Mode:** Specify shards. **1 shard = 1 MB/s (or 1,000 records/s) IN** and **2 MB/s OUT**. Scale by splitting/merging shards (PDF1 p.111, 136; PDF2 p.260–261).
  - **On-Demand Mode:** Default **4 MB/s (or 4,000 records/s)** capacity; auto-scales based on throughput peaks over the **last 30 days** (PDF1 p.111; PDF2 p.261).
- **Producers & Consumers:**
  - **Producers:** AWS SDK, **Kinesis Producer Library (KPL)** (batches/aggregates records for optimization), Kinesis Agent (PDF1 p.110, 115; PDF2 p.259).
  - **Consumers:** AWS SDK, **Kinesis Client Library (KCL)** (polls shards—default every 1s for < 1s propagation delay—tracks checkpoints in DynamoDB), AWS Lambda, Data Firehose, Managed Apache Flink (PDF1 p.110, 117; PDF2 p.262, 267).
- **Enhanced Fan-Out (EFO):** Standard consumers *share* the 2 MB/s/shard read limit. EFO pushes records over **HTTP/2** giving **up to 20 registered consumers** their own **dedicated 2 MB/s per shard** and **~70 ms latency** (higher cost; use for many concurrent consumers or strict low latency) (PDF2 p.270–272).
- **Troubleshooting KDS:**
  - **Hot Shards / Producer Throttling:** Improve partition key cardinality/randomness, batch via KPL / `PutRecords`, exponential backoff; stream-level control APIs (`CreateStream`, `ListStreams`, `DescribeStreams`) have 5–20 calls/s limits (PDF1 p.115–116; PDF2 p.274).
  - **500 / 503 Errors:** Indicates > 1% `AmazonKinesisException` rate → implement retries (PDF1 p.116, 119).
  - **Consumer Lag / `ReadProvisionedThroughputExceeded`:** Monitor **`IteratorAgeMilliseconds`** / **`MillisBehindLatest`** and `GetRecords.Latency`; reshard, enable **Enhanced Fan-Out**, optimize `processRecords`, increase `maxLeasesPerWorker`, scale DynamoDB write capacity for KCL shard table, handle `ZOMBIE` shutdowns, or raise Lambda timeout/concurrency (PDF1 p.117–119; PDF2 p.275).

#### Amazon Data Firehose (formerly Kinesis Data Firehose)
- **Fully managed, serverless, stateless, auto-scaling, near real-time** delivery (buffers by **size or time**) with **no data storage** and **no replay** (PDF1 p.113–114; PDF2 p.221).
- **Destinations:** **S3, Redshift, OpenSearch Service**, 3rd-party (Splunk, MongoDB, Datadog, NewRelic), custom HTTP endpoints; **S3 backup bucket** for all or failed records (PDF1 p.112–113).
- **Transformations & Formats:** Supports CSV, JSON, Parquet, Avro, raw text, binary; built-in **conversion to Parquet / ORC** and **compression (`gzip`, `snappy`)**; custom inline transforms via **AWS Lambda** (e.g., CSV → JSON) (PDF1 p.113).

#### Managed Service for Apache Flink (formerly Kinesis Data Analytics)
- Serverless Apache Flink supporting **Java, Python, Scala**, DataStream API, and Table/SQL API (`SELECT STREAM`) (PDF1 p.122, 125).
- Reads from Kinesis Data Streams or **Amazon MSK**; writes to KDS, Firehose, S3, or **Lambda** (enabling output to DynamoDB, Aurora, Redshift, SNS, SQS); supports inexpensive **S3 Reference Tables** for stream enrichment joins (PDF1 p.123–125).
- Billed per **Kinesis Processing Unit (KPU)** per hour (**1 KPU = 1 vCPU + 4 GB memory**) (PDF1 p.127).
- **`RANDOM_CUT_FOREST`:** Built-in SQL function for real-time **numeric anomaly/outlier detection** on streams (PDF1 p.128).

#### Amazon MSK (Managed Streaming for Apache Kafka)
- Managed Apache Kafka brokers + Zookeeper in your VPC across **2 or 3 AZs (3 recommended)** with EBS storage (1 GB–16 TB) (PDF1 p.129–131).
- **MSK Connect:** Managed auto-scaling Kafka Connect workers for plugins (S3, Redshift, OpenSearch, Debezium) (PDF1 p.134).
- **MSK Serverless:** Auto-provisions compute/storage (define topics/partitions only); uses **IAM Access Control** (PDF1 p.135).

#### Streaming Services Comparison: KDS vs. Data Firehose vs. MSK vs. Managed Flink

| Feature | Kinesis Data Streams | Amazon Data Firehose | Amazon MSK | Managed Apache Flink | Slide Ref |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Delivery / Latency** | Real-time (sub-sec; ~70 ms EFO) | Near real-time (size/time buffer) | Real-time | Real-time stream processing | (PDF1 p.114, 125; PDF2 p.271) |
| **Storage & Replay** | **Up to 365 days**; supports **replay** | **No storage**; **no replay** | EBS-backed retention; replay via offsets | Stateful stream operators | (PDF1 p.114, 129) |
| **Scaling Unit** | **Shards** (split & merge) | Fully automatic / serverless | **Topic Partitions** (**can only add** partitions, not merge) | Auto-scaling **KPUs** (1 vCPU + 4 GB) | (PDF1 p.113, 127, 136) |
| **Max Message Size** | Up to **10 MB** (slides note 1–10 MiB) | Up to **1 MB** record | **1 MB default**, configurable higher (e.g., **10 MB**) | Depends on source/sink | (PDF1 p.110, 112, 129, 136) |
| **Security / Auth** | TLS in-flight, KMS at-rest; **IAM policies** | IAM, S3/destination encryption | **PLAINTEXT or TLS** in-flight, KMS EBS; **mTLS + Kafka ACLs**, **SASL/SCRAM + ACLs**, or **IAM Access Control** | IAM roles for sources/sinks | (PDF1 p.132, 136) |

---

### 1.1.5 `[NEW MLA-C02]` Vector Databases & Multimodal Data for RAG

- **Retrieval Augmented Generation (RAG):** Queries an external knowledge store to inject relevant context into an LLM prompt ("open-book exam"). Faster and cheaper than fine-tuning for fresh/proprietary data, prevents hallucinations, and updates simply by updating the database—though sensitive to prompt templates and retrieval quality (PDF1 p.561–562).
- **Choosing a Data Store for RAG:** Graph DB (Neo4j/Neptune) for relationships; keyword/TF-IDF search (OpenSearch) for traditional text; **Vector Databases** for semantic similarity search (K-Nearest Neighbor / KNN) (PDF1 p.564, 566).
- **Embeddings (Dense vs. Sparse) & Similarity:**
  - **Dense Embeddings:** Smaller, continuous vectors (e.g., **Amazon Titan default 1,024+ dimensions**) packed with semantic meaning; far more memory/compute efficient (PDF1 p.567–568). Smaller vector dimensions cut storage/compute costs at the expense of retrieval nuance (PDF1 p.567).
  - **Sparse Embeddings:** Very large, mostly empty vectors (e.g., one-hot / lexical matching); higher exact similarity discrimination, higher storage cost unless compressed (PDF1 p.568).
  - **Similarity Metric:** **Cosine similarity** (angle between vectors—smooth and scale-invariant) is standard (PDF1 p.568).
- **Metadata Filtering & Keeping KB Up to Date:**
  - Pass a `metadata.json` file alongside documents so Bedrock Knowledge Bases store attributes (creation date, section, topic, keywords, access control, data lineage) **separately from chunked content** for **hybrid search / metadata filtering and relevance ranking** (PDF1 p.569, 577).
  - **Syncing Updates:** Trigger **AWS Lambda** from S3 object events (or run on a **schedule**) to call Bedrock **`StartIngestionJob`** and batch-regenerate embeddings (PDF1 p.570).

#### AWS Vector Store Options Comparison `[NEW MLA-C02]`

| Vector Store | Core Architecture & Features | Performance, Limits & Cost Profile | Best Exam Use Case | Slide Ref |
| :--- | :--- | :--- | :--- | :--- |
| **Amazon OpenSearch Service** | Primary default vector store for **Bedrock Knowledge Bases** (also works with SageMaker/HuggingFace). Supports **Semantic** (vector) AND **Hybrid** search (vector + filterable keyword metadata). Serverless option available | **"Serverless" does NOT scale to zero** — shut down unused serverless collections to avoid ongoing billing | Production RAG needing **low-latency**, **hybrid (semantic + keyword) search**, or default Bedrock KB | (PDF1 p.574, 577) |
| **Amazon S3 Vectors** | Native vector storage in S3: create **S3 vector bucket** → **vector index** (dimensions + distance metric) → `put_vectors` (with metadata) / `query_vectors`. **Strongly consistent** (immediately queryable) | **Up to 90% cheaper**; max **10,000 indices/bucket**, **2B vectors/index**; query latency **100 ms – 1 s**. Can pair in a **tiered search strategy** with OpenSearch (export copies data → double storage cost if unmanaged) or OpenSearch managed cluster with S3 Vectors engine | **Cost-optimized** or **infrequently queried** large vector repositories tolerating 100 ms–1 s latency | (PDF1 p.578–579) |
| **Amazon Aurora (`pgvector`)** | PostgreSQL `pgvector` extension adds `vector` column type, **cosine / L2 / inner product** distances, IVF similarity search, and SQL vector operators | Stores **structured relational data + vectors together**; supports **complex SQL filtering logic** | **Small-to-medium RAG** workloads with mostly structured data or complex relational SQL filters | (PDF1 p.580) |

- *(Note: Amazon Bedrock Knowledge Bases also support **MemoryDB** with vector capabilities, MongoDB Atlas, Pinecone, and Redis Enterprise Cloud, and ingest from S3, web crawlers, Confluence, Salesforce, and SharePoint using **Amazon Titan** or **Cohere** embedding models.)* (PDF1 p.574)

#### Multimodal Models & Pipelines `[NEW MLA-C02]`
- Multimodal models (e.g., **Claude, Nova, Titan** on Bedrock) and **multimodal embedding models** map text, images, audio, video, and PDFs into a **shared, compatible vector space** using specialized encoders (PDF1 p.571).
- **Pipeline Preparation:** Data pipelines (SageMaker/Glue) must format inputs as structured JSON—for example, **`amazon.titan-embed-image-v1`** (Titan Multimodal Embeddings G1) expects JSON containing `inputText`, **`base64`-encoded `inputImage`**, or both (PDF1 p.572).

---

## Task Statement 1.2: Perform Data Transformation, Feature Engineering, and Pre-processing

### 1.2.1 Amazon EMR, Apache Spark & EMR Serverless

- **Amazon EMR:** Managed Hadoop ecosystem (HDFS, YARN, MapReduce, **Spark**, HBase, Presto, Flink, Hive) on EC2; integrates with S3 (**EMRFS** treats S3 like HDFS; optional **EMRFS Consistent View** using DynamoDB), VPC, CloudWatch, IAM, CloudTrail, Data Pipeline (PDF1 p.139, 142–143, 151).
- **EMR Node Types & Instance Selection:**
  - **Master Node:** Single EC2 instance managing the cluster (`m4.large` if < 50 nodes, `m4.xlarge` if > 50 nodes) (PDF1 p.140, 161).
  - **Core Nodes:** Host HDFS data **and** run tasks; can resize, but scaling down or using Spot risks partial data loss (PDF1 p.140, 144, 161).
  - **Task Nodes:** Run tasks only (**no HDFS data**); **safe to remove** without data loss → **ideal for Spot Instances** (PDF1 p.140, 161).
  - **Cluster Sizing / Types:** Transient (Spot task nodes) vs. long-running (Reserved Instances); GPU instances (`g3`, `g4`, `p2`, `p3`) for accelerated AI/ML; high-CPU/memory/cluster compute for NLP/ML/caching (PDF1 p.141, 161).
- **Apache Spark on EMR:** In-memory distributed processing (Driver + Cluster Manager + Executors with cache & tasks) featuring Spark Core, **Spark SQL**, **Spark MLlib** (classification, regression, decision trees, ALS recommendations, K-Means, LDA, PCA, SVD, pipelines), **Spark Structured Streaming** (integrates with Kinesis via KCL), and GraphX (PDF1 p.152–157).
- **Interactive & Security:** **EMR Notebooks** (VPC-hosted, backed up to S3, console-only, provisions clusters; similar to Apache Zeppelin) (PDF1 p.158–159). Security via IAM, Kerberos, SSH, Lake Formation security configs, and **Apache Ranger** (Hadoop/Hive) (PDF1 p.160).
- **EMR Serverless:** Run Spark/Hive/Presto jobs without managing clusters across multiple AZs in a region (PDF1 p.145).
  - **Lifecycle Trap:** Must explicitly manage `CreateApplication` → `StartApplication` → `StopApplication` → **`DeleteApplication`** to avoid excess charges (PDF1 p.147).
  - **Pre-Initialized Capacity Rule:** Spark adds **10% memory overhead** to drivers & executors—ensure initial capacity is **at least 10% more** than job-requested memory (PDF1 p.148).
  - **Security:** EMRFS SSE/CSE, TLS in transit (including driver–executor & Hive–Glue Metastore), local disk encryption, `aws:SecureTransport` on S3 (PDF1 p.149).
- **EMR on EKS:** Submit Spark jobs onto Amazon EKS clusters to share Kubernetes compute without dedicated EMR clusters (PDF1 p.150).

---

### 1.2.2 Core Feature Engineering & Classical Pre-Processing

- **Curse of Dimensionality:** Too many features create sparse data spaces where models struggle; mitigate via domain-driven feature selection, **Recursive Feature Elimination (RFE)**, or unsupervised dimensionality reduction (**PCA**, **K-Means**) (PDF1 p.164; PDF2 p.31).
- **TF-IDF & N-Grams:** $\text{TF-IDF} = \text{Term Frequency} \times \log(\text{Inverse Document Frequency})$ measures word importance in a document while downweighting ubiquitous words ("a", "the"); uses log IDF because word frequencies follow exponential distributions. Extends to **unigrams, bigrams, n-grams** and word hashing on Spark (PDF1 p.166–171).
- **Imputing Missing Data:**
  - **Mean / Median / Mode (Column-level):** Fast, preserves sample size, but **ignores feature correlations**; use **median** over mean when outliers exist; use **most frequent value (mode)** for categorical features (PDF1 p.174; PDF2 p.31).
  - **Dropping Rows:** Acceptable only if few rows are missing and dropping does **not** introduce bias; never the "best" answer (or substitute a correlated field like review summary vs. full text) (PDF1 p.175).
  - **ML-Based Imputation:** **KNN** (averages K nearest rows; numerical by default, Hamming distance for categorical), **Regression**, **Deep Learning** (excels on categorical data, complex), and **MICE (Multiple Imputation by Chained Equations)** (most advanced) (PDF1 p.176).
  - **Best Alternative:** Collect more real data when feasible (PDF1 p.177).
- **Handling Unbalanced Data:** (Critical especially for neural networks; remember "positive" = target event being detected, e.g., fraud) (PDF1 p.179).
  - **Random Oversampling:** Duplicate minority class samples (PDF1 p.180).
  - **Undersampling:** Remove majority class samples—**avoid** throwing away data unless solving big-data scaling limits (PDF1 p.181).
  - **SMOTE (Synthetic Minority Over-sampling Technique):** Runs KNN on minority samples to synthesize new minority points (mean of neighbors) while also undersampling majority class; **generally better than plain oversampling** (PDF1 p.182).
  - **Adjusting Classification Thresholds:** Raising probability threshold reduces false positives (at the cost of more false negatives) (PDF1 p.183).
- **Handling Outliers:**
  - **Variance ($\sigma^2$) & Standard Deviation ($\sigma$):** $\sigma^2$ = average squared deviation from the mean; $\sigma = \sqrt{\sigma^2}$. Flag points > $k\sigma$ from mean (PDF1 p.185–186, 188). Remove responsibly (e.g., remove bot web logs or extreme collaborative-filtering raters, but *do not* remove valid extreme values like billionaires when estimating mean income) (PDF1 p.187).
  - **Random Cut Forest (RCF):** AWS's built-in algorithm for **unsupervised outlier/anomaly detection** across QuickSight, Kinesis Analytics/Flink, and SageMaker (PDF1 p.188).
- **Binning, Transforming, Encoding, Scaling, Shuffling:**
  - **Binning:** Group continuous values into ranges; **Quantile binning** creates equal-sized bins (numeric → ordinal), reducing measurement-uncertainty impact (PDF1 p.190).
  - **Non-Linear Transforms:** **Log transform** for exponential trends; adding **$x^2$ and $\sqrt{x}$** lets models learn super- and sub-linear functions (PDF1 p.191; PDF2 p.31).
  - **Encoding:** **One-hot encoding** (binary vector per category, common in deep learning) vs. Label encoding (PDF1 p.192; PDF2 p.31).
  - **Scaling / Normalization:** Required by neural nets & distance/gradient models so large-magnitude features (income) don't dominate small ones (age); e.g., Scikit-learn `MinMaxScaler`, standardization (mean 0). Remember to **inverse-scale predictions** when interpreting outputs (PDF1 p.193; PDF2 p.31).
  - **Shuffling:** Prevents models from learning spurious collection-order signals (PDF1 p.194).

---

### 1.2.3 `[NEW MLA-C02]` GenAI Text Pre-Processing, Masking, & RAG Chunking

- **Advanced Text Pre-Processing for AI `[NEW MLA-C02]`:**
  - **Normalization:** Lowercase, strip unwanted characters, filter irrelevant text *before* tokenization (PDF1 p.195).
  - **Tokenization:** Splits text into **words, subwords, or model-specific units** (e.g., `"AFib"` → `[AFib]` word-level vs. `[A][Fib]` subword-level); choice of tokenizer changes input representation and **token count** (PDF1 p.195).
  - **Domain-Specific Augmentation:** Add/modify examples covering domain terminology, phrasing, and underrepresented edge cases without altering intended meaning (PDF1 p.195).
- **Data Masking & Anonymization `[NEW MLA-C02]`:**
  - **Masking:** Obfuscates sensitive parts (e.g., keep only last 4 SSN/CC digits, mask passwords); supported in **AWS Glue DataBrew** and **Amazon Redshift** (`CREATE MASKING POLICY ...`) (PDF1 p.196).
  - **Anonymization Techniques:** Replace with random values, shuffle rows, deterministic or probabilistic encryption, cryptographic hashing, or delete/omit columns before import (PDF1 p.197, 244).
- **RAG Pre-Retrieval & Chunking Strategies in Bedrock `[NEW MLA-C02]`:**
  - Chunking splits documents before embedding so chunks fit LLM context limits and maximize retrieval relevance (PDF1 p.581–583).

| Chunking Strategy | How It Works & Configuration | Tradeoffs & Best Use Case | Slide Ref |
| :--- | :--- | :--- | :--- |
| **Standard: Default** | **300 tokens/chunk** while **honoring sentence boundaries** (preserves complete sentences) | Out-of-the-box balanced baseline | (PDF1 p.584) |
| **Standard: Fixed-Size** | Specify exact **tokens per chunk** and **overlap percentage** (e.g., size 5, overlap 20%) | Simple & predictable; overlap prevents boundary context loss | (PDF1 p.584) |
| **Standard: No Chunking** | Each document = 1 chunk (or bring your own pre-chunked files) | Small self-contained docs or custom pre-processing pipelines | (PDF1 p.584) |
| **Hierarchical Chunking** | Nested **parent/child** chunks (specify parent size, child size, overlap). Search matches **smaller child chunks** for embedding precision, then returns **larger parent chunks** to the LLM | Best when you need **high retrieval precision AND broad surrounding context** | (PDF1 p.585) |
| **Semantic Chunking** | Uses an **FM / embedding model** to split by semantic topic rather than fixed size. Configure: **Max tokens**, **Buffer size** (surrounding sentences considered, e.g., buffer 1 = 3 sentences; larger = more noise, smaller = sharper precision), and **Breakpoint percentile threshold** (higher = fewer, larger, more distinct chunks) | Highest semantic coherence, **but incurs FM invocation costs** (also note LLM proposition decomposition is high cost) | (PDF1 p.583, 586) |

- **Post-Retrieval Re-Ranking `[NEW MLA-C02]`:** **Amazon Bedrock Re-ranker Models** (Amazon or Cohere models, region-dependent) score and re-order retrieved Knowledge Base chunks relative to the query via the `Rerank` API or KB query config to boost precision (PDF1 p.587).

---

### 1.2.4 Amazon SageMaker AI Data Services

- **SageMaker AI Overview & Domains:**
  - **Domains** organize users, apps, and shared **Amazon EFS** storage: **User profiles** get personal Studio apps and private EFS directories; **Shared spaces** provide communal IDE apps and shared EFS directories (PDF1 p.205).
  - **Domain VPC Modes:** Default uses **two VPCs** (one SageMaker-managed for internet access + your VPC for encrypted EFS traffic). For strict isolation, select **"VPC Only"** to route all traffic through your own VPC/subnets/security groups (PDF1 p.206).
  - **Data Ingestion:** Primarily S3 (often **RecordIO / Protobuf** for built-in algorithms), plus Athena, EMR, Redshift, Amazon Keyspaces, and Apache Spark integration (PDF1 p.207).
- **SageMaker Processing:** Spins up managed container jobs (built-in Scikit-learn/Spark or custom Docker image) that copy raw data from S3, run pre-processing/feature engineering/evaluation, and output results back to S3 (PDF1 p.208).
- **Labeling & Annotation Workflows:**
  - **Task Types:** Classification (single label for whole image/text), Multi-label classification, Object detection (bounding boxes + class), Semantic segmentation (pixel-level), Named Entity Recognition (NER), Video/Audio/3D tracking (PDF1 p.212–213; PDF2 p.37).
  - **Label Sources (Cost & Strategy Hierarchy):** (1) **Existing business data** (purchases, churn, clicks, fraud flags—cheapest, check first); (2) **Model-assisted labeling / Active Learning** (pre-trained models like Rekognition/Comprehend or active learning auto-label easy items, routing low-confidence/ambiguous items to humans to retrain the labeler); (3) **Human annotation** (in-house experts, vendors, crowd—best for judgment calls, slowest/costliest) (PDF1 p.214; PDF2 p.38).
  - **Quality Control:** Clear guidelines with examples, **multiple annotators per item** for agreement, consolidation/adjudication of disagreements, and spot-checking low-confidence labels (PDF1 p.215).
  - **GenAI Human-in-the-Loop Use Cases:** Evaluating & **Red Teaming** FMs (detect bias/toxicity), **Comparison & Ranking** of model responses for RLHF/fine-tuning, and human-generated Q&A/summarization/caption data (PDF2 p.39–40).
  - **Legacy Note:** SageMaker Ground Truth and Amazon Mechanical Turk are in maintenance mode / deprecated; focus on the labeling workflow patterns rather than legacy service names (PDF1 p.214–215).
- **SageMaker Feature Store:**
  - Centralized repository organizing features in **Feature Groups** indexed by **Record Identifier** and **Event Time** (supports versioning) (PDF1 p.230, 232; PDF2 p.33–34).
  - **Online Store:** Low-latency, real-time inference via `PutRecord` / `GetRecord` streaming APIs (PDF1 p.233; PDF2 p.33).
  - **Offline Store:** Historical batch training/analysis stored in **Amazon S3**; automatically creates an **AWS Glue Data Catalog** table for querying with **Athena** or Spark; supports **Point-in-Time Queries (Time Travel)** to retrieve exact past feature values (preventing data leakage in financial/medical ML) and built-in **SageMaker Lineage** tracking (PDF1 p.233; PDF2 p.33, 35).
  - **Security:** KMS CMK encryption at rest, encryption in transit, IAM fine-grained access control, and **AWS PrivateLink** (PDF1 p.234).
- **SageMaker Canvas:** No-code visual ML for business analysts: upload CSV, join datasets, automatic cleaning (missing values, outliers, duplicates), build classification/regression models, share models/datasets with SageMaker Studio, and access/fine-tune **GenAI FMs via Amazon Bedrock or SageMaker JumpStart** (PDF1 p.235). *(Note: Modern SageMaker Canvas/Studio absorbs Data Wrangler's visual transformations—balancing with SMOTE/oversampling/undersampling, PCA, image resizing, and text featurization—and requires `AmazonSageMakerFullAccess` + Studio KernelGateway EC2 instance quotas such as `ml.m5.4xlarge` when troubleshooting Studio jobs.)* (PDF1 p.195, 217, 225)

---

### 1.2.5 AWS Glue & AWS Glue DataBrew

- **Glue Crawlers & Data Catalog:** Serverless schema discovery across S3, RDS, Redshift, DynamoDB, and SQL DBs; writes table definitions/metadata *only* (data stays in S3) to the **Glue Data Catalog** for Athena, Redshift Spectrum, EMR, and QuickSight (PDF1 p.237–238).
  - **Data Catalog Pricing:** First **1 million objects free**; $\$1.00$ per 100,000 objects/month thereafter (PDF2 p.212).
  - **S3 Partitioning Design:** Crawlers extract partitions from S3 key prefixes—align folder hierarchy with dominant query filter (e.g., `yyyy/mm/dd/device` for time-range queries vs. `device/yyyy/mm/dd` for device-first queries; or Hive-style `/year=2023/month=01/day=01`) to skip segments and cut I/O & cost (PDF1 p.239; PDF2 p.232).
- **Glue ETL Jobs, DPUs & Transformations:**
  - **1 DPU (Data Processing Unit) = 4 vCPU + 16 GB memory** ($\$0.44$/DPU-Hour example rate). Crawlers/legacy jobs: 10-min minimum; **Glue 2.0+ ETL & Notebooks/Interactive Sessions: 1-min minimum** (Notebooks: min 2 DPUs, default 5 DPUs) (PDF2 p.212–215).
  - **Job Types:**
    - **Apache Spark ETL:** Large-scale batch ETL; **2–100 DPUs** (min 2, default 10) (PDF2 p.213, 229).
    - **Spark Streaming ETL:** Real-time streaming ETL; **min 2, default 2 DPUs** (PDF2 p.213, 229).
    - **Ray Jobs (ML/AI):** Distributed Python/AI workloads; **min 2 M-DPUs (high memory), default 6 M-DPUs** (up to 100 DPU scale) (PDF2 p.213, 229).
    - **Python Shell Jobs:** Lightweight tasks; **0.0625 DPU (default) or 1 DPU** (PDF2 p.213, 229).
  - **Execution Types:** **Standard Execution** (immediate start, predictable SLAs) vs. **Flex Execution** (cost-effective for non-time-sensitive ETL; may start with delay) (PDF2 p.230).
  - **Stateful vs. Stateless ETL:** Use **Glue Job Bookmarks** to make ETL jobs **stateful** (tracking already-processed data so incremental runs don't reprocess old S3 files) (PDF2 p.221).
  - **Built-in ML/AI Transforms:** Filtering, joining, aggregation, format conversion (`CSV <-> Parquet <-> JSON <-> XML`), **`FindMatches ML`** (entity resolution/deduplication), and **`Detect PII`** (PDF2 p.223–224).
- **Glue Studio & Glue Workflows:**
  - **Glue Studio:** Visual DAG job editor connecting S3, Kinesis, Kafka, JDBC → transforms/joins → S3 or Glue Data Catalog, with job monitoring dashboard (PDF1 p.240).
  - **Glue Workflows:** Orchestrate multi-step crawlers and jobs (manually or via **Glue Blueprints**) initiated by **Schedule**, **On-Demand**, **EventBridge Event**, On-Demand + EventBridge, or **Lambda** triggers (PDF2 p.226).
- **AWS Glue DataBrew:**
  - No-code visual data prep tool (Projects → Steps → reusable **Recipes** → **Jobs** → Schedules + **Data Profiling**) with **250+ transformations**, reading from S3, Redshift, Snowflake, DBs and writing to S3 (PDF1 p.243; PDF2 p.234, 236).
  - **Structural Transforms:** `NEST_TO_MAP`, `NEST_TO_ARRAY`, `NEST_TO_STRUCT` (preserves exact types/order), `UNNEST_ARRAY`, `PIVOT`, `UNPIVOT`, `TRANSPOSE`, Join, Split, Filter, Sort, Date/Time Conversions, Count Distinct (PDF2 p.237–241).
  - **PII Detection & Handling:** Enable PII statistics in a DataBrew **profile job**, then transform via `REPLACE_WITH_RANDOM`, `SHUFFLE_ROWS`, `DETERMINISTIC_ENCRYPT`, `ENCRYPT` (probabilistic), `DECRYPT`, `DELETE` (null/drop), `MASK_CUSTOM` / `_DATE` / `_DELIMITER` / `_RANGE`, and `CRYPTOGRAPHIC_HASH` (PDF1 p.244).
  - **Security:** KMS (**Customer Master Keys only**), SSL in transit, IAM, CloudWatch & CloudTrail (PDF1 p.243).

---

### 1.2.6 Amazon Athena

- **Serverless Interactive SQL (Presto under the hood) & Spark:** Queries S3 in-place using Glue Data Catalog schemas; supports CSV, TSV, JSON, **ORC**, **Parquet**, **Avro** with Snappy, Zlib, LZO, Gzip compression (PDF1 p.246; PDF2 p.199, 204).
- **Cost Model:** **$\$5$ per TB scanned** (pay for successful and cancelled queries; **failed queries and DDL like `CREATE`/`ALTER`/`DROP` are free**); reserved capacity also available. Converting to **Parquet/ORC saves 30–90%** (PDF1 p.250; PDF2 p.205).
- **CTAS (`CREATE TABLE AS SELECT`):** Trick to convert S3 datasets from CSV/JSON into compressed **Parquet** (`write_compression = 'SNAPPY'`) or **ORC** at a specified `external_location` (PDF1 p.257).
- **Performance Optimizations:**
  - Convert to **columnar formats (Parquet/ORC)** + compress + consolidate **many small files into fewer large files** (PDF1 p.253; PDF2 p.209).
  - **Partitioning & Pruning:** Use `MSCK REPAIR TABLE` to register retroactively added partitions; use **Partition Projection** to automate management on tables with massive partition counts; use **AWS Glue Partition Indexes** to speed up query planning (PDF1 p.253; PDF2 p.206).
  - **Query Result Reuse:** Caches and reuses results matching query + max age for repeated queries on infrequently changing large datasets (PDF2 p.207–208).
- **Workgroups:** Up to **1,000 workgroups per region** (plus `primary`); isolate teams/apps, set engine type (**Athena SQL vs. Apache Spark**), enforce **per-query/workgroup data scan limits**, and control IAM/encryption/history (PDF1 p.249; PDF2 p.204).
- **Federated Queries:** Query non-S3 sources via data connectors (Amazon RDS, DynamoDB, DocumentDB, CloudWatch Logs, custom sources) and join across them in one SQL query (PDF2 p.201–202).
- **ACID Transactions (Apache Iceberg):** Specify `'table_type' = 'ICEBERG'` in `CREATE TABLE` for row-level concurrent modifications, **Time Travel `SELECT`** (recover deleted data), compatibility with EMR/Spark, and periodic compaction via `OPTIMIZE table REWRITE DATA USING BIN_PACK` (PDF1 p.254).
- **Security & Fine-Grained Access:** Encrypt results in S3 staging dir (SSE-S3, SSE-KMS, CSE-KMS) + TLS in transit; IAM policies control Glue Data Catalog database/table/partition actions (broader than Lake Formation row/column filters; cannot restrict specific table versions) (PDF1 p.251, 255–256).
- **Athena Anti-Patterns:** Do **NOT** use Athena for highly formatted BI dashboards/visualizations (**use QuickSight**) or heavy **ETL** pipelines (**use AWS Glue**) (PDF1 p.252).

*(Also note: **AWS Lambda** provides stateless event-driven ingestion/transforms from S3/Kinesis/DynamoDB with **Lambda Layers** sharing dependencies across functions, while **AWS Budgets** monitors actual/forecasted ML & data spend—two action-enabled budgets are free, then $\$0.10$/day—PDF2 p.217, 244–250.)*

---

## Task Statement 1.3: Validate Data Quality and Manage Bias

### 1.3.1 `[NEW MLA-C02]` AI Training-Data Integrity
- High-quality GenAI training data must be **both structurally valid AND semantically trustworthy** (PDF1 p.198):
  1. **Validate format & required fields** (e.g., JSONL with `prompt` and `completion` keys) (PDF1 p.198).
  2. **Verify prompt–completion alignment:** Remove malformed, missing-field, duplicate, mislabeled, or **contradictory** pairs (contradictory answers directly teach the model wrong behavior) (PDF1 p.198–199).
  3. **Representativeness:** Ensure training examples match production workload distribution (PDF1 p.198).
  4. **Safety & Sensitive Content Screening:** Screen out unsafe, inappropriate, policy-violating, or sensitive (**PII**) data *before* fine-tuning (PDF1 p.199).
  - **Key Exam Distinction:** Dataset preparation & integrity screening are **customer-owned pre-training steps**, separate from AWS-managed runtime safeguards like **Amazon Bedrock Guardrails** (PDF1 p.199).

### 1.3.2 AWS Glue Data Quality
- Evaluates data quality using **Data Quality Definition Language (DQDL)** rulesets (authored manually or **recommended automatically** from data profiles) (PDF1 p.241).
- Integrates directly into **AWS Glue ETL jobs** (and Data Catalog) to either **fail the job** on rule violations or **publish metrics/results to Amazon CloudWatch** (PDF1 p.241).

### 1.3.3 Pre-Training Bias Metrics, Mitigation & Explainability

#### Pre-Training Bias Metrics (SageMaker Clarify Concepts)

| Metric | Abbreviation | What It Measures | Slide Ref |
| :--- | :--- | :--- | :--- |
| **Class Imbalance** | **CI** | Difference in sample counts between demographic facets (one facet has fewer training records) | (PDF1 p.226) |
| **Difference in Proportions of Labels** | **DPL** | Imbalance of positive outcomes between facet values | (PDF1 p.226) |
| **Kullback-Leibler Divergence** | **KL** | How much outcome distributions between facets diverge from one another | (PDF1 p.226) |
| **Jensen-Shannon Divergence** | **JS** | Symmetrized measure of divergence between facet outcome distributions | (PDF1 p.226) |
| **Lp-norm** | **LP** | $L_p$-norm difference between outcome distributions of facets | (PDF1 p.226) |
| **Total Variation Distance** | **TVD** | $L_1$-norm difference between outcome distributions of facets | (PDF1 p.226) |
| **Kolmogorov-Smirnov** | **KS** | Maximum divergence between outcome distributions of facets | (PDF1 p.226) |
| **Conditional Demographic Disparity** | **CDD** | Disparity of outcomes across facets **as a whole and within subgroups** | (PDF1 p.226) |

#### Mitigating Bias in ML & GenAI `[NEW MLA-C02]`
- **Data-Level Fixes:** Analyze training data for biases, **rebalance** or **synthesize balanced data**, and perform **counterfactual data augmentation** (Detect → Segment → Augment, e.g., modifying attributes in images) (PDF1 p.227).
- **Prompt & Inference-Level Mitigation (LLMs / Text-to-Image):**
  - **Disambiguation:** Require prompts to specify demographic attributes explicitly (e.g., **TIED** — Text-to-Image Disambiguation framework; **TAB** — Text-to-Image Ambiguity Benchmark) (PDF1 p.227).
  - **Few-Shot Learning & System Prompts:** Enforce diversity or balanced outputs via system instructions and few-shot examples (PDF1 p.227).
  - **Output Auditing:** Use image recognition/classifiers to detect demographic imbalances in generated outputs (PDF1 p.227).

#### Explainability: PDPs, Shapley Values & SHAP
- **Partial Dependence Plots (PDPs):** Visualize how varying one or a set of input feature values changes the predicted target response (plus value distributions per bucket) (PDF1 p.228).
- **Shapley Values & SHAP:** Game-theory-based attribution measuring each feature's marginal contribution to a prediction (impact of dropping features). **SHAP (Shapley Additive exPlanations)** approximates exact Shapley values efficiently at scale (used by SageMaker Clarify) (PDF1 p.229).
- **Asymmetric Shapley Values:** Specialized for **Time Series** forecasting—attributes the contribution of input features **at each time step** toward forecasted predictions (PDF1 p.229).

---

## Exam Decision Rules & Common Traps

### Exam Decision Rules (When to Choose X vs. Y)
1. **Data Lake (S3) vs. Data Warehouse (Redshift) vs. Lakehouse (Lake Formation):** Choose **S3 Data Lake** for mixed/unstructured raw data + ML + schema-on-read; choose **Redshift** for structured BI & complex SQL joins; choose **Lakehouse** when you need warehouse ACID/performance over open data lake storage (PDF1 p.30–32).
2. **Parquet/ORC vs. Avro vs. RecordIO/Protobuf:** Choose **Parquet/ORC** for analytical column scans in Athena/Spark (30–90% cost savings); choose **Avro** for streaming serialization & schema evolution; choose **RecordIO/Protobuf** for SageMaker built-in training algorithms (PDF1 p.41–42, 207, 250).
3. **S3 Intelligent-Tiering vs. Glacier vs. One Zone-IA:** Choose **Intelligent-Tiering** for unknown/unpredictable access patterns (zero retrieval fees); choose **Glacier Instant** for quarterly millisecond access, **Flexible** for hours, **Deep Archive** for 12–48h compliance; choose **One Zone-IA** *only* for recreable/secondary data (e.g., thumbnails) (PDF1 p.62–65, 69).
4. **S3 SSE-S3 vs. SSE-KMS vs. DSSE-KMS vs. SSE-C:** Choose **SSE-S3** for zero-admin default AES-256; **SSE-KMS** when CloudTrail key auditing or customer-controlled rotation/access is required; **DSSE-KMS** for dual-layer compliance; **SSE-C** when keys must stay outside AWS (HTTPS mandatory) (PDF1 p.78–83).
5. **EFS vs. FSx for Lustre vs. EBS:** Choose **EBS** for single-EC2, single-AZ block storage (or multi-attach `io1`/`io2`); **EFS** for multi-AZ shared POSIX Linux storage (e.g., SageMaker Domains); **FSx for Lustre** for **high-throughput HPC/ML training directly reading/writing S3** at sub-ms latency (PDF1 p.97, 101, 105, 205).
6. **Kinesis Data Streams vs. Data Firehose vs. MSK:** Choose **Firehose** for zero-ops serverless delivery + Parquet/ORC conversion to S3/Redshift/OpenSearch (no replay); **Kinesis Data Streams** for custom real-time consumers, strict per-key ordering, and **replay up to 365 days**; **MSK** for existing Apache Kafka workloads or custom broker configs (PDF1 p.113–114, 129, 136).
7. **Standard Kinesis Consumers vs. Enhanced Fan-Out:** Use **Enhanced Fan-Out** when **multiple (>1–2) consumers** read concurrently or **~70 ms latency** is required (each gets dedicated 2 MB/s/shard via HTTP/2) (PDF2 p.270–272).
8. **`[NEW MLA-C02]` OpenSearch Service vs. S3 Vectors vs. Aurora `pgvector`:** Choose **OpenSearch** for low-latency production RAG + **hybrid (semantic + keyword) search**; **S3 Vectors** for **90% lower cost / infrequent queries** tolerating 100 ms–1 s latency (or tiered with OpenSearch); **Aurora `pgvector`** for small/medium RAG with **mostly structured data and complex SQL filtering** (PDF1 p.577–580).
9. **`[NEW MLA-C02]` Standard vs. Hierarchical vs. Semantic Chunking:** Choose **Hierarchical** when you need precise child-chunk retrieval *and* rich parent-chunk context; choose **Semantic** when topic boundaries matter most and FM chunking cost is acceptable; choose **Standard (Default 300 tokens / Fixed-Size with overlap)** for fast, low-cost baselines (PDF1 p.584–586).
10. **SageMaker Feature Store Online vs. Offline:** Use **Online Store** for low-latency real-time inference (`GetRecord`); use **Offline Store (S3)** for batch training, Athena SQL queries, and **Point-in-Time (Time Travel)** historical lookups (PDF1 p.233; PDF2 p.33, 35).
11. **Glue ETL vs. Glue DataBrew vs. EMR Serverless vs. Athena:** Use **Glue DataBrew** for no-code visual cleaning & PII masking; **Glue ETL** (with Job Bookmarks) for serverless stateful batch/streaming ETL or `FindMatches ML`; **EMR / EMR Serverless** for heavy custom Hadoop/Spark/MLlib jobs; **Athena** for serverless ad-hoc SQL on S3 or Iceberg ACID/CTAS format conversion (never heavy ETL or BI dashboards) (PDF1 p.145, 243, 252, 254, 257; PDF2 p.221, 223).

### Common Exam Traps
- **Bucket Policies vs. Default Encryption:** Bucket policies are evaluated **before** SSE-S3 Default Encryption—a policy requiring explicit encryption headers will reject uploads without them (PDF1 p.87).
- **S3 Replication Chaining & Versioned Deletes:** Replication does **not** chain (A → B → C fails to copy A → C), does **not** replicate existing objects automatically (needs S3 Batch Replication), and does **not** replicate Version-ID deletes (PDF1 p.58).
- **S3 KMS Throttling:** High-concurrency S3 reads/writes using **SSE-KMS** can hit regional KMS `GenerateDataKey` / `Decrypt` API quotas (5,500–30,000 req/s) (PDF1 p.81).
- **Serverless OpenSearch Billing `[NEW MLA-C02]`:** OpenSearch Serverless **does NOT scale to zero**—unused instances continue incurring charges until deleted/shut down (PDF1 p.577).
- **S3 Vectors + OpenSearch Tiered Export Cost `[NEW MLA-C02]`:** Connecting S3 Vectors to OpenSearch **copies/exports** data into OpenSearch, meaning you pay for **both** if not carefully managed (PDF1 p.579).
- **Bedrock Guardrails vs. Training Integrity `[NEW MLA-C02]`:** Runtime **Bedrock Guardrails** do *not* replace pre-training dataset validation (checking JSONL schemas, contradictory prompt–completion pairs, duplicates, and PII removal) (PDF1 p.198–199).
- **EMR Serverless Lifecycle & Memory Overhead:** Must call `StopApplication` and `DeleteApplication` to stop billing, and size initial capacity **≥ 10% higher** than job requests for Spark overhead (PDF1 p.147–148).
- **Athena Billing:** You pay **$\$5$/TB** for **successful AND cancelled** queries (not failed queries or DDL). Small unpartitioned CSV/JSON files drastically inflate Athena cost and latency (PDF1 p.250, 253).
- **EBS Shrink & Multi-AZ:** EBS volumes are locked to a **single AZ** and can only be **increased** in size, never decreased (PDF1 p.93, 96).
- **MSK Partitions vs. Kinesis Shards:** In Kinesis you can split and merge shards; in **Kafka/MSK you can ONLY add partitions** to a topic (PDF1 p.136).
