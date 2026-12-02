# Domain 4: Operating, Monitoring, and Securing ML and AI Solutions (24%)

**Exam:** AWS Certified Machine Learning Engineer – Associate (`MLA-C02`)  
**Domain Weighting:** 24% of scored exam content  
**Source Coverage:** Grounded strictly in `d4_slides.txt` (`PDF1 p.546-876`, `PDF2 p.82-118`)

---

## Domain Overview & Key `MLA-C02` Shifts

Domain 4 tests your ability to keep traditional ML pipelines, Foundation Model (FM) applications, and autonomous AI agents **observable, cost-efficient, compliant, and secure** in production.

### Key `MLA-C02` Exam Shifts
1. **Maintenance Mode vs. Modern AWS Monitoring & Responsible AI Stack:**
   - **SageMaker Model Monitor, SageMaker Clarify, Amazon A2I, and SageMaker Role Manager are now in maintenance mode** (no new features planned) `(PDF1 p.676, p.872)`.
   - For **traditional ML**, AWS now recommends **MLflow Apps + Evidently AI** reference solutions, **Amazon CloudWatch**, and **Amazon QuickSight** `(PDF1 p.676, p.678, p.872)`. However, you must still know **SageMaker Model Monitor** (4 drift types, Deequ baselines, ground truth merge jobs) and **SageMaker Clarify** (SHAP, bias detection) because their concepts remain tested `(PDF2 p.84-87, p.104-118)`.
   - For **Generative AI**, Responsible AI splits into **Evaluation** (`Amazon Bedrock Model Evaluations`) and **Runtime Safeguards** (`Amazon Bedrock Guardrails`) `(PDF1 p.873)`.
2. **`[NEW MLA-C02]` Agentic & GenAI Observability (AgentCore Evaluations):** Evaluating agent task performance, built-in and custom LLM-as-a-judge evaluators, CloudWatch AgentCore Observability Insights, and recovering from coordination, streaming, and tool failure modes `(PDF1 p.618-622)`.
3. **`[NEW MLA-C02]` GenAI & Token Cost Optimization:** Understanding AI-specific cost drivers (FM tokens, embeddings, vector stores, agent call multipliers), `CountTokens` pre-flight estimation, CloudWatch `InputTokenCount`/`outputTokenCount`/`TTFT`, prompt compression, and Bedrock Provisioned Throughput `(PDF1 p.661-665, p.671)`.
4. **`[NEW MLA-C02]` GenAI & Agent Security:** Bedrock API endpoints and IAM permissions, Bedrock API Keys vs. IAM roles, Bedrock Guardrails (content/topic/word/PII filtering + contextual grounding), AgentCore Identity, and AgentCore Cedar Policy Enforcement `(PDF1 p.548-551, p.588, p.615-617)`.

---

## Task Statement 4.1: Monitor Data, Models, Agents, and Operational Infrastructure

### 1. Baselines, Drift Detection & SageMaker Model Monitor

#### Baselines & Drift Concepts `(PDF1 p.674-675)`
- **Baseline:** Captures expected reference behavior so production telemetry can be compared against it `(PDF1 p.674)`:
  - **Data baseline:** Feature distributions, ranges, missing-value rates, categorical proportions, means, and standard deviations `(PDF1 p.674)`.
  - **Performance baseline:** Accuracy, precision, recall, F1, AUC, RMSE, MAE — selected to fit the workload `(PDF1 p.674)`.
- **Data Drift vs. Model Quality Drift `(PDF1 p.674)`:**
  - **Data drift:** Production input distributions shift away from training/reference data. **Important:** Data drift does *not* automatically prove accuracy dropped, but it warns that the model is seeing unfamiliar inputs `(PDF1 p.674)`.
  - **Model quality drift:** Prediction quality degrades over time. Measuring it often requires **delayed real-world ground-truth labels** or feedback `(PDF1 p.674, p.677)`.
- **Drift Detection Loop `(PDF1 p.675)`:** Establish baseline from training/reference data → compute current statistics on production inference data → compare to baseline via statistical tests/metrics/thresholds → alert team if threshold exceeded → investigate & respond (inspect upstream data, retrain & revalidate, adjust preprocessing, replace model, or roll back) `(PDF1 p.675)`.

#### SageMaker Model Monitor (`PDF2 p.103-118`, `PDF1 p.676`)
- **Deployment Modes:** Continuous monitoring with a **real-time endpoint**, continuous monitoring with a **batch transform**, or **on-schedule monitoring** `(PDF2 p.106)`. Supports prebuilt and custom monitoring capabilities `(PDF2 p.107)`.
- **Maintenance Mode Caveat `(PDF1 p.676)`:** SageMaker Model Monitor is in **maintenance mode** (no new features planned); AWS advises against building *new* monitoring on Model Monitor and instead publishes open-source reference solutions using **MLflow Apps and Evidently AI** alongside **CloudWatch** and **QuickSight** `(PDF1 p.676)`.

| Model Monitor Type | What It Detects | Underlying Tool / Requirement | Key Metrics & Workflow Details |
| :--- | :--- | :--- | :--- |
| **Data Quality** `(PDF2 p.107-112)` | Drift in input data quality (missing/malformed features, unexpected ranges/categories, distribution shifts) | **Deequ** (used by baseline job) + Data Capture `(PDF2 p.110)` | 1. Enable data capture (real-time or batch)<br>2. Create baseline with Deequ<br>3. Schedule monitoring job<br>4. View metrics & integrate with CloudWatch `(PDF2 p.110-112)` |
| **Model Quality** `(PDF2 p.107, p.113-118)` | Drift in prediction performance over time | **Merge Job** + **Ingested Ground Truth labels** `(PDF2 p.114, p.117)` | **Regression:** MAE, MSE, RMSE<br>**Binary:** Confusion matrix, Recall, Precision, Accuracy<br>**Multiclass:** Confusion matrix, Weighted Recall, Weighted Precision, Accuracy `(PDF2 p.115)` |
| **Model Bias (Bias Drift)** `(PDF2 p.87, p.105, p.107)` | Bias drift in model predictions | **SageMaker Clarify** integrated with Model Monitor `(PDF2 p.87)` | Tracks and notifies users of fairness/bias changes in deployed model behavior `(PDF2 p.87, p.107)` |
| **Model Explainability (Feature Attribution Drift)** `(PDF2 p.86, p.105, p.107)` | Drift in feature importance / attributions over time | **SageMaker Clarify** using **SHAP** `(PDF2 p.86)` | Monitors shifts in how much each feature contributes to predictions `(PDF2 p.86, p.107)` |

#### Production ML Monitoring Architecture & 4 Monitoring Pillars `(PDF1 p.677-678)`
No universal metric or drift threshold proves every model is healthy; monitoring is workload-specific `(PDF1 p.677)`. Monitor across four pillars:
1. **Infrastructure:** Endpoint invocations & traffic, latency, errors & failures, CPU/GPU/memory utilization, capacity & throttling, resource saturation `(PDF1 p.677)`.
2. **Input Data:** Missing/malformed features, unexpected ranges/categories, input distribution shifts, data drift vs. baseline `(PDF1 p.677)`.
3. **Model Quality:** Prediction/output distributions; accuracy, precision, recall, F1, RMSE when delayed ground truth arrives `(PDF1 p.677)`.
4. **Response:** Dashboards & alerts → investigate upstream data/infrastructure → retrain & revalidate, deploy another model version, or roll back `(PDF1 p.677)`.

**Modern Production Architecture Flow `(PDF1 p.678)`:**  
`Application` → `SageMaker AI Endpoint` → `Predictions` (same telemetry powers **A/B tests** & **shadow-mode** candidate evaluation)  
- **Infrastructure telemetry** → **Amazon CloudWatch** (invocations, latency, errors, CPU/GPU/memory, throttling) `(PDF1 p.678)`.
- **Captured input/output data** → **MLflow + Evidently AI reference solutions** (statistical & model-quality analysis; MLflow retains experiment/model context for root-cause analysis) `(PDF1 p.676, p.678)`.
- **Dashboards & Alarms** → CloudWatch alarms & anomaly detection, custom metrics, MLflow & QuickSight dashboards `(PDF1 p.678)`.

---

### 2. AWS Monitoring, Tracing & Auditing

#### Amazon CloudWatch `(PDF1 p.661-662, p.668, p.763, p.798-815)`
- **Metrics `(PDF1 p.798)`:** Belong to **namespaces**, have timestamps, and up to **30 dimensions** per metric (e.g., instance ID, environment). Supports Custom Metrics (e.g., EC2 RAM, which is *not* collected out of the box) `(PDF1 p.798, p.810)`.
  - **Bedrock / GenAI Metrics `(PDF1 p.661-662)`:** `InputTokenCount`, `outputTokenCount`, **TTFT (Time to First Token)** in streaming, request count/time, model latency, invocation count, throttles, server errors, client errors `(PDF1 p.661-662)`.
  - **SageMaker Metrics `(PDF1 p.668, p.763)`:** Endpoints (invocations, latency, node CPU/memory); Serverless Inference (`ModelSetupTime`, `Invocations`, `MemoryUtilization`) `(PDF1 p.668, p.763)`.
- **CloudWatch Metric Streams `(PDF1 p.799)`:** Continually streams metrics in **near-real-time** with low latency (with optional subset filtering) to **Kinesis Data Firehose** (→ S3, Redshift, OpenSearch, Athena) or 3rd-party providers (Datadog, Dynatrace, New Relic, Splunk, Sumo Logic) `(PDF1 p.799)`.
- **CloudWatch Logs `(PDF1 p.800-807)`:**
  - Organized into **Log Groups** (application) and **Log Streams** (instances/containers/files); retention policies from **1 day to 10 years or never expire**; encrypted by default (supports KMS CMK) `(PDF1 p.800)`.
  - **Sources `(PDF1 p.801)`:** SDK, Logs Agent, Unified Agent, Elastic Beanstalk, ECS, Lambda, VPC Flow Logs, API Gateway, CloudTrail (filtered), Route53 DNS queries.
  - **CloudWatch Logs Insights `(PDF1 p.803)`:** Purpose-built query language; auto-discovers fields from AWS services and JSON logs; queries multiple Log Groups across accounts; results can be added to dashboards. **Not a real-time engine** `(PDF1 p.803)`.
  - **S3 Export vs. Logs Subscriptions `(PDF1 p.804-807)`:**
    - `CreateExportTask` to S3 can take **up to 12 hours** (batch export, *not* real-time) `(PDF1 p.804)`.
    - **Logs Subscriptions** deliver **real-time / near-real-time** log events (filtered via Subscription Filter) to **Kinesis Data Streams, Kinesis Data Firehose, Lambda, or OpenSearch** `(PDF1 p.805)`. Supports cross-account / multi-region log aggregation via a Destination Access Policy + cross-account IAM Role `(PDF1 p.806-807)`.
- **CloudWatch Logs Agent vs. CloudWatch Unified Agent `(PDF1 p.808-810)`:**
  - EC2 sends *no* logs to CloudWatch by default `(PDF1 p.808)`. Out-of-the-box EC2 metrics cover high-level disk, CPU, and network only `(PDF1 p.810)`.
  - **Old Logs Agent:** Sends logs to CloudWatch Logs only `(PDF1 p.809)`.
  - **Unified Agent:** Collects **both logs and system-level metrics** (CPU active/guest/idle/system/user/steal, Disk free/used/total & IO, **RAM** free/inactive/used/total/cached, Netstat TCP/UDP, Processes, Swap Space) and supports **centralized configuration via SSM Parameter Store** `(PDF1 p.809-810)`.
- **CloudWatch Alarms `(PDF1 p.811-815)`:**
  - States: `OK`, `INSUFFICIENT_DATA`, `ALARM`. High-resolution custom metric periods: **10 sec, 30 sec, or multiples of 60 sec** `(PDF1 p.811)`.
  - **Targets:** Stop/Terminate/Reboot/Recover EC2 instance, EC2 Auto Scaling, or Amazon SNS `(PDF1 p.812)`.
  - **Composite Alarms:** Combine multiple single-metric alarms using **AND / OR** logic to reduce "alarm noise" `(PDF1 p.813)`.
  - **EC2 Instance Recovery:** Triggered by `StatusCheckFailed_System` (underlying hardware); keeps the same private/public/Elastic IP, metadata, and placement group `(PDF1 p.814)`.
  - Can trigger alarms from **Logs Metric Filters**; test alarms using `aws cloudwatch set-alarm-state` `(PDF1 p.815)`.

#### AWS X-Ray `(PDF1 p.816-823)`
- **Purpose:** End-to-end **distributed tracing** and visual **service map** for microservices to find latency bottlenecks, errors/exceptions, throttling, SLA violations, and impacted users `(PDF1 p.817-818, p.822)`.
- **Compatibility:** Lambda, Elastic Beanstalk, ECS, ELB, API Gateway, EC2, or any on-premises application server `(PDF1 p.819)`.
- **Architecture:** Requests generate **traces** composed of **segments** (and **subsegments**) plus **annotations** for metadata. Can trace every request or sample by percentage / rate per minute `(PDF1 p.820)`.
- **Setup & Security:** Import AWS X-Ray SDK (Java, Python, Go, Node.js, .NET) to capture AWS SDK calls, HTTP/HTTPS, DBs (MySQL, PostgreSQL, DynamoDB), and queues (SQS) `(PDF1 p.821)`. Run the **X-Ray Daemon** (UDP interceptor batching every 1 sec; managed automatically by Lambda/AWS services) with IAM write permissions (`AWSX-RayWriteOnlyAccess` + **Active Tracing** on Lambda) `(PDF1 p.821, p.823)`. Secured with IAM (auth) and KMS (encryption at rest) `(PDF1 p.820)`.

#### AWS CloudTrail `(PDF1 p.763, p.851-855)`
- **Purpose:** Account governance, compliance, and auditing of **all API calls / events** (Console, SDK, CLI, AWS Services). **Enabled by default** across **All Regions** (or single region); logs can go to CloudWatch Logs or S3 `(PDF1 p.851)`. *Rule of thumb: If a resource is deleted in AWS, check CloudTrail first* `(PDF1 p.851)`.
- **Event Categories `(PDF1 p.853-854)`:**
  - **Management Events:** Control-plane operations (e.g., `AttachRolePolicy`, `CreateSubnet`, `CreateTrail`). **Logged by default**; can separate Read vs. Write events `(PDF1 p.853)`.
  - **Data Events:** High-volume data-plane operations (**NOT logged by default**): S3 object-level (`GetObject`, `DeleteObject`, `PutObject`) and Lambda `Invoke` API; can separate Read vs. Write `(PDF1 p.853)`.
  - **CloudTrail Insights Events:** Baselines normal management events and continuously analyzes write events to flag unusual activity (inaccurate provisioning, hitting service limits, bursts of IAM actions, gaps in periodic maintenance). Outputs to CloudTrail console, S3, and **EventBridge** `(PDF1 p.854)`.
- **Retention `(PDF1 p.855)`:** Stored for **90 days** in CloudTrail; for long-term retention, deliver to **S3** and query with **Athena** `(PDF1 p.855)`.

#### AWS Config `(PDF1 p.856-860)`
- **Purpose:** Records **resource configurations, compliance status, and change timelines** over time (e.g., unrestricted SSH in SGs, public S3 buckets, ALB config history) `(PDF1 p.856, p.858)`. **Per-region service** (aggregatable across regions/accounts); can store config history in S3 for Athena analysis `(PDF1 p.856)`.
- **Config Rules `(PDF1 p.857)`:** Over **75 AWS-managed rules** plus **custom rules defined in AWS Lambda**. Triggered on configuration changes and/or at regular intervals. **Does NOT prevent actions (no deny)** `(PDF1 p.857)`. Pricing: no free tier; `$0.003` per configuration item recorded/region + `$0.001` per rule evaluation/region `(PDF1 p.857)`.
- **Remediation & Notifications `(PDF1 p.859-860)`:**
  - **Auto-Remediation:** Uses **SSM Automation Documents** (AWS-managed or custom calling Lambda) with configurable **Remediation Retries** `(PDF1 p.859)`.
  - **Notifications:** Use **EventBridge** for `NON_COMPLIANT` event routing (to Lambda, SNS, SQS) or **SNS** for all config/compliance changes `(PDF1 p.860)`.

#### CloudWatch vs. CloudTrail vs. AWS Config `(PDF1 p.861-862)`

| Service | Primary Role | Scope / Retention | ELB Example `(PDF1 p.862)` |
| :--- | :--- | :--- | :--- |
| **Amazon CloudWatch** | Performance monitoring (metrics, logs), dashboards, alerting | Metrics, Logs (1 day–10 yrs / never), Alarms | Monitor incoming connections, % error codes over time, performance dashboard |
| **AWS CloudTrail** | API call & user/service activity auditing | Global service; 90 days in console (S3 + Athena for longer) | Track *who* made API changes to the Load Balancer |
| **AWS Config** | Configuration history & compliance evaluation over time | Per-region (aggregatable); timeline + Config Rules | Track SG rules, config history, and verify SSL cert is always attached |

---

### 3. Visualization & BI: Amazon QuickSight `(PDF1 p.824-850)`

- **Overview:** Serverless business analytics and interactive dashboarding `(PDF1 p.825)`.
- **Data Sources `(PDF1 p.826, p.828, p.832)`:** Redshift, Aurora/RDS, Athena, EC2 DBs, S3/on-prem files (Excel, CSV, TSV, log formats), AWS IoT Analytics, Salesforce, any JDBC/ODBC source. Supports limited ETL data prep — **anti-pattern for heavy ETL (use AWS Glue instead)** `(PDF1 p.826, p.832)`.
- **SPICE Engine `(PDF1 p.827, p.835)`:** **S**uper-fast, **P**arallel, **I**n-memory **C**alculation **E**ngine using columnar storage, in-memory execution, and machine code generation. Includes **10 GB per user**; extra SPICE capacity costs `$0.25/GB/month` (Standard) or `$0.38/GB/month` (Enterprise) `(PDF1 p.827, p.835)`.
- **Advanced Capabilities:**
  - **ML Insights `(PDF1 p.829)`:** Anomaly detection, forecasting, auto-narratives.
  - **QuickSight Q `(PDF1 p.830)`:** NLP-powered Q&A on business data (requires setting up datasets as topics with NLP-friendly fields and date handling).
  - **Paginated Reports `(PDF1 p.831-832)`:** Multi-page printable reports built on dashboards (removed the old "no canned reports" anti-pattern).
- **Security & Editions `(PDF1 p.833-835)`:** MFA, SAML SSO, IAM or email users; VPC connectivity (add QuickSight IP range to DB SGs, or private VPC via ENI / Direct Connect); **Row-Level Security (RLS)**; **Column-Level Security (CLS) and Active Directory integration require Enterprise Edition** `(PDF1 p.833-835)`. Pricing: Standard `$9/user/mo` annual (`$12` monthly); Enterprise `$18` annual (`$24` monthly); Enterprise + Q `$28` annual (`$34` monthly) `(PDF1 p.835)`.

#### QuickSight Visual Types Cheat Sheet `(PDF1 p.837-850)`

| Visual Type | Best Used For | Slide Reference |
| :--- | :--- | :--- |
| **AutoGraph** | Automatic visual selection based on selected fields | `(PDF1 p.837)` |
| **Bar Chart** | Comparison and distribution (histograms) | `(PDF1 p.837, p.839)` |
| **Line Graph / Chart** | Changes / trends over time | `(PDF1 p.837, p.840)` |
| **Scatter Plot** | Correlation between two variables | `(PDF1 p.837, p.841)` |
| **Heat Map** | Correlation across two dimensions via color intensity | `(PDF1 p.837, p.842)` |
| **Pie Chart** | Aggregation / part-to-whole shares | `(PDF1 p.837, p.843)` |
| **Donut Chart** | Percentage of total amount | `(PDF1 p.838, p.844)` |
| **Gauge Chart** | Compare values in a single measure against a scale/range | `(PDF1 p.838, p.845)` |
| **Tree Map** | Hierarchical aggregation | `(PDF1 p.837, p.846)` |
| **Pivot Table** | Tabular data summarization | `(PDF1 p.837, p.847)` |
| **KPI** | Compare a key value directly to its target value | `(PDF1 p.838, p.848)` |
| **Geospatial Chart** | Geographic / map visualizations | `(PDF1 p.838, p.849)` |
| **Word Cloud** | Word or phrase frequency | `(PDF1 p.838, p.850)` |

---

### 4. `[NEW MLA-C02]` Agent & FM Observability: AgentCore Evaluations `(PDF1 p.618-622)`

- **Purpose & Integrations `(PDF1 p.618)`:** Assesses how well an AI agent performs tasks, handles edge cases, and maintains consistency. Integrates with **Strands, LangGraph, OpenTelemetry, and OpenInference** `(PDF1 p.618)`.
- **CloudWatch Visualization `(PDF1 p.618-619)`:** Results visualize in **CloudWatch AgentCore Observability Insights**, with standard CloudWatch alerts and alarms `(PDF1 p.618)`.
- **Cross-Region Inference `(PDF1 p.618)`:** Automatically selects the optimal region for processing; data remains resident to the originating region while transmitted and processed **encrypted** in other regions `(PDF1 p.618)`.
- **Built-In Evaluations (Prompt Templates) `(PDF1 p.620)`:**
  - *Quality & Task:* **Correctness**, **Helpfulness** (user standpoint), **Conciseness**, **Instruction following**, **Faithfulness** (supported by context/sources), **Response relevance**, **Coherence**, **Refusal** (evasiveness), **Goal success rate**, **Tool selection and parameter accuracy** `(PDF1 p.620)`.
  - *Safety:* **Harmfulness**, **Stereotyping** `(PDF1 p.620)`.
  - Scope can be limited via specified **filters and sampling rates** `(PDF1 p.620)`.
- **Custom Evaluators `(PDF1 p.621)`:**
  - Specify and configure an **LLM-as-a-judge model** and define its prompt (optionally starting from a built-in template).
  - Define **scales** mapping numeric result ranges to labels.
  - Define **evaluation level**: **Session**, **Trace**, or **Tool call** `(PDF1 p.621)`.

#### Handling AgentCore Failure Modes `(PDF1 p.622)`

| Failure Mode | Symptom | Mitigation / Recovery Pattern `(PDF1 p.622)` |
| :--- | :--- | :--- |
| **Coordination Failures** | Multi-agent workflows stall or lose state mid-handoff | Checkpoint state in **AgentCore Memory**; time out & retry **idempotent** handoffs; supervisor agent detects stalled workers |
| **Truncated Streaming** | Streamed responses cut off mid-generation | Check **stop reason** to detect truncation; buffer events & resume from last chunk; fall back to non-streaming retry |
| **Tool Failures** | Gateway tool calls error out or time out | Return **structured errors** the LLM can act on; retry with **exponential backoff**; circuit breakers & fallback tools |

*Exam Golden Rule:* Trace every step (CloudWatch / OpenTelemetry), alarm on error rates, and keep tools **idempotent** so retries are always safe `(PDF1 p.622)`.

---

### 5. Responsible AI, Governance & MLOps Frameworks

- **8 Core Dimensions of Responsible AI `(PDF1 p.871)`:** Fairness, Explainability, Privacy and Security, Safety, Controllability, Veracity and Robustness, Governance, Transparency.
- **Responsible AI for Traditional ML `(PDF1 p.872)`:**
  - *Pipeline:* Bias & fairness metrics → **SHAP** (individual/aggregate feature attribution) → **SageMaker AI MLflow** (experiment/model metrics & artifact tracking for reproducibility and auditability) → **Human review** (workflow pattern for high-risk/uncertain predictions, not tied to one service) → **Production monitoring** (CloudWatch, QuickSight, AWS-published solutions) `(PDF1 p.872)`.
  - *Maintenance Mode Reminder:* SageMaker Clarify, Model Monitor, A2I, and Role Manager are in maintenance mode `(PDF1 p.872)`.
- **Responsible AI for Generative AI `(PDF1 p.873)`:**
  - **Evaluation (Offline / Pre- & Post-Deploy Measure):** **Amazon Bedrock Model Evaluations** (automated metrics, human evaluation, or LLM-as-a-judge) measuring correctness, relevance, safety, and bias `(PDF1 p.873)`.
  - **Runtime Safeguards (Online Enforcement):** **Amazon Bedrock Guardrails** inspecting prompts and responses `(PDF1 p.873)`.
  - *Key Exam Principle:* **"Evaluation measures behavior. Guardrails enforce runtime policy. Responsible AI needs both — one does not replace the other."** Use **Amazon Macie** to discover sensitive data in S3 `(PDF1 p.873)`.
- **Amazon SageMaker Clarify `(PDF2 p.82-87)`:**
  - **Bias Detection `(PDF2 p.85)`:** Script-free pre-training and post-training bias analysis with visual reports; integrates with **SageMaker Data Wrangler** for class balancing (**Random Undersampling**, **Random Oversampling**, **SMOTE**).
  - **Explainability `(PDF2 p.86)`:** **SHAP** global and local explanations, aggregated feature importance charts, SageMaker Experiments integration.
  - **Transparency & Compliance `(PDF2 p.87)`:** Regulatory reports (healthcare, finance, insurance), alignment with **ISO 42001**, Foundation Model evaluation (accuracy, robustness, toxicity, human evaluation), and deployed monitoring via Model Monitor `(PDF2 p.87)`.
- **AWS Well-Architected Machine Learning (ML) Lens `(PDF1 p.874)`:** A custom lens (JSON file) in the **AWS Well-Architected Tool** that walks teams through an ML architecture assessment and recommends best practices `(PDF1 p.874)`.
- **MLOps Workload Orchestrator `(PDF1 p.875-876)`:** AWS Solutions Library **CloudFormation template** providing **12 pre-built pipelines** (training with SageMaker + HPO or Autopilot, BYOM real-time/batch inference, custom Docker/ECR algorithm pipeline, and Model Monitor pipelines for data quality, model quality, bias, and explainability) `(PDF1 p.875)`.

---

## Task Statement 4.2: Optimize and Manage ML and AI Solutions

### 1. Compute, Training & Inference Optimization `(PDF1 p.658-670, p.673)`

- **Instance Selection `(PDF1 p.658)`:** Deep learning training benefits from pricey GPU instances (`P3`, `g4dn`); inference is typically less demanding and can often run on compute instances (`C5`) `(PDF1 p.658)`.
- **Managed Spot Training `(PDF1 p.659)`:** Runs SageMaker training on EC2 Spot instances for **up to 90% savings** over On-Demand. Because Spot instances can be interrupted, **save checkpoints to S3** so training resumes cleanly (note: waiting for Spot availability can increase total training duration) `(PDF1 p.659)`.
- **Automatic Scaling & Multi-AZ HA `(PDF1 p.660, p.670)`:**
  - Configure scaling policy (target metrics, min/max capacity, cooldown periods) backed by CloudWatch; **always load test** your configuration before production `(PDF1 p.660)`.
  - For High Availability, SageMaker distributes across AZs **only if you deploy >1 instance** and configure a VPC with **at least two subnets in different AZs** `(PDF1 p.670)`.
- **Inference Deployment Options `(PDF1 p.666-669, p.673)`:**
  - Deployment tooling: **SageMaker JumpStart** (pre-trained models), **`ModelBuilder`** (SageMaker Python SDK), **AWS CloudFormation** (`AWS::SageMaker::Model` for repeatable IaC) `(PDF1 p.666)`.
  - **Real-time Inference:** Interactive, low-latency workloads `(PDF1 p.667)`.
  - **Serverless Inference:** Infrequent/unpredictable traffic with idle periods; **scales to zero**, pay-per-use, tolerates cold starts; specify container, memory, and concurrency; monitor via CloudWatch (`ModelSetupTime`, `Invocations`, `MemoryUtilization`) `(PDF1 p.667-668)`.
  - **Asynchronous Inference:** Queues large payloads (**up to 1 GB**) with long processing times and near-real-time latency `(PDF1 p.667)`.
  - **SageMaker Neo:** Compiles/optimizes models for target hardware such as **AWS Inferentia** chips `(PDF1 p.667)`.
  - **Inference Pipelines `(PDF1 p.673)`:** Linear sequence of **2–15 containers** combining preprocessing, prediction, and post-processing (Spark ML via Glue/EMR serialized to **MLeap**, scikit-learn, built-in or custom Docker containers) for real-time or batch transforms `(PDF1 p.673)`.
  - **SageMaker Inference Recommender `(PDF1 p.669)`:** Registers model in Model Registry and benchmarks configurations (`CostPerHour`, `CostPerInference`, `MaximumInvocations`, `ModelLatency`). **Instance Recommendations** (~45 min) vs. **Endpoint Recommendations** (~2 hours custom load test with traffic/latency/throughput constraints) `(PDF1 p.669)`.
- **Maximizing Resource Utilization `(PDF1 p.664-665)`:**
  - **Batching:** Batch embeddings for vector stores; use **Bedrock Batch Inference** (submit prompts in S3, receive responses in S3) `(PDF1 p.664)`.
  - **Capacity Planning (Bedrock):** Calculate target **TPM (tokens per minute)** and **RPM (requests per minute)**; check **AWS Service Quotas** Bedrock tool; request quota increases or **Provisioned Throughput**; use CloudFormation templates `(PDF1 p.664)`.
  - **Tensor Parallelism:** Shards LLM weights across multiple GPUs for better per-container memory utilization `(PDF1 p.664)`.
  - **Bedrock Provisioned Throughput `(PDF1 p.665)`:** Provision by Tokens or **Model Units (MUs)** for consistent high-volume performance; **mandatory for customized (fine-tuned) models**. Must specify the provisioned model **ARN** as `modelID` at inference `(PDF1 p.665)`.

---

### 2. `[NEW MLA-C02]` GenAI & Token Cost Optimization `(PDF1 p.661-663, p.671)`

#### AI-Specific Cost Drivers `(PDF1 p.671)`

| Cost Driver | What Drives Cost Up | Optimization Strategy `(PDF1 p.671)` |
| :--- | :--- | :--- |
| **FM Inference** | Billed per input + output token; model choice sets rate; pricing mode (on-demand vs. provisioned vs. batch) | Right-size the model; match pricing mode to traffic pattern (batch for offline, provisioned for sustained high volume) |
| **Token Usage** | System prompts, conversation history, retrieved RAG context, long generated responses | Trim prompts and context; cap response length; estimate upfront with `CountTokens` |
| **Embeddings** | Every embedding call consumes resources; frequent re-embedding and oversized vector dimensions | Embed once (avoid redundant re-embedding); batch embedding jobs; right-size vector dimensions |
| **Vector Stores** | Storage size, vector dimensions, index/query capacity, excess indexed content | Index only the content retrieval actually needs |
| **Agents (Multiplier)** | **One user request can trigger many model calls, retrievals, and tool calls** | Optimize cost **together with quality and latency** — cheapest is useless if it fails the workload |

#### Token Efficiency Techniques `(PDF1 p.661-663)`
- **Pre-Flight Estimation (`CountTokens` API) `(PDF1 p.661)`:** Returns exact token count for a request **without running inference** and **costs nothing** (model-specific). Used to estimate cost beforehand and keep prompts within context limits `(PDF1 p.661)`.
- **CloudWatch Token & Performance Monitoring `(PDF1 p.661-662)`:** Track `InputTokenCount`, `outputTokenCount`, **TTFT**, model latency, invocation count, throttles, and server/client errors `(PDF1 p.661-662)`.
- **Context Window Optimization / Pruning `(PDF1 p.663)`:** Chunk RAG documents appropriately, limit the number of retrieved chunks, filter chunks with **metadata** to drop irrelevant context, and summarize or drop older conversation turns `(PDF1 p.663)`.
- **Response Size Controls / Limiting `(PDF1 p.663)`:** Set `maxTokens`, instruct length limits in the prompt (e.g., *"respond in 50 words or less"*), use few-shot examples demonstrating desired brevity, and enforce **JSON output** to constrain structure and length `(PDF1 p.663)`.
- **Prompt Compression `(PDF1 p.663)`:** Use a **smaller model** to summarize large chats or documents before passing them to a larger model; use **Knowledge Bases** instead of stuffing entire documents into prompts `(PDF1 p.663)`.

---

### 3. Cloud Financial Management Tools `(PDF1 p.863-869)`

| Tool | Core Purpose | Key Features, Limits & Exam Details |
| :--- | :--- | :--- |
| **AWS Budgets** `(PDF1 p.863)` | Track spend/usage and trigger alarms when thresholds are exceeded | **4 budget types:** Usage, Cost, Reservation (RI utilization for EC2, ElastiCache, RDS, Redshift), Savings Plans.<br>Up to **5 SNS notifications** per budget; filter by Service, Linked Account, Tag, Purchase Option, Instance Type, Region, AZ, API Operation.<br>**2 budgets free**, then `$0.02/day/budget`. |
| **AWS Cost Explorer** `(PDF1 p.864-868)` | Visualize, analyze, attribute, and forecast historical & future AWS costs | Monthly, **hourly**, and **resource-level** granularity; custom reports.<br>Recommend optimal **Savings Plan** (alternative to RIs).<br>**Forecast usage up to 18 months** based on history; attribute Bedrock/model costs to business functions `(PDF1 p.665, p.864)`. |
| **AWS Trusted Advisor** `(PDF1 p.869)` | Agentless high-level AWS account assessment | **6 categories:** Cost optimization, Performance, Security, Fault tolerance, Service limits, Operational Excellence.<br>**Full set of checks** and programmatic **AWS Support API** access require **Business or Enterprise Support plan**. |

---

## Task Statement 4.3: Secure ML and AI Workloads and Model Endpoints

### 1. IAM, Least Privilege & Workload Vulnerability Scanning

- **IAM Fundamentals `(PDF1 p.764-772)`:**
  - **Global service**; never use or share the Root account `(PDF1 p.764)`.
  - **Users & Groups:** Groups contain only users (no nested groups); a user can belong to zero or multiple groups `(PDF1 p.764)`.
  - **JSON Policies `(PDF1 p.765-767)`:** Include `Version: "2012-10-17"`, optional `Id`, and required `Statement` (`Sid`, `Effect` Allow/Deny, `Principal`, `Action`, `Resource`, optional `Condition`).
  - **Least Privilege & IAM Access Analyzer `(PDF1 p.757)`:** Start broad during dev if needed, then lock down; use **IAM Access Analyzer** to generate least-privilege policies from observed access activity `(PDF1 p.757)`.
  - **Password Policy & MFA `(PDF1 p.768-771)`:** Enforce length, character types, expiration, reuse prevention. MFA options: **Virtual MFA** (Google Authenticator, Authy), **U2F Security Key** (YubiKey — supports multiple root/IAM users on one key), **Hardware Key Fob** (Gemalto; SurePassID for AWS GovCloud) `(PDF1 p.770-771)`.
  - **IAM Roles for Services `(PDF1 p.772)`:** Assign permissions to EC2, Lambda, CloudFormation, and SageMaker `(PDF1 p.760, p.772)`.
- **SageMaker AI + IAM `(PDF1 p.762)`:** Granular permissions (`CreateTrainingJob`, `CreateModel`, `CreateEndpointConfig`, `CreateTransformJob`, `CreateHyperParameterTuningJob`, `CreateNotebookInstance`, `UpdateNotebookInstance`) and predefined policies (`AmazonSageMakerReadOnly`, `AmazonSageMakerFullAccess`, `AdministratorAccess`, `DataScientist`) `(PDF1 p.762)`.
- **Amazon Inspector (Workload Vulnerability Scanning) `(PDF1 p.783-784)`:** Automated continuous scanning for **EC2 instances** (via SSM Agent — OS CVEs & unintended network reachability), **ECR Container Images** (on push), and **Lambda Functions** (code & package dependency CVEs on deploy); assigns risk scores and integrates with **Security Hub** and **EventBridge** `(PDF1 p.783-784)`.

---

### 2. Encryption, Secrets Management & PII Discovery

- **Encryption Models `(PDF1 p.773-775)`:**
  - **In-Flight (TLS/SSL):** Encrypts between client and server to prevent Man-in-the-Middle (MITM) attacks `(PDF1 p.773)`.
  - **Server-Side Encryption at Rest:** Server encrypts upon receipt and decrypts before sending using managed data keys `(PDF1 p.774)`.
  - **Client-Side Encryption:** Client encrypts/decrypts (e.g., **Envelope Encryption**); server stores ciphertext and can never decrypt `(PDF1 p.775)`.
- **AWS KMS `(PDF1 p.776-781)`:**
  - **Symmetric (AES-256):** Single key for encrypt/decrypt; used by AWS service integrations; unencrypted key never leaves KMS `(PDF1 p.777)`.
  - **Asymmetric (RSA & ECC):** Public/private key pair for Encrypt/Decrypt or Sign/Verify; downloadable public key for encryption outside AWS without calling KMS API `(PDF1 p.777)`.
  - **KMS Key Types & Rotation `(PDF1 p.778)`:**
    - *AWS Owned Keys* (free): SSE-S3, SSE-SQS, SSE-DDB.
    - *AWS Managed Keys* (free, `aws/service-name`): Automatic rotation **every 1 year**.
    - *Customer Managed Keys (CMKs)* (`$1/mo` + `$0.03/10,000` API calls): Automatic rotation (**must be enabled**) & on-demand rotation.
    - *Imported CMKs* (`$1/mo`): **Manual rotation only** (via alias) `(PDF1 p.778)`.
  - **KMS Key Policies & Cross-Account/Region `(PDF1 p.779-781)`:** Unlike S3 bucket policies, **you cannot control access to a KMS key without a KMS Key Policy** `(PDF1 p.780)`. Default key policy grants full access to root/entire account; Custom Key Policy specifies admins/users/roles and enables **cross-account sharing** (attach cross-account KMS Key Policy → share encrypted snapshot → target copies & re-encrypts with target CMK) `(PDF1 p.780-781)`. Cross-region snapshot copies re-encrypt with the destination region's KMS key `(PDF1 p.779)`. All KMS key usage is audited in **CloudTrail** `(PDF1 p.776)`.
- **SageMaker AI Encryption `(PDF1 p.759-760)`:**
  - **At Rest:** KMS keys supported on notebooks and all SageMaker jobs (training, tuning, batch transform, endpoints), encrypting `/opt/ml/` and `/tmp`, as well as KMS-encrypted S3 buckets for training data and model artifacts `(PDF1 p.759)`.
  - **In Transit:** All traffic supports TLS/SSL. **Inter-node / inter-container traffic encryption** is optional on training/tuning jobs — *exam note: enabling it can increase training time and cost for deep learning* `(PDF1 p.760)`.
- **AWS Secrets Manager `(PDF1 p.785-786)`:** Stores KMS-encrypted secrets, supports **forced automatic rotation every X days** (generated via Lambda), native **Amazon RDS** integration (MySQL, PostgreSQL, Aurora), and **Multi-Region Replication** (read replicas stay in sync and can be promoted to standalone secrets for DR) `(PDF1 p.785-786)`.
- **Amazon Macie `(PDF1 p.782, p.873)`:** Fully managed data security and privacy service using ML and pattern matching to **discover and alert on sensitive data (PII) in S3 buckets**, publishing findings to **Amazon EventBridge** `(PDF1 p.782)`.

---

### 3. Data Governance & Fine-Grained Access: AWS Lake Formation `(PDF1 p.748-755)`

- **Overview & Pricing:** Built on top of **AWS Glue** (crawlers, ETL, Data Catalog, S3/RDBMS/NoSQL → Athena, Redshift, EMR) to build secure data lakes `(PDF1 p.748-749)`. **No charge for Lake Formation itself** — you pay for underlying Glue, S3, EMR, Athena, Redshift `(PDF1 p.750)`.
- **Cross-Account & KMS Rules `(PDF1 p.752)`:** Recipient needs a data lake administrator; use **AWS Resource Access Manager (RAM)** for external accounts; IAM permissions on the **KMS key** are required for encrypted data catalogs; does *not* support manifests in Athena or Redshift queries `(PDF1 p.752)`.
- **Governed Tables `(PDF1 p.753)`:** S3 table type supporting **ACID transactions** across multiple tables (choice of governed vs. standard cannot be changed later), streaming ingestion (Kinesis), Athena queries, and **Automatic Compaction** (incurs additional usage charges) `(PDF1 p.753)`.
- **Data Permissions & Data Filters `(PDF1 p.754-755)`:** Grant permissions via IAM users/roles, SAML, external accounts, or policy tags on databases/tables/columns `(PDF1 p.754)`. Apply **Data Filters** on `SELECT` (console or `CreateDataCellsFilter` API) `(PDF1 p.755)`:
  - **Row-level security:** "All columns" + row filter.
  - **Column-level security:** "All rows" + specific columns.
  - **Cell-level security:** Specific columns + specific rows `(PDF1 p.755)`.

---

### 4. Network Security & SageMaker VPC Isolation `(PDF1 p.761, p.787-797)`

- **Core VPC Primitives `(PDF1 p.787-789, p.796)`:** VPC (regional) partitioned into **Subnets** (AZ-specific); Route Tables direct traffic; **Internet Gateway (IGW)** provides internet access to public subnets; **NAT Gateway (AWS-managed) / NAT Instance (self-managed)** gives private subnets outbound internet access while remaining private `(PDF1 p.787-789)`.
- **Security Groups vs. Network ACLs `(PDF1 p.790-791, p.796)`:**

| Feature | Security Group (SG) | Network ACL (NACL) |
| :--- | :--- | :--- |
| **Scope / Level** | Instance / ENI level | Subnet level |
| **Statefulness** | **Stateful** (return traffic auto-allowed) | **Stateless** (must allow inbound & outbound) |
| **Rule Types** | **ALLOW rules only** | **ALLOW and DENY rules** |
| **Rule Targets** | IP addresses and **other Security Groups** | **IP addresses only** |

- **VPC Flow Logs `(PDF1 p.792)`:** Captures IP traffic at VPC, Subnet, or ENI level (including ELB, ElastiCache, RDS, Aurora) and delivers to **S3, CloudWatch Logs, or Kinesis Data Firehose** `(PDF1 p.792)`.
- **VPC Peering `(PDF1 p.793)`:** Private AWS network link between two VPCs. Requires **non-overlapping CIDRs** and is **non-transitive** (A↔B and B↔C does *not* allow A↔C) `(PDF1 p.793)`.
- **Site-to-Site VPN vs. Direct Connect `(PDF1 p.795)`:** Site-to-Site VPN is encrypted over the **public internet**; **Direct Connect (DX)** is a fast, private physical connection (**takes at least a month to establish**) `(PDF1 p.795)`.
- **VPC Endpoints & AWS PrivateLink `(PDF1 p.794, p.797)`:**

| Endpoint Type | Supported Services | Mechanism & Use Case |
| :--- | :--- | :--- |
| **VPC Endpoint Gateway** `(PDF1 p.794)` | **Amazon S3 and DynamoDB** only | Route-table target providing private VPC access without internet |
| **VPC Endpoint Interface (AWS PrivateLink)** `(PDF1 p.794, p.797)` | Most AWS services (**including S3 & DynamoDB**) and 3rd-party/custom services | Provisions an **ENI** in Customer VPC (connecting to an **NLB** in Service VPC). Scales to 1,000s of VPCs without peering, IGW, NAT, or route tables |

- **SageMaker AI + VPC & Network Isolation `(PDF1 p.761)`:**
  - Training jobs run inside a VPC; for private VPCs, configure **S3 VPC endpoints** with custom endpoint policies and S3 bucket policies `(PDF1 p.761)`.
  - Notebooks and training/inference containers are **Internet-enabled by default** (security risk) `(PDF1 p.761)`.
  - When internet access is disabled, the VPC requires an **Interface Endpoint (PrivateLink)** or **NAT Gateway** with outbound connections allowed for training and hosting to work `(PDF1 p.761)`.
  - **Network Isolation:** Blocks all network access for containers — **critical trap: Network Isolation also prevents S3 access** `(PDF1 p.761)`.

---

### 5. `[NEW MLA-C02]` GenAI & Agent Security `(PDF1 p.548-551, p.588-589, p.615-617)`

#### Bedrock API Endpoints, Model Access & IAM `(PDF1 p.548-550)`
- **4 Bedrock Endpoints `(PDF1 p.548)`:**
  - `bedrock`: Control plane — manage, deploy, train models.
  - `bedrock-runtime`: Inference — `Converse`, `ConverseStream`, `InvokeModel`, `InvokeModelWithResponseStream`, embeddings.
  - `bedrock-agent`: Control plane — manage, deploy, train agents and knowledge bases.
  - `bedrock-agent-runtime`: Inference — `InvokeAgent`, `Retrieve`, `RetrieveAndGenerate`.
- **IAM & Model Access `(PDF1 p.549-550)`:** Must use IAM users/roles (not root) with permissions such as `AmazonBedrockFullAccess` or `AmazonBedrockReadOnly` `(PDF1 p.549)`. Before calling a base model, **request model access**: Amazon Titan models approve immediately; 3rd-party models may require extra info, take a few minutes, and bill 3rd-party rates through AWS `(PDF1 p.550)`.

#### Amazon Bedrock Credentials: API Keys vs. IAM `(PDF1 p.551)`

| Dimension | IAM Roles / Temporary Credentials | Amazon Bedrock API Keys |
| :--- | :--- | :--- |
| **Mechanism** | Standard AWS IAM authorization & temporary STS credentials | Simpler bearer-token-style authentication for Bedrock APIs |
| **Lifetime / Scope** | Temporary, supports **least privilege** | **Short-term:** inherits generating IAM principal's permissions, expires **max 12 hours**<br>**Long-term:** exploration / dev only |
| **Best Use Case** | **Production AWS workloads** & apps with stronger security requirements | **Developer / quick experimentation** |

*Security Rule:* Never hard-code credentials in source code `(PDF1 p.551)`.

#### Amazon Bedrock Guardrails `(PDF1 p.588-589, p.873)`
Provides runtime **content filtering on prompts and responses** for text FMs, agents, and knowledge bases `(PDF1 p.588)`:
- **Content filters** & **Profanities**
- **Word filtering** & **Topic filtering** (denied topics)
- **PII removal or masking**
- **Contextual Grounding Check:** Prevents hallucinations by measuring **grounding** (similarity of response to retrieved context) and **relevance** (to user query) `(PDF1 p.588)`
- Configurable **blocked message** response `(PDF1 p.588)`

#### AgentCore Identity & Policy Enforcement `(PDF1 p.615-617)`
- **AgentCore Identity `(PDF1 p.615)`:** Central identity repository for your **agent's own identities** (analogous to a Cognito user pool, distinct from end-user OAuth) for secure access to external tools and AWS services. Provides secure credential storage and **OAuth 2.0** with built-in support for **Google, GitHub, Slack, Salesforce, and Atlassian** `(PDF1 p.615)`.
- **Policy in AgentCore `(PDF1 p.616-617)`:**
  - Integrates with **AgentCore Gateways** to intercept tool calls and evaluate policies **outside of the agent's code** `(PDF1 p.616)`.
  - Authored in the **Cedar language** (or generated via NLP / form) for fine-grained control (`who can do what under what conditions`) `(PDF1 p.616)`.
  - **Deny by default:** All actions are denied unless explicitly permitted `(PDF1 p.617)`.
  - **Contextual validation:** Validates full context, OAuth `sub`-claims, and specific tool arguments `(PDF1 p.617)`.
  - **Dual Modes:** **Enforce mode** (actively blocks unauthorized tool actions) vs. **Log-only mode** (tests and validates policies without blocking) `(PDF1 p.617)`.

---

## Exam Decision Rules & Common Exam Traps

### High-Yield Exam Decision Rules ("When to Choose X vs. Y")
1. **Production Bedrock auth vs. quick local prototyping:** Choose **IAM Roles / temporary credentials** for production AWS workloads; choose **Bedrock API Keys** only for quick developer experimentation `(PDF1 p.551)`.
2. **Preventing runtime FM harms/hallucinations vs. measuring FM quality:** Choose **Bedrock Guardrails** to enforce runtime policies (PII masking, denied topics, contextual grounding checks); choose **Bedrock Model Evaluations** to measure quality/safety/bias over an evaluation dataset `(PDF1 p.588, p.873)`.
3. **Testing AgentCore tool policies safely vs. blocking unauthorized calls:** Start in **Log-only mode** to validate Cedar policies, then switch to **Enforce mode** `(PDF1 p.617)`.
4. **Estimating Bedrock token costs without incurring inference spend:** Call the free **`CountTokens`** API before inference `(PDF1 p.661, p.671)`.
5. **Serving a fine-tuned / customized Bedrock model:** You **must** purchase **Bedrock Provisioned Throughput** (provisioned by Tokens or Model Units) and pass the provisioned model **ARN** as `modelID` `(PDF1 p.665)`.
6. **Reducing SageMaker training cost by up to 90%:** Use **Managed Spot Training** with **S3 checkpointing** `(PDF1 p.659)`.
7. **Choosing SageMaker deployment mode:** Interactive low latency → **Real-time**; spiky/idle traffic tolerating cold starts → **Serverless Inference**; payloads up to **1 GB** with long processing → **Asynchronous Inference**; multi-step pre/predict/post (2–15 containers) → **Inference Pipeline** `(PDF1 p.667, p.673)`.
8. **CloudWatch Logs real-time processing vs. batch S3 archive:** Use **CloudWatch Logs Subscriptions** (to KDS/KDF/Lambda/OpenSearch) for real-time/near-real-time; `CreateExportTask` to S3 takes **up to 12 hours** `(PDF1 p.804-805)`.
9. **Monitoring EC2 RAM / process metrics:** Install the **CloudWatch Unified Agent** (configured via SSM Parameter Store) — default EC2 metrics and the legacy Logs Agent do *not* collect RAM `(PDF1 p.798, p.809-810)`.
10. **CloudWatch vs. CloudTrail vs. Config:** Performance/latency/metrics/logs → **CloudWatch**; *who* called an API or deleted a resource → **CloudTrail**; resource configuration history, compliance rules, and SSM auto-remediation → **AWS Config** `(PDF1 p.851, p.859, p.861-862)`.
11. **Private S3/DynamoDB access vs. private SageMaker/Bedrock/CloudWatch API access:** Use a **VPC Gateway Endpoint** for S3 & DynamoDB; use a **VPC Interface Endpoint (AWS PrivateLink)** for most other AWS services `(PDF1 p.794, p.797)`.
12. **Blocking specific malicious IP addresses at the subnet boundary vs. instance firewall:** Use a **Network ACL (NACL)** (supports explicit **DENY** rules, stateless, IP-only); **Security Groups** only support ALLOW rules (stateful, ENI-level) `(PDF1 p.790)`.
13. **Row/column/cell-level governance on S3 data lakes:** Use **AWS Lake Formation Data Filters** (`CreateDataCellsFilter`) `(PDF1 p.755)`.
14. **Discovering PII in S3 buckets vs. masking PII in LLM prompts/responses:** Use **Amazon Macie** for S3 buckets; use **Bedrock Guardrails** for FM prompt/response PII masking `(PDF1 p.588, p.782, p.873)`.

### Common Exam Traps
- **Trap 1: Assuming Data Drift = Model Accuracy Dropped.** Data drift only means input distributions shifted from the baseline; verifying actual model quality drift requires merging predictions with (often delayed) ground-truth labels `(PDF1 p.674, p.677, PDF2 p.114)`.
- **Trap 2: Building brand-new pipelines on SageMaker Model Monitor / Clarify / A2I.** The `MLA-C02` slides explicitly flag Model Monitor, Clarify, A2I, and Role Manager as in **maintenance mode**; know Model Monitor's 4 drift types and Deequ/SHAP mechanics, but recognize **MLflow + Evidently AI + CloudWatch + QuickSight** as the modern AWS recommendation `(PDF1 p.676, p.872)`.
- **Trap 3: Enabling SageMaker Network Isolation when containers still need S3.** Enabling **Network Isolation** blocks *all* container network access, **including S3 access** `(PDF1 p.761)`. To keep training/hosting private while accessing S3 and AWS APIs, disable internet access and configure **S3 VPC endpoints + Interface Endpoints (PrivateLink)** (or NAT Gateway) `(PDF1 p.761)`.
- **Trap 4: Expecting AWS Config Rules to block non-compliant API calls.** AWS Config Rules evaluate compliance and can trigger **SSM Automation Remediation** or EventBridge/SNS alerts, **but they do NOT prevent/deny actions from happening** `(PDF1 p.857, p.859)`.
- **Trap 5: Thinking CloudTrail logs S3 object reads (`GetObject`/`PutObject`) by default.** CloudTrail logs **Management Events** by default; **Data Events** (S3 object-level and Lambda `Invoke`) are **NOT logged by default** and must be explicitly enabled `(PDF1 p.853)`. Also remember CloudTrail retains events for **90 days** unless shipped to S3 `(PDF1 p.855)`.
- **Trap 6: Relying on Multi-AZ HA with a single SageMaker endpoint instance.** SageMaker only distributes across AZs when you deploy **more than one instance** across at least two subnets in different AZs `(PDF1 p.670)`.
- **Trap 7: Enabling SageMaker inter-container traffic encryption blindly.** Inter-node/inter-container encryption protects data in transit during distributed training, **but can increase training time and cost for deep learning** `(PDF1 p.760)`.
- **Trap 8: Sharing KMS-encrypted resources using only IAM policies.** Unlike S3 bucket policies, **you cannot control access to a KMS key without a KMS Key Policy** (e.g., for cross-account snapshot or Lake Formation encrypted catalog access) `(PDF1 p.752, p.780-781)`.
- **Trap 9: Assuming VPC Peering is transitive.** Peering A↔B and B↔C does *not* connect A to C; you must establish A↔C directly (and CIDRs must not overlap) `(PDF1 p.793)`.
- **Trap 10: Treating Agent retries without idempotency.** Retrying stalled multi-agent handoffs or failed Gateway tool calls without **idempotent tools** and **AgentCore Memory checkpointing** risks duplicate side effects or lost state `(PDF1 p.622)`.
