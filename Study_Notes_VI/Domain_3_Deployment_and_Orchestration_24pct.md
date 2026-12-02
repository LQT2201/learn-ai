# Domain 3: Triển khai và Điều phối ML & AI Workflows — Deployment and Orchestration of ML and AI Workflows (24%)

**Kỳ thi:** AWS Certified Machine Learning Engineer – Associate (`MLA-C02`)  
**Tỷ trọng Domain:** 24% nội dung tính điểm  

## Tổng quan Domain & Các thay đổi trọng tâm trong `MLA-C02`

Domain 3 đánh giá khả năng triển khai các mô hình machine learning và hệ thống generative AI vào môi trường production, quản lý hạ tầng tính toán và container bên dưới, cấp phát tài nguyên thông qua Infrastructure as Code (IaC — hạ tầng dưới dạng mã), và tự động hóa các pipeline MLOps và LLMOps từ đầu đến cuối.

Các điểm mới và mở rộng quan trọng trong **`MLA-C02`** so với các workflow ML truyền thống bao gồm:
- **`[NEW MLA-C02]` Tối ưu hóa Foundation Model (FM) & Các yếu tố chi phí (Cost Drivers):** Tối ưu token (`CountTokens` API, cắt tỉa ngữ cảnh, giới hạn độ dài phản hồi, nén prompt), Bedrock Provisioned Throughput (Tokens / Model Units), Batch Inference, các model server (DJL Serving, TorchServe, Triton, DLCs), Tensor Parallelism (song song hóa tensor), và Bedrock Custom Model Import `(PDF1 p.642–644, p.661–665, p.671)`.
- **`[NEW MLA-C02]` Prompt Management, LLM Agents & Multi-Agent Patterns:** Amazon Bedrock Prompt Management (biến giữ chỗ `{{variable}}`, các variants, flows), agent tích hợp công cụ (tool-augmented agents), Short-term Memory vs. Long-term Memory, và năm mẫu điều phối đa tác tử (multi-agent orchestration patterns) cốt lõi `(PDF1 p.595–607)`.
- **`[NEW MLA-C02]` Amazon Bedrock AgentCore & Model Context Protocol (MCP):** Nền tảng host agent serverless, độc lập framework (`Agent Runtime`, `AgentCore Memory`, `Gateway`, `Identity`, Cedar `Policy`, `Evaluations`, xử lý các chế độ lỗi), chuyển đổi từ Bedrock Agents đã ngừng khuyến nghị (`agentcore create --type import`), và triển khai các custom MCP server `(PDF1 p.608–625)`.
- **`[NEW MLA-C02]` LLMOps / AIOps CI/CD:** Quản lý phiên bản cho các AI artifact không phải mã nguồn (prompts, models, agent configs, retrieval configs), tự động làm mới Knowledge Base theo cơ chế tăng dần (`StartIngestionJob`), và GenAI Regression Testing (kiểm thử hồi quy chất lượng) dựa trên ngưỡng điểm đánh giá thay vì so khớp chuỗi chính xác `(PDF1 p.718–722)`.
- **Cập nhật công cụ lập trình viên (Developer Tooling Update):** Cả **AWS CodeCommit** (được khôi phục trạng thái General Availability vào tháng 11/2025) và **AWS CodeConnections** (cho GitHub, GitHub Enterprise, GitLab và Bitbucket) đều là các nguồn CI/CD hợp lệ `(PDF1 p.716–717)`.

---

## Task Statement 3.1: Quản lý hạ tầng triển khai cho ML và AI Workflows (Manage Deployment Infrastructure for ML and AI Workflows)

### 1. Các tùy chọn Hosting suy luận trên SageMaker (SageMaker Inference Hosting Options)

Amazon SageMaker AI triển khai các mô hình lên các endpoint được quản lý hoặc các batch job để bạn phục vụ dự đoán mà không phải quản lý hạ tầng thủ công `(PDF2 p.96–97)`.

| Tùy chọn Hosting | Độ trễ & Mức độ phù hợp tải | Ghi chú về Payload / Thời lượng / Scaling | Tình huống sử dụng điển hình |
| :--- | :--- | :--- | :--- |
| **Real-Time Inference** `(PDF1 p.667; PDF2 p.98)` | Các workload tương tác đòi hỏi **độ trễ thấp** và phản hồi tức thì | Endpoint chạy liên tục (persistent endpoint); hỗ trợ autoscaling và Deployment Guardrails (cơ chế bảo vệ triển khai tự rollback) `(PDF1 p.645, p.667)` | Gợi ý theo thời gian thực, chấm điểm trực tuyến độ trễ thấp `(PDF2 p.98)` |
| **Serverless Inference** `(PDF1 p.667–668; PDF2 p.99)` | Lưu lượng ngắt quãng, khó dự đoán hoặc biến động theo đỉnh kèm khoảng thời gian rảnh | **Scale-to-zero (tự co về 0 instance khi rảnh)**; trả tiền theo lượt dùng; chấp nhận được **Cold Start (độ trễ khởi động nguội)**; cấu hình container, memory và concurrency; theo dõi `ModelSetupTime`, `Invocations`, `MemoryUtilization` trong CloudWatch `(PDF1 p.667–668; PDF2 p.99)` | Các đợt tăng lưu lượng đột biến khó lường mà chi phí khi nhàn rỗi cần được loại bỏ hoàn toàn `(PDF1 p.668; PDF2 p.99)` |
| **Asynchronous Inference** `(PDF1 p.644, p.667; PDF2 p.101)` | Chấp nhận độ trễ gần thời gian thực (near-real-time); thời gian xử lý lâu | Đưa request vào hàng đợi và xử lý bất đồng bộ; hỗ trợ payload lớn tới **1 GB**; hỗ trợ auto-scaling (bao gồm tự co về 0 khi hàng đợi rỗng) và Deployment Guardrails `(PDF1 p.645, p.667; PDF2 p.101)` | Tài liệu kích thước lớn, dữ liệu audio/video/hình ảnh cần thời gian xử lý kéo dài `(PDF1 p.667; PDF2 p.101)` |
| **Batch Transform** `(PDF2 p.100)` | Dự đoán ngoại tuyến / theo lịch trên toàn bộ tập dữ liệu; **không có persistent endpoint** | Chạy inference theo lô bằng processing job; cũng được dùng để tiền xử lý tập dữ liệu trước khi huấn luyện `(PDF2 p.100)` | Chấm điểm các tập dữ liệu tĩnh lớn trong S3 mà không cần duy trì endpoint chạy liên tục `(PDF2 p.100)` |
| **Multi-Model Endpoints (MME)** `(PDF1 p.642)` | Lưu trữ nhiều mô hình trên một endpoint dùng chung duy nhất | Giảm chi phí hosting trên nhiều mô hình `(PDF1 p.642)` | Nhiều mô hình có tần suất gọi ít hoặc trung bình dùng chung tài nguyên tính toán `(PDF1 p.642)` |
| **Multi-Container Endpoints (MCE) & Inference Components** `(PDF1 p.642)` | Lưu trữ nhiều container trên một endpoint; **Inference Components** cho phép mỗi mô hình có **chính sách scaling riêng** | Hỗ trợ Deployment Guardrails, VPC và cô lập mạng (network isolation) `(PDF1 p.642)` | Các framework mô hình đa dạng hoặc các FM cần scale độc lập theo từng mô hình `(PDF1 p.642)` |

#### Inference Pipelines `(PDF1 p.672–673)`
- Là một **chuỗi tuyến tính gồm 2 đến 15 container** xử lý được cả **Real-Time Inference** và **Batch Transform** `(PDF1 p.673)`.
- Kết hợp tiền xử lý (pre-processing), dự đoán (prediction) và hậu xử lý (post-processing) bằng bất kỳ sự pha trộn nào giữa các thuật toán tích hợp sẵn đã huấn luyện hoặc custom Docker containers `(PDF1 p.673)`.
- Hỗ trợ các container **Spark ML** (có thể chạy với AWS Glue hoặc Amazon EMR và tuần tự hóa sang định dạng **MLeap**) và **scikit-learn** `(PDF1 p.673)`.

#### Triển khai từ Model Artifacts & Công cụ triển khai `(PDF1 p.666–667)`
- **SageMaker JumpStart:** Triển khai các mô hình đã huấn luyện sẵn lên các endpoint cấu hình sẵn `(PDF1 p.666)`.
- **`ModelBuilder` (SageMaker Python SDK):** Cấu hình và triển khai thiết lập mô hình trực tiếp từ code `(PDF1 p.666)`.
- **AWS CloudFormation:** Triển khai nhất quán, có thể lặp lại bằng tài nguyên `AWS::SageMaker::Model` để tạo model phục vụ endpoint hosting `(PDF1 p.666)`.
- **SageMaker Neo (Tóm tắt):** Biên dịch/tối ưu hóa mô hình cho phần cứng đích như chip **AWS Inferentia** `(PDF1 p.667)`.

#### Bối cảnh SageMaker Debugger & Profiling cho mức độ sẵn sàng triển khai `(PDF2 p.88–94)`
Trước khi đưa mô hình lên triển khai production, **SageMaker Debugger** giám sát và phân tích hiệu năng (profile) các training job theo thời gian thực để phát hiện sớm lỗi, tránh lãng phí tài nguyên tính toán và đảm bảo chất lượng mô hình `(PDF2 p.89–94)`:
- **Các Framework được hỗ trợ:** Apache MXNet, TensorFlow, PyTorch, XGBoost `(PDF2 p.90)`.
- **Quy trình thiết lập:** Định nghĩa các debug rule tích hợp sẵn hoặc tùy chỉnh $\rightarrow$ cấu hình Debugger hook trong training script $\rightarrow$ chạy training job $\rightarrow$ theo dõi/phân tích các tensor thu thập được theo thời gian thực trong SageMaker Studio hoặc Console, kèm cảnh báo (alarm notifications) và hành động khắc phục `(PDF2 p.89, p.91)`.
- **Các vấn đề phát hiện được:** Vanishing gradients hoặc exploding gradients (điều chỉnh learning rate, gradient clipping, tinh chỉnh kiến trúc), **overfitting (quá khớp)** (theo dõi validation metrics), và **underfitting (chưa khớp)** (theo dõi đường cong loss để cải thiện độ phức tạp mô hình hoặc chất lượng dữ liệu) `(PDF2 p.92)`.
- **Profiling:** Giám sát các chỉ số hệ thống và framework để tối ưu hóa mức sử dụng tài nguyên và giảm chi phí huấn luyện `(PDF2 p.94)`.

---

### 2. Production Variants, Shadow Testing & Các cơ chế bảo vệ triển khai

#### Production Variants & A/B Testing `(PDF1 p.656)`
- Chạy nhiều phiên bản mô hình phía sau một endpoint duy nhất bằng **Production Variants** `(PDF1 p.656)`.
- **Variant Weights** kiểm soát tỷ lệ phân phối lưu lượng (ví dụ: gửi **10%** lưu lượng thực tế sang một model variant mới để A/B testing và kiểm chứng ngoài thực tế, sau đó tăng lên **100%** khi đã tự tin — vì đánh giá ngoại tuyến đơn thuần không phải lúc nào cũng đủ) `(PDF1 p.656)`.

#### Deployment Safeguards: Deployment Guardrails vs. Shadow Testing `(PDF1 p.645)`
Khả dụng cho cả endpoint **Real-Time** và **Asynchronous Inference** `(PDF1 p.645)`:

| Cơ chế bảo vệ | Cách thức hoạt động | Các biến thể / Chế độ | Rollback & Đưa lên chính thức (Promotion) |
| :--- | :--- | :--- | :--- |
| **Deployment Guardrails (Blue/Green Deployments)** `(PDF1 p.645)` | Kiểm soát việc chuyển lưu lượng production trực tiếp từ cụm cũ (blue fleet) sang cụm mới (green fleet) `(PDF1 p.645)` | • **All at once:** Chuyển 100% lưu lượng ngay lập tức, theo dõi, rồi tắt blue fleet.<br>• **Canary:** Chuyển một phần nhỏ lưu lượng trước, theo dõi, rồi chuyển phần còn lại.<br>• **Linear:** Chuyển lưu lượng theo các bước đều nhau tuyến tính `(PDF1 p.645)`. | Hỗ trợ **auto-rollbacks** nếu các CloudWatch alarm/metric vượt ngưỡng `(PDF1 p.645)`. |
| **Shadow Tests (Shadow Variants)** `(PDF1 p.645, p.656)` | **Shadow Testing (chạy thử nghiệm song song không ảnh hưởng user thật)**: định tuyến bản sao các request thực tế sang shadow variant song song mà không trả kết quả của shadow về cho người gọi `(PDF1 p.645)` | So sánh hiệu năng/độ trễ/đầu ra của shadow variant với phiên bản production hiện tại `(PDF1 p.645)` | Bạn tự theo dõi trong SageMaker console và **quyết định thủ công** khi nào đưa nó lên thay thế `(PDF1 p.645)`. |

---

### 3. Quản lý tài nguyên SageMaker, Scaling & Tính sẵn sàng cao (High Availability)

- **Loại Instance (`Instance Types`) `(PDF1 p.658)`:**
  - **Training (Deep Learning):** Dùng các GPU instance (`P3`, `g4dn`) `(PDF1 p.658)`.
  - **Inference:** Thường ít tốn tài nguyên tính toán hơn; các CPU instance tối ưu tính toán (`C5`, ví dụ `ml.c5.xlarge`) thường là đủ và tránh được chi phí GPU đắt đỏ `(PDF1 p.658, p.669)`.
- **Managed Spot Training `(PDF1 p.659)`:**
  - Sử dụng EC2 Spot instances để tiết kiệm tới **90%** chi phí so với On-Demand `(PDF1 p.659)`.
  - Spot instances có thể bị gián đoạn (interrupted) $\rightarrow$ luôn cấu hình **checkpoint về Amazon S3** để quá trình training có thể tiếp tục lại; tổng thời gian training có thể tăng lên trong lúc chờ Spot capacity `(PDF1 p.659)`.
- **Automatic Scaling `(PDF1 p.660, p.667)`:**
  - Scaling policy định nghĩa **target metrics (chỉ số mục tiêu)**, **min/max capacity**, và **Cooldown Period (thời gian chờ ổn định giữa các lần scale)** tích hợp với Amazon CloudWatch để scale động số lượng instance cho một production variant `(PDF1 p.660)`.
  - Luôn **load test (kiểm thử tải)** cấu hình scaling trước khi đưa vào sử dụng ở production `(PDF1 p.660)`.
- **Amazon SageMaker Inference Recommender `(PDF1 p.669)`:**
  - Tự động hóa việc load testing và tinh chỉnh mô hình dựa trên mô hình đã đăng ký trong **Model Registry** (các mô hình có sẵn trong model-zoo có thể đã có sẵn benchmark) `(PDF1 p.669)`.
  - **Instance Recommendations (~45 phút):** Chạy load test tự động trên các loại instance được khuyến nghị `(PDF1 p.669)`.
  - **Endpoint Recommendations (~2 giờ):** Load test tùy chỉnh nơi bạn chỉ định các instance, mẫu lưu lượng, độ trễ và yêu cầu thông lượng (throughput) `(PDF1 p.669)`.
  - Trả về các chỉ số như `CostPerHour`, `CostPerInference`, `MaximumInvocations`, `ModelLatency`, cùng với `EndpointConfiguration` (`InstanceType`, `InitialInstanceCount`, `VariantName`) `(PDF1 p.669)`.
- **Availability Zones & High Availability `(PDF1 p.670)`:**
  - SageMaker tự động cố gắng phân bổ các endpoint instance qua nhiều Availability Zones (AZs), **nhưng yêu cầu phải có nhiều hơn một instance** (`InitialInstanceCount > 1`) để phân bổ đa AZ (multi-AZ) `(PDF1 p.670)`.
  - Khi triển khai trong VPC, hãy cấu hình VPC với **ít nhất hai subnet, mỗi subnet nằm ở một AZ khác nhau** `(PDF1 p.670)`.

---

### 4. SageMaker & Docker Containers (BYOC — Bring Your Own Container)

Mọi mô hình trong SageMaker đều được huấn luyện và lưu trữ bên trong các **Docker container** cô lập lưu trên **Amazon ECR** `(PDF1 p.647–649)`. Bạn có thể dùng các container dựng sẵn của AWS (TensorFlow, PyTorch, XGBoost, Scikit-learn, MXNet, Chainer, Spark ML; huấn luyện phân tán qua **Horovod** hoặc **Parameter Servers**), mở rộng từ image dựng sẵn, hoặc **Bring Your Own Container (BYOC)** `(PDF1 p.647, p.649)`.

#### Bộ công cụ Container của SageMaker (SageMaker Container Toolkits) `(PDF1 p.649)`
- **SageMaker Training Toolkit** (`pip install sagemaker-training`): Điều chỉnh một base image để chạy các training job trên SageMaker `(PDF1 p.649, p.653)`.
- **SageMaker AI Inference Toolkit** (`pip install sagemaker-inference`): Điều chỉnh một base image để hosting/inference mô hình `(PDF1 p.649)`.

#### Cấu trúc thư mục bắt buộc (`/opt/ml`) `(PDF1 p.650–651)`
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
  ├── model          # Ghi model artifacts đã train vào đây để SageMaker upload lên S3
  ├── code
  │   └── <script files>
  └── output
      └── failure    # Ghi lý do lỗi vào đây nếu training thất bại
  ```
- **Deployment / Inference Container `(PDF1 p.651)`:**
  ```text
  /opt/ml
  └── model
      └── <model files>
  ```
- **Bố cục Custom Docker Image điển hình (`WORKDIR`) `(PDF1 p.652)`:** `nginx.conf`, `predictor.py`, `serve/`, `train/`, `wsgi.py` `(PDF1 p.652)`.

#### `Dockerfile` & Các biến môi trường quan trọng `(PDF1 p.653–655)`
```dockerfile
FROM tensorflow/tensorflow:2.0.0a0
RUN pip3 install sagemaker-training
COPY train.py /opt/ml/code/train.py
ENV SAGEMAKER_PROGRAM train.py
```
*(Nguồn: `PDF1 p.653`)*

- **Các biến môi trường chính `(PDF1 p.654)`:**
  - `SAGEMAKER_PROGRAM`: Script điểm đầu vào (entrypoint) nằm trong `/opt/ml/code` `(PDF1 p.654)`.
  - `SAGEMAKER_TRAINING_MODULE` / `SAGEMAKER_SERVICE_MODULE`: Các module training/serving tùy chỉnh `(PDF1 p.654)`.
  - `SM_MODEL_DIR`: Đường dẫn tới `/opt/ml/model` `(PDF1 p.654)`.
  - `SM_CHANNELS` / `SM_CHANNEL_*`: Các kênh dữ liệu đầu vào `(PDF1 p.654)`.
  - `SM_HPS` / `SM_HP_*`: Các siêu tham số (hyperparameters) `(PDF1 p.654)`.
  - `SM_USER_ARGS`: Các tham số dòng lệnh của người dùng `(PDF1 p.654)`.
- **Kiểm thử cục bộ & Gọi BYOC `(PDF1 p.655)`:** Build cục bộ (`docker build -t foo .`), sau đó test bằng `Estimator(image_name='foo', role='SageMakerRole', train_instance_count=1, train_instance_type='local')` và `estimator.fit()` trước khi push lên Amazon ECR `(PDF1 p.655)`.

---

### 5. Điều phối Compute & Container trên AWS (AWS Compute & Container Orchestration)

- **Docker vs. Virtual Machines `(PDF1 p.688)`:** Máy ảo (VMs) ảo hóa phần cứng qua Hypervisor với một Guest OS đầy đủ cho mỗi VM; Docker container dùng chung nhân Host OS thông qua Docker Daemon, cho phép mật độ triển khai cao hơn, khởi chạy nhanh hơn và khả chuyển (portable) giữa các môi trường `(PDF1 p.685, p.688)`.
- **Amazon ECR (Elastic Container Registry) `(PDF1 p.687, p.697)`:** Registry lưu trữ Docker image riêng tư và công khai (`gallery.ecr.aws`) được quản lý, lưu trữ trên nền **Amazon S3**, kiểm soát truy cập qua **IAM**, hỗ trợ **quét lỗ hổng image (image vulnerability scanning), quản lý phiên bản, image tags, và lifecycle policies** `(PDF1 p.687, p.697)`.

#### So sánh Amazon ECS, Amazon EKS, AWS Fargate & AWS Batch

| Dịch vụ / Tùy chọn | Kiến trúc & Quản lý | Tùy chọn Compute / Node | IAM, Networking & Storage Volumes |
| :--- | :--- | :--- | :--- |
| **Amazon ECS — EC2 Launch Type** `(PDF1 p.691, p.693–696)` | Điều phối container gốc của AWS; bạn tự cấp phát & bảo trì EC2 instance chạy **ECS Agent** `(PDF1 p.691)` | Các EC2 instance được đăng ký vào ECS Cluster `(PDF1 p.691)` | • **EC2 Instance Profile:** Được ECS Agent dùng để gọi ECS, gửi log tới CloudWatch, kéo ECR image, đọc Secrets Manager / SSM Parameter Store.<br>• **ECS Task Role:** IAM role riêng cho từng task (truy cập S3, DynamoDB, v.v.).<br>• **Load Balancers:** ALB (đa số trường hợp), NLB (thông lượng cao/PrivateLink), CLB (cũ, không khuyến nghị).<br>• **Volumes:** Hỗ trợ **Amazon EFS**; **Amazon S3 Files KHÔNG được hỗ trợ** trên EC2 launch type `(PDF1 p.693–696)`. |
| **Amazon ECS — Fargate Launch Type** `(PDF1 p.692, p.694–696)` | Container **Serverless**; không cần quản lý EC2 instance; scale bằng cách thay đổi số lượng task `(PDF1 p.692)` | Các task serverless định kích thước theo CPU / RAM `(PDF1 p.692)` | • **ECS Task Role** cho quyền của task.<br>• **Load Balancers:** ALB hoặc NLB (CLB **không** hỗ trợ Fargate).<br>• **Volumes:** **Amazon EFS** (lưu trữ chia sẻ multi-AZ serverless) và **Amazon S3 Files** (hỗ trợ trên Fargate và ECS Managed Instances) `(PDF1 p.694–696)`. |
| **Amazon EKS** `(PDF1 p.698–701)` | Dịch vụ **Kubernetes** mã nguồn mở được quản lý; lý tưởng để chuyển dịch K8s hybrid/on-prem/multi-cloud; một EKS cluster cho mỗi region; log/metric qua **CloudWatch Container Insights** `(PDF1 p.698)` | • **Managed Node Groups:** ASG do EKS quản lý (On-Demand hoặc Spot).<br>• **Self-Managed Nodes:** ASG do người dùng tự tạo (có thể dùng Amazon EKS Optimized AMI, On-Demand hoặc Spot).<br>• **AWS Fargate:** Các pod serverless `(PDF1 p.700)`. | • **Storage (`StorageClass` + CSI driver):** Amazon EBS, **Amazon EFS** (chạy được với Fargate), **Amazon FSx for Lustre**, **Amazon FSx for NetApp ONTAP** `(PDF1 p.701)`. |
| **AWS Batch** `(PDF1 p.702–703)` | Thực thi batch job serverless sử dụng **Docker images**; tự động cấp phát EC2/Spot instance tối ưu; lập lịch bằng CloudWatch Events / EventBridge `(PDF1 p.702–703)` | Các EC2 & Spot instance tạo động trong tài khoản của bạn, do Batch quản lý `(PDF1 p.702–703)` | **AWS Batch vs. AWS Glue:** Dùng **Glue** cho ETL Spark/Scala/Python tích hợp Data Catalog/Athena/Redshift Spectrum; dùng **AWS Batch** cho **mọi tác vụ tính toán tổng quát không phải ETL** được đóng gói trong Docker `(PDF1 p.703)`. |

---

### 6. `[NEW MLA-C02]` Tối ưu hóa triển khai Foundation Model (FM)

#### Hosting, Serving & Nén mô hình (Model Compression) `(PDF1 p.642–644)`
- **SageMaker AI sang Bedrock Custom Model Import:** Huấn luyện hoặc fine-tune mô hình trong SageMaker AI, sau đó triển khai qua **Amazon Bedrock Custom Model Import** để có serverless inference `(PDF1 p.642)`.
- **Cross-Region Inference Profiles (Bedrock):** Tự động định tuyến lưu lượng qua nhiều region để tăng thông lượng và khả năng chịu lỗi (resilience) `(PDF1 p.643)`.
- **EC2 Auto Scaling Groups / Load Balancing:** Có thể đặt phía trước các SageMaker AI endpoint `(PDF1 p.643)`.
- **Model Servers trên SageMaker AI:** **DJL Serving (Deep Java Library)** (do Amazon tạo ra — rất dễ ra thi!), **TorchServe**, **Deep Learning Containers (DLCs)**, và **Triton Inference Server** `(PDF1 p.643)`.
- **Tensor Parallelism (song song hóa tensor):** Chia nhỏ trọng số LLM cỡ lớn qua nhiều GPU để sử dụng bộ nhớ tốt hơn trên mỗi container `(PDF1 p.664)`.
- **Mô hình bất đồng bộ (Asynchronous Pattern):** Dùng SageMaker Async Endpoints hoặc hàng đợi tùy chỉnh **SNS + SQS** khi không yêu cầu độ trễ thấp `(PDF1 p.644)`.
- **Các kỹ thuật nén mô hình (Model Compression Techniques) `(PDF1 p.644)`:**
  - **Quantization (lượng tử hóa):** Giảm độ chính xác bit của trọng số mô hình.
  - **Pruning (cắt tỉa):** Loại bỏ các trọng số/kết nối ít quan trọng.
  - **Knowledge Distillation (chưng cất tri thức):** Huấn luyện một mô hình học trò (student model) nhỏ hơn từ một mô hình thầy (teacher model) lớn hơn.
  - *Best Practice:* **Tránh tối ưu hóa quá sớm (avoid premature optimization)** — hãy đo lường hiệu năng, chi phí và mức sử dụng tài nguyên trước `(PDF1 p.644)`.

#### Tối ưu Token, Hoạch định năng lực & Các yếu tố chi phí AI `(PDF1 p.661–665, p.671)`
- **Ước lượng Token & Chỉ số CloudWatch `(PDF1 p.661–662)`:**
  - **Bedrock `CountTokens` API:** Lời gọi API miễn phí trả về chính xác số lượng token cho một request *trước khi* chạy inference (hành vi thay đổi tùy mô hình), giúp ước lượng chi phí và giữ prompt trong giới hạn token `(PDF1 p.661, p.671)`.
  - **CloudWatch Metrics cho Bedrock:** `InputTokenCount`, `outputTokenCount`, **TTFT (Time to First Token)** khi streaming, số lượt gọi (invocation count), độ trễ mô hình (model latency), throttles, lỗi server và lỗi client `(PDF1 p.661–662)`.
- **Các kỹ thuật tối ưu Token (Token Efficiency Techniques) `(PDF1 p.663)`:**
  - **Tối ưu hóa / Cắt tỉa Context Window:** Chia nhỏ (chunk) dữ liệu RAG, giới hạn số lượng chunk truy xuất, lọc chunk theo metadata, tóm tắt hoặc loại bỏ lịch sử hội thoại cũ `(PDF1 p.663)`.
  - **Kiểm soát kích thước phản hồi (Response Size Controls):** Thiết lập `maxTokens`, chỉ rõ ràng buộc độ dài trong prompt, dùng few-shot examples để định hình độ dài câu trả lời, hoặc bắt buộc định dạng đầu ra JSON `(PDF1 p.663)`.
  - **Nén Prompt & RAG:** Dùng một mô hình nhỏ để tóm tắt các đoạn chat/tài liệu lớn trước khi gửi tới mô hình lớn hơn; dùng Knowledge Bases thay vì nhồi toàn bộ tài liệu vào prompt `(PDF1 p.663)`.
- **Batching & Hoạch định năng lực (Capacity Planning) `(PDF1 p.664–665)`:**
  - **Batching:** Gom lô (batch) các embeddings cho vector store; dùng **Bedrock Batch Inference** (nộp prompt trên S3, nhận phản hồi trên S3) `(PDF1 p.664)`.
  - **Capacity Planning:** Tính toán **TPM (Tokens Per Minute)** và **RPM (Requests Per Minute)** cần thiết; dùng công cụ Bedrock **AWS Service Quotas** để yêu cầu tăng hạn mức, hoặc dùng các template CloudFormation cho việc hoạch định năng lực `(PDF1 p.664)`.
  - **Provisioned Throughput:** Cấp phát theo Tokens hoặc **Model Units (MUs)** để đảm bảo hiệu năng ổn định ở lưu lượng cao; **bắt buộc đối với các mô hình tùy chỉnh (customized models)**; truyền ARN của provisioned model làm `modelId` khi chạy inference `(PDF1 p.665)`.
  - **Phân bổ chi phí (Cost Attribution):** Dùng **AWS Cost Explorer** để phân bổ chi phí mô hình cho từng bộ phận kinh doanh song song với các dashboard CloudWatch `(PDF1 p.665)`.
- **5 yếu tố chi phí đặc thù của AI (5 AI-Specific Cost Drivers) `(PDF1 p.671)`:**
  1. **FM Inference** (token đầu vào + đầu ra; On-Demand vs. Batch vs. Provisioned).
  2. **Token Usage** (prompts, lịch sử chat, ngữ cảnh RAG, đầu ra dài).
  3. **Embeddings** (chỉ embed một lần, chạy theo batch job, chọn kích thước vector phù hợp).
  4. **Vector Stores** (lưu trữ, số chiều, năng lực đánh chỉ mục/truy vấn — chỉ index những gì thực sự cần truy xuất).
  5. **Agents nhân rộng chi phí (Agents Multiply Cost)** (một yêu cầu người dùng kích hoạt nhiều lần gọi mô hình, truy xuất dữ liệu và gọi tool — cần tối ưu chi phí cùng lúc với chất lượng và độ trễ) `(PDF1 p.671)`.

---

## Task Statement 3.2: Cấp phát và Cấu hình tài nguyên cho ML và AI Workflows (Provision and Configure Resources for ML and AI Workloads)

### 1. Infrastructure as Code (IaC): CloudFormation, CDK & SAM

- **AWS CloudFormation `(PDF1 p.704–707)`:**
  - Các template JSON/YAML khai báo (declarative) định nghĩa tài nguyên AWS và các phụ thuộc theo đúng thứ tự khởi tạo `(PDF1 p.704, p.706)`.
  - Hỗ trợ hầu hết mọi tài nguyên AWS (bao gồm `AWS::SageMaker::Model`), cộng thêm **Custom Resources** cho các tài nguyên chưa được hỗ trợ `(PDF1 p.666, p.706)`.
  - **Lợi ích:** Quản lý phiên bản hạ tầng / review code, tự động gắn thẻ chi phí stack và ước lượng chi phí, lịch trình tiết kiệm chi phí môi trường dev (ví dụ: xóa hạ tầng lúc 5 PM, tạo lại lúc 8 AM), tự động vẽ sơ đồ `(PDF1 p.705–706)`.
  - **CloudFormation + Infrastructure Composer:** Trực quan hóa tài nguyên và mối quan hệ trong một stack (ví dụ: kiến trúc WordPress hoặc serverless) `(PDF1 p.707)`.
- **AWS Cloud Development Kit (CDK) `(PDF1 p.708–711)`:**
  - Định nghĩa hạ tầng bằng các ngôn ngữ lập trình mệnh lệnh (**JavaScript/TypeScript, Python, Java, .NET**) thông qua các **constructs** mức cao `(PDF1 p.708)`.
  - `cdk synth` biên dịch code CDK thành một **CloudFormation template (JSON/YAML)**, cho phép bạn triển khai hạ tầng và mã runtime ứng dụng cùng nhau (rất phù hợp cho Lambda và container ECS/EKS) `(PDF1 p.708–709)`.
- **CDK vs. SAM & CDK + SAM `(PDF1 p.710–711)`:**
  - **SAM (Serverless Application Model):** JSON/YAML khai báo tập trung vào serverless để bắt đầu nhanh với Lambda; tận dụng CloudFormation bên dưới `(PDF1 p.710)`.
  - **CDK:** Bao phủ toàn bộ dịch vụ AWS bằng ngôn ngữ lập trình phổ thông; tận dụng CloudFormation bên dưới `(PDF1 p.710)`.
  - **Kiểm thử cục bộ CDK + SAM:** Chạy `cdk synth` để tạo `MyCDKStack.template.json`, sau đó test các hàm Lambda cục bộ bằng `sam local invoke -t MyCDKStack.template.json myFunction` `(PDF1 p.711)`.

---

### 2. `[NEW MLA-C02]` Prompt Management, LLM Agents & Multi-Agent Orchestration

#### Prompt Management với Amazon Bedrock `(PDF1 p.595)`
- Lưu trữ, chia sẻ và **quản lý phiên bản (version)** các prompt tái sử dụng xuyên suốt các ứng dụng `(PDF1 p.595)`.
- Đưa vào các **biến động (dynamic variables)** đặt trong cặp dấu ngoặc nhọn kép: `{{genre}}`, `{{number}}` `(PDF1 p.595)`.
- Tạo **Prompt Variants** để thử nghiệm các mô hình hoặc cấu hình inference khác nhau `(PDF1 p.595)`.
- Dùng **Prompt Builder** trên console, gắn kết **Tools** và **Caching**, và triển khai các prompt đã kiểm thử vào một **Bedrock Flow** `(PDF1 p.595)`.

#### LLM Agents & Lựa chọn công cụ (Tool Selection) `(PDF1 p.597–599)`
- Một LLM agent kết hợp một foundation model với **memory (bộ nhớ)**, một **planning module (module lập kế hoạch)** (hướng dẫn phân rã yêu cầu thành các câu hỏi con), và **tools (công cụ)** `(PDF1 p.597)`.
- **Cách Tools hoạt động:** Các tool là những hàm được phơi bày qua tools API (trong Bedrock AgentCore, **Gateway** phơi bày các hàm Lambda và API dưới dạng **MCP tools**) `(PDF1 p.598–599)`.
- **Định nghĩa Tool:** Được định nghĩa qua **JSON schemas** (hoặc **OpenAPI / Smithy specs** cho các Gateway target dạng API) chỉ rõ tên tham số, kiểu dữ liệu, cờ bắt buộc (required flag), và **mô tả (description)** — LLM phụ thuộc rất nhiều vào phần mô tả tool/tham số để chọn đúng tool và trích xuất đối số, hoặc hỏi lại người dùng nếu thiếu thông tin `(PDF1 p.599)`.
- **Agentic RAG & Thực thi code:** Knowledge Bases đóng vai trò như một tool khác (`"Use this for answering questions about X"`), và **Code Interpreter** của AgentCore cho phép agent viết/chạy code để trả lời câu hỏi hoặc tạo biểu đồ `(PDF1 p.599)`.

#### Bổ sung Bộ nhớ cho Agents (Adding Memory to Agents) `(PDF1 p.607, p.611)`
- **Short-Term Memory (Bộ nhớ ngắn hạn):** Lịch sử chat và **Events** trong một **Session** đang hoạt động (ngữ cảnh tức thời). Có thể lưu trong bộ nhớ (in-memory) hoặc các bộ nhớ đệm/lưu trữ phân tán như **Amazon ElastiCache**, **Amazon MemoryDB**, hoặc **Amazon DynamoDB** `(PDF1 p.607, p.611)`.
- **Long-Term Memory (Bộ nhớ dài hạn):** Lưu trữ **các thông tin chi tiết được trích xuất (extracted insights)** xuyên suốt nhiều phiên — tóm tắt phiên (session summaries), sở thích người dùng (user preferences), và các sự kiện ngữ nghĩa (semantic facts) — sử dụng **Memory Records** và các **Strategies** trích xuất `(PDF1 p.607, p.611)`. Lưu trong DynamoDB, SQLite, RDS, Aurora, **AgentCore Memory**, **Mem0** (được AWS Strands sử dụng), hoặc Bedrock Knowledge Bases `(PDF1 p.607)`.

#### Các mẫu điều phối Đa tác tử (Multi-Agent Orchestration Patterns) `(PDF1 p.600–606)`
Sử dụng nhiều agent chuyên biệt khi một agent đơn lẻ có **quá nhiều tool** (gặp khó khăn khi chọn tool) hoặc **logic điều kiện phức tạp** khiến một prompt đơn trở nên cồng kềnh; ngược lại hãy giữ các workflow tất định thật đơn giản `(PDF1 p.600–601)`.

| Mẫu (Pattern) | Kiến trúc & Luồng xử lý | Phù hợp nhất cho |
| :--- | :--- | :--- |
| **Manager (Orchestrator–Workers)** `(PDF1 p.600, p.602)` | **Orchestrator** phân rã tác vụ và giao việc cho các **Worker** LLM chuyên biệt (mỗi worker có tool/memory riêng); một **Synthesizer** tổng hợp kết quả `(PDF1 p.600, p.602)`. | Các tác vụ nhiều bước phức tạp đòi hỏi phân rã động (ví dụ: chỉnh sửa code trên nhiều file, dịch đồng thời sang nhiều ngôn ngữ) `(PDF1 p.600, p.602)`. |
| **Routing** `(PDF1 p.603)` | Một **Router** phân loại đầu vào và chọn **một** LLM/agent chuyên biệt phía sau `(PDF1 p.603)`. | Các workflow phức tạp chỉ cần phân loại một bước (ví dụ: định tuyến theo kích cỡ mô hình, phân loại yêu cầu chăm sóc khách hàng) `(PDF1 p.603)`. |
| **Parallelization** `(PDF1 p.604)` | Chạy đồng thời các worker độc lập và gộp kết quả qua **Aggregator** mà không cần điều phối phức tạp `(PDF1 p.604)`. | **Sectioning** (chạy các tác vụ con độc lập, nhiều guardrail hoặc nhiều bộ đánh giá song song) hoặc **Voting** (nhiều mô hình/prompt bỏ phiếu chọn đầu ra tốt nhất) `(PDF1 p.604)`. |
| **Prompt Chaining** `(PDF1 p.605)` | Pipeline tuần tự (`LLM 1` $\rightarrow$ `LLM 2` $\rightarrow$ `GATE` $\rightarrow$ `LLM 3`) kèm các cổng đạt/trượt (pass/fail gates) để thoát sớm hoặc giữ đúng hướng `(PDF1 p.605)`. | Chuỗi các bước rời rạc đã biết trước (ví dụ: viết tài liệu $\rightarrow$ dịch; viết dàn ý $\rightarrow$ tạo slide) `(PDF1 p.605)`. |
| **Evaluator–Optimizer** `(PDF1 p.606)` | **Generator** tạo đầu ra; **Evaluator** phê bình và lặp lại phản hồi cho tới khi đạt chất lượng `(PDF1 p.606)`. | Tinh chỉnh lặp đi lặp lại (ví dụ: review code + sửa lại, tìm kiếm phức tạp nhiều vòng) `(PDF1 p.606)`. |

---

### 3. `[NEW MLA-C02]` Amazon Bedrock AgentCore & Model Context Protocol (MCP)

#### Tổng quan Amazon Bedrock AgentCore `(PDF1 p.608–609, p.613)`
- **Nền tảng Agent Serverless, Độc lập Framework:** Lưu trữ và tự động scale các AI agent mà không cần quản lý thủ công Docker/ECR/ECS `(PDF1 p.608)`. Hoạt động với **bất kỳ** framework nào (**AWS Strands** [hỗ trợ tốt nhất], **OpenAI Agents SDK**, **LangGraph / LangChain**, **CrewAI**, **Google ADK**) thông qua **`agentcore` CLI** và tích hợp với Bedrock Knowledge Bases `(PDF1 p.608)`.
- **Lộ trình cũ đã ngừng khuyến nghị — Import Bedrock Agents `(PDF1 p.613)`:** **Bedrock Agents bản cổ điển đã bị deprecated cho khách hàng mới**; AWS khuyến nghị chuyển sang AgentCore `(PDF1 p.613)`. Chạy `agentcore create --type import` kèm `agent-id`, `agent-alias-id`, và `region` để sinh mã **Strands** (hoặc LangChain/LangGraph) phục vụ kiểm thử và triển khai `(PDF1 p.613)`.
- **Các năng lực cốt lõi `(PDF1 p.609)`:** Agent Identity, Tools, Memory, Gateways, Agent Runtime, Observability, Evaluations, Policies, Payments, Insights `(PDF1 p.609)`.

#### Phân tích chuyên sâu các thành phần của AgentCore

| Thành phần | Năng lực chính & Chi tiết cần nhớ khi thi |
| :--- | :--- |
| **Agent Runtime** `(PDF1 p.610)` | Các endpoint serverless; `agentcore` CLI đóng gói qua **CodeBuild** và triển khai lên **ECR** (hoặc tự mang custom Docker container); hỗ trợ nhiều endpoint; có dashboard **GenAI Observability** trong CloudWatch `(PDF1 p.610)`. |
| **AgentCore Memory** `(PDF1 p.611)` | Giải pháp thay thế serverless, có khả năng mở rộng cho SQLite cục bộ; **Short-term** (các đối tượng `Session` chứa `Events`) + **Long-term** (`Memory Records` + các `Strategies` trích xuất sở thích, sự kiện ngữ nghĩa, tóm tắt phiên) `(PDF1 p.611)`. |
| **Built-In Tools** `(PDF1 p.612)` | • **Browser Tool:** Điều khiển trình duyệt để tương tác với các trang web.<br>• **Code Interpreter:** Thực thi **Python, JavaScript, hoặc TypeScript** bên trong một container cô lập `(PDF1 p.612)`. |
| **AgentCore Gateway** `(PDF1 p.614)` | Chuyển đổi **OpenAPI (REST)**, **Smithy models**, và các hàm **AWS Lambda** thành **MCP tools** ở quy mô lớn; quản lý thông tin xác thực OAuth và **lựa chọn tool theo ngữ nghĩa (semantic tool selection)** `(PDF1 p.614)`. |
| **AgentCore Identity** `(PDF1 p.615)` | Kho lưu trữ trung tâm cho **danh tính agent** (tương tự như Cognito user pool) để truy cập an toàn vào các tool bên ngoài và dịch vụ AWS; lưu trữ thông tin xác thực bảo mật, **OAuth 2.0**, hỗ trợ tích hợp sẵn **Google, GitHub, Slack, Salesforce, Atlassian** `(PDF1 p.615)`. |
| **Policy & Enforcement** `(PDF1 p.616–617)` | Tích hợp với AgentCore Gateways để chặn kiểm tra các lời gọi tool **bên ngoài mã nguồn agent**; viết bằng **Cedar** (hoặc NLP/form). Áp dụng **Deny by default (mặc định từ chối mọi quyền nếu không cho phép rõ)**; xác thực toàn bộ ngữ cảnh, OAuth `sub` claims, và các đối số của tool; hỗ trợ **Enforce mode** (chặn thực thi) và **Log-only mode** (chỉ ghi log để test/xác thực chính sách) `(PDF1 p.616–617)`. |
| **AgentCore Evaluations** `(PDF1 p.618–621)` | Tích hợp với **Strands, LangGraph, OpenTelemetry, OpenInference**; trực quan hóa trong **CloudWatch AgentCore Observability Insights** kèm CloudWatch alarms; hỗ trợ **cross-region inference** được mã hóa mà vẫn giữ nguyên nơi cư trú dữ liệu gốc (origin data residency) `(PDF1 p.618)`.<br>• **Built-In Evaluators:** Correctness, Helpfulness, Conciseness, Instruction following, Faithfulness, Response relevance, Coherence, Refusal, Goal success rate, Tool selection & parameter accuracy, Harmfulness, Stereotyping (tùy chỉnh được bộ lọc & tỷ lệ lấy mẫu) `(PDF1 p.620)`.<br>• **Custom Evaluators:** Tự chọn judge model, prompt, nhãn thang điểm, và cấp độ đánh giá (**Session, Trace, hoặc Tool call**) `(PDF1 p.621)`. |

#### Xử lý các chế độ lỗi của AgentCore (Handling AgentCore Failure Modes) `(PDF1 p.622)`
- **Lỗi điều phối (Coordination Failures)** (bàn giao đa tác tử bị treo / mất trạng thái): Lưu checkpoint trạng thái trong **AgentCore Memory**, đặt timeout & thử lại các bàn giao có tính **Idempotent (tính lũy đẳng — gọi lại nhiều lần không gây trùng tác dụng phụ)**, dùng supervisor agent để phát hiện worker bị treo `(PDF1 p.622)`.
- **Ngắt quãng Streaming (Truncated Streaming)** (phản hồi bị cắt ngang): Kiểm tra **stop reason**, lưu đệm (buffer) các event và tiếp tục từ chunk cuối cùng, hoặc dự phòng bằng cách thử lại không streaming (non-streaming retry) `(PDF1 p.622)`.
- **Lỗi công cụ (Tool Failures)** (Gateway timeout/lỗi): Trả về lỗi có cấu trúc để LLM có thể xử lý tiếp, thử lại với **Exponential Backoff (thử lại với thời gian chờ tăng theo cấp số nhân)**, và dùng **Circuit Breakers (bộ ngắt mạch chống lỗi dây chuyền) & các fallback tools** `(PDF1 p.622)`.
- **Lưới an toàn (Safety Net):** Truy vết mọi bước qua CloudWatch / OpenTelemetry, đặt cảnh báo trên tỷ lệ lỗi, và giữ cho các tool có tính **idempotent** `(PDF1 p.622)`.

#### Các tính năng bổ sung của Amazon Bedrock `(PDF1 p.623)`
- **Imported Models** (từ S3 hoặc SageMaker), **Model Evaluation** (Tự động: accuracy, toxicity, robustness, BERTScore, F1; Con người: đội ngũ tự mang BYO team hoặc đội ngũ do AWS quản lý), **Provisioned Throughput**, **Watermark Detection** (phát hiện hình ảnh tạo bởi Titan), và **Bedrock Studio** (không gian làm việc web không cần tài khoản AWS bằng SSO + IAM + IdP bên ngoài) `(PDF1 p.623)`.

#### Model Context Protocol (MCP) & Triển khai Custom MCP Servers `(PDF1 p.624–625)`
- **Chuẩn MCP:** Giao diện chuẩn hóa giữa agent và tool (*"Cổng USB-C cho các ứng dụng AI"*); tầng dữ liệu dùng **JSON-RPC 2.0** qua **stdio** hoặc **HTTP streaming**; các server phơi bày **tools, resources, và prompts** `(PDF1 p.624)`.
- **Tự host MCP Server của riêng bạn `(PDF1 p.625)`:**
  - **Truy cập nhẹ, không trạng thái (Stateless, lightweight access):** **AWS Lambda** (có thể ghép với **API Gateway** để phơi bày MCP endpoint) `(PDF1 p.625)`.
  - **Các tool phức tạp / có trạng thái (Complex / stateful tools):** **Amazon ECS** hoặc **AWS Fargate** `(PDF1 p.625)`.
  - **Nền tảng Agent được quản lý:** Triển khai trực tiếp với **AgentCore** `(PDF1 p.625)`.
  - Luôn sử dụng **các thư viện MCP client** thay vì tự cài đặt lại giao thức `(PDF1 p.625)`.

---

## Task Statement 3.3: Thiết lập CI/CD Pipelines và Điều phối ML & AI Workflows (Set up CI/CD Pipelines and Orchestration of ML and AI Workflows)

### 1. Điều phối MLOps: SageMaker Pipelines, Projects, Model Registry & Kubeflow

- **SageMaker Pipelines `(PDF2 p.120–125)`:**
  - Dịch vụ điều phối workflow serverless được định nghĩa qua **Drag-and-drop UI**, **Pipelines SDK**, hoặc **DAG JSON** `(PDF2 p.121)`.
  - **Cấu trúc:** Tên **pipeline duy nhất** trên mỗi cặp `(account, region)`, các **steps** (ví dụ: execute code, create model, register model), và các **parameters** có giá trị mặc định (`ParameterString`, `ParameterInteger`, `ParameterBoolean`, `ParameterFloat`) `(PDF2 p.122–124)`.
- **SageMaker Projects `(PDF1 p.682–683)`:**
  - Giải pháp MLOps CI/CD gốc của SageMaker Studio tích hợp các kho mã nguồn với SageMaker Pipelines để build image, chuẩn bị dữ liệu, huấn luyện, đánh giá, triển khai và giám sát/cập nhật mô hình `(PDF1 p.682)`.
- **SageMaker Model Registry `(PDF2 p.126–129)`:**
  - Kho lưu trữ tập trung để đăng ký mô hình, gắn kèm **Model Metrics**, theo dõi **Model Lineage (nguồn gốc phả hệ mô hình)**, và quản lý phiên bản qua **Model Groups** và **Model Packages** `(PDF2 p.127–129)`.
  - **Approval Status** (`Approved`, `PendingManualApproval`, `Rejected`) đóng vai trò cổng kiểm soát kích hoạt triển khai CI/CD tự động qua các môi trường/tài khoản `(PDF2 p.128–129)`.
- **SageMaker Components for Kubeflow Pipelines `(PDF1 p.680–681)`:**
  - Tích hợp SageMaker với hạ tầng Kubernetes/Kubeflow cho các **hybrid ML workflows (on-premises + cloud)** `(PDF1 p.680)`.

---

### 2. Dịch vụ Workflow & Sự kiện: EventBridge, Step Functions & MWAA

| Dịch vụ | Thành phần cốt lõi & Giới hạn | Tính năng chính & Tích hợp ML/AI |
| :--- | :--- | :--- |
| **Amazon EventBridge** *(trước đây là CloudWatch Events)* `(PDF1 p.733–737)` | **Event Buses** (Default, Partner, Custom) + **Rules** (Schedules/Cron hoặc Event Patterns) `(PDF1 p.733–735)` | • Phản ứng với sự kiện upload S3, lỗi CodeBuild, CloudTrail API calls, thay đổi trạng thái EC2, hoặc sự kiện SageMaker/Model Registry $\rightarrow$ gọi tới Lambda, Batch, ECS Task, SQS, SNS, Kinesis, **Step Functions**, **CodePipeline**, CodeBuild `(PDF1 p.734)`.<br>• **Schema Registry:** Suy luận các schema có phiên bản từ sự kiện trên bus và sinh code ứng dụng `(PDF1 p.736)`.<br>• **Archive & Replay:** Lưu trữ các sự kiện đã lọc/toàn bộ sự kiện vô thời hạn hoặc trong một khoảng thời gian và phát lại (replay) chúng `(PDF1 p.735)`.<br>• **Resource-based Policies:** Cho phép/từ chối `PutEvents` liên tài khoản hoặc liên region để gom sự kiện tập trung `(PDF1 p.735, p.737)`. |
| **AWS Step Functions** `(PDF1 p.738–742)` | **State Machine** trực quan; thời gian chạy tối đa = **1 năm** `(PDF1 p.738, p.742)` | • Cấu hình retry/xử lý lỗi khai báo bên ngoài code, lịch sử kiểm toán (audit history), và các trạng thái chờ **Wait** tùy ý `(PDF1 p.738)`.<br>• **Các loại State:** `Task` (Lambda, dịch vụ AWS, API bên thứ 3), `Choice`, `Wait`, `Parallel`, `Map` (lặp song song qua JSON/S3 objects/tập dữ liệu CSV), `Pass`, `Succeed`, `Fail` `(PDF1 p.742)`.<br>• **Ví dụ ML:** Train một mô hình ML, Tune một mô hình ML, Quản lý một Batch job `(PDF1 p.739–741)`. |
| **Amazon MWAA** *(Managed Workflows for Apache Airflow)* `(PDF1 p.743–747)` | Các **Python DAGs** hướng batch lưu trên **Amazon S3** (kèm plugins/requirements dạng zip) `(PDF1 p.743–745)` | • Chạy bên trong một **VPC trải rộng ít nhất 2 AZs** (private hoặc public endpoints); Airflow Web Server quản lý qua IAM `(PDF1 p.745)`.<br>• **Schedulers và Workers chạy trên AWS Fargate containers** và tự động scale lên tới giới hạn đã định `(PDF1 p.745–746)`.<br>• Tích hợp mã nguồn mở với Athena, Batch, EMR, Fargate, EKS, Glue, Lambda, Redshift, SageMaker, S3, Secrets Manager `(PDF1 p.746)`. |

---

### 3. Công cụ CI/CD cho Lập trình viên & Git Workflows

- **AWS CodeCommit `(PDF1 p.716)`:** Kho Git riêng tư do AWS lưu trữ; đóng vai trò giai đoạn Source của CodePipeline nơi `git push` kích hoạt huấn luyện lại/triển khai lại `(PDF1 p.716)`. *(Lưu ý: AWS đã khôi phục CodeCommit về trạng thái General Availability vào tháng 11/2025; cả CodeCommit và CodeConnections đều hợp lệ trong bài thi.)*
- **AWS CodeConnections `(PDF1 p.717)`:** Kết nối được quản lý từ các dịch vụ AWS/CodePipeline tới các nhà cung cấp Git bên ngoài (**GitHub, GitHub Enterprise, GitLab, Bitbucket**) mà không cần lưu thông tin xác thực bên thứ ba trong pipeline `(PDF1 p.717)`.
- **AWS CodeBuild `(PDF1 p.714)`:** Dịch vụ build serverless được quản lý hoàn toàn, trả tiền theo mức sử dụng dùng để biên dịch code, chạy test và tạo ra các artifact sẵn sàng triển khai `(PDF1 p.714)`.
- **AWS CodeDeploy `(PDF1 p.713)`:** Triển khai tự động lên **các EC2 instance và máy chủ on-premises** (hybrid); máy đích phải được cài sẵn **CodeDeploy Agent** `(PDF1 p.713)`.
- **AWS CodePipeline `(PDF1 p.715)`:** Điều phối CI/CD được quản lý (`Code -> Build -> Test -> Provision -> Deploy`) tích hợp CodeCommit, CodeConnections, CodeBuild, CodeDeploy, Elastic Beanstalk, CloudFormation, GitHub, và các custom plugin `(PDF1 p.715)`.

#### Ôn tập Git & Chiến lược phân nhánh (Branching Strategies) `(PDF1 p.723–732)`
- **Các lệnh cốt lõi:** `git init`, `git clone`, `git status`, `git add`, `git commit -m`, `git log`, `git branch`, `git checkout -b`, `git merge`, `git push`, `git pull`, `git fetch` `(PDF1 p.724–726, p.729)`.
- **Hoàn tác, Nâng cao & Khôi phục:** `git reset` / `git reset --hard` (staging/working tree cục bộ), `git revert <commit>` (hoàn tác an toàn qua commit mới), `git stash` / `git stash pop`, `git rebase`, `git cherry-pick`, `git blame`, `git diff`, `git fsck`, `git gc`, `git reflog` (khôi phục các commit bị mất) `(PDF1 p.727–730)`.
- **Git Flow `(PDF1 p.731)`:** Phân nhánh có cấu trúc cho các đợt phát hành theo lịch/Scrum — `main` (production), `develop` (bản phát hành kế tiếp), `feature` (tách từ `develop`), `release` (merge với `develop`), `hotfix` (tách từ `main`) `(PDF1 p.731)`.
- **GitHub Flow `(PDF1 p.732)`:** Mô hình dựa trên trunk gọn nhẹ chỉ gồm nhánh `main` và `feature`; sau khi các bài test tự động đạt yêu cầu, merge vào `main` và triển khai thẳng lên production ngay lập tức (hỗ trợ nhiều lần phát hành mỗi ngày) `(PDF1 p.732)`.

---

### 4. `[NEW MLA-C02]` LLMOps / AIOps CI/CD

- **CI/CD cho các AI Artifacts `(PDF1 p.718–719)`:**
  - Các ứng dụng Generative AI đòi hỏi quản lý phiên bản và quản trị vượt ra ngoài mã nguồn:
    1. **Prompt templates & phiên bản** $\rightarrow$ **Amazon Bedrock Prompt Management** `(PDF1 p.718)`.
    2. **ML models & custom/fine-tuned FMs** $\rightarrow$ **SageMaker Model Registry / MLflow** `(PDF1 p.718)`.
    3. **Agents & cấu hình agent** $\rightarrow$ **Bedrock agent versions & aliases** `(PDF1 p.718)`.
    4. **Cấu hình Knowledge-base / retrieval** $\rightarrow$ quản lý phiên bản song hành cùng ứng dụng `(PDF1 p.718)`.
  - **Luồng Pipeline:** *Build & package* $\rightarrow$ *Test + AI evaluations* $\rightarrow$ *Register & version* $\rightarrow$ *Promote to production* (điều phối bởi CodePipeline / CodeBuild); rollback về phiên bản tốt đã biết trước đó nếu bước kiểm chứng thất bại `(PDF1 p.719)`.
- **Tự động hóa cập nhật RAG / Knowledge Base `(PDF1 p.720)`:**
  - Khi tài liệu nguồn thay đổi: *Ingest, preprocess & chunk* $\rightarrow$ *Update embeddings* $\rightarrow$ *Update vector store/KB* $\rightarrow$ *Validate retrieval quality* $\rightarrow$ *Promote refreshed KB* `(PDF1 p.720)`.
  - Quá trình đồng bộ của Bedrock Knowledge Bases là **Incremental Sync (đồng bộ tăng dần chỉ xử lý phần thay đổi)**: **`StartIngestionJob`** chỉ xử lý lại các tài liệu được thêm mới, chỉnh sửa và đã xóa `(PDF1 p.720)`. Kích hoạt qua sự kiện (ví dụ: S3 + EventBridge) hoặc theo lịch, kiểm tra job hoàn tất, và **kiểm chứng chất lượng truy xuất (validate retrieval quality)** trước khi đưa lên sử dụng chính thức `(PDF1 p.720)`.
- **Prompt và GenAI Regression Testing trong CI/CD `(PDF1 p.721–722)`:**
  - Vì đầu ra của FM mang tính **Non-deterministic (không tất định — cùng input có thể ra output hơi khác)**, các bài test CI/CD **bắt buộc phải so sánh điểm đánh giá với các ngưỡng chấp nhận (acceptance thresholds) — KHÔNG được so khớp chuỗi chính xác** `(PDF1 p.721–722)`.
  - Duy trì một **tập dữ liệu đánh giá cố định (fixed evaluation dataset)** (các trường hợp bình thường, trường hợp biên, kịch bản nghiệp vụ chính, tùy chọn kèm câu trả lời chuẩn ground-truth) cộng thêm một **Held-out Test Set (tập kiểm thử tách biệt hoàn toàn)** riêng biệt với dữ liệu dùng để tối ưu prompt/mô hình `(PDF1 p.721)`.
  - Chấm điểm theo các tiêu chí (correctness, completeness, relevance, safety, các tiêu chí đặc thù tác vụ) bằng **Amazon Bedrock Model Evaluations** (**Built-in metrics, Custom metrics, Human evaluation, hoặc LLM-as-a-judge**) và chặn việc đưa lên production nếu chất lượng bị suy giảm dưới ngưỡng `(PDF1 p.722)`.

---

## Quy tắc chọn đáp án & Bẫy đề thi thường gặp (Exam Decision Rules & Common Exam Traps)

### Quy tắc chọn đáp án (Khi nào chọn X vs. Y)
1. **Chọn SageMaker Endpoint:**
   - Lưu lượng tương tác cần độ trễ thấp $\rightarrow$ **Real-Time Inference** `(PDF1 p.667; PDF2 p.98)`.
   - Lưu lượng thất thường/khó đoán, cần tối ưu chi phí co về 0 khi rảnh và chấp nhận Cold Start $\rightarrow$ **Serverless Inference** `(PDF1 p.667–668; PDF2 p.99)`.
   - Payload lớn tới **1 GB**, thời gian xử lý lâu, hàng đợi gần thời gian thực $\rightarrow$ **Asynchronous Inference** `(PDF1 p.667; PDF2 p.101)`.
   - Chấm điểm ngoại tuyến toàn bộ tập dữ liệu S3 không cần endpoint chạy trực tiếp $\rightarrow$ **Batch Transform** `(PDF2 p.100)`.
   - Tiền xử lý/hậu xử lý + suy luận mô hình qua 2–15 bước tuần tự $\rightarrow$ **Inference Pipeline** `(PDF1 p.673)`.
   - Nhiều mô hình cần chính sách scaling độc lập trên cùng một endpoint $\rightarrow$ **Inference Components** `(PDF1 p.642)`.
2. **Chiến lược đưa lên Production an toàn (Safe Rollout Strategy):**
   - So sánh mô hình mới trên lưu lượng thực tế *mà không* ảnh hưởng tới phản hồi trả về cho người dùng $\rightarrow$ **Shadow Tests** `(PDF1 p.645)`.
   - Chuyển dần lưu lượng thực tế kèm tự động rollback theo CloudWatch $\rightarrow$ **Deployment Guardrails (Canary hoặc Linear Blue/Green)** `(PDF1 p.645)`.
   - Chia lưu lượng thủ công để A/B testing $\rightarrow$ **Production Variants với Variant Weights** `(PDF1 p.656)`.
3. **Điều phối & Compute:**
   - DAG chuyên biệt cho ML, tích hợp Model Registry, CI/CD trong SageMaker Studio $\rightarrow$ **SageMaker Pipelines / Projects** `(PDF1 p.682; PDF2 p.121)`.
   - Đã có sẵn Apache Airflow Python DAGs, phối hợp ETL + ML phức tạp $\rightarrow$ **Amazon MWAA** `(PDF1 p.743–745)`.
   - State machine trực quan chạy dài (tối đa 1 năm) có retry/wait/Map lặp qua S3/CSV $\rightarrow$ **AWS Step Functions** `(PDF1 p.738, p.742)`.
   - Kích hoạt theo sự kiện, lịch cron, định tuyến sự kiện liên tài khoản, hoặc suy luận schema $\rightarrow$ **Amazon EventBridge** `(PDF1 p.733–737)`.
   - Đã có sẵn Kubernetes / workflow ML hybrid on-prem + cloud $\rightarrow$ **Amazon EKS + SageMaker Components for Kubeflow Pipelines** `(PDF1 p.680, p.698)`.
   - Tính toán batch bằng Docker bất kỳ không phải ETL $\rightarrow$ **AWS Batch** (so với **AWS Glue** cho Spark ETL) `(PDF1 p.703)`.
4. **Hosting & Công cụ cho GenAI / Agent:**
   - Cần serverless FM inference từ một mô hình đã fine-tune trên SageMaker $\rightarrow$ **Bedrock Custom Model Import** `(PDF1 p.642)`.
   - FM đã tùy chỉnh (customized) trên Bedrock với SLA lưu lượng cao ổn định $\rightarrow$ **Provisioned Throughput** (dùng provisioned ARN làm `modelId`) `(PDF1 p.665)`.
   - Ước lượng chi phí/kích thước token của prompt trước khi gọi FM $\rightarrow$ **Bedrock `CountTokens` API** `(PDF1 p.661)`.
   - Xây dựng các agent mới trên AWS $\rightarrow$ **Amazon Bedrock AgentCore** (hoặc `agentcore create --type import` để chuyển đổi từ Bedrock Agents đã deprecated) `(PDF1 p.608, p.613)`.
   - MCP server nhẹ, không trạng thái $\rightarrow$ **AWS Lambda (+ API Gateway)**; MCP server phức tạp/có trạng thái $\rightarrow$ **Amazon ECS / Fargate** hoặc **AgentCore** `(PDF1 p.625)`.
   - Kho Git bên ngoài (GitHub/GitLab/Bitbucket) làm nguồn CodePipeline mà không cần lưu credential $\rightarrow$ **AWS CodeConnections**; kho Git riêng tư do AWS lưu trữ $\rightarrow$ **AWS CodeCommit** `(PDF1 p.716–717)`.

### Bẫy đề thi thường gặp (Common Exam Traps)
- **Ngộ nhận Multi-AZ với 1 Instance:** SageMaker không thể phân bổ endpoint qua nhiều Availability Zones trừ khi **`InitialInstanceCount > 1`** và VPC có **ít nhất 2 subnet nằm ở các AZ khác nhau** `(PDF1 p.670)`.
- **Bẫy hỗ trợ Volume trên ECS:** **Amazon EFS** hoạt động trên cả EC2 và Fargate launch types `(PDF1 p.695)`, trong khi **Amazon S3 Files** chỉ hoạt động trên **Fargate và ECS Managed Instances** — **EC2 launch type KHÔNG được hỗ trợ** `(PDF1 p.696)`. Ngoài ra, **Classic Load Balancer KHÔNG hỗ trợ Fargate** `(PDF1 p.694)`.
- **Mất dữ liệu khi Spot Training:** Managed Spot Training tiết kiệm tới 90%, **nhưng** việc gián đoạn Spot sẽ làm mất tiến trình trừ khi đã bật **S3 checkpointing** `(PDF1 p.659)`.
- **Shadow Test vs. Canary Guardrail:** Shadow tests **không** tự động đưa lên chính thức hay rollback dựa trên alarm — bạn theo dõi trên console và tự promote thủ công; còn Blue/Green Deployment Guardrails mới hỗ trợ **auto-rollbacks** `(PDF1 p.645)`.
- **Bẫy kiểm thử hồi quy GenAI CI/CD:** Không bao giờ kiểm thử thay đổi của LLM/prompt bằng **so khớp chuỗi chính xác (exact string equality)**; phải dùng các tập dữ liệu đánh giá (kèm một tập held-out riêng biệt) được chấm điểm theo **ngưỡng chấp nhận (acceptance thresholds)** `(PDF1 p.721–722)`.
- **Bẫy làm mới Knowledge Base:** Gọi `StartIngestionJob` chạy theo cơ chế incremental, nhưng một đợt làm mới RAG chỉ được coi là thành công sau khi quá trình nạp hoàn tất **và chất lượng truy xuất (retrieval quality) đã được kiểm chứng** trước khi đưa lên sử dụng `(PDF1 p.720)`.
- **Ngừng khuyến nghị Classic Bedrock Agents:** Classic Bedrock Agents đã bị **deprecated cho khách hàng mới** — hãy ưu tiên **AgentCore** (và dùng `agentcore create --type import` cho việc chuyển đổi) `(PDF1 p.613)`.
- **Bẫy chế độ chính sách AgentCore Policy:** AgentCore Policies (viết bằng Cedar) đánh giá **bên ngoài mã nguồn agent** và **Deny by default**; hãy dùng **Log-only mode** (không phải Enforce mode) khi thử nghiệm/xác thực các policy mới để tránh làm gián đoạn lưu lượng production `(PDF1 p.616–617)`.
