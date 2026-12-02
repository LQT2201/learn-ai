# Domain 3: Deployment and Orchestration of ML and AI Workflows (24%)

**Exam:** AWS Certified Machine Learning Engineer – Associate (`MLA-C02`)  
**Domain Weighting:** 24% of scored content  

## Domain Overview & Key `MLA-C02` Shifts

Domain 3 evaluates your ability to deploy machine learning models and generative AI systems into production, manage underlying compute and container infrastructure, provision resources via Infrastructure as Code (IaC), and automate end-to-end MLOps and LLMOps pipelines.

Key shifts and expansions introduced in **`MLA-C02`** compared to legacy ML workflows include:
- **`[NEW MLA-C02]` Foundation Model (FM) Optimization & Cost Drivers:** Token efficiency (`CountTokens` API, context pruning, response capping, prompt compression), Bedrock Provisioned Throughput (Tokens / Model Units), Batch Inference, model servers (DJL Serving, TorchServe, Triton, DLCs), tensor parallelism, and Bedrock Custom Model Import `(PDF1 p.642–644, p.661–665, p.671)`.
- **`[NEW MLA-C02]` Prompt Management, LLM Agents & Multi-Agent Patterns:** Amazon Bedrock Prompt Management (`{{variable}}` placeholders, variants, flows), tool-augmented agents, short-term vs. long-term memory, and five core multi-agent orchestration patterns `(PDF1 p.595–607)`.
- **`[NEW MLA-C02]` Amazon Bedrock AgentCore & Model Context Protocol (MCP):** Serverless, framework-agnostic agent hosting (`Agent Runtime`, `AgentCore Memory`, `Gateway`, `Identity`, Cedar `Policy`, `Evaluations`, failure mode handling), migration from deprecated Bedrock Agents (`agentcore create --type import`), and deploying custom MCP servers `(PDF1 p.608–625)`.
- **`[NEW MLA-C02]` LLMOps / AIOps CI/CD:** Versioning non-code AI artifacts (prompts, models, agent configs, retrieval configs), automating incremental Knowledge Base refreshes (`StartIngestionJob`), and threshold-based GenAI regression testing instead of exact string matching `(PDF1 p.718–722)`.
- **Developer Tooling Update:** Both **AWS CodeCommit** (restored to General Availability in November 2025) and **AWS CodeConnections** (for GitHub, GitHub Enterprise, GitLab, and Bitbucket) are valid CI/CD source mechanisms `(PDF1 p.716–717)`.

---

## Task Statement 3.1: Manage Deployment Infrastructure for ML and AI Workflows

### 1. SageMaker Inference Hosting Options

Amazon SageMaker AI deploys models to managed endpoints or batch jobs so you can serve predictions without manually managing infrastructure `(PDF2 p.96–97)`.

| Hosting Option | Latency & Workload Fit | Payload / Duration / Scaling Notes | Typical Use Cases |
| :--- | :--- | :--- | :--- |
| **Real-Time Inference** `(PDF1 p.667; PDF2 p.98)` | Interactive workloads requiring **low latency** and immediate responses | Persistent endpoint; supports autoscaling and deployment guardrails `(PDF1 p.645, p.667)` | Real-time recommendations, low-latency online scoring `(PDF2 p.98)` |
| **Serverless Inference** `(PDF1 p.667–668; PDF2 p.99)` | Intermittent, unpredictable, or fluctuating traffic peaks with idle periods | Scales down to **zero** when idle; pay-per-use; can tolerate **cold starts**; specify container, memory, and concurrency; monitor `ModelSetupTime`, `Invocations`, `MemoryUtilization` in CloudWatch `(PDF1 p.667–668; PDF2 p.99)` | Unpredictable traffic spikes where idle cost must be eliminated `(PDF1 p.668; PDF2 p.99)` |
| **Asynchronous Inference** `(PDF1 p.644, p.667; PDF2 p.101)` | Near-real-time latency acceptable; long processing times | Queues incoming requests and processes asynchronously; supports large payloads up to **1 GB**; supports auto-scaling (including scaling down when queue is empty) and deployment guardrails `(PDF1 p.645, p.667; PDF2 p.101)` | Large documents, audio/video/image payloads with long processing durations `(PDF1 p.667; PDF2 p.101)` |
| **Batch Transform** `(PDF2 p.100)` | Offline / scheduled predictions on entire datasets; **no persistent endpoint** | Runs inference in batches using a processing job; also used to preprocess datasets prior to training `(PDF2 p.100)` | Scoring large static datasets in S3 without keeping an endpoint running `(PDF2 p.100)` |
| **Multi-Model Endpoints (MME)** `(PDF1 p.642)` | Host multiple models on a single shared endpoint | Reduces hosting cost across many models `(PDF1 p.642)` | Many infrequently/moderately invoked models sharing compute `(PDF1 p.642)` |
| **Multi-Container Endpoints (MCE) & Inference Components** `(PDF1 p.642)` | Host multiple containers on one endpoint; **Inference Components** give each model its **own scaling policy** | Supports deployment guardrails, VPC, and network isolation `(PDF1 p.642)` | Diverse model frameworks or FMs needing per-model independent scaling `(PDF1 p.642)` |

#### Inference Pipelines `(PDF1 p.672–673)`
- A **linear sequence of 2 to 15 containers** that handles both **real-time inference** and **batch transforms** `(PDF1 p.673)`.
- Combines pre-processing, prediction, and post-processing using any mix of pre-trained built-in algorithms or custom Docker containers `(PDF1 p.673)`.
- Supports **Spark ML** (which can be run with AWS Glue or Amazon EMR and serialized into **MLeap** format) and **scikit-learn** containers `(PDF1 p.673)`.

#### Deploying from Model Artifacts & Deployment Tooling `(PDF1 p.666–667)`
- **SageMaker JumpStart:** Deploy pre-trained models to pre-configured endpoints `(PDF1 p.666)`.
- **`ModelBuilder` (SageMaker Python SDK):** Configure and deploy model settings directly from code `(PDF1 p.666)`.
- **AWS CloudFormation:** Consistent, repeatable deployments using `AWS::SageMaker::Model` resources to create a model for endpoint hosting `(PDF1 p.666)`.
- **SageMaker Neo (Brief):** Compiles/optimizes models for target hardware such as **AWS Inferentia** chips `(PDF1 p.667)`.

#### SageMaker Debugger & Profiling Context for Deployment Readiness `(PDF2 p.88–94)`
Before promoting a model to production deployment, **SageMaker Debugger** monitors and profiles training jobs in real time to catch issues early, prevent wasted compute, and ensure model quality `(PDF2 p.89–94)`:
- **Supported Frameworks:** Apache MXNet, TensorFlow, PyTorch, XGBoost `(PDF2 p.90)`.
- **Setup Workflow:** Define built-in or custom debug rules $\rightarrow$ configure the Debugger hook in your training script $\rightarrow$ launch training job $\rightarrow$ monitor/analyze captured tensors in real time in SageMaker Studio or Console, with alarm notifications and corrective actions `(PDF2 p.89, p.91)`.
- **Issues Detected:** Vanishing or exploding gradients (adjust learning rates, gradient clipping, tweak architecture), **overfitting** (monitor validation metrics), and **underfitting** (monitor loss curves to improve model complexity or data quality) `(PDF2 p.92)`.
- **Profiling:** Monitors system and framework metrics to optimize resource utilization and reduce training costs `(PDF2 p.94)`.

---

### 2. Production Variants, Shadow Testing & Deployment Safeguards

#### Production Variants & A/B Testing `(PDF1 p.656)`
- Host multiple model versions behind a single endpoint using **Production Variants** `(PDF1 p.656)`.
- **Variant Weights** control traffic distribution (e.g., send **10%** live traffic to a new model variant for A/B testing and real-world validation, then ramp to **100%** once confident—since offline validation alone is not always sufficient) `(PDF1 p.656)`.

#### Deployment Safeguards: Guardrails vs. Shadow Testing `(PDF1 p.645)`
Available for **real-time** and **asynchronous** inference endpoints `(PDF1 p.645)`:

| Safeguard Mechanism | How It Works | Variants / Modes | Rollback & Promotion |
| :--- | :--- | :--- | :--- |
| **Deployment Guardrails (Blue/Green Deployments)** `(PDF1 p.645)` | Controls shifting live production traffic from the old (blue) fleet to the new (green) fleet `(PDF1 p.645)` | • **All at once:** Shift 100% traffic immediately, monitor, terminate blue fleet.<br>• **Canary:** Shift a small portion of traffic first, monitor, then shift the rest.<br>• **Linear:** Shift traffic in linearly spaced steps `(PDF1 p.645)`. | Supports **auto-rollbacks** if CloudWatch alarms/metrics breach thresholds `(PDF1 p.645)`. |
| **Shadow Tests (Shadow Variants)** `(PDF1 p.645, p.656)` | Routes a copy of live requests to a shadow variant in parallel without returning shadow predictions to callers `(PDF1 p.645)` | Compares performance/latency/outputs of shadow variant against production `(PDF1 p.645)` | You monitor in the SageMaker console and manually decide when to promote it `(PDF1 p.645)`. |

---

### 3. SageMaker Resource Management, Scaling & High Availability

- **Instance Types `(PDF1 p.658)`:**
  - **Training (Deep Learning):** Use GPU instances (`P3`, `g4dn`) `(PDF1 p.658)`.
  - **Inference:** Typically less compute-intensive; compute-optimized CPU instances (`C5`, e.g., `ml.c5.xlarge`) often suffice and avoid pricey GPU costs `(PDF1 p.658, p.669)`.
- **Managed Spot Training `(PDF1 p.659)`:**
  - Uses EC2 Spot instances for up to **90% savings** over On-Demand `(PDF1 p.659)`.
  - Spot instances can be interrupted $\rightarrow$ always configure **checkpoints to Amazon S3** so training can resume; total training duration may increase while waiting for Spot capacity `(PDF1 p.659)`.
- **Automatic Scaling `(PDF1 p.660, p.667)`:**
  - Scaling policy defines **target metrics**, **min/max capacity**, and **cooldown periods** integrated with Amazon CloudWatch to dynamically scale instances for a production variant `(PDF1 p.660)`.
  - Always **load test** your scaling configuration before production use `(PDF1 p.660)`.
- **Amazon SageMaker Inference Recommender `(PDF1 p.669)`:**
  - Automates load testing and model tuning against a model registered in **Model Registry** (existing model-zoo models may already have benchmarks) `(PDF1 p.669)`.
  - **Instance Recommendations (~45 minutes):** Runs automated load tests on recommended instance types `(PDF1 p.669)`.
  - **Endpoint Recommendations (~2 hours):** Custom load test where you specify instances, traffic patterns, latency, and throughput requirements `(PDF1 p.669)`.
  - Outputs metrics such as `CostPerHour`, `CostPerInference`, `MaximumInvocations`, `ModelLatency`, plus `EndpointConfiguration` (`InstanceType`, `InitialInstanceCount`, `VariantName`) `(PDF1 p.669)`.
- **Availability Zones & High Availability `(PDF1 p.670)`:**
  - SageMaker automatically attempts to distribute endpoint instances across Availability Zones (AZs), **but requires more than one instance** (`InitialInstanceCount > 1`) for multi-AZ distribution `(PDF1 p.670)`.
  - When deploying in a VPC, configure the VPC with **at least two subnets, each in a different AZ** `(PDF1 p.670)`.

---

### 4. SageMaker & Docker Containers (BYOC)

All models in SageMaker are trained and hosted inside isolated **Docker containers** stored in **Amazon ECR** `(PDF1 p.647–649)`. You can use AWS pre-built containers (TensorFlow, PyTorch, XGBoost, Scikit-learn, MXNet, Chainer, Spark ML; distributed training via **Horovod** or **Parameter Servers**), extend a pre-built image, or **Bring Your Own Container (BYOC)** `(PDF1 p.647, p.649)`.

#### SageMaker Container Toolkits `(PDF1 p.649)`
- **SageMaker Training Toolkit** (`pip install sagemaker-training`): Adapts a base image to run training jobs on SageMaker `(PDF1 p.649, p.653)`.
- **SageMaker AI Inference Toolkit** (`pip install sagemaker-inference`): Adapts a base image for model hosting/inference `(PDF1 p.649)`.

#### Required Directory Structure (`/opt/ml`) `(PDF1 p.650–651)`
- **Training Container `(PDF1 p.650)`:**
  ```text
  /opt/ml
  ├── input
  │   ├── config
  │   │   ├── hyperparameters.json
  │   │   └── resourceConfig.json
  │   └── data
  │       └── <channel_name>
  │           └── <input data>
  ├── model          # Write trained model artifacts here for SageMaker to upload to S3
  ├── code
  │   └── <script files>
  └── output
      └── failure    # Write failure reason here if training fails
  ```
- **Deployment / Inference Container `(PDF1 p.651)`:**
  ```text
  /opt/ml
  └── model
      └── <model files>
  ```
- **Typical Custom Docker Image Layout (`WORKDIR`) `(PDF1 p.652)`:** `nginx.conf`, `predictor.py`, `serve/`, `train/`, `wsgi.py` `(PDF1 p.652)`.

#### `Dockerfile` & Key Environment Variables `(PDF1 p.653–655)`
```dockerfile
FROM tensorflow/tensorflow:2.0.0a0
RUN pip3 install sagemaker-training
COPY train.py /opt/ml/code/train.py
ENV SAGEMAKER_PROGRAM train.py
```
*(Source: `PDF1 p.653`)*

- **Key Environment Variables `(PDF1 p.654)`:**
  - `SAGEMAKER_PROGRAM`: Entrypoint script inside `/opt/ml/code` `(PDF1 p.654)`.
  - `SAGEMAKER_TRAINING_MODULE` / `SAGEMAKER_SERVICE_MODULE`: Custom training/serving modules `(PDF1 p.654)`.
  - `SM_MODEL_DIR`: Path to `/opt/ml/model` `(PDF1 p.654)`.
  - `SM_CHANNELS` / `SM_CHANNEL_*`: Input data channels `(PDF1 p.654)`.
  - `SM_HPS` / `SM_HP_*`: Hyperparameters `(PDF1 p.654)`.
  - `SM_USER_ARGS`: User CLI arguments `(PDF1 p.654)`.
- **Local Testing & BYOC Invocation `(PDF1 p.655)`:** Build locally (`docker build -t foo .`), then test with `Estimator(image_name='foo', role='SageMakerRole', train_instance_count=1, train_instance_type='local')` and `estimator.fit()` before pushing to Amazon ECR `(PDF1 p.655)`.

---

### 5. AWS Compute & Container Orchestration

- **Docker vs. Virtual Machines `(PDF1 p.688)`:** VMs virtualize hardware via a Hypervisor with a full Guest OS per VM; Docker containers share the Host OS kernel via the Docker Daemon, enabling denser, faster, portable deployments across environments `(PDF1 p.685, p.688)`.
- **Amazon ECR (Elastic Container Registry) `(PDF1 p.687, p.697)`:** Managed private and public (`gallery.ecr.aws`) Docker image registry backed by **Amazon S3**, access-controlled via **IAM**, supporting **image vulnerability scanning, versioning, image tags, and lifecycle policies** `(PDF1 p.687, p.697)`.

#### Amazon ECS, Amazon EKS, AWS Fargate & AWS Batch Comparison

| Service / Option | Architecture & Management | Compute / Node Options | IAM, Networking & Storage Volumes |
| :--- | :--- | :--- | :--- |
| **Amazon ECS — EC2 Launch Type** `(PDF1 p.691, p.693–696)` | AWS-native container orchestration; you provision & maintain EC2 instances running the **ECS Agent** `(PDF1 p.691)` | EC2 instances registered to ECS Cluster `(PDF1 p.691)` | • **EC2 Instance Profile:** Used by ECS Agent to call ECS, send logs to CloudWatch, pull ECR images, read Secrets Manager / SSM Parameter Store.<br>• **ECS Task Role:** Per-task IAM role (S3, DynamoDB, etc.).<br>• **LBs:** ALB (most cases), NLB (high throughput/PrivateLink), CLB (legacy, not recommended).<br>• **Volumes:** **Amazon EFS** supported; **Amazon S3 Files is NOT supported** on EC2 launch type `(PDF1 p.693–696)`. |
| **Amazon ECS — Fargate Launch Type** `(PDF1 p.692, p.694–696)` | **Serverless** containers; no EC2 instances to manage; scale by changing task count `(PDF1 p.692)` | Serverless tasks sized by CPU / RAM `(PDF1 p.692)` | • **ECS Task Role** for task permissions.<br>• **LBs:** ALB or NLB (CLB does **not** support Fargate).<br>• **Volumes:** **Amazon EFS** (serverless multi-AZ shared storage) and **Amazon S3 Files** (supported on Fargate and ECS Managed Instances) `(PDF1 p.694–696)`. |
| **Amazon EKS** `(PDF1 p.698–701)` | Managed open-source **Kubernetes**; ideal for hybrid/on-prem/multi-cloud K8s migrations; one EKS cluster per region; logs/metrics via **CloudWatch Container Insights** `(PDF1 p.698)` | • **Managed Node Groups:** EKS-managed ASG (On-Demand or Spot).<br>• **Self-Managed Nodes:** User-created ASG (can use Amazon EKS Optimized AMI, On-Demand or Spot).<br>• **AWS Fargate:** Serverless pods `(PDF1 p.700)`. | • **Storage (`StorageClass` + CSI driver):** Amazon EBS, **Amazon EFS** (works with Fargate), **Amazon FSx for Lustre**, **Amazon FSx for NetApp ONTAP** `(PDF1 p.701)`. |
| **AWS Batch** `(PDF1 p.702–703)` | Serverless batch job execution using **Docker images**; dynamically provisions optimal EC2/Spot instances; schedule with CloudWatch Events / EventBridge `(PDF1 p.702–703)` | Dynamic EC2 & Spot instances created in your account, managed by Batch `(PDF1 p.702–703)` | **AWS Batch vs. AWS Glue:** Use **Glue** for Spark/Scala/Python ETL integrated with Data Catalog/Athena/Redshift Spectrum; use **AWS Batch** for **any non-ETL general computing job** packaged in Docker `(PDF1 p.703)`. |

---

### 6. `[NEW MLA-C02]` Optimizing Foundation Model (FM) Deployments

#### Hosting, Serving & Model Compression `(PDF1 p.642–644)`
- **SageMaker AI to Bedrock Custom Model Import:** Train or fine-tune a model in SageMaker AI, then deploy via **Amazon Bedrock Custom Model Import** to get serverless inference `(PDF1 p.642)`.
- **Cross-Region Inference Profiles (Bedrock):** Route traffic across regions automatically for throughput/resilience `(PDF1 p.643)`.
- **EC2 Auto Scaling Groups / Load Balancing:** Can be placed in front of SageMaker AI endpoints `(PDF1 p.643)`.
- **Model Servers on SageMaker AI:** **DJL Serving (Deep Java Library)** (created by Amazon—high exam relevance!), **TorchServe**, **Deep Learning Containers (DLCs)**, and **Triton Inference Server** `(PDF1 p.643)`.
- **Tensor Parallelism:** Shards large LLM weights across multiple GPUs for better memory utilization per container `(PDF1 p.664)`.
- **Asynchronous Pattern:** Use SageMaker Async Endpoints or a custom **SNS + SQS** queue when low latency is not required `(PDF1 p.644)`.
- **Model Compression Techniques `(PDF1 p.644)`:**
  - **Quantization:** Lower precision of model weights.
  - **Pruning:** Remove less important weights/connections.
  - **Knowledge Distillation:** Train a smaller student model from a larger teacher model.
  - *Best Practice:* **Avoid premature optimization**—measure performance, cost, and resource utilization first `(PDF1 p.644)`.

#### Token Efficiency, Capacity Planning & AI Cost Drivers `(PDF1 p.661–665, p.671)`
- **Token Estimation & CloudWatch Metrics `(PDF1 p.661–662)`:**
  - **Bedrock `CountTokens` API:** Free API call that returns the exact token count for a request *before* running inference (behavior varies by model), letting you estimate costs and keep prompts within token limits `(PDF1 p.661, p.671)`.
  - **CloudWatch Metrics for Bedrock:** `InputTokenCount`, `outputTokenCount`, **TTFT (Time to First Token)** in streaming, invocation count, model latency, throttles, server errors, and client errors `(PDF1 p.661–662)`.
- **Token Efficiency Techniques `(PDF1 p.663)`:**
  - **Context Window Optimization / Pruning:** Chunk RAG data, cap retrieved chunks, filter chunks by metadata, summarize or drop older conversation history `(PDF1 p.663)`.
  - **Response Size Controls:** Set `maxTokens`, specify length constraints in prompts, use few-shot examples to set verbosity, or enforce JSON output format `(PDF1 p.663)`.
  - **Prompt Compression & RAG:** Use a small model to summarize large chats/documents before sending to a larger model; use Knowledge Bases instead of stuffing full documents into prompts `(PDF1 p.663)`.
- **Batching & Capacity Planning `(PDF1 p.664–665)`:**
  - **Batching:** Batch embeddings for vector stores; use **Bedrock Batch Inference** (submit prompts in S3, receive responses in S3) `(PDF1 p.664)`.
  - **Capacity Planning:** Calculate required **TPM (Tokens Per Minute)** and **RPM (Requests Per Minute)**; use the **AWS Service Quotas** Bedrock tool to request quota increases, or use CloudFormation templates for capacity planning `(PDF1 p.664)`.
  - **Provisioned Throughput:** Provision by Tokens or **Model Units (MUs)** for consistent high-volume performance; **mandatory for customized models**; pass the provisioned model ARN as `modelId` during inference `(PDF1 p.665)`.
  - **Cost Attribution:** Use **AWS Cost Explorer** to attribute model costs to business functions alongside CloudWatch dashboards `(PDF1 p.665)`.
- **5 AI-Specific Cost Drivers `(PDF1 p.671)`:**
  1. **FM Inference** (input + output tokens; On-Demand vs. Batch vs. Provisioned).
  2. **Token Usage** (prompts, history, RAG context, long outputs).
  3. **Embeddings** (embed once, batch jobs, right-size vector dimensions).
  4. **Vector Stores** (storage, dimensions, index/query capacity—index only what retrieval needs).
  5. **Agents Multiply Cost** (one user request triggers many model calls, retrievals, and tool invocations—optimize cost together with quality and latency) `(PDF1 p.671)`.

---

## Task Statement 3.2: Provision and Configure Resources for ML and AI Workloads

### 1. Infrastructure as Code (IaC): CloudFormation, CDK & SAM

- **AWS CloudFormation `(PDF1 p.704–707)`:**
  - Declarative JSON/YAML templates defining AWS resources and dependencies in the exact creation order `(PDF1 p.704, p.706)`.
  - Supports nearly all AWS resources (including `AWS::SageMaker::Model`), plus **Custom Resources** for unsupported resources `(PDF1 p.666, p.706)`.
  - **Benefits:** Infrastructure version control/code review, automatic stack cost tagging and cost estimation, dev cost-saving schedules (e.g., tear down at 5 PM, recreate at 8 AM), automated diagramming `(PDF1 p.705–706)`.
  - **CloudFormation + Infrastructure Composer:** Visualizes resources and relationships in a stack (e.g., WordPress or serverless architectures) `(PDF1 p.707)`.
- **AWS Cloud Development Kit (CDK) `(PDF1 p.708–711)`:**
  - Define infrastructure using imperative programming languages (**JavaScript/TypeScript, Python, Java, .NET**) via high-level **constructs** `(PDF1 p.708)`.
  - `cdk synth` compiles CDK code into a **CloudFormation template (JSON/YAML)**, letting you deploy infrastructure and application runtime code together (great for Lambda and ECS/EKS containers) `(PDF1 p.708–709)`.
- **CDK vs. SAM & CDK + SAM `(PDF1 p.710–711)`:**
  - **SAM (Serverless Application Model):** Serverless-focused declarative JSON/YAML for quickly starting with Lambda; leverages CloudFormation `(PDF1 p.710)`.
  - **CDK:** Covers all AWS services in general-purpose languages; leverages CloudFormation `(PDF1 p.710)`.
  - **CDK + SAM Local Testing:** Run `cdk synth` to generate `MyCDKStack.template.json`, then test Lambda functions locally via `sam local invoke -t MyCDKStack.template.json myFunction` `(PDF1 p.711)`.

---

### 2. `[NEW MLA-C02]` Prompt Management, LLM Agents & Multi-Agent Orchestration

#### Prompt Management with Amazon Bedrock `(PDF1 p.595)`
- Store, share, and **version** reusable prompts across applications `(PDF1 p.595)`.
- Include dynamic **variables** enclosed in double curly braces: `{{genre}}`, `{{number}}` `(PDF1 p.595)`.
- Create **Prompt Variants** to test different models or inference configurations `(PDF1 p.595)`.
- Use **Prompt Builder** in the console, associate **Tools** and **Caching**, and deploy tested prompts into a **Bedrock Flow** `(PDF1 p.595)`.

#### LLM Agents & Tool Selection `(PDF1 p.597–599)`
- An LLM agent pairs a foundation model with **memory**, a **planning module** (guidance to decompose requests into sub-questions), and **tools** `(PDF1 p.597)`.
- **How Tools Work:** Tools are functions exposed via a tools API (in Bedrock AgentCore, the **Gateway** exposes Lambda functions and APIs as **MCP tools**) `(PDF1 p.598–599)`.
- **Tool Definitions:** Defined via **JSON schemas** (or **OpenAPI / Smithy specs** for API-based Gateway targets) specifying parameter name, type, required flag, and **description**—the LLM relies heavily on tool/parameter descriptions to choose tools and extract arguments, or ask the user for missing information `(PDF1 p.599)`.
- **Agentic RAG & Code Execution:** Knowledge Bases act as another tool (`"Use this for answering questions about X"`), and AgentCore's **Code Interpreter** lets the agent write/execute code to answer questions or generate charts `(PDF1 p.599)`.

#### Adding Memory to Agents `(PDF1 p.607, p.611)`
- **Short-Term Memory:** Chat history and **Events** within an active **Session** (immediate context). Can live in-memory or in distributed caches/stores such as **Amazon ElastiCache**, **Amazon MemoryDB**, or **Amazon DynamoDB** `(PDF1 p.607, p.611)`.
- **Long-Term Memory:** Stores **extracted insights** across sessions—session summaries, user preferences, and semantic facts—using **Memory Records** and extraction **Strategies** `(PDF1 p.607, p.611)`. Stored in DynamoDB, SQLite, RDS, Aurora, **AgentCore Memory**, **Mem0** (used by AWS Strands), or Bedrock Knowledge Bases `(PDF1 p.607)`.

#### Multi-Agent Orchestration Patterns `(PDF1 p.600–606)`
Use multiple specialized agents when a single agent has **too many tools** (struggles with tool selection) or **complex conditional logic** makes a single prompt unwieldy; otherwise keep deterministic workflows simple `(PDF1 p.600–601)`.

| Pattern | Architecture & Flow | Best Used For |
| :--- | :--- | :--- |
| **Manager (Orchestrator–Workers)** `(PDF1 p.600, p.602)` | **Orchestrator** breaks down tasks and delegates to specialized **Worker** LLMs (each with its own tools/memory); a **Synthesizer** combines results `(PDF1 p.600, p.602)`. | Complex multi-step tasks requiring dynamic decomposition (e.g., multi-file coding changes, simultaneous multi-language translation) `(PDF1 p.600, p.602)`. |
| **Routing** `(PDF1 p.603)` | A **Router** classifies the input and selects **one** specialized downstream LLM/agent `(PDF1 p.603)`. | Complex workflows needing single-step classification (e.g., model-size routing, customer service query triage) `(PDF1 p.603)`. |
| **Parallelization** `(PDF1 p.604)` | Runs independent workers concurrently and combines via an **Aggregator** without complex orchestration `(PDF1 p.604)`. | **Sectioning** (running independent subtasks, multiple guardrails, or multiple evals in parallel) or **Voting** (different models/prompts vote on best output) `(PDF1 p.604)`. |
| **Prompt Chaining** `(PDF1 p.605)` | Sequential pipeline (`LLM 1` $\rightarrow$ `LLM 2` $\rightarrow$ `GATE` $\rightarrow$ `LLM 3`) with pass/fail gates to exit early or stay on track `(PDF1 p.605)`. | Discrete, known sequence of steps (e.g., write doc $\rightarrow$ translate; write outline $\rightarrow$ create slides) `(PDF1 p.605)`. |
| **Evaluator–Optimizer** `(PDF1 p.606)` | **Generator** produces output; **Evaluator** critiques it and loops back with feedback until quality passes `(PDF1 p.606)`. | Iterative refinement (e.g., code review + revision, multi-round complex search) `(PDF1 p.606)`. |

---

### 3. `[NEW MLA-C02]` Amazon Bedrock AgentCore & Model Context Protocol (MCP)

#### Amazon Bedrock AgentCore Overview `(PDF1 p.608–609, p.613)`
- **Serverless, Framework-Agnostic Agent Platform:** Hosts and scales AI agents without managing Docker/ECR/ECS manually `(PDF1 p.608)`. Works with **any** framework (**AWS Strands** [best support], **OpenAI Agents SDK**, **LangGraph / LangChain**, **CrewAI**, **Google ADK**) via the **`agentcore` CLI** and integrates with Bedrock Knowledge Bases `(PDF1 p.608)`.
- **Deprecated Legacy Path — Importing Bedrock Agents `(PDF1 p.613)`:** Classic **Bedrock Agents is deprecated for new customers**; AWS recommends migrating to AgentCore `(PDF1 p.613)`. Run `agentcore create --type import` with `agent-id`, `agent-alias-id`, and `region` to generate **Strands** (or LangChain/LangGraph) code for testing and deployment `(PDF1 p.613)`.
- **Core Capabilities `(PDF1 p.609)`:** Agent Identity, Tools, Memory, Gateways, Agent Runtime, Observability, Evaluations, Policies, Payments, Insights `(PDF1 p.609)`.

#### AgentCore Components Deep Dive

| Component | Key Capabilities & Exam Details |
| :--- | :--- |
| **Agent Runtime** `(PDF1 p.610)` | Serverless endpoints; `agentcore` CLI packages via **CodeBuild** and deploys to **ECR** (or bring custom Docker containers); supports multiple endpoints; **GenAI Observability** dashboard in CloudWatch `(PDF1 p.610)`. |
| **AgentCore Memory** `(PDF1 p.611)` | Serverless, scalable alternative to local SQLite; **Short-term** (`Session` objects containing `Events`) + **Long-term** (`Memory Records` + extraction `Strategies` for preferences, semantic facts, session summaries) `(PDF1 p.611)`. |
| **Built-In Tools** `(PDF1 p.612)` | • **Browser Tool:** Controls a browser to interact with web pages.<br>• **Code Interpreter:** Executes **Python, JavaScript, or TypeScript** inside an isolated container `(PDF1 p.612)`. |
| **AgentCore Gateway** `(PDF1 p.614)` | Converts **OpenAPI (REST)**, **Smithy models**, and **AWS Lambda** functions into **MCP tools** at scale; manages OAuth credentials and **semantic tool selection** `(PDF1 p.614)`. |
| **AgentCore Identity** `(PDF1 p.615)` | Central repository for **agent identities** (analogous to a Cognito user pool) for secure access to external tools and AWS services; secure credential storage, **OAuth 2.0**, built-in support for **Google, GitHub, Slack, Salesforce, Atlassian** `(PDF1 p.615)`. |
| **Policy & Enforcement** `(PDF1 p.616–617)` | Integrates with AgentCore Gateways to intercept tool calls **outside agent code**; written in **Cedar** (or NLP/form). **Deny by default**; validates full context, OAuth `sub` claims, and tool arguments; supports **Enforce** (block) and **Log-only** (test/validate) modes `(PDF1 p.616–617)`. |
| **AgentCore Evaluations** `(PDF1 p.618–621)` | Integrates with **Strands, LangGraph, OpenTelemetry, OpenInference**; visualizes in **CloudWatch AgentCore Observability Insights** with CloudWatch alarms; supports encrypted **cross-region inference** while maintaining origin data residency `(PDF1 p.618)`.<br>• **Built-In Evaluators:** Correctness, Helpfulness, Conciseness, Instruction following, Faithfulness, Response relevance, Coherence, Refusal, Goal success rate, Tool selection & parameter accuracy, Harmfulness, Stereotyping (configurable filters & sampling rate) `(PDF1 p.620)`.<br>• **Custom Evaluators:** Choose judge model, prompt, scoring scale labels, and evaluation level (**Session, Trace, or Tool call**) `(PDF1 p.621)`. |

#### Handling AgentCore Failure Modes `(PDF1 p.622)`
- **Coordination Failures** (stalled multi-agent handoffs / lost state): Checkpoint state in **AgentCore Memory**, time out & retry **idempotent** handoffs, use supervisor agent to detect stalled workers `(PDF1 p.622)`.
- **Truncated Streaming** (cut-off responses): Check the **stop reason**, buffer events and resume from last chunk, or fall back to non-streaming retry `(PDF1 p.622)`.
- **Tool Failures** (Gateway timeouts/errors): Return structured errors the LLM can act on, retry with **exponential backoff**, and use **circuit breakers & fallback tools** `(PDF1 p.622)`.
- **Safety Net:** Trace every step via CloudWatch / OpenTelemetry, alarm on error rates, and keep tools **idempotent** `(PDF1 p.622)`.

#### Additional Amazon Bedrock Features `(PDF1 p.623)`
- **Imported Models** (from S3 or SageMaker), **Model Evaluation** (Automatic: accuracy, toxicity, robustness, BERTScore, F1; Human: BYO team or AWS-managed team), **Provisioned Throughput**, **Watermark Detection** (detects Titan-generated images), and **Bedrock Studio** (web workspace without AWS accounts using SSO + IAM + external IdP) `(PDF1 p.623)`.

#### Model Context Protocol (MCP) & Deploying Custom MCP Servers `(PDF1 p.624–625)`
- **MCP Standard:** Standardized agent-tool interface (*"USB-C port for AI Applications"*); data layer uses **JSON-RPC 2.0** over **stdio** or **HTTP streaming**; servers expose **tools, resources, and prompts** `(PDF1 p.624)`.
- **Hosting Your Own MCP Server `(PDF1 p.625)`:**
  - **Stateless, lightweight access:** **AWS Lambda** (can pair with **API Gateway** to expose MCP endpoints) `(PDF1 p.625)`.
  - **Complex / stateful tools:** **Amazon ECS** or **AWS Fargate** `(PDF1 p.625)`.
  - **Managed Agent Platform:** Deploy directly with **AgentCore** `(PDF1 p.625)`.
  - Always use **MCP client libraries** rather than re-implementing the protocol `(PDF1 p.625)`.

---

## Task Statement 3.3: Set up CI/CD Pipelines and Orchestration of ML and AI Workflows

### 1. MLOps Orchestration: SageMaker Pipelines, Projects, Model Registry & Kubeflow

- **SageMaker Pipelines `(PDF2 p.120–125)`:**
  - Serverless workflow orchestration service defined via **Drag-and-drop UI**, **Pipelines SDK**, or **DAG JSON** `(PDF2 p.121)`.
  - **Structure:** Unique **pipeline name** per `(account, region)` pair, **steps** (e.g., execute code, create model, register model), and **parameters** with default values (`ParameterString`, `ParameterInteger`, `ParameterBoolean`, `ParameterFloat`) `(PDF2 p.122–124)`.
- **SageMaker Projects `(PDF1 p.682–683)`:**
  - SageMaker Studio's native MLOps CI/CD solution integrating source code repositories with SageMaker Pipelines to build images, prep data, train, evaluate, deploy, and monitor/update models `(PDF1 p.682)`.
- **SageMaker Model Registry `(PDF2 p.126–129)`:**
  - Centralized repository for registering models, associating **Model Metrics**, tracking **Model Lineage**, and managing versions via **Model Groups** and **Model Packages** `(PDF2 p.127–129)`.
  - **Approval Status** (`Approved`, `PendingManualApproval`, `Rejected`) gates automated CI/CD deployment triggers across environments/accounts `(PDF2 p.128–129)`.
- **SageMaker Components for Kubeflow Pipelines `(PDF1 p.680–681)`:**
  - Integrates SageMaker with Kubernetes/Kubeflow infrastructure for **hybrid ML workflows (on-premises + cloud)** `(PDF1 p.680)`.

---

### 2. Workflow & Event Services: EventBridge, Step Functions & MWAA

| Service | Core Abstraction & Limits | Key Features & ML/AI Integrations |
| :--- | :--- | :--- |
| **Amazon EventBridge** *(formerly CloudWatch Events)* `(PDF1 p.733–737)` | **Event Buses** (Default, Partner, Custom) + **Rules** (Schedules/Cron or Event Patterns) `(PDF1 p.733–735)` | • Reacts to S3 uploads, CodeBuild failures, CloudTrail API calls, EC2 state changes, or SageMaker/Model Registry events $\rightarrow$ targets Lambda, Batch, ECS Task, SQS, SNS, Kinesis, **Step Functions**, **CodePipeline**, CodeBuild `(PDF1 p.734)`.<br>• **Schema Registry:** Infers versioned schemas from bus events and generates application code `(PDF1 p.736)`.<br>• **Archive & Replay:** Archive filtered/all events indefinitely or for a set period and replay them `(PDF1 p.735)`.<br>• **Resource-based Policies:** Allow/deny cross-account or cross-region `PutEvents` to aggregate events centrally `(PDF1 p.735, p.737)`. |
| **AWS Step Functions** `(PDF1 p.738–742)` | Visual **State Machine**; max execution time = **1 year** `(PDF1 p.738, p.742)` | • Declarative retry/error handling outside code, audit history, and arbitrary **Wait** states `(PDF1 p.738)`.<br>• **State Types:** `Task` (Lambda, AWS services, 3rd-party APIs), `Choice`, `Wait`, `Parallel`, `Map` (parallel iteration over JSON/S3 objects/CSV datasets), `Pass`, `Succeed`, `Fail` `(PDF1 p.742)`.<br>• **ML Examples:** Train an ML model, Tune an ML model, Manage a Batch job `(PDF1 p.739–741)`. |
| **Amazon MWAA** *(Managed Workflows for Apache Airflow)* `(PDF1 p.743–747)` | Batch-oriented **Python DAGs** stored in **Amazon S3** (with zipped plugins/requirements) `(PDF1 p.743–745)` | • Runs inside a **VPC across at least 2 AZs** (private or public endpoints); IAM-managed Airflow Web Server `(PDF1 p.745)`.<br>• **Schedulers and Workers run on AWS Fargate containers** and autoscale up to defined limits `(PDF1 p.745–746)`.<br>• Open-source integrations with Athena, Batch, EMR, Fargate, EKS, Glue, Lambda, Redshift, SageMaker, S3, Secrets Manager `(PDF1 p.746)`. |

---

### 3. CI/CD Developer Tools & Git Workflows

- **AWS CodeCommit `(PDF1 p.716)`:** AWS-hosted private Git repository; acts as a CodePipeline Source stage where `git push` triggers retraining/redeployment `(PDF1 p.716)`. *(Note: AWS restored CodeCommit to General Availability in Nov 2025; both CodeCommit and CodeConnections are valid on the exam.)*
- **AWS CodeConnections `(PDF1 p.717)`:** Managed connections from AWS services/CodePipeline to external Git providers (**GitHub, GitHub Enterprise, GitLab, Bitbucket**) without storing third-party credentials in the pipeline `(PDF1 p.717)`.
- **AWS CodeBuild `(PDF1 p.714)`:** Fully managed, serverless, pay-as-you-go build service that compiles code, runs tests, and produces deployable artifacts `(PDF1 p.714)`.
- **AWS CodeDeploy `(PDF1 p.713)`:** Automated deployment to **EC2 instances and on-premises servers** (hybrid); targets must have the **CodeDeploy Agent** pre-installed `(PDF1 p.713)`.
- **AWS CodePipeline `(PDF1 p.715)`:** Managed CI/CD orchestration (`Code -> Build -> Test -> Provision -> Deploy`) integrating CodeCommit, CodeConnections, CodeBuild, CodeDeploy, Elastic Beanstalk, CloudFormation, GitHub, and custom plugins `(PDF1 p.715)`.

#### Git Review & Branching Strategies `(PDF1 p.723–732)`
- **Core Commands:** `git init`, `git clone`, `git status`, `git add`, `git commit -m`, `git log`, `git branch`, `git checkout -b`, `git merge`, `git push`, `git pull`, `git fetch` `(PDF1 p.724–726, p.729)`.
- **Undoing, Advanced & Recovery:** `git reset` / `git reset --hard` (local staging/working tree), `git revert <commit>` (safe undo via new commit), `git stash` / `git stash pop`, `git rebase`, `git cherry-pick`, `git blame`, `git diff`, `git fsck`, `git gc`, `git reflog` (recover lost commits) `(PDF1 p.727–730)`.
- **Git Flow `(PDF1 p.731)`:** Structured branching for scheduled/Scrum releases—`main` (production), `develop` (next release), `feature` (off `develop`), `release` (merge with `develop`), `hotfix` (off `main`) `(PDF1 p.731)`.
- **GitHub Flow `(PDF1 p.732)`:** Lightweight trunk-based model with only `main` and `feature` branches; after automated tests pass, merge to `main` and deploy to production immediately (supports multiple releases per day) `(PDF1 p.732)`.

---

### 4. `[NEW MLA-C02]` LLMOps / AIOps CI/CD

- **CI/CD for AI Artifacts `(PDF1 p.718–719)`:**
  - Generative AI apps require versioning and governance beyond source code:
    1. **Prompt templates & versions** $\rightarrow$ **Amazon Bedrock Prompt Management** `(PDF1 p.718)`.
    2. **ML models & custom/fine-tuned FMs** $\rightarrow$ **SageMaker Model Registry / MLflow** `(PDF1 p.718)`.
    3. **Agents & agent configurations** $\rightarrow$ **Bedrock agent versions & aliases** `(PDF1 p.718)`.
    4. **Knowledge-base / retrieval configurations** $\rightarrow$ versioned alongside the application `(PDF1 p.718)`.
  - **Pipeline Flow:** *Build & package* $\rightarrow$ *Test + AI evaluations* $\rightarrow$ *Register & version* $\rightarrow$ *Promote to production* (orchestrated by CodePipeline / CodeBuild); roll back to an earlier known-good version if validation fails `(PDF1 p.719)`.
- **Automating RAG / Knowledge Base Updates `(PDF1 p.720)`:**
  - When source documents change: *Ingest, preprocess & chunk* $\rightarrow$ *Update embeddings* $\rightarrow$ *Update vector store/KB* $\rightarrow$ *Validate retrieval quality* $\rightarrow$ *Promote refreshed KB* `(PDF1 p.720)`.
  - Bedrock Knowledge Bases sync is **incremental**: **`StartIngestionJob`** re-processes added, modified, and deleted documents `(PDF1 p.720)`. Trigger via events (e.g., S3 + EventBridge) or schedule, check job completion, and **validate retrieval quality** before promoting `(PDF1 p.720)`.
- **Prompt and GenAI Regression Testing in CI/CD `(PDF1 p.721–722)`:**
  - Because FM outputs are non-deterministic, CI/CD tests **must compare evaluation scores against acceptance thresholds—NOT exact string matches** `(PDF1 p.721–722)`.
  - Maintain a **fixed evaluation dataset** (normal cases, edge cases, key business scenarios, optional ground-truth references) plus a separate **held-out test set** distinct from prompt/model optimization data `(PDF1 p.721)`.
  - Score dimensions (correctness, completeness, relevance, safety, task-specific criteria) using **Amazon Bedrock Model Evaluations** (**Built-in metrics, Custom metrics, Human evaluation, or LLM-as-a-judge**) and block promotion if quality regresses below thresholds `(PDF1 p.722)`.

---

## Exam Decision Rules & Common Exam Traps

### Decision Rules (When to Choose X vs. Y)
1. **SageMaker Endpoint Selection:**
   - Low-latency interactive traffic $\rightarrow$ **Real-Time Inference** `(PDF1 p.667; PDF2 p.98)`.
   - Spiky/unpredictable traffic with idle zero-scale cost savings and cold-start tolerance $\rightarrow$ **Serverless Inference** `(PDF1 p.667–668; PDF2 p.99)`.
   - Payloads up to **1 GB**, long processing times, near-real-time queue $\rightarrow$ **Asynchronous Inference** `(PDF1 p.667; PDF2 p.101)`.
   - Offline scoring of entire S3 datasets with no live endpoint $\rightarrow$ **Batch Transform** `(PDF2 p.100)`.
   - Pre/post-processing + model inference in 2–15 sequential steps $\rightarrow$ **Inference Pipeline** `(PDF1 p.673)`.
   - Multiple models needing independent scaling policies on one endpoint $\rightarrow$ **Inference Components** `(PDF1 p.642)`.
2. **Safe Rollout Strategy:**
   - Compare a new model on live traffic *without* affecting user responses $\rightarrow$ **Shadow Tests** `(PDF1 p.645)`.
   - Shift live traffic gradually with automatic CloudWatch rollback $\rightarrow$ **Deployment Guardrails (Canary or Linear Blue/Green)** `(PDF1 p.645)`.
   - Manual traffic split for A/B testing $\rightarrow$ **Production Variants with Variant Weights** `(PDF1 p.656)`.
3. **Orchestration & Compute:**
   - ML-specific DAGs, Model Registry integration, SageMaker Studio CI/CD $\rightarrow$ **SageMaker Pipelines / Projects** `(PDF1 p.682; PDF2 p.121)`.
   - Existing Apache Airflow Python DAGs, complex ETL + ML coordination $\rightarrow$ **Amazon MWAA** `(PDF1 p.743–745)`.
   - Long-running (up to 1 year) visual state machines with retries/waits/Map over S3/CSV $\rightarrow$ **AWS Step Functions** `(PDF1 p.738, p.742)`.
   - Event-driven triggers, cron schedules, cross-account event routing, or schema inference $\rightarrow$ **Amazon EventBridge** `(PDF1 p.733–737)`.
   - Existing Kubernetes / hybrid on-prem + cloud ML workflows $\rightarrow$ **Amazon EKS + SageMaker Components for Kubeflow Pipelines** `(PDF1 p.680, p.698)`.
   - Non-ETL arbitrary Docker batch compute $\rightarrow$ **AWS Batch** (vs. **AWS Glue** for Spark ETL) `(PDF1 p.703)`.
4. **GenAI / Agent Hosting & Tooling:**
   - Need serverless FM inference from a SageMaker-tuned model $\rightarrow$ **Bedrock Custom Model Import** `(PDF1 p.642)`.
   - Customized FM in Bedrock with consistent high-volume SLA $\rightarrow$ **Provisioned Throughput** (using provisioned ARN as `modelId`) `(PDF1 p.665)`.
   - Estimate prompt token cost/size before calling an FM $\rightarrow$ **Bedrock `CountTokens` API** `(PDF1 p.661)`.
   - Building new agents on AWS $\rightarrow$ **Amazon Bedrock AgentCore** (or `agentcore create --type import` to migrate deprecated Bedrock Agents) `(PDF1 p.608, p.613)`.
   - Stateless lightweight MCP server $\rightarrow$ **AWS Lambda (+ API Gateway)**; complex/stateful MCP server $\rightarrow$ **Amazon ECS / Fargate** or **AgentCore** `(PDF1 p.625)`.
   - External Git repo (GitHub/GitLab/Bitbucket) as CodePipeline source without storing credentials $\rightarrow$ **AWS CodeConnections**; AWS-hosted private Git repo $\rightarrow$ **AWS CodeCommit** `(PDF1 p.716–717)`.

### Common Exam Traps
- **Single-Instance Multi-AZ Myth:** SageMaker cannot distribute an endpoint across multiple Availability Zones unless **`InitialInstanceCount > 1`** and the VPC has **at least 2 subnets in different AZs** `(PDF1 p.670)`.
- **ECS Volume Support Trap:** **Amazon EFS** works on both EC2 and Fargate launch types `(PDF1 p.695)`, whereas **Amazon S3 Files** works on **Fargate and ECS Managed Instances only**—**EC2 launch type is NOT supported** `(PDF1 p.696)`. Also, **Classic Load Balancer does NOT support Fargate** `(PDF1 p.694)`.
- **Spot Training Data Loss:** Managed Spot Training saves up to 90%, **but** Spot interruptions will lose progress unless **S3 checkpointing** is enabled `(PDF1 p.659)`.
- **Shadow Test vs. Canary Guardrail:** Shadow tests do **not** automatically promote or roll back based on alarms—you monitor in the console and manually promote; Blue/Green Deployment Guardrails support **auto-rollbacks** `(PDF1 p.645)`.
- **GenAI CI/CD Regression Trap:** Never test LLM/prompt changes with **exact string equality**; use evaluation datasets (plus a separate held-out set) scored against **acceptance thresholds** `(PDF1 p.721–722)`.
- **Knowledge Base Refresh Trap:** Calling `StartIngestionJob` is incremental, but a RAG refresh is only considered successful after ingestion completes **and retrieval quality is validated** before promotion `(PDF1 p.720)`.
- **Classic Bedrock Agents Deprecation:** Classic Bedrock Agents is **deprecated for new customers**—prefer **AgentCore** (and `agentcore create --type import` for migrations) `(PDF1 p.613)`.
- **AgentCore Policy Mode Trap:** AgentCore Policies (in Cedar) evaluate **outside agent code** and **deny by default**; use **Log-only mode** (not Enforce mode) when testing/validating new policies without breaking production traffic `(PDF1 p.616–617)`.
