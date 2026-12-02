# AWS Certified Machine Learning Engineer – Associate (`MLA-C02`) — Tổng Hợp Trọng Tâm & Cheat Sheets (Song Ngữ Việt–Anh)

> **Thông tin kỳ thi:** `MLA-C02` (mã đăng ký beta `ME1-C02`) thay thế `MLA-C01` (ngừng bản tiếng Anh: 28/09/2026; thi Beta từ 29/09/2026; GA từ 14/01/2027). Định dạng chuẩn: **~65 câu hỏi**, **130 phút** (cộng thêm +30 phút ESL accommodation nếu xin trước khi đặt lịch), điểm đậu **720 / 1000**.
>
> **Quy ước song ngữ:** Phần giải thích viết bằng **tiếng Việt**, giữ nguyên toàn bộ **từ khóa kỹ thuật, tên dịch vụ AWS, API/CLI, metrics và tham số bằng tiếng Anh** để khớp 100% với đề thi; các từ khóa khó dịch/dễ nhầm có **chú thích tiếng Việt trong ngoặc đơn**. (Xem thêm bộ bản gốc tiếng Anh tại [Study_Notes/](file:///e:/Learning/AWS_MLA_C002/Study_Notes/00_MLA-C02_Exam_Summary_Index.md)).

---

## 1. Tài Liệu Ôn Thi Theo 4 Content Domains Chính Thức

| Content Domain | Trọng số | Tài liệu (Song ngữ) | Trọng tâm & Các phần `[NEW MLA-C02]` |
| --- | :---: | --- | --- |
| **Domain 1:** Data Preparation for ML and AI | **28%** | [Domain_1_Data_Preparation_28pct.md](file:///e:/Learning/AWS_MLA_C002/Study_Notes_VI/Domain_1_Data_Preparation_28pct.md) | **Task 1.1–1.3:** S3 (storage classes, encryption, events, performance), EBS/EFS/FSx for Lustre, Kinesis/Firehose/Flink/MSK, EMR/Spark, Glue/DataBrew/Data Quality, Athena (CTAS, Iceberg, Workgroups, Federated), Feature Store, Ground Truth, Clarify pre-training bias/SHAP; **`[NEW]`** **OpenSearch vs. S3 Vectors vs. Aurora `pgvector`**, multimodal data, **RAG Chunking** (Standard/Hierarchical/Semantic), PII masking, **AI training-data integrity (tính toàn vẹn dữ liệu huấn luyện AI)**. |
| **Domain 2:** ML Model and Foundation Model (FM) Development | **24%** | [Domain_2_Model_and_FM_Development_24pct.md](file:///e:/Learning/AWS_MLA_C002/Study_Notes_VI/Domain_2_Model_and_FM_Development_24pct.md) | **Task 2.1–2.3:** Managed AI services (Comprehend, Rekognition, Textract, Transcribe, Polly, Translate, Lex, Quick), AWS AI hardware (`Inf1/Inf2`, `Trn1/Trn2`), Input modes (`FastFile`), toàn bộ 18 SageMaker Built-in Algorithms, AMT/HPO (`Hyperband`/Bayesian), Autopilot, SMDDP/SMP/EFA/MiCS, MLflow & Model Registry; **`[NEW]`** Transformers & Self-Attention, LLM controls, **Prompt Engineering & Management**, **Fine-Tuning/LoRA**, **Continued Pre-Training**, **Catastrophic Forgetting**, **Model Distillation**, **ROUGE/BLEU/BERTScore**, **LLM-as-a-Judge**, **Bedrock Model Evaluations**. |
| **Domain 3:** Deployment and Orchestration of ML and AI Workflows | **24%** | [Domain_3_Deployment_and_Orchestration_24pct.md](file:///e:/Learning/AWS_MLA_C002/Study_Notes_VI/Domain_3_Deployment_and_Orchestration_24pct.md) | **Task 3.1–3.3:** SageMaker Endpoints (Real-Time, Serverless, Async, Batch Transform, MME, Inference Components, Inference Pipelines), Production Variants, Shadow Tests vs. Deployment Guardrails, Inference Recommender, Docker/BYOC (`/opt/ml/...`), ECS/EKS/Batch, CloudFormation/CDK/SAM, SageMaker Pipelines & Projects, EventBridge/Step Functions/MWAA, CodePipeline/CodeBuild/CodeDeploy/CodeCommit/CodeConnections; **`[NEW]`** FM deployment optimization (`CountTokens`, Provisioned Throughput, Custom Model Import), **Multi-Agent Patterns**, **Bedrock AgentCore**, **MCP**, **LLMOps CI/CD** (incremental RAG sync, threshold regression tests). |
| **Domain 4:** Operating, Monitoring, and Securing ML and AI Solutions | **24%** | [Domain_4_Operations_Monitoring_Security_24pct.md](file:///e:/Learning/AWS_MLA_C002/Study_Notes_VI/Domain_4_Operations_Monitoring_Security_24pct.md) | **Task 4.1–4.3:** Model Monitor (4 drift types + baseline/schedule), CloudWatch (Unified Agent, Logs Insights, Subscriptions vs. S3 export), X-Ray, CloudTrail, Config, QuickSight (SPICE + 13 visual types), Well-Architected ML Lens, Budgets/Cost Explorer/Trusted Advisor, IAM/KMS/Secrets Manager/Macie, Lake Formation Data Filters, VPC/SG/NACL/PrivateLink; **`[NEW]`** **AgentCore Evaluations & Failure Modes**, **AI Cost Drivers & Token Efficiency**, **Bedrock API Keys vs. IAM**, **Bedrock Guardrails**, **AgentCore Identity & Cedar Policies**. |

---

## 2. Ma Trận Quyết Định Nhanh Xuyên Suốt 4 Domains (Exam Decision Matrices)

### A. Storage, Streaming & Vector Stores (Domain 1)

| Nhu cầu / Workload | Lựa chọn AWS tối ưu | Thông số & Phân biệt cần nhớ |
| --- | --- | --- |
| HPC / Distributed ML training tốc độ cao đọc trực tiếp từ S3 | **Amazon FSx for Lustre** | Độ trễ sub-ms, đồng bộ hai chiều với S3; dùng **EFS** cho shared POSIX storage đa AZ (vd: SageMaker Domains); **EBS** là block storage khóa vào 1 AZ. |
| Dataset S3 lớn bị chậm lúc khởi động job vì chờ tải hết về | **SageMaker `FastFile` mode** | Stream trực tiếp từ S3 (thay thế `Pipe` mode cũ; khởi động nhanh hơn `File` mode). |
| Đẩy streaming không cần quản trị (zero-ops) + chuyển Parquet/ORC | **Amazon Data Firehose** | Serverless delivery tới S3/Redshift/OpenSearch; **không có replay (phát lại dữ liệu)**. |
| Custom streaming consumers, giữ thứ tự theo shard, cần replay | **Amazon Kinesis Data Streams** | Retention tối đa **365 ngày**; dùng **Enhanced Fan-Out** khi có `> 1–2` consumers hoặc cần độ trễ `~70 ms`. Dùng **MSK** cho hệ thống Apache Kafka có sẵn (chỉ *thêm* được partition, không split/merge như shard của Kinesis). |
| Production RAG độ trễ thấp + hybrid search (semantic + keyword) `[NEW]` | **Amazon OpenSearch Service** | Hỗ trợ hybrid search k-NN + keyword; lưu ý OpenSearch Serverless **không scale về 0 (does not scale to zero)**. |
| RAG vector tối ưu chi phí / dữ liệu cực lớn / truy vấn thưa `[NEW]` | **Amazon S3 Vectors** | Giảm tới **90% chi phí**, độ trễ `100 ms–1 s`; có thể tiering với OpenSearch (lưu ý: export sang OpenSearch sẽ **copy dữ liệu**, nên trả tiền cho cả hai). |
| RAG quy mô vừa/nhỏ nhiều dữ liệu có cấu trúc + lọc SQL phức tạp `[NEW]` | **Amazon Aurora / RDS `pgvector`** | Tốt nhất khi truy vấn chủ yếu dựa vào metadata quan hệ và SQL joins. |

### B. Chiến Lược Chunking Cho RAG Trong Amazon Bedrock `[NEW MLA-C02]` (Domain 1)

| Chiến lược (Strategy) | Cơ chế hoạt động | Khi nào chọn |
| --- | --- | --- |
| **Standard (Fixed-Size)** | Chia chunk theo số token cố định (mặc định ~300 tokens) có overlap (gối đầu) | Baseline nhanh, chi phí thấp cho tài liệu đồng nhất |
| **Hierarchical (Phân cấp)** | Parent chunks (ngữ cảnh rộng) + Child chunks (khớp vector chính xác) | Khi cần **match chính xác theo đoạn nhỏ** nhưng đưa **ngữ cảnh đoạn cha đầy đủ** vào FM |
| **Semantic (Ngữ nghĩa)** | Dùng FM tách đoạn theo sự chuyển ý / ranh giới chủ đề | Tài liệu phức tạp cần giữ trọn vẹn mạch chủ đề và chấp nhận thêm chi phí FM chunking |

### C. Bảng Chọn Nhanh SageMaker Built-in Algorithms (Domain 2)

| Bài toán | Algorithm | Format đầu vào / Quy tắc quan trọng | Lưu ý phần cứng (Hardware) |
| --- | --- | --- | --- |
| Phân loại / Hồi quy dữ liệu bảng (Tabular) | **XGBoost / LightGBM** | XGBoost: CSV, libsvm, RecordIO, Parquet; LightGBM: **chỉ txt/CSV** | **Memory-bound (`M5`)**, *không* chọn `C5` |
| Phân loại / Hồi quy tuyến tính | **Linear Learner** | **`Float32` RecordIO-protobuf** hoặc CSV (cột 1 = label); tự normalize | Multi-GPU **không** giúp tăng tốc |
| Dự báo chuỗi thời gian (Time-Series) | **DeepAR** | **JSON Lines** (`start`, `target`, `dynamic_feat`, `cat`); `prediction_length <= 400` | **Inference chỉ chạy CPU** |
| Phát hiện bất thường chuỗi thời gian | **Random Cut Forest (RCF)** | RecordIO-protobuf hoặc CSV | **Chỉ CPU** (không hỗ trợ GPU) |
| Phát hiện IP / đăng nhập bất thường | **IP Insights** | **Chỉ CSV (`Entity, IP`)**; `num_entity_vectors = 2x` số entity duy nhất | Khuyến nghị GPU |
| Tương tác cặp trên dữ liệu thưa (Sparse Matrix) | **Factorization Machines** | **`Float32` RecordIO-protobuf** (CSV không thực tế) | **Khuyến nghị CPU** (GPU lỗi với dữ liệu thưa) |
| Phân loại văn bản / Word Embeddings | **BlazingText** | `__label__<label>` (supervised) hoặc plain text (Word2vec, cấp độ từ) | `C5` (`< 2GB`) hoặc single GPU |
| Thị giác máy tính (Box / Nhãn ảnh / Mask từng pixel) | **Object Detection / Image Clf / Semantic Seg** | Bounding boxes / nhãn toàn ảnh / mask JPG+PNG từng pixel | Train GPU; inference CPU hoặc GPU |
| Phân cụm / Giảm chiều / Chủ đề | **K-Means / PCA / LDA / NTM** | RecordIO-protobuf hoặc CSV | **K-Means:** tối đa 1 GPU (ưu tiên CPU); **LDA:** single CPU |

### D. Tùy Biến Foundation Models Trong Amazon Bedrock `[NEW MLA-C02]` (Domain 2)

| Phương pháp | Dữ liệu cần có | Trọng số gốc (Base Weights) có đổi? | Khi nào chọn |
| --- | --- | --- | --- |
| **Prompt Engineering / Prompt Management** | Không cần train (chỉ instructions + few-shot) | **Không** | Lựa chọn đầu tiên; thử nghiệm nhanh, ép format/tone, CoT reasoning, chi phí train = 0 |
| **RAG (Bedrock Knowledge Bases)** | Tài liệu ngoài lưu trong Vector DB | **Không** | Neo câu trả lời vào dữ liệu mới/nội bộ, có trích dẫn nguồn, tránh phải train lại |
| **Fine-Tuning & LoRA (PEFT)** | Cặp có nhãn JSONL (`prompt`–`completion`) | **Có** (**LoRA** đóng băng base weights, chỉ train ma trận low-rank ở attention layers) | Dạy phong cách riêng, phân loại đặc thù, hoặc giảm bớt token prompt dài hạn |
| **Continued Pre-Training** | Kho văn bản miền chuyên ngành **không nhãn** (`{"input": "..."}`) | **Có** | Giúp FM quen thuật ngữ/tài liệu nội bộ đồ sộ; đề phòng **Catastrophic Forgetting** |
| **Model Distillation** | Production prompts → Teacher FM sinh dữ liệu tổng hợp | Train ra **Student FM mới nhỏ hơn** | Giảm mạnh **latency & chi phí inference** nhưng vẫn giữ chất lượng theo tác vụ |

### E. SageMaker Inference Endpoints & Chiến Lược Rollout An Toàn (Domain 3)

| Tùy chọn Inference | Độ trễ / Payload / Hành vi lúc rảnh | Use case chuẩn |
| --- | --- | --- |
| **Real-Time Inference** | Vài mili-giây; instance chạy liên tục (Multi-AZ bắt buộc **`InitialInstanceCount > 1`** ở `>= 2` AZ subnets) | API tương tác trực tiếp cần độ trễ thấp ổn định |
| **Serverless Inference** | Co về 0 khi rảnh (tiết kiệm chi phí); có **Cold Start (khởi động nguội)** | Traffic gián đoạn/thất thường chấp nhận được cold start |
| **Asynchronous Inference** | Payload tới **1 GB**, xử lý lâu, scale về 0 + gửi SNS notification | Request nặng (ảnh/video/file lớn) xử lý hàng đợi gần thời gian thực |
| **Batch Transform** | Chấm điểm offline toàn bộ dataset trên S3; không dựng endpoint 24/7 | Chạy batch định kỳ trên dữ liệu lớn |
| **Inference Pipelines** | 2–15 containers tuần tự trên 1 endpoint (vd: Spark/sklearn preprocessing + model) | Gộp tiền xử lý + dự đoán + hậu xử lý |
| **Multi-Model / Inference Components** | Dùng chung container (MME) hoặc scale độc lập từng model trên chung endpoint (Inference Components) | Host nhiều model tối ưu chi phí |

- **Triển khai an toàn:** Dùng **Shadow Tests (chạy ngầm đối chứng)** để đo model mới trên traffic thật *mà không* trả kết quả mới cho người dùng (promote thủ công); dùng **Deployment Guardrails (Blue/Green Canary hoặc Linear)** để chuyển dần traffic thật kèm **CloudWatch auto-rollback**.
- **Điều phối & CI/CD:** **SageMaker Pipelines / Projects** (DAG chuyên cho ML + Model Registry), **Step Functions** (state machine trực quan chạy tối đa **1 năm**), **MWAA** (Apache Airflow Python DAGs chạy trong VPC/Fargate), **EventBridge** (rule theo sự kiện + Schema Registry), **AWS CodeCommit** *(đã khôi phục GA từ 11/2025)* / **CodeConnections** (GitHub/GitLab/Bitbucket).

### F. Giám Sát, Tối Ưu Chi Phí & Bảo Mật (Domain 4)

| Mảng | Quy tắc & Lựa chọn dịch vụ thi `MLA-C02` |
| --- | --- |
| **Drift Monitoring** | **Model Monitor** theo dõi 4 loại: Data Quality (Deequ), Model Quality (cần ground-truth Merge Job), Bias Drift (Clarify), Feature Attribution Drift (SHAP). *Lưu ý:* Slide nhấn mạnh Model Monitor/Clarify/A2I đang ở **maintenance mode**, khuyến nghị stack hiện đại **MLflow + Evidently AI + CloudWatch + QuickSight**. |
| **CloudWatch vs. CloudTrail vs. Config** | Metrics/logs/RAM (qua **Unified Agent**) & đẩy log real-time Subscriptions → **CloudWatch**; *ai* đã gọi API nào (bật riêng **Data Events** cho S3 object; lưu mặc định 90 ngày) → **CloudTrail**; lịch sử cấu hình + rule tuân thủ + **SSM Remediation** (*không* chặn được API call) → **Config**. |
| **GenAI Cost Drivers & Token Efficiency `[NEW]`** | Gọi API **`CountTokens`** (miễn phí) trước khi inference; dùng **Intelligent Prompt Routing**, prompt caching/compression, cắt gọn context, giới hạn `max_tokens`; model fine-tuned trên Bedrock bắt buộc mua **Provisioned Throughput** (truyền provisioned ARN vào `modelId`). |
| **Bedrock Auth & Guardrails `[NEW]`** | **IAM Roles / STS** cho workload production; **Bedrock API Keys** (ngắn hạn max 12h; dài hạn chỉ dùng dev) cho thử nghiệm nhanh. Dùng **Bedrock Guardrails** để lọc nội dung/từ ngữ/chủ đề cấm, che PII runtime, chống prompt attack và **Contextual Grounding Check**. |
| **AgentCore Security & Policy `[NEW]`** | **AgentCore Identity** quản lý OAuth/credential riêng cho agent; **AgentCore Policies** (viết bằng ngôn ngữ **Cedar**) kiểm soát **bên ngoài code agent** qua Gateway, **deny by default (mặc định từ chối)**, có **Log-only mode** (test an toàn) vs. **Enforce mode** (chặn thật). |
| **VPC & SageMaker Network Isolation** | **Gateway Endpoints** = chỉ S3 & DynamoDB; **Interface Endpoints (PrivateLink)** = hầu hết dịch vụ AWS qua ENI. **Bẫy:** Bật **SageMaker Network Isolation** sẽ chặn *toàn bộ* mạng của container, **bao gồm cả quyền truy cập S3**. |

---

## 3. Bộ Lọc Dịch Vụ Outdated / Out-of-Scope (Loại Trừ Đáp Án Nhiễu)

- **Ngoài phạm vi thi `MLA-C02` (Out-of-Scope — loại bỏ nếu xuất hiện làm đáp án nhiễu):**
  - **Amazon Fraud Detector** *(ngừng nhận khách mới từ 07/11/2025; out-of-scope)*
  - **Amazon Kendra** *(out-of-scope; RAG dùng Bedrock Knowledge Bases)*
  - **Amazon Forecast**, **Amazon Personalize** *(out-of-scope / hạ ưu tiên)*
  - **AWS Clean Rooms**, **Amazon DataZone**, **Amazon FinSpace**, **Amazon AppFlow**, **Amazon MQ**, **Amazon SWF**, **AWS App Runner**, **Elastic Beanstalk**, **Amazon Lightsail**, **AWS Outposts**, **ROSA**, **AWS Shield**, **AWS Data Exchange**
- **Tính năng đã thay thế / Maintenance Mode cần lưu ý:**
  - **Classic Bedrock Agents** → deprecated cho khách mới; dùng/migrate sang **Amazon Bedrock AgentCore** (`agentcore create --type import`).
  - **Studio Classic Data Wrangler UI** → tính năng đã gộp vào **Amazon SageMaker Canvas**.
  - **SageMaker Training Compiler & SageMaker Debugger** → ngừng phát triển / maintenance mode (thay bằng **MLflow**, **TensorBoard**, **CloudWatch**).
  - **KHÔNG lỗi thời:** **AWS CodeCommit** đã **khôi phục General Availability (GA) từ tháng 11/2025** và vẫn hợp lệ cùng **AWS CodeConnections**.

---

## 4. Bảng Từ Điển Keyword Khó Dịch Hay Gặp Trong Đề `MLA-C02`

| Keyword tiếng Anh | Nghĩa ngắn gọn & Ngữ cảnh ra đề thi |
| --- | --- |
| **Catastrophic Forgetting** | *Quên kiến thức nền:* Khi fine-tune FM quá sâu trên dữ liệu hẹp làm model mất khả năng suy luận/code/tuân lệnh chung (chống bằng **data mixing**, LR nhỏ, ít epoch). |
| **Contextual Grounding Check** | *Kiểm tra độ bám sát ngữ cảnh:* Tính năng của **Bedrock Guardrails** đo độ bám nguồn tài liệu RAG và độ liên quan câu hỏi để chặn **hallucination (bịa đặt)**. |
| **Hallucination** | *Ảo giác / bịa đặt:* LLM tự bịa ra thông tin sai sự thật không có trong tài liệu ngữ cảnh. |
| **Idempotency / Idempotent** | *Tính lũy đẳng:* Gọi lại một thao tác/API/tool nhiều lần vẫn cho kết quả như gọi 1 lần, không tạo tác dụng phụ trùng lặp (rất quan trọng khi retry AgentCore tool calls). |
| **Non-deterministic** | *Không tất định:* Cùng một prompt có thể sinh ra câu trả lời khác nhau, nên CI/CD GenAI không được dùng `==` (exact string match) mà phải đo theo **ngưỡng điểm đánh giá (acceptance thresholds)**. |
| **Held-out Test Set** | *Tập kiểm thử tách biệt hoàn toàn:* Bộ dữ liệu giữ riêng biệt, không dùng lúc tối ưu prompt/model, chỉ dùng để đánh giá regression khách quan. |
| **Cold Start** | *Khởi động nguội:* Độ trễ ở request đầu tiên khi **Serverless Inference** hoặc Lambda phải khởi tạo lại container từ trạng thái 0. |
| **Scale-to-zero** | *Tự co về 0:* Khả năng tắt hết compute khi không có traffic để không tốn tiền nhàn rỗi (**Serverless / Async Inference** hỗ trợ; **OpenSearch Serverless** *không* scale về 0). |
| **Shadow Testing** | *Chạy thử nghiệm song song (chạy ngầm):* Nhân bản traffic thật sang variant mới để đo latency/output nhưng **không trả output đó cho user**; tự động hóa rollback thuộc về **Deployment Guardrails (Canary/Linear)**, không phải Shadow Test. |
| **Deny by default** | *Mặc định từ chối:* Nguyên tắc của IAM, S3 Bucket Policy và **AgentCore Cedar Policies** — mọi hành động đều bị chặn trừ khi có rule `Allow/Permit` rõ ràng. |
| **Log-only mode vs. Enforce mode** | *Chế độ chỉ ghi log vs. Chế độ cưỡng chế chặn:* Dùng **Log-only mode** khi mới thử nghiệm policy Cedar trên AgentCore để tránh làm sập traffic thật; chuyển **Enforce mode** khi đã kiểm chứng xong. |
| **Least Privilege** | *Nguyên tắc đặc quyền tối thiểu:* Chỉ cấp đúng quyền cần thiết trên đúng resource cụ thể (tránh `*`). |
| **Non-transitive** | *Không có tính bắc cầu:* Đặc tính của **VPC Peering** (A nối B, B nối C không tự nối A với C). |
| **Stateless vs. Stateful Firewall** | *Tường lửa không trạng thái vs. có trạng thái:* **NACL** là stateless (phải mở cả Inbound & Outbound + hỗ trợ `DENY` IP); **Security Group** là stateful (tự cho chiều về, chỉ có `ALLOW`). |
| **Data Drift vs. Model Quality Drift** | *Trôi dữ liệu đầu vào vs. Suy giảm chất lượng dự đoán:* Data drift chỉ báo phân phối input lệch baseline; muốn kết luận Model Quality giảm phải merge với **ground truth (nhãn thực tế)** thường bị trễ. |
| **Incremental Sync** | *Đồng bộ tăng dần:* Cơ chế `StartIngestionJob` của Bedrock Knowledge Base chỉ xử lý lại file mới/sửa/xóa thay vì index lại từ đầu. |
| **Curse of Dimensionality** | *Lời nguyền số chiều:* Khi số lượng feature quá lớn làm dữ liệu bị thưa (sparse), dễ overfit và tốn chi phí tính toán (giảm bằng PCA, feature selection, embeddings). |
| **Class Imbalance** | *Mất cân bằng lớp:* Tỉ lệ nhãn dương quá ít so với nhãn âm (vd: gian lận 0.1%), gây **Accuracy Paradox**; xử lý bằng **SMOTE**, class weights (`scale_pos_weight`), và đánh giá bằng **Precision, Recall, F1, PR-AUC**. |
| **Memory-bound vs. Compute-bound** | *Nghẽn RAM vs. Nghẽn CPU:* **XGBoost/LightGBM** là memory-bound nên chọn instance dòng **`M5`** thay vì `C5`. |
| **Vanishing / Exploding Gradient** | *Triệt tiêu / Bùng nổ đạo hàm:* Đạo hàm về 0 khiến mạng sâu ngừng học (trị bằng **ReLU, LSTM, ResNet**), hoặc tăng vọt thành `NaN` (trị bằng chuẩn hóa dữ liệu, giảm LR, gradient clipping). |
| **Brevity Penalty** | *Phạt câu trả lời quá ngắn:* Cơ chế trong metric **BLEU** nhằm ngăn model gian lận precision bằng cách chỉ sinh 1–2 từ khớp chính xác. |
| **Recall-oriented vs. Precision-oriented** | *Ưu tiên độ phủ vs. ưu tiên độ chính xác:* **ROUGE** thiên về recall (tóm tắt văn bản: có bao phủ đủ ý mẫu không); **BLEU** thiên về precision (dịch máy: từ sinh ra có chuẩn không). |
| **Point-in-Time / Time Travel** | *Truy vấn tại một mốc thời gian quá khứ:* Tính năng của **SageMaker Feature Store Offline Store** và **Athena Iceberg** để tái tạo dữ liệu training đúng thời điểm quá khứ, tránh **data leakage (rò rỉ dữ liệu tương lai)**. |
| **Byte-Range Fetches** | *Tải song song theo khoảng byte:* Kỹ thuật tăng tốc tải file lớn từ S3 bằng nhiều luồng đọc các đoạn byte khác nhau cùng lúc. |
| **Time to First Token (TTFT)** | *Thời gian chờ đến token đầu tiên:* Metric đo độ trễ phản hồi ban đầu của LLM streaming (phân biệt với tốc độ sinh token/s sau đó). |
| **Inter-container Traffic Encryption** | *Mã hóa lưu lượng giữa các container:* Bảo mật gói tin khi train phân tán đa node trên SageMaker, nhưng có thể làm **tăng thời gian và chi phí training** cho Deep Learning. |
