# AWS Certified Machine Learning Engineer – Associate (`MLA-C02`) — Master Exam Summary & Cheat Sheets

> **Exam Snapshot:** `MLA-C02` (beta registration code `ME1-C02`) replaces `MLA-C01` (English retirement: Sep 28, 2026; Beta testing began Sep 29, 2026; GA Jan 14, 2027). Standard format: **~65 questions**, **130 minutes** (+30 min ESL accommodation if requested prior to scheduling), passing score **720 / 1000**.

---

## 1. Study Guides by Official Exam Domain

| Content Domain | Exam Weight | Study Guide | Key Focus & `[NEW MLA-C02]` Additions |
| --- | :---: | --- | --- |
| **Domain 1:** Data Preparation for ML and AI | **28%** | [Domain_1_Data_Preparation_28pct.md](file:///e:/Learning/AWS_MLA_C002/Study_Notes/Domain_1_Data_Preparation_28pct.md) | **Task 1.1–1.3:** S3 (storage classes, encryption, events, performance), EBS/EFS/FSx for Lustre, Kinesis/Firehose/Flink/MSK, EMR/Spark, Glue/DataBrew/Data Quality, Athena (CTAS, Iceberg, Workgroups, Federated), Feature Store, Ground Truth, Clarify pre-training bias/SHAP; **`[NEW]`** **OpenSearch vs. S3 Vectors vs. Aurora `pgvector`**, multimodal data, **RAG Chunking** (Standard/Hierarchical/Semantic), PII masking, **AI training-data integrity**. |
| **Domain 2:** ML Model and Foundation Model (FM) Development | **24%** | [Domain_2_Model_and_FM_Development_24pct.md](file:///e:/Learning/AWS_MLA_C002/Study_Notes/Domain_2_Model_and_FM_Development_24pct.md) | **Task 2.1–2.3:** Managed AI services (Comprehend, Rekognition, Textract, Transcribe, Polly, Translate, Lex, Quick), AWS AI hardware (`Inf1/Inf2`, `Trn1/Trn2`), Input modes (`FastFile`), all 18 SageMaker Built-in Algorithms, AMT/HPO (`Hyperband`/Bayesian), Autopilot, SMDDP/SMP/EFA/MiCS, MLflow & Model Registry; **`[NEW]`** Transformers & Self-Attention, LLM controls, **Prompt Engineering & Management**, **Fine-Tuning/LoRA**, **Continued Pre-Training**, **Catastrophic Forgetting**, **Model Distillation**, **ROUGE/BLEU/BERTScore**, **LLM-as-a-Judge**, **Bedrock Model Evaluations**. |
| **Domain 3:** Deployment and Orchestration of ML and AI Workflows | **24%** | [Domain_3_Deployment_and_Orchestration_24pct.md](file:///e:/Learning/AWS_MLA_C002/Study_Notes/Domain_3_Deployment_and_Orchestration_24pct.md) | **Task 3.1–3.3:** SageMaker Endpoints (Real-Time, Serverless, Async, Batch Transform, MME, Inference Components, Inference Pipelines), Production Variants, Shadow Tests vs. Deployment Guardrails, Inference Recommender, Docker/BYOC (`/opt/ml/...`), ECS/EKS/Batch, CloudFormation/CDK/SAM, SageMaker Pipelines & Projects, EventBridge/Step Functions/MWAA, CodePipeline/CodeBuild/CodeDeploy/CodeCommit/CodeConnections; **`[NEW]`** FM deployment optimization (`CountTokens`, Provisioned Throughput, Custom Model Import), **Multi-Agent Patterns**, **Bedrock AgentCore**, **MCP**, **LLMOps CI/CD** (incremental RAG sync, threshold regression tests). |
| **Domain 4:** Operating, Monitoring, and Securing ML and AI Solutions | **24%** | [Domain_4_Operations_Monitoring_Security_24pct.md](file:///e:/Learning/AWS_MLA_C002/Study_Notes/Domain_4_Operations_Monitoring_Security_24pct.md) | **Task 4.1–4.3:** Model Monitor (4 drift types + baseline/schedule), CloudWatch (Unified Agent, Logs Insights, Subscriptions vs. S3 export), X-Ray, CloudTrail, Config, QuickSight (SPICE + 13 visual types), Well-Architected ML Lens, Budgets/Cost Explorer/Trusted Advisor, IAM/KMS/Secrets Manager/Macie, Lake Formation Data Filters, VPC/SG/NACL/PrivateLink; **`[NEW]`** **AgentCore Evaluations & Failure Modes**, **AI Cost Drivers & Token Efficiency**, **Bedrock API Keys vs. IAM**, **Bedrock Guardrails**, **AgentCore Identity & Cedar Policies**. |

---

## 2. High-Yield Cross-Domain Decision Matrices

### A. Storage, Streaming & Vector Stores (Domain 1)

| Need / Workload | Best AWS Choice | Key Exam Specs / Distinctions |
| --- | --- | --- |
| High-throughput HPC / Distributed ML training directly on S3 | **Amazon FSx for Lustre** | Sub-ms latency, syncs directly with S3; use **EFS** for multi-AZ POSIX shared storage (e.g., SageMaker Domains); **EBS** is single-AZ block storage. |
| Large S3 datasets where training startup lags downloading files | **SageMaker `FastFile` mode** | Streams directly from S3 (replaces legacy `Pipe` mode; faster startup than `File` mode). |
| Zero-ops streaming delivery + Parquet/ORC conversion | **Amazon Data Firehose** | Serverless delivery to S3/Redshift/OpenSearch; **no replay**. |
| Custom streaming consumers, ordering per shard, replay | **Amazon Kinesis Data Streams** | Retention up to **365 days**; use **Enhanced Fan-Out** when `> 1–2` consumers or `~70 ms` latency needed. Use **MSK** for existing Apache Kafka clusters (can only *add* partitions, never split/merge). |
| Production low-latency RAG + hybrid (semantic + keyword) search `[NEW]` | **Amazon OpenSearch Service** | Supports k-NN + keyword hybrid search; note OpenSearch Serverless **does not scale to zero**. |
| Cost-optimized / massive / infrequent-query RAG vectors `[NEW]` | **Amazon S3 Vectors** | Up to **90% lower cost**, `100 ms–1 s` latency; can tier with OpenSearch (note: exporting copies data so you pay for both). |
| Small/medium RAG with mostly structured data + SQL joins `[NEW]` | **Amazon Aurora / RDS `pgvector`** | Best when metadata/relational SQL filtering dominates. |

### B. RAG Chunking Strategies in Amazon Bedrock `[NEW MLA-C02]` (Domain 1)

| Strategy | How It Works | Best For |
| --- | --- | --- |
| **Standard (Fixed-Size)** | Fixed token chunks (default ~300 tokens) with overlap | Fast, low-cost baseline across uniform docs |
| **Hierarchical** | Parent chunks (broad context) + child chunks (precise vector match) | Returning **small matched child chunks** while passing **rich parent context** to the FM |
| **Semantic** | Splits text by meaning/topic shifts using an FM | Complex docs where preserving topic boundaries justifies extra FM chunking cost |

### C. Top SageMaker Built-in Algorithms Cheat Sheet (Domain 2)

| Problem | Algorithm | Input Format / Key Rule | Hardware Note |
| --- | --- | --- | --- |
| Tabular Classification / Regression | **XGBoost / LightGBM** | XGBoost: CSV, libsvm, RecordIO, Parquet; LightGBM: **txt/CSV only** | **Memory-bound (`M5`)**, *not* `C5` |
| Linear Classification / Regression | **Linear Learner** | **`Float32` RecordIO-protobuf** or CSV (label col 1); auto-normalizes | Multi-GPU does **not** help |
| Time-Series Forecasting | **DeepAR** | **JSON Lines** (`start`, `target`, `dynamic_feat`, `cat`); prediction len `<= 400` | **CPU-only for inference** |
| Time-Series Anomaly Detection | **Random Cut Forest (RCF)** | RecordIO-protobuf or CSV | **CPU only** (no GPU) |
| Anomalous IP / Login Detection | **IP Insights** | **CSV only (`Entity, IP`)**; `num_entity_vectors = 2x` unique entities | GPU recommended |
| Sparse Pairwise Interactions | **Factorization Machines** | **`Float32` RecordIO-protobuf** (CSV impractical) | **CPU recommended** (GPU fails on sparse data) |
| Text Classification / Word Embeddings | **BlazingText** | `__label__<label>` (supervised) or plain text (Word2vec, words only) | `C5` (`< 2GB`) or single GPU |
| Vision (Box / Label / Pixel Mask) | **Object Detection / Image Clf / Semantic Seg** | Bounding boxes / whole-image labels / pixel-level JPG+PNG masks | GPU training; CPU or GPU inference |
| Clustering / Dim Reduction / Topics | **K-Means / PCA / LDA / NTM** | RecordIO-protobuf or CSV | **K-Means:** 1 GPU max (`CPU` preferred); **LDA:** single CPU |

### D. Customizing Foundation Models in Amazon Bedrock `[NEW MLA-C02]` (Domain 2)

| Approach | Training Data Needed | Base Weights Changed? | When to Choose |
| --- | --- | --- | --- |
| **Prompt Engineering / Prompt Management** | None (instructions + few-shot) | **No** | First choice; fast iteration, output formatting, CoT reasoning, zero training cost |
| **RAG (Bedrock Knowledge Bases)** | External docs in vector DB | **No** | Grounding in up-to-date, proprietary, citable facts without retraining |
| **Fine-Tuning & LoRA (PEFT)** | Labeled `prompt`–`completion` JSONL pairs | **Yes** (**LoRA** freezes base weights & trains low-rank matrices in attention layers) | Teaching specific style, tone, classification, or saving prompt tokens long-term |
| **Continued Pre-Training** | **Unlabeled** domain corpus (`{"input": "..."}`) | **Yes** | Adapting FM to dense proprietary jargon/docs; watch for **Catastrophic Forgetting** |
| **Model Distillation** | Production prompts → Teacher generates synthetic data | Trains a **new smaller Student FM** | Cutting inference latency & cost while preserving task quality |

### E. SageMaker Inference Endpoints & Rollout Safeguards (Domain 3)

| Inference Option | Latency / Payload / Idle Behavior | Best Use Case |
| --- | --- | --- |
| **Real-Time Inference** | Milliseconds; persistent instances (Multi-AZ requires **`InitialInstanceCount > 1`** in `>= 2` AZ subnets) | Interactive, steady low-latency APIs |
| **Serverless Inference** | Scales to zero (saves idle cost); has **cold starts** | Spiky, intermittent traffic tolerating cold starts |
| **Asynchronous Inference** | Payloads up to **1 GB**, long processing, scales to zero + SNS notifications | Heavy media/batch-like single requests queued near-real-time |
| **Batch Transform** | Offline scoring of S3 datasets; no persistent endpoint | Scheduled bulk inference over S3 |
| **Inference Pipelines** | 2–15 sequential containers on one endpoint (e.g., Spark/sklearn preproc + model) | Coupled preprocessing + prediction |
| **Multi-Model / Inference Components** | Share endpoint containers (MME) or scale individual models independently (Inference Components) | Hosting many models cost-effectively |

- **Safe Rollout:** Use **Shadow Tests** to compare a new model on live traffic *without* returning its predictions to users (manual promotion); use **Deployment Guardrails (Blue/Green Canary or Linear)** for gradual live traffic shifting with **CloudWatch auto-rollback**.
- **Orchestration:** **SageMaker Pipelines / Projects** (ML-native DAGs + Model Registry), **Step Functions** (visual state machines up to **1 year**), **MWAA** (Apache Airflow Python DAGs in VPC/Fargate), **EventBridge** (event-driven rules + Schema Registry), **AWS CodeCommit** *(restored to GA Nov 2025)* / **CodeConnections** (GitHub/GitLab/Bitbucket).

### F. Monitoring, Cost Optimization & Security (Domain 4)

| Area | Exam Rule / Service Choice |
| --- | --- |
| **Drift Monitoring** | **Model Monitor** tracks 4 types: Data Quality (Deequ), Model Quality (requires ground-truth Merge Job), Bias Drift (Clarify), Feature Attribution Drift (SHAP). *Note:* Slides flag Model Monitor/Clarify/A2I as **maintenance mode**, recommending **MLflow + Evidently AI + CloudWatch + QuickSight** for modern stacks. |
| **CloudWatch vs. CloudTrail vs. Config** | Metrics/logs/RAM (via **Unified Agent**) & real-time log Subscriptions → **CloudWatch**; *who* made API calls (enable **Data Events** explicitly for S3 objects; 90-day default retention) → **CloudTrail**; resource config history + compliance rules + **SSM Remediation** (does *not* block calls) → **Config**. |
| **GenAI Cost Drivers & Token Efficiency `[NEW]`** | Call free **`CountTokens`** API first; use **Intelligent Prompt Routing**, prompt caching/compression, context pruning, `max_tokens` limits; fine-tuned Bedrock models require **Provisioned Throughput** (pass provisioned ARN as `modelId`). |
| **Bedrock Auth & Guardrails `[NEW]`** | **IAM Roles / STS** for production AWS workloads; **Bedrock API Keys** (short-term max 12h; long-term dev only) for quick developer experiments. Use **Bedrock Guardrails** for runtime PII masking, content/topic/word filtering, prompt attack defense, and **Contextual Grounding Checks**. |
| **AgentCore Security & Policy `[NEW]`** | **AgentCore Identity** manages agent OAuth/tool credentials; **AgentCore Policies** (in **Cedar**) evaluate **outside agent code** via Gateways, **deny by default**, and support **Log-only mode** (safe testing) vs. **Enforce mode**. |
| **VPC & SageMaker Isolation** | **Gateway Endpoints** = S3 & DynamoDB only; **Interface Endpoints (PrivateLink)** = most AWS services via ENI. **Trap:** Enabling **SageMaker Network Isolation** blocks *all* container network access, **including S3**. |

---

## 3. Outdated & Out-of-Scope Services Filter (Eliminate as Exam Distractors)

- **Excluded / Out-of-Scope in `MLA-C02`:**
  - **Amazon Fraud Detector** *(deprecated for new customers Nov 7, 2025; out-of-scope)*
  - **Amazon Kendra** *(out-of-scope; RAG uses Bedrock Knowledge Bases)*
  - **Amazon Forecast**, **Amazon Personalize** *(out-of-scope / deprioritized)*
  - **AWS Clean Rooms**, **Amazon DataZone**, **Amazon FinSpace**, **Amazon AppFlow**, **Amazon MQ**, **Amazon SWF**, **AWS App Runner**, **Elastic Beanstalk**, **Amazon Lightsail**, **AWS Outposts**, **ROSA**, **AWS Shield**, **AWS Data Exchange**
- **Replaced / Maintenance-Mode Features to Watch:**
  - **Classic Bedrock Agents** → deprecated for new customers; migrate/build with **Amazon Bedrock AgentCore** (`agentcore create --type import`).
  - **Studio Classic Data Wrangler UI** → capabilities merged into **Amazon SageMaker Canvas**.
  - **SageMaker Training Compiler & SageMaker Debugger** → no longer maintained / maintenance mode (use **MLflow**, **TensorBoard**, **CloudWatch**).
  - **NOT Outdated:** **AWS CodeCommit** was **restored to General Availability in Nov 2025** and remains valid alongside **AWS CodeConnections**.
