# Tổng Hợp Kiến Thức Ôn Thi AWS Certified Machine Learning Engineer – Associate (`MLA-C02` / Beta `ME1-C02`)

Tài liệu này tổng hợp toàn bộ kiến thức **còn hiệu lực và trọng tâm** theo Exam Guide mới nhất của **`MLA-C02`** (mã đăng ký beta **`ME1-C02`**), đồng thời **loại bỏ / hạ ưu tiên** các phần đã lỗi thời (outdated) hoặc ngoài phạm vi thi (out-of-scope) dựa trên đối chiếu với 2 khóa học Udemy:
- **Course 1 (Trục chính):** [udemy_outline_frank_kane_mla_c02.md](file:///e:/Learning/AWS_MLA_C002/Data_source/udemy_outline_frank_kane_mla_c02.md) — *Frank Kane & Stephane Maarek*
- **Course 2 (Bổ trợ thực hành):** [udemy_outline_nikolai_schuler_mla_c02.md](file:///e:/Learning/AWS_MLA_C002/Data_source/udemy_outline_nikolai_schuler_mla_c02.md) — *Nikolai Schuler*

---

## 1. Thông Tin Kỳ Thi `MLA-C02` (Beta `ME1-C02`)

- **Lộ trình chuyển đổi:**
  - **`MLA-C01` (tiếng Anh):** Ngừng thi từ **28/09/2026**.
  - **`MLA-C02` Beta (mã đăng ký `ME1-C02`):** Mở đăng ký từ **01/09/2026**, bắt đầu thi từ **29/09/2026** (tiếng Anh).
  - **`MLA-C02` General Availability (GA):** Dự kiến phát hành rộng rãi từ **14/01/2027**.
- **Định dạng đề thi (Standard):**
  - **Số lượng câu hỏi:** ~**65 câu** (gồm câu tính điểm và câu thử nghiệm không tính điểm).
  - **Thời gian làm bài:** **130 phút** *(thí sinh không phải người bản ngữ tiếng Anh có thể xin cộng thêm +30 phút ESL accommodation trước khi đặt lịch thi)*.
  - **Điểm đậu:** **720 / 1000**.
- **Thay đổi cốt lõi so với `MLA-C01`:** Chuyển dịch mạnh từ ML bảng/truyền thống thuần SageMaker sang kết hợp **MLOps + GenAI / LLMOps / Agentic AI** (đưa **Amazon Bedrock**, **RAG & Vector Stores**, **AgentCore**, **Prompt Management**, **Guardrails**, **FM Evaluation & Cost Optimization** thành trọng tâm ngang hàng với **Amazon SageMaker AI**).

### Bảng 4 Content Domains & Trọng Số Chính Thức

| Content Domain | Trọng số (Scored) | Điểm nhấn mới ở `MLA-C02` |
| --- | :---: | --- |
| **Domain 1:** Data Preparation for ML and AI | **28%** | Vector databases (`S3 Vectors`, OpenSearch, `pgvector`), dữ liệu đa phương thức, chunking/embedding cho RAG, data integrity cho AI |
| **Domain 2:** ML Model and Foundation Model (FM) Development | **24%** | Chọn FM vs Traditional ML, Prompt Engineering, Fine-tuning (LoRA/PEFT), Continuous Pre-Training, Distillation, đánh giá LLM/RAG (`BLEU/ROUGE/BERTScore`, LLM-as-a-judge) |
| **Domain 3:** Deployment and Orchestration of ML and AI Workflows | **24%** | Bedrock inference options, Knowledge Bases, **Agentic Workflows & AgentCore**, MCP, LLMOps CI/CD & Prompt Regression Testing |
| **Domain 4:** Operating, Monitoring, and Securing ML and AI Solutions | **24%** | FM/Agent observability, tối ưu chi phí Token/Embedding/Vector DB, **Bedrock Guardrails**, Bedrock API Keys vs IAM, Responsible AI |

---

## 2. Tổng Hợp Kiến Thức Trọng Tâm Theo 4 Domains & 12 Task Statements

> Các chủ đề mới hoặc được mở rộng mạnh trong `MLA-C02` được gắn nhãn **`[MỚI MLA-C02]`**.

### Domain 1: Data Preparation for ML and AI (28%)

#### Task Statement 1.1: Collect and Store Data
- **Kiến trúc & Loại dữ liệu:** Structured / Semi-structured / Unstructured; Volume–Velocity–Variety (3 V's); Data Warehouse vs Data Lake vs Lakehouse vs Data Mesh; định dạng file tối ưu cho ML (`Parquet`, `ORC`, `Avro`, `JSON`, `CSV`, `RecordIO-protobuf`, `TFRecord`).
  - *Tham khảo:* Course 1 Sec 2 (bài 7–13); Course 2 Sec 15 (bài 189).
- **Amazon S3 (trọng tâm cao):**
  - Storage Classes & Intelligent-Tiering, Lifecycle Rules, Versioning, Cross/Same-Region Replication, S3 Event Notifications (S3 → SQS/SNS/Lambda/EventBridge).
  - Security & Access: Bucket Policies, Access Points, S3 Object Lambda (biến đổi dữ liệu khi đọc), Encryption (SSE-S3, SSE-KMS, **DSSE-KMS**), Performance (multipart upload, byte-range fetch, prefix/partitioning).
  - *Tham khảo:* Course 1 Sec 2 (bài 14–35); Course 2 Sec 12 & Sec 15 (bài 121–123, 171–188).
- **Block & File Storage cho Training:**
  - **Amazon EBS** (Elastic Volumes, throughput/IOPS), **Amazon EFS** (shared POSIX file system cho nhiều EC2/containers), **Amazon FSx for Lustre** (high-throughput cho distributed ML training đọc từ S3).
  - *Tham khảo:* Course 1 Sec 2 (bài 36–43); Course 2 Sec 15 (bài 191–194).
- **Streaming Data Ingestion:**
  - **Amazon Kinesis Data Streams** (shards, Enhanced Fan-Out, scaling, troubleshooting throttling), **Amazon Data Firehose** (near real-time delivery tới S3/OpenSearch/Redshift, Lambda transformation), **Amazon Managed Service for Apache Flink** (stateful stream analytics), **Amazon MSK / MSK Connect / MSK Serverless** (so sánh khi nào chọn Kinesis vs MSK), Replayability.
  - *Tham khảo:* Course 1 Sec 2 (bài 44–53); Course 2 Sec 14 (bài 152–166).
- **Databases:** **Amazon RDS / Aurora**, **Amazon DynamoDB**, **Amazon Redshift** cho feature lookup và metadata/training sources.
- **`[MỚI MLA-C02]` Vector Databases & Dữ liệu Đa Phương Thức (Multimodal):**
  - Lưu trữ & truy vấn vector embeddings cho RAG và semantic search: **Amazon S3 Vectors** (vector buckets & indexes tối ưu chi phí ở quy mô lớn), **Amazon OpenSearch Service** (k-NN vector engine), **Amazon RDS / Aurora PostgreSQL (`pgvector`)**.
  - Thu thập và lưu trữ dữ liệu đa phương thức (**text, image, audio**) cho workflow ML và GenAI.
  - *Tham khảo:* Course 1 Sec 8 (bài 184–191).

#### Task Statement 1.2: Perform Data Transformation, Feature Engineering, and Pre-processing
- **AWS Glue & Glue DataBrew:**
  - Glue Data Catalog, Crawlers, Glue ETL Jobs (Spark/Python Shell/Ray), **Job Bookmarks (Stateful vs Stateless ingestion)**, Glue Workflows, Partitioning; **AWS Glue DataBrew** (no-code visual prep & xử lý PII).
  - *Tham khảo:* Course 1 Sec 3 (bài 80–85); Course 2 Sec 12 & Sec 14 (bài 125–126, 133–148).
- **Amazon EMR & EMR Serverless:** Apache Spark trên EMR, chọn EMR Serverless vs EC2/EKS clusters, xử lý dữ liệu lớn (VD: TF-IDF / feature pipelines).
  - *Tham khảo:* Course 1 Sec 3 (bài 55–60); Course 2 Sec 14 (bài 167–170).
- **Amazon Athena:** Truy vấn serverless trên S3 qua Glue Catalog, **CTAS (`CREATE TABLE AS SELECT`)**, Workgroups, **Federated Queries**, ACID transactions (Iceberg), tối ưu hiệu năng & chi phí (Parquet, partitioning, compression).
  - *Tham khảo:* Course 1 Sec 3 (bài 86–91); Course 2 Sec 13 (bài 127–132).
- **SageMaker AI Data & Labeling Tools:**
  - **SageMaker Processing Jobs**, **SageMaker Feature Store** (Online Store cho low-latency inference vs Offline Store trên S3 cho training/time-travel), **SageMaker Ground Truth & Ground Truth Plus** (workforce private/public/vendor, active learning), **SageMaker Canvas** *(lưu ý: tính năng của Data Wrangler cũ trong Studio Classic đã được hợp nhất vào SageMaker Canvas)*.
  - *Tham khảo:* Course 1 Sec 3 (bài 68–79); Course 2 Sec 3 (bài 18–26).
- **Kỹ thuật Feature Engineering truyền thống:**
  - Imputing missing data (mean/median/mode/KNN/model-based), xử lý outliers (IQR, Z-score, clipping), xử lý **unbalanced data** (SMOTE, oversampling, undersampling, class weights), binning, log/power transforms, encoding (One-Hot, Ordinal, Target encoding), scaling/normalization vs standardization, shuffling, Curse of Dimensionality (PCA).
  - *Tham khảo:* Course 1 Sec 3 (bài 58, 61–64); Course 2 Sec 3 (bài 19).
- **`[MỚI MLA-C02]` Pre-processing cho GenAI / Foundation Models & RAG:**
  - Cấu hình và dùng **Embedding Models** (text & multimodal embeddings) chuyển dữ liệu thành vectors.
  - Xử lý văn bản nâng cao: **Tokenization**, domain-specific augmentation.
  - **Chuẩn bị tài liệu cho RAG:** Chiến lược **Chunking** (fixed-size, semantic, hierarchical), pre-retrieval processing, **Metadata extraction** & filtering.
  - **Data Masking, Redaction & Anonymization** (xử lý PII trước khi đưa vào training/RAG).
  - Chuẩn bị dataset cho **FM Fine-tuning**, **Continuous Pre-Training** và **Model Distillation**.
  - *Tham khảo:* Course 1 Sec 3 (bài 65–66) & Sec 8 (bài 179–186, 192–193).

#### Task Statement 1.3: Validate Data Quality and Manage Bias
- **Kiểm soát chất lượng dữ liệu:** **AWS Glue Data Quality** (DQDL rules), deduplication, phát hiện schema drift và giá trị ngoại lai.
  - *Tham khảo:* Course 1 Sec 3 (bài 82); Course 2 Sec 14 (bài 140).
- **Phát hiện & giảm thiểu thiên kiến (Bias):**
  - **Amazon SageMaker Clarify** pre-training bias metrics (Class Imbalance `CI`, DPL, KL/JS divergence), giải thích mô hình với **PDPs (Partial Dependence Plots)** và **SHAP / Shapley values**.
  - *Tham khảo:* Course 1 Sec 3 (bài 76–77); Course 2 Sec 6 (bài 49–55).
- **`[MỚI MLA-C02]` AI Training Data Integrity & Multimodal Bias:**
  - Kiểm tra tính toàn vẹn dữ liệu huấn luyện AI (**prompt–response pair validation**, content safety screening).
  - Đánh giá và tối ưu phân phối dữ liệu đa phương thức (numeric, text, image) để giảm bias trước khi train hoặc fine-tune FM.
  - *Tham khảo:* Course 1 Sec 3 (bài 67, 76).

---

### Domain 2: ML Model and Foundation Model (FM) Development (24%)

#### Task Statement 2.1: Choose Appropriate Modeling Approaches
- **AWS Managed AI Services (in-scope):** Chọn giải pháp API dựng sẵn thay vì tự train khi phù hợp bài toán:
  - **Amazon Comprehend** (& Comprehend Medical — NLP, NER, sentiment, PII), **Amazon Rekognition** (vision), **Amazon Textract** (OCR/forms/tables), **Amazon Transcribe** (speech-to-text), **Amazon Polly** (TTS/SSML), **Amazon Translate**, **Amazon Lex** (conversational bots), **Amazon Augmented AI (A2I)** (human review loop).
  - *Tham khảo:* Course 1 Sec 4 (bài 92–106, 108–109); Course 2 Sec 11 & Sec 19 (bài 109–117, 242–249).
- **Traditional ML & SageMaker Built-in Algorithms (nắm chắc bảng chọn thuật toán):**
  - Tabular: **XGBoost**, **LightGBM**, **Linear Learner**, **KNN**, **K-Means**, **PCA**.
  - Time-series & Anomaly: **DeepAR**, **Random Cut Forest (RCF)**.
  - Text & Vision: **BlazingText**, **Image Classification**, **Object Detection**, **Semantic Segmentation**.
  - *(Nhóm thuật toán ít gặp như Seq2Seq, Object2Vec, LDA, NTM, Factorization Machines, IP Insights chỉ cần nhớ 1 dòng use case).*
  - *Tham khảo:* Course 1 Sec 5 (bài 113–133); Course 2 Sec 4 & Sec 10 (bài 27, 79–83).
- **`[MỚI MLA-C02]` Foundation Models (FMs) vs Traditional ML & Cost-Effective Model Selection:**
  - Tiêu chí quyết định khi nào dùng **Traditional ML** (dữ liệu tabular nhỏ/vừa, yêu cầu độ trễ cực thấp, chi phí rẻ, giải thích rõ ràng) vs **Foundation Models trên Amazon Bedrock / SageMaker JumpStart** (tác vụ ngôn ngữ tự nhiên phức tạp, tóm tắt, sinh nội dung, suy luận đa bước, multimodal).
  - Lựa chọn FM tối ưu chi phí, latency, context window, khả năng multimodal và **Model Distillation** (dùng model lớn dạy model nhỏ hơn).
  - *Tham khảo:* Course 1 Sec 7 (bài 161–173) & Sec 8 (bài 175, 182, 215); Course 2 Sec 11 (bài 90–92).

#### Task Statement 2.2: Train, Fine-tune, and Customize Models
- **SageMaker Training & Distributed Training:**
  - **Input Modes:** `File` mode vs `Pipe` mode vs **`FastFile` mode** (streaming từ S3 không cần tải hết dữ liệu trước).
  - Tối ưu training job: **Managed Spot Training** + **Checkpointing**, **Warm Pools**, Cluster Health Checks & Automatic Restarts, **SageMaker Training Compiler**.
  - **Distributed Training:** Data Parallelism (`SMDDP`), Model Parallelism (`SMP`), **Elastic Fabric Adapter (EFA)**, **MiCS**.
  - Custom Training Scripts & Custom Docker Containers (BYOC).
  - *Tham khảo:* Course 1 Sec 5 (bài 115) & Sec 6 (bài 156–160); Course 2 Sec 4 (bài 30–33, 41–43).
- **Hyperparameter Tuning & AutoML:**
  - **Automatic Model Tuning (AMT):** Grid Search, Random Search, **Bayesian Optimization**, Hyperband; chọn objective metric & early stopping.
  - **SageMaker Autopilot / SageMaker Canvas AutoML**.
  - *Tham khảo:* Course 1 Sec 6 (bài 148–150); Course 2 Sec 4 (bài 34–40).
- **Deep Learning Fundamentals:** Activation functions (ReLU, Sigmoid, Softmax), CNNs, RNNs/LSTMs, Vanishing Gradient, Regularization (**Dropout, Early Stopping, L1/L2**), Bagging vs Boosting.
  - *Tham khảo:* Course 1 Sec 6 (bài 135–143, 147).
- **`[MỚI MLA-C02]` Transformer, Prompt Engineering & FM Customization:**
  - Kiến trúc **Transformer**, **Self-Attention / Multi-Head Attention**, Positional Encoding, LLM controls (`temperature`, `top_p`, `top_k`, max tokens, stop sequences).
  - **Prompt Engineering:** Zero-shot, Few-shot, Chain-of-Thought (CoT), System Prompts, **Amazon Bedrock Prompt Management**.
  - **Customizing FMs:**
    - **Fine-Tuning** (labeled prompt-completion pairs) & **LoRA / PEFT (Parameter-Efficient Fine-Tuning)**.
    - **Continuous Pre-Training** (unlabeled domain corpus) & rủi ro **Catastrophic Forgetting**.
    - **RAG vs Fine-Tuning vs Prompt Engineering** (khi nào dùng cách nào — câu hỏi kinh điển).
    - Tối ưu mô hình Embedding/Retrieval và **Re-Ranker Models trong Amazon Bedrock**.
  - *Tham khảo:* Course 1 Sec 7 (bài 162–173) & Sec 8 (bài 179–182, 194, 197–201).

#### Task Statement 2.3: Analyze and Evaluate the Performance of ML and AI Systems
- **Traditional Evaluation Metrics:**
  - Classification: Confusion Matrix, Accuracy, **Precision, Recall, F1-Score, ROC-AUC, PR-AUC** (lưu ý bài toán mất cân bằng lớp).
  - Regression: **RMSE, MAE, R²**.
  - *Tham khảo:* Course 1 Sec 6 (bài 144–146); Course 2 Sec 10 (bài 86–87).
- **Debugging, Tracking & Versioning:**
  - **SageMaker Debugger & Profiler** (phát hiện vanishing gradients, overfitting, bottleneck GPU/CPU), **TensorBoard**.
  - **Experiment Tracking:** **SageMaker Experiments** & **MLflow** (managed tracking server trên SageMaker cho cả ML & LLM experimentation).
  - **SageMaker Model Registry** (model packages, approval status: `PendingManualApproval`, `Approved`, `Rejected`).
  - **SageMaker Clarify** post-training bias metrics & SHAP explainability.
  - *Tham khảo:* Course 1 Sec 6 (bài 151–155); Course 2 Sec 5, 6, 7, 9 (bài 44–48, 52–58, 76–77).
- **`[MỚI MLA-C02]` Đánh giá Foundation Models, RAG & Agents:**
  - Metrics tự động cho NLP/LLM: **ROUGE**, **BLEU**, **BERTScore**.
  - **LLM-as-a-Judge** & **Amazon Bedrock Model Evaluations** (automatic evaluation vs human evaluation).
  - Đánh giá **RAG Retrieval Accuracy** (context relevance, faithfulness/groundedness, answer correctness).
  - **Human-in-the-loop (HITL)** & **Amazon Bedrock AgentCore Evaluators**.
  - *Tham khảo:* Course 1 Sec 8 (bài 209, 212, 214, 216–218).

---

### Domain 3: Deployment and Orchestration of ML and AI Workflows (24%)

#### Task Statement 3.1: Manage Deployment Infrastructure for ML and AI Workflows
- **SageMaker Hosting Options (bài thi hỏi rất nhiều theo use case):**
  - **Real-Time Inference:** low latency (ms), payload nhỏ, persistent endpoint.
  - **Serverless Inference:** traffic gián đoạn/không đều, chịu được cold start, pay-per-use.
  - **Asynchronous Inference:** payload lớn (tới 1GB), thời gian xử lý lâu (tới 1 giờ), hỗ trợ scale-to-zero với SNS notification.
  - **Batch Transform:** xử lý offline theo lô dữ liệu lớn lưu trên S3, không cần endpoint chạy 24/7.
  - **Multi-Model Endpoints (MME)** & **Multi-Container Endpoints (MCE)**, **Inference Pipelines** (chuỗi preprocessing + model + postprocessing).
  - *Tham khảo:* Course 1 Sec 9 (bài 223, 228–229, 231); Course 2 Sec 7 (bài 59–66).
- **Traffic Shifting, Scaling & Hardware:**
  - **Production Variants** (A/B testing), **Shadow Testing**, **Deployment Guardrails** (Blue/Green, Canary, Linear traffic shifting + CloudWatch Auto-rollback).
  - **Inference Recommender**, Application Auto Scaling (target tracking, cooldown), AI Hardware (**AWS Trainium** cho training, **AWS Inferentia / Inf2** cho inference), Spot instances.
  - Containers & Compute: **Docker**, **Amazon ECR**, **Amazon ECS**, **Amazon EKS**, **AWS Batch**, **AWS Lambda**.
  - *Tham khảo:* Course 1 Sec 4 (bài 111–112) & Sec 9 (bài 222–227, 235–242); Course 2 Sec 17 (bài 221–226).
- **`[MỚI MLA-C02]` Triển khai Foundation Models (Bedrock & SageMaker):**
  - Tối ưu triển khai FM trên SageMaker (LMI/vLLM/TGI containers, tensor parallelism) & **Amazon Bedrock** inference options: On-Demand, **Provisioned Throughput** (cam kết TPS cho custom/fine-tuned models), Batch Inference, **Cross-Region Inference Profiles**, **Custom Model Import**.
  - *Tham khảo:* Course 1 Sec 8 (bài 179, 207) & Sec 9 (bài 221, 226–227).

#### Task Statement 3.2: Provision and Configure Resources for ML and AI Workloads
- **Infrastructure as Code (IaC):** **AWS CloudFormation** & **AWS CDK** để cấp phát hạ tầng ML lặp lại được (SageMaker domains, VPC, endpoints, pipelines).
  - *Tham khảo:* Course 1 Sec 9 (bài 243–246); Course 2 Sec 17 (bài 219–220).
- **`[MỚI MLA-C02]` Kiến trúc RAG & Agentic Workflows:**
  - **Amazon Bedrock Knowledge Bases:** Cấu hình data sources (S3), chunking strategies, embedding models, vector stores (OpenSearch Serverless, S3 Vectors, Aurora `pgvector`), re-rankers & retrieval filters.
  - **Agentic AI & Multi-Agent Workflows:** Điều phối agent lập luận đa bước, Action Groups (OpenAPI + Lambda), **Short-term & Long-term Agent Memory**.
  - **Amazon Bedrock AgentCore:** Runtime harnesses, Memory & Tools, Gateway & Identity, Policies, Evaluators và xử lý **AgentCore Failure Modes**.
  - **Model Context Protocol (MCP):** Chuẩn hóa kết nối giữa LLM/Agents và external tools/data sources.
  - *Tham khảo:* Course 1 Sec 8 (bài 183–194, 202–213).

#### Task Statement 3.3: Set up CI/CD Pipelines and Orchestration of ML and AI Workflows
- **MLOps Pipelines & Orchestration:**
  - **Amazon SageMaker Pipelines & SageMaker Projects** (tích hợp Model Registry để tự động trigger deploy khi model được `Approved`).
  - **AWS Step Functions** (state machines điều phối workflow), **Amazon Managed Workflows for Apache Airflow (MWAA)** (DAG phức tạp), **Amazon EventBridge** (event-driven triggers: S3 upload, drift alert, Model Registry status change).
  - *Tham khảo:* Course 1 Sec 9 (bài 234, 256–260); Course 2 Sec 9 (bài 74–78).
- **CI/CD Developer Tools:**
  - **AWS CodePipeline**, **AWS CodeBuild**, **AWS CodeDeploy**, **AWS CodeConnections** (GitHub/GitLab/Bitbucket), **AWS CodeCommit** *(lưu ý: AWS đã khôi phục GA từ tháng 11/2025)*, Gitflow vs GitHub Flow.
  - *Tham khảo:* Course 1 Sec 9 (bài 247–250, 254–255).
- **`[MỚI MLA-C02]` LLMOps / AIOps CI/CD:**
  - **CI/CD cho AI Artifacts** (weights, prompts, eval datasets, agent configs).
  - **Prompt & GenAI Regression Testing trong CI/CD** (tự động chạy eval trước khi promote prompt/model mới).
  - **Tự động cập nhật RAG (Automating RAG Updates):** EventBridge/Step Functions trigger ingestion sync cho Bedrock Knowledge Base khi tài liệu S3 thay đổi.
  - Versioning cho **Prompt Management** & **Deployment Validation Systems**.
  - *Tham khảo:* Course 1 Sec 8 (bài 201, 219) & Sec 9 (bài 251–253).

---

### Domain 4: Operating, Monitoring, and Securing ML and AI Solutions (24%)

#### Task Statement 4.1: Monitor Data, Models, Agents, and Operational Infrastructure
- **Amazon SageMaker Model Monitor:**
  - Phát hiện 4 loại drift: **Data Quality** (schema/statistics drift), **Model Quality** (accuracy/F1/RMSE giảm khi có ground truth), **Bias Drift** (Clarify), **Feature Attribution Drift** (SHAP).
  - Quy trình: Tạo **Baseline** (từ training dataset) → Thiết lập **Monitoring Schedule** (xuất violation reports ra S3 & CloudWatch Metrics/Alarms → trigger retraining qua EventBridge).
  - *Tham khảo:* Course 1 Sec 9 (bài 232–233); Course 2 Sec 8 (bài 68–73).
- **Infrastructure & Observability:**
  - **Amazon CloudWatch** (Metrics, Logs, Unified Agent, Metric Filters, Alarms, Invocation/Latency/4xx/5xx/GPU/CPU metrics), **AWS X-Ray** (distributed tracing), **AWS CloudTrail** (API audit logs), **AWS Config** (compliance & configuration drift), **Amazon QuickSight / Quick Suite** (BI dashboards).
  - *Tham khảo:* Course 1 Sec 11 (bài 287–303); Course 2 Sec 16 & Sec 18 (bài 213–216, 227–235).
- **`[MỚI MLA-C02]` FM/LLM Observability, Agent Monitoring & Responsible AI:**
  - Theo dõi hiệu năng FM/LLM: Bedrock Model Invocation Logging (S3/CloudWatch), latency (TTFT, tokens/sec), chất lượng đầu ra và hallucination.
  - Giám sát và tự động hóa hiệu năng **Agentic Workflows** (tool call failures, coordination bottlenecks, guardrails triggers).
  - **Responsible AI & AWS Well-Architected Machine Learning Lens** (fairness, explainability, privacy, robustness, governance).
  - *Tham khảo:* Course 1 Sec 8 (bài 209, 211) & Sec 12 (bài 308–310).

#### Task Statement 4.2: Optimize and Manage ML and AI Solutions
- **Cost Management & Resource Efficiency:**
  - **AWS Budgets**, **AWS Cost Explorer**, **AWS Trusted Advisor**.
  - Tối ưu ML truyền thống: Spot Training, Inference Recommender, Right-sizing instances, Serverless/Async inference (scale-to-zero), Multi-Model Endpoints, S3 Intelligent-Tiering/Lifecycle.
  - *Tham khảo:* Course 1 Sec 9 (bài 224–225) & Sec 11 (bài 304–307).
- **`[MỚI MLA-C02]` Tối ưu Chi phí & Hiệu suất GenAI:**
  - **AI-Specific Cost Drivers** (input/output tokens, Provisioned Throughput vs On-Demand, embedding generation cost, vector DB storage/query cost, agent multi-step loops).
  - **Token Efficiency:** Prompt compression, prompt caching, giới hạn `max_tokens`, model routing/cascading (dùng model nhỏ cho tác vụ đơn giản, model lớn cho suy luận phức tạp).
  - Tối ưu throughput & resource utilization cho LLM endpoints.
  - *Tham khảo:* Course 1 Sec 8 (bài 215) & Sec 9 (bài 226–227, 230).

#### Task Statement 4.3: Secure ML and AI Workloads and Model Endpoints
- **IAM, Encryption & Secrets:**
  - **Principle of Least Privilege**, IAM Roles (Execution Role cho SageMaker, Service Roles), Resource-based Policies.
  - **AWS KMS** (Customer Managed Keys vs AWS Managed Keys, Cross-account/Cross-region encryption, encryption at rest cho S3/EBS/SageMaker volumes & model artifacts), **Encryption in Transit** (TLS/HTTPS, inter-container traffic encryption).
  - **AWS Secrets Manager** (rotation, DB/API credentials), **Amazon Macie** (tự động phát hiện PII/sensitive data trong S3).
  - **AWS Lake Formation** (row/column/cell-level **Data Filters**) & Athena Fine-Grained Access Control.
  - *Tham khảo:* Course 1 Sec 3 (bài 91), Sec 9 (bài 261–262), Sec 10 (bài 263–281); Course 2 Sec 16 (bài 195–206).
- **Network Isolation:**
  - **VPC, Subnets, Security Groups, NACLs, VPC Flow Logs**.
  - **VPC Endpoints (Gateway & Interface / AWS PrivateLink)** để SageMaker/Bedrock truy cập S3/ECR/CloudWatch không đi qua Internet công cộng; **SageMaker Network Isolation** (`enable_network_isolation=True`).
  - *Tham khảo:* Course 1 Sec 10 (bài 266, 282–286); Course 2 Sec 16 (bài 208–212).
- **`[MỚI MLA-C02]` Bảo mật GenAI, Guardrails & CI/CD Security:**
  - **Bedrock Credentials:** Phân biệt **Amazon Bedrock API Keys vs IAM Credentials** (short-term vs long-term, nguyên tắc ưu tiên IAM Roles).
  - **Amazon Bedrock Guardrails:** Content filtering (hate/insults/sexual/violence/misconduct), **Prompt Attack (jailbreak/injection) defense**, Denied Topics, Word Filters, **Sensitive Information Filters (PII masking/blocking)**, **Contextual Grounding Checks** (chống hallucination).
  - **AgentCore Identity & Policies** (kiểm soát quyền gọi tool/API của agent).
  - Bảo mật CI/CD pipelines (dùng các công cụ kiểm tra mã & lỗ hổng như **Amazon CodeGuru** / **Amazon Inspector**).
  - *Tham khảo:* Course 1 Sec 8 (bài 176, 195–196, 207–208).

---

## 3. Danh Sách Các Phần OUTDATED / OUT-OF-SCOPE Cần Loại Bỏ

### A. Loại bỏ hoàn toàn (Không thi / Đã deprecated / Out-of-scope chính thức)

| Chủ đề / Dịch vụ | Lý do loại bỏ | Bài cụ thể cần BỎ QUA trong 2 khóa Udemy |
| --- | --- | --- |
| **Amazon Fraud Detector** | AWS ngừng nhận khách hàng mới từ **07/11/2025** (khuyến nghị chuyển sang SageMaker/AutoGluon) và thuộc danh sách **out-of-scope** của `MLA-C02`. | **Course 2** Sec 11: bài **103–108** *(và Quiz 16 phần Fraud Detector)* |
| **Amazon Kendra** | Thuộc danh sách **out-of-scope** của `MLA-C02`. RAG & Enterprise search trong đề thi chuyển hẳn sang **Bedrock Knowledge Bases** (+ OpenSearch / S3 Vectors / pgvector). | **Course 2** Sec 11: bài **118–120** |
| **Amazon Forecast** | Thuộc danh sách **out-of-scope** của `MLA-C02` (time-series trong thi dùng SageMaker DeepAR hoặc custom/FM). | Không xuất hiện nhiều — nếu gặp trong đề mẫu cũ thì bỏ qua |
| **Các dịch vụ Out-of-scope khác theo AWS Exam Guide** | Không được kiểm tra làm đáp án đúng: `AWS Clean Rooms`, `Amazon DataZone`, `Amazon FinSpace`, `Amazon AppFlow`, `Amazon MQ`, `Amazon SWF`, `AWS App Runner`, `Elastic Beanstalk`, `Amazon Lightsail`, `AWS Outposts`, `ROSA`, `Amazon Connect`, `Amazon SES`, `WorkDocs`, `WorkMail`, `AWS DeepRacer`, `AWS DeepComposer`, `Amazon Braket`. | Chỉ cần nhớ tên để **loại trừ đáp án nhiễu** trong câu hỏi trắc nghiệm |
| **AWS Shield & AWS Data Exchange** | Không nằm trong trọng tâm kỹ năng của `MLA-C02`. | **Course 2** Sec 15 bài **190**, Sec 16 bài **207** |
| **UI cũ của SageMaker Data Wrangler (Studio Classic)** | Giao diện Data Wrangler cũ đã bị thay thế/tích hợp vào **SageMaker Canvas**. | **Course 2** Sec 3: bài **13–17** *(chỉ xem 1 lần khái niệm transform ở Course 1 bài 73–75 là đủ)* |
| **Code gọi API Amazon Titan thế hệ cũ** | Cách gọi model cũ trong Course 2 kém cập nhật hơn kiến thức Bedrock hiện đại (Converse API, Knowledge Bases, Guardrails, AgentCore). | **Course 2** Sec 11: bài **96** *(học Bedrock hoàn toàn theo Course 1 Sec 8)* |

### B. Hạ ưu tiên (Giảm trọng số mạnh từ `MLA-C01` → `MLA-C02`, chỉ đọc lướt 1–2 phút)

| Chủ đề | Hướng xử lý | Bài nên bỏ qua / lướt nhanh |
| --- | --- | --- |
| **Amazon Personalize** | Rất ít xuất hiện hoặc out-of-scope ở bản cập nhật mới; chỉ cần nhớ 1 dòng: *dịch vụ managed cho real-time recommendation*. | Bỏ 5 bài lab dài **Course 2** bài **98–102**; chỉ xem **Course 1** bài **107** (3 phút) |
| **Amazon Q Business hands-on UI chi tiết** | Chỉ cần nắm vai trò tổng quan (enterprise AI assistant) & xu hướng tích hợp **Amazon QuickSight / Quick Suite**. | Lướt hoặc bỏ lab **Course 2** Sec 19: bài **236–241** |
| **Nhóm Built-in Algorithms ít gặp** (`Seq2Seq`, `Object2Vec`, `IP Insights`, `NTM`, `LDA`, `Factorization Machines`) | Đề `MLA-C02` giảm câu hỏi học vẹt chi tiết thuật toán cũ để nhường chỗ cho FM/Bedrock. | Chỉ học cheat-sheet 1 dòng/thuật toán (đầu vào–đầu ra–use case), không học sâu hyperparameters |
| **SageMaker Neo & Reinforcement Learning chi tiết** | Không phải trọng tâm của `MLA-C02`. | Xem lướt khái niệm 2 phút (**Course 2** bài **67, 84–85**) |
| **Bài cài đặt cơ bản lặp lại** | Tránh mất thời gian xem lại giữa 2 khóa. | Bỏ **Course 2** bài **5, 12, 94–95** nếu đã học ở **Course 1** |

### C. Lưu ý quan trọng (KHÔNG outdated như nhiều blog/tài liệu 2024–2025 viết nhầm)
1. **AWS CodeCommit:** Từng bị AWS tạm đóng với khách hàng mới vào 07/2024, nhưng từ **11/2025 AWS đã khôi phục General Availability (GA)** trở lại. Do đó **CodeCommit + CodeConnections** vẫn hợp lệ trong phần CI/CD.
2. **Đổi tên thương hiệu dịch vụ:**
   - **Amazon SageMaker** → **Amazon SageMaker AI** (trong console & tài liệu mới).
   - **Amazon QuickSight** → đang gắn/mở rộng sang hệ sinh thái **Amazon Quick Suite / AWS Quick**.

---

## 4. Lộ Trình Học Kết Hợp Tối Ưu (Course 1 + Course 2)

1. **Trục học chính (100% theo Course 1 — Frank Kane & Stephane Maarek):**
   - Học toàn bộ **Sections 1 → 14** của Course 1 (đặc biệt **Sec 7, 8, 9** vì phủ đầy đủ các chủ đề mới nhất của `MLA-C02`: Bedrock Playground, LoRA, Distillation, RAG, **S3 Vectors**, Re-Ranker, Guardrails, Prompt Management, **AgentCore**, **MCP**, LLM Eval, Token Efficiency, GenAI CI/CD).
2. **Bổ sung có chọn lọc từ Course 2 (Nikolai Schuler) ở 7 cụm mà Course 2 thực hành sâu hơn:**
   - **Cụm 1 – SageMaker Clarify Hands-on:** Course 2 Sec 6 (bài 51–55) — bù cho phần demo Clarify còn mỏng ở Course 1.
   - **Cụm 2 – SageMaker Debugger & Profiling Hands-on:** Course 2 Sec 7 (bài 56–58).
   - **Cụm 3 – SageMaker Model Monitor (Baseline & Schedule):** Course 2 Sec 8 (bài 68–73).
   - **Cụm 4 – MLflow Tracking Server Hands-on:** Course 2 Sec 5 (bài 44–48).
   - **Cụm 5 – SageMaker Ground Truth Hands-on:** Course 2 Sec 3 (bài 23–26).
   - **Cụm 6 – SageMaker Deployment Endpoints Hands-on:** Course 2 Sec 7 (bài 60–66: Real-Time, Serverless, Batch Transform, Async, Multi-Model).
   - **Cụm 7 – Glue Bookmarks (Stateful vs Stateless) & Athena Federated Queries:** Course 2 Sec 13 (bài 129–132) & Sec 14 (bài 136–138).
3. **Luyện đề cuối khóa:**
   - Làm hết **11 Section Quizzes + Practice Test (65 câu)** ở Course 1.
   - Làm **Practice Exam (85 câu)** ở Course 2 Sec 20 *(lưu ý: tự bỏ qua hoặc không bận tâm nếu đề mẫu Course 2 còn sót câu về Fraud Detector, Kendra hoặc Personalize sâu)*.
