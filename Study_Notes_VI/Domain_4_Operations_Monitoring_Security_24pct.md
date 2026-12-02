# Domain 4: Operating, Monitoring, and Securing ML and AI Solutions (24%)

**Kỳ thi:** AWS Certified Machine Learning Engineer – Associate (`MLA-C02`)  
**Trọng số Domain:** 24% nội dung tính điểm của bài thi  
**Phạm vi nguồn:** Bám sát hoàn toàn theo `d4_slides.txt` (`PDF1 p.546-876`, `PDF2 p.82-118`)

---

## Tổng quan Domain & Những thay đổi trọng tâm trong `MLA-C02`

Domain 4 kiểm tra khả năng vận hành các traditional ML pipelines (quy trình ML truyền thống), ứng dụng Foundation Model (FM), và các autonomous AI agents (tác tử AI tự chủ) sao cho **có thể quan sát được (observable), tối ưu chi phí (cost-efficient), tuân thủ (compliant), và bảo mật (secure)** trong môi trường production.

### Những thay đổi trọng tâm trong đề thi `MLA-C02`
1. **Maintenance Mode vs. Stack Monitoring & Responsible AI hiện đại của AWS:**
   - **SageMaker Model Monitor, SageMaker Clarify, Amazon A2I, và SageMaker Role Manager hiện đang ở trạng thái Maintenance Mode (chế độ bảo trì — không phát triển tính năng mới)** `(PDF1 p.676, p.872)`.
   - Đối với **traditional ML**, AWS hiện khuyến nghị dùng các giải pháp tham khảo **MLflow Apps + Evidently AI**, **Amazon CloudWatch**, và **Amazon QuickSight** `(PDF1 p.676, p.678, p.872)`. Tuy nhiên, bạn vẫn phải nắm rõ **SageMaker Model Monitor** (4 loại drift, Deequ baselines, ground truth merge jobs) và **SageMaker Clarify** (SHAP, bias detection) vì các khái niệm của chúng vẫn được hỏi trong đề thi `(PDF2 p.84-87, p.104-118)`.
   - Đối với **Generative AI**, Responsible AI được tách thành **Evaluation** (`Amazon Bedrock Model Evaluations` — đánh giá ngoại tuyến/trước & sau triển khai) và **Runtime Safeguards** (`Amazon Bedrock Guardrails` — bảo vệ tại thời điểm chạy) `(PDF1 p.873)`.
2. **`[NEW MLA-C02]` Agentic & GenAI Observability (AgentCore Evaluations):** Đánh giá hiệu năng tác vụ của agent, các bộ đánh giá LLM-as-a-judge tích hợp sẵn (built-in) và tùy chỉnh (custom), **CloudWatch AgentCore Observability Insights**, cùng cách khôi phục từ các lỗi điều phối (coordination), streaming và gọi tool `(PDF1 p.618-622)`.
3. **`[NEW MLA-C02]` GenAI & Token Cost Optimization (Tối ưu chi phí GenAI & Token):** Hiểu các yếu tố làm tăng chi phí đặc thù của AI (FM tokens, embeddings, vector stores, hệ số nhân cuộc gọi của agent), ước tính trước khi chạy bằng `CountTokens`, theo dõi CloudWatch `InputTokenCount`/`outputTokenCount`/`TTFT` (Time to First Token — thời gian chờ đến token đầu tiên), prompt compression (nén prompt), và Bedrock Provisioned Throughput `(PDF1 p.661-665, p.671)`.
4. **`[NEW MLA-C02]` GenAI & Agent Security:** Các Bedrock API endpoints và quyền IAM, Bedrock API Keys vs. IAM roles, Bedrock Guardrails (lọc nội dung/chủ đề/từ ngữ/PII + Contextual Grounding Check), AgentCore Identity, và AgentCore Cedar Policy Enforcement `(PDF1 p.548-551, p.588, p.615-617)`.

---

## Task Statement 4.1: Monitor Data, Models, Agents, and Operational Infrastructure

### 1. Baselines, Drift Detection & SageMaker Model Monitor

#### Khái niệm Baselines & Drift `(PDF1 p.674-675)`
- **Baseline (Đường cơ sở tham chiếu):** Ghi lại hành vi kỳ vọng làm chuẩn để so sánh dữ liệu telemetry trong production với chuẩn ban đầu `(PDF1 p.674)`:
  - **Data baseline:** Phân phối của các feature, miền giá trị (ranges), tỷ lệ giá trị thiếu (missing-value rates), tỷ lệ phân loại (categorical proportions), giá trị trung bình (means), và độ lệch chuẩn (standard deviations) `(PDF1 p.674)`.
  - **Performance baseline:** Accuracy, precision, recall, F1, AUC, RMSE, MAE — được chọn phù hợp với từng bài toán/workload `(PDF1 p.674)`.
- **Data Drift vs. Model Quality Drift (trôi phân phối dữ liệu đầu vào vs. suy giảm chất lượng dự đoán thực tế) `(PDF1 p.674)`:**
  - **Data drift:** Phân phối dữ liệu đầu vào trong production bị lệch khỏi dữ liệu huấn luyện/tham chiếu. **Quan trọng:** Data drift *không* tự động chứng minh accuracy đã giảm, nhưng nó cảnh báo rằng model đang gặp các đầu vào lạ chưa từng thấy `(PDF1 p.674)`.
  - **Model quality drift:** Chất lượng dự đoán suy giảm theo thời gian. Việc đo lường nó thường đòi hỏi **ground-truth labels thực tế đến trễ (delayed real-world ground-truth labels)** hoặc phản hồi từ người dùng `(PDF1 p.674, p.677)`.
- **Vòng lặp phát hiện Drift (Drift Detection Loop) `(PDF1 p.675)`:** Thiết lập baseline từ dữ liệu training/reference → tính toán thống kê hiện tại trên dữ liệu inference trong production → so sánh với baseline bằng kiểm định thống kê/metrics/ngưỡng (thresholds) → cảnh báo cho team nếu vượt ngưỡng → điều tra & phản hồi (kiểm tra dữ liệu thượng nguồn, train lại & xác thực lại, điều chỉnh preprocessing, thay thế model, hoặc rollback) `(PDF1 p.675)`.

#### SageMaker Model Monitor (`PDF2 p.103-118`, `PDF1 p.676`)
- **Chế độ triển khai (Deployment Modes):** Giám sát liên tục với **real-time endpoint**, giám sát liên tục với **batch transform**, hoặc **on-schedule monitoring** (theo lịch) `(PDF2 p.106)`. Hỗ trợ cả khả năng giám sát tích hợp sẵn (prebuilt) và tùy chỉnh (custom) `(PDF2 p.107)`.
- **Lưu ý Maintenance Mode `(PDF1 p.676)`:** SageMaker Model Monitor đang ở **Maintenance Mode (chế độ bảo trì — không phát triển tính năng mới)**; AWS khuyên không nên xây dựng hệ thống giám sát *mới* trên Model Monitor mà thay vào đó cung cấp các giải pháp tham khảo mã nguồn mở dùng **MLflow Apps và Evidently AI** kết hợp với **CloudWatch** và **QuickSight** `(PDF1 p.676)`.

| Loại Model Monitor | Phát hiện vấn đề gì | Công cụ nền tảng / Yêu cầu | Chi tiết Metrics & Quy trình |
| :--- | :--- | :--- | :--- |
| **Data Quality** `(PDF2 p.107-112)` | Drift về chất lượng dữ liệu đầu vào (feature bị thiếu/sai định dạng, miền giá trị/phân loại bất thường, lệch phân phối) | **Deequ** (dùng bởi baseline job) + Data Capture `(PDF2 p.110)` | 1. Bật data capture (real-time hoặc batch)<br>2. Tạo baseline với Deequ<br>3. Lên lịch monitoring job<br>4. Xem metrics & tích hợp với CloudWatch `(PDF2 p.110-112)` |
| **Model Quality** `(PDF2 p.107, p.113-118)` | Drift về hiệu năng dự đoán theo thời gian | **Merge Job** + **Ingested Ground Truth labels** (nhãn thực tế được nạp vào) `(PDF2 p.114, p.117)` | **Regression:** MAE, MSE, RMSE<br>**Binary:** Confusion matrix, Recall, Precision, Accuracy<br>**Multiclass:** Confusion matrix, Weighted Recall, Weighted Precision, Accuracy `(PDF2 p.115)` |
| **Model Bias (Bias Drift)** `(PDF2 p.87, p.105, p.107)` | Drift về độ thiên lệch (bias) trong các dự đoán của model | **SageMaker Clarify** tích hợp với Model Monitor `(PDF2 p.87)` | Theo dõi và thông báo cho người dùng về các thay đổi công bằng/thiên lệch (fairness/bias) trong hành vi của model đã triển khai `(PDF2 p.87, p.107)` |
| **Model Explainability (Feature Attribution Drift)** `(PDF2 p.86, p.105, p.107)` | Drift về mức độ quan trọng / đóng góp của các feature theo thời gian | **SageMaker Clarify** sử dụng **SHAP** `(PDF2 p.86)` | Giám sát sự dịch chuyển trong mức độ đóng góp của từng feature vào kết quả dự đoán `(PDF2 p.86, p.107)` |

#### Kiến trúc giám sát ML Production & 4 trụ cột Monitoring `(PDF1 p.677-678)`
Không có một metric hay ngưỡng drift chung nào chứng minh được mọi model đều khỏe mạnh; việc giám sát phụ thuộc vào từng workload cụ thể `(PDF1 p.677)`. Cần giám sát trên 4 trụ cột:
1. **Infrastructure (Hạ tầng):** Số lượng invocation & traffic của endpoint, latency, errors & failures, mức sử dụng CPU/GPU/memory, capacity & throttling, tình trạng bão hòa tài nguyên (resource saturation) `(PDF1 p.677)`.
2. **Input Data (Dữ liệu đầu vào):** Feature thiếu/sai định dạng, miền giá trị/phân loại ngoài dự kiến, lệch phân phối đầu vào, data drift so với baseline `(PDF1 p.677)`.
3. **Model Quality (Chất lượng model):** Phân phối dự đoán/đầu ra; accuracy, precision, recall, F1, RMSE khi nhận được ground truth đến trễ `(PDF1 p.677)`.
4. **Response (Phản ứng xử lý):** Dashboards & alerts → điều tra dữ liệu thượng nguồn/hạ tầng → retrain & revalidate, triển khai phiên bản model khác, hoặc rollback `(PDF1 p.677)`.

**Luồng Kiến trúc Production hiện đại `(PDF1 p.678)`:**  
`Application` → `SageMaker AI Endpoint` → `Predictions` (cùng một luồng telemetry hỗ trợ đánh giá **A/B tests** & ứng viên **shadow-mode** — chế độ chạy song song không ảnh hưởng người dùng)  
- **Infrastructure telemetry** → **Amazon CloudWatch** (invocations, latency, errors, CPU/GPU/memory, throttling) `(PDF1 p.678)`.
- **Dữ liệu input/output được capture** → **Các giải pháp tham khảo MLflow + Evidently AI** (phân tích thống kê & model-quality; MLflow lưu giữ ngữ cảnh experiment/model để phân tích nguyên nhân gốc rễ / root-cause analysis) `(PDF1 p.676, p.678)`.
- **Dashboards & Alarms** → CloudWatch alarms & anomaly detection, custom metrics, MLflow & QuickSight dashboards `(PDF1 p.678)`.

---

### 2. AWS Monitoring, Tracing & Auditing

#### Amazon CloudWatch `(PDF1 p.661-662, p.668, p.763, p.798-815)`
- **Metrics `(PDF1 p.798)`:** Thuộc về các **namespaces**, có timestamps, và tối đa **30 dimensions** cho mỗi metric (ví dụ: instance ID, environment). Hỗ trợ Custom Metrics (ví dụ: EC2 RAM, vốn *không* được thu thập mặc định) `(PDF1 p.798, p.810)`.
  - **Bedrock / GenAI Metrics `(PDF1 p.661-662)`:** `InputTokenCount`, `outputTokenCount`, **TTFT (Time to First Token — thời gian chờ đến token đầu tiên)** khi streaming, request count/time, model latency, invocation count, throttles, server errors, client errors `(PDF1 p.661-662)`.
  - **SageMaker Metrics `(PDF1 p.668, p.763)`:** Endpoints (invocations, latency, node CPU/memory); Serverless Inference (`ModelSetupTime`, `Invocations`, `MemoryUtilization`) `(PDF1 p.668, p.763)`.
- **CloudWatch Metric Streams `(PDF1 p.799)`:** Truyền liên tục các metrics theo thời gian **near-real-time (gần thời gian thực)** với độ trễ thấp (có tùy chọn lọc theo tập con) tới **Kinesis Data Firehose** (→ S3, Redshift, OpenSearch, Athena) hoặc các nhà cung cấp bên thứ 3 (Datadog, Dynatrace, New Relic, Splunk, Sumo Logic) `(PDF1 p.799)`.
- **CloudWatch Logs `(PDF1 p.800-807)`:**
  - Được tổ chức thành **Log Groups** (cấp ứng dụng) và **Log Streams** (các instances/containers/files); chính sách lưu trữ (retention policies) từ **1 ngày đến 10 năm hoặc không bao giờ hết hạn (never expire)**; mã hóa mặc định (hỗ trợ KMS CMK) `(PDF1 p.800)`.
  - **Nguồn log `(PDF1 p.801)`:** SDK, Logs Agent, Unified Agent, Elastic Beanstalk, ECS, Lambda, VPC Flow Logs, API Gateway, CloudTrail (đã lọc), Route53 DNS queries.
  - **CloudWatch Logs Insights `(PDF1 p.803)`:** Ngôn ngữ truy vấn chuyên dụng; tự động phát hiện các trường từ dịch vụ AWS và JSON logs; truy vấn nhiều Log Groups xuyên tài khoản (cross-account); có thể đưa kết quả lên dashboards. **Không phải công cụ real-time** `(PDF1 p.803)`.
  - **S3 Export vs. Logs Subscriptions `(PDF1 p.804-807)`:**
    - `CreateExportTask` xuất ra S3 có thể mất **tới 12 giờ** (xuất theo lô / batch export, *không* phải real-time) `(PDF1 p.804)`.
    - **Logs Subscriptions** gửi các log events theo **real-time / near-real-time** (được lọc qua Subscription Filter) tới **Kinesis Data Streams, Kinesis Data Firehose, Lambda, hoặc OpenSearch** `(PDF1 p.805)`. Hỗ trợ tổng hợp log đa tài khoản / đa vùng (cross-account / multi-region) thông qua Destination Access Policy + cross-account IAM Role `(PDF1 p.806-807)`.
- **CloudWatch Logs Agent vs. CloudWatch Unified Agent `(PDF1 p.808-810)`:**
  - EC2 mặc định *không* gửi bất kỳ log nào tới CloudWatch `(PDF1 p.808)`. Các EC2 metrics mặc định chỉ bao gồm mức cao của disk, CPU, và network `(PDF1 p.810)`.
  - **Old Logs Agent (bản cũ):** Chỉ gửi logs tới CloudWatch Logs `(PDF1 p.809)`.
  - **Unified Agent:** Thu thập **cả logs lẫn system-level metrics** (CPU active/guest/idle/system/user/steal, Disk free/used/total & IO, **RAM** free/inactive/used/total/cached, Netstat TCP/UDP, Processes, Swap Space) và hỗ trợ **cấu hình tập trung qua SSM Parameter Store** `(PDF1 p.809-810)`.
- **CloudWatch Alarms `(PDF1 p.811-815)`:**
  - Các trạng thái: `OK`, `INSUFFICIENT_DATA`, `ALARM`. Chu kỳ high-resolution custom metric: **10 giây, 30 giây, hoặc bội số của 60 giây** `(PDF1 p.811)`.
  - **Targets (Đích tác động):** Stop/Terminate/Reboot/Recover EC2 instance, EC2 Auto Scaling, hoặc Amazon SNS `(PDF1 p.812)`.
  - **Composite Alarms:** Kết hợp nhiều single-metric alarms bằng logic **AND / OR** để giảm "nhiễu cảnh báo" (alarm noise) `(PDF1 p.813)`.
  - **EC2 Instance Recovery:** Kích hoạt bởi `StatusCheckFailed_System` (lỗi phần cứng bên dưới); giữ nguyên private/public/Elastic IP, metadata, và placement group `(PDF1 p.814)`.
  - Có thể kích hoạt alarms từ **Logs Metric Filters**; kiểm thử alarms bằng lệnh `aws cloudwatch set-alarm-state` `(PDF1 p.815)`.

#### AWS X-Ray `(PDF1 p.816-823)`
- **Mục đích:** **Distributed tracing (truy vết phân tán)** đầu-cuối và **service map** trực quan cho microservices nhằm tìm nút thắt độ trễ (latency bottlenecks), lỗi/ngoại lệ, throttling, vi phạm SLA, và người dùng bị ảnh hưởng `(PDF1 p.817-818, p.822)`.
- **Khả năng tương thích:** Lambda, Elastic Beanstalk, ECS, ELB, API Gateway, EC2, hoặc bất kỳ application server on-premises nào `(PDF1 p.819)`.
- **Kiến trúc:** Các request tạo ra **traces** gồm nhiều **segments** (và **subsegments**) kèm **annotations** cho metadata. Có thể trace mọi request hoặc lấy mẫu theo tỷ lệ phần trăm / số lượng mỗi phút `(PDF1 p.820)`.
- **Thiết lập & Bảo mật:** Import AWS X-Ray SDK (Java, Python, Go, Node.js, .NET) để ghi lại các cuộc gọi AWS SDK, HTTP/HTTPS, DBs (MySQL, PostgreSQL, DynamoDB), và hàng đợi (SQS) `(PDF1 p.821)`. Chạy **X-Ray Daemon** (bộ chặn UDP gom lô mỗi 1 giây; được quản lý tự động bởi Lambda/các dịch vụ AWS) với quyền ghi IAM (`AWSX-RayWriteOnlyAccess` + bật **Active Tracing** trên Lambda) `(PDF1 p.821, p.823)`. Bảo mật bằng IAM (xác thực) và KMS (mã hóa khi lưu trữ / encryption at rest) `(PDF1 p.820)`.

#### AWS CloudTrail `(PDF1 p.763, p.851-855)`
- **Mục đích:** Quản trị tài khoản (governance), tuân thủ (compliance), và kiểm toán (auditing) **tất cả API calls / events** (Console, SDK, CLI, AWS Services). **Được bật mặc định** trên **All Regions** (hoặc một region đơn lẻ); logs có thể đẩy về CloudWatch Logs hoặc S3 `(PDF1 p.851)`. *Quy tắc kinh nghiệm: Nếu một tài nguyên bị xóa trong AWS, hãy kiểm tra CloudTrail trước tiên* `(PDF1 p.851)`.
- **Các nhóm Event `(PDF1 p.853-854)`:**
  - **Management Events:** Các thao tác control-plane (ví dụ: `AttachRolePolicy`, `CreateSubnet`, `CreateTrail`). **Được ghi log mặc định**; có thể tách riêng Read vs. Write events `(PDF1 p.853)`.
  - **Data Events:** Các thao tác data-plane lưu lượng cao (**KHÔNG được ghi log mặc định**): cấp độ object trên S3 (`GetObject`, `DeleteObject`, `PutObject`) và Lambda `Invoke` API; có thể tách riêng Read vs. Write `(PDF1 p.853)`.
  - **CloudTrail Insights Events:** Tạo đường cơ sở cho management events bình thường và liên tục phân tích write events để gắn cờ hoạt động bất thường (cấp phát sai, chạm giới hạn dịch vụ / service limits, bùng nổ hành động IAM, khoảng trống trong bảo trì định kỳ). Xuất kết quả ra CloudTrail console, S3, và **EventBridge** `(PDF1 p.854)`.
- **Thời gian lưu trữ `(PDF1 p.855)`:** Lưu **90 ngày** trong CloudTrail; để lưu dài hạn, hãy chuyển tới **S3** và truy vấn bằng **Athena** `(PDF1 p.855)`.

#### AWS Config `(PDF1 p.856-860)`
- **Mục đích:** Ghi lại **cấu hình tài nguyên, trạng thái tuân thủ (compliance status), và dòng thời gian thay đổi** theo thời gian (ví dụ: SSH mở không giới hạn trong SGs, S3 buckets công khai, lịch sử cấu hình ALB) `(PDF1 p.856, p.858)`. Là **dịch vụ theo từng region (per-region service)** (có thể tổng hợp xuyên regions/accounts); có thể lưu lịch sử cấu hình trong S3 để phân tích bằng Athena `(PDF1 p.856)`.
- **Config Rules `(PDF1 p.857)`:** Hơn **75 rules do AWS quản lý (AWS-managed rules)** cộng với **custom rules viết bằng AWS Lambda**. Kích hoạt khi cấu hình thay đổi và/hoặc theo định kỳ. **KHÔNG ngăn chặn hành động (không có cơ chế deny)** `(PDF1 p.857)`. Chi phí: không có free tier; `\$0.003` cho mỗi configuration item được ghi nhận/region + `\$0.001` cho mỗi lần đánh giá rule/region `(PDF1 p.857)`.
- **Khắc phục & Thông báo (Remediation & Notifications) `(PDF1 p.859-860)`:**
  - **Auto-Remediation (AWS Config Remediation):** Sử dụng **SSM Automation Documents** (do AWS quản lý hoặc tùy chỉnh gọi Lambda) với cấu hình **Remediation Retries** `(PDF1 p.859)`.
  - **Notifications:** Dùng **EventBridge** để định tuyến sự kiện `NON_COMPLIANT` (tới Lambda, SNS, SQS) hoặc dùng **SNS** cho toàn bộ thay đổi cấu hình/tuân thủ `(PDF1 p.860)`.

#### So sánh CloudWatch vs. CloudTrail vs. AWS Config `(PDF1 p.861-862)`

| Dịch vụ | Vai trò chính | Phạm vi / Lưu trữ | Ví dụ với ELB `(PDF1 p.862)` |
| :--- | :--- | :--- | :--- |
| **Amazon CloudWatch** | Giám sát hiệu năng (metrics, logs), dashboards, cảnh báo | Metrics, Logs (1 ngày–10 năm / vĩnh viễn), Alarms | Theo dõi kết nối đến, % mã lỗi theo thời gian, performance dashboard |
| **AWS CloudTrail** | Kiểm toán API call & hoạt động của user/dịch vụ | Dịch vụ toàn cục (Global); 90 ngày trong console (dùng S3 + Athena nếu lưu lâu hơn) | Theo dõi *ai* đã thực hiện các thay đổi API đối với Load Balancer |
| **AWS Config** | Lịch sử cấu hình & đánh giá mức độ tuân thủ theo thời gian | Theo từng region (có thể tổng hợp); timeline + Config Rules | Theo dõi các rule của SG, lịch sử cấu hình, và xác minh chứng chỉ SSL luôn được gắn |

---

### 3. Visualization & BI: Amazon QuickSight `(PDF1 p.824-850)`

- **Tổng quan:** Dịch vụ phân tích nghiệp vụ serverless và tạo dashboard tương tác `(PDF1 p.825)`.
- **Nguồn dữ liệu `(PDF1 p.826, p.828, p.832)`:** Redshift, Aurora/RDS, Athena, EC2 DBs, các file S3/on-prem (Excel, CSV, TSV, các định dạng log), AWS IoT Analytics, Salesforce, bất kỳ nguồn JDBC/ODBC nào. Hỗ trợ chuẩn bị dữ liệu ETL ở mức hạn chế — **anti-pattern nếu dùng cho ETL nặng (hãy dùng AWS Glue thay thế)** `(PDF1 p.826, p.832)`.
- **SPICE Engine `(PDF1 p.827, p.835)`:** **S**uper-fast, **P**arallel, **I**n-memory **C**alculation **E**ngine sử dụng lưu trữ dạng cột (columnar storage), thực thi trong bộ nhớ (in-memory), và sinh mã máy (machine code generation). Bao gồm **10 GB mỗi user**; dung lượng SPICE mua thêm có giá `\$0.25/GB/month` (Standard) hoặc `\$0.38/GB/month` (Enterprise) `(PDF1 p.827, p.835)`.
- **Các tính năng nâng cao:**
  - **ML Insights `(PDF1 p.829)`:** Phát hiện bất thường (anomaly detection), dự báo (forecasting), tự động tạo tường thuật (auto-narratives).
  - **QuickSight Q `(PDF1 p.830)`:** Hỏi đáp bằng ngôn ngữ tự nhiên (NLP-powered Q&A) trên dữ liệu kinh doanh (yêu cầu thiết lập datasets thành các topics với tên trường thân thiện với NLP và xử lý ngày tháng chuẩn).
  - **Paginated Reports `(PDF1 p.831-832)`:** Báo cáo nhiều trang có thể in được xây dựng dựa trên dashboards (loại bỏ anti-pattern cũ trước đây là "không hỗ trợ canned reports").
- **Bảo mật & Các phiên bản (Editions) `(PDF1 p.833-835)`:** MFA, SAML SSO, IAM hoặc email users; kết nối VPC (thêm dải IP của QuickSight vào DB SGs, hoặc kết nối private VPC qua ENI / Direct Connect); **Row-Level Security (RLS)**; **Column-Level Security (CLS) và tích hợp Active Directory yêu cầu Enterprise Edition** `(PDF1 p.833-835)`. Giá: Standard `\$9/user/mo` trả theo năm (`\$12` theo tháng); Enterprise `\$18` theo năm (`\$24` theo tháng); Enterprise + Q `\$28` theo năm (`\$34` theo tháng) `(PDF1 p.835)`.

#### Bảng tra cứu nhanh các loại biểu đồ QuickSight `(PDF1 p.837-850)`

| Loại biểu đồ (Visual Type) | Dùng tốt nhất cho | Tham chiếu Slide |
| :--- | :--- | :--- |
| **AutoGraph** | Tự động chọn loại biểu đồ dựa trên các trường được chọn | `(PDF1 p.837)` |
| **Bar Chart** | So sánh và phân phối (histograms) | `(PDF1 p.837, p.839)` |
| **Line Graph / Chart** | Thay đổi / xu hướng theo thời gian | `(PDF1 p.837, p.840)` |
| **Scatter Plot** | Tương quan giữa hai biến | `(PDF1 p.837, p.841)` |
| **Heat Map** | Tương quan trên hai chiều thông qua cường độ màu sắc | `(PDF1 p.837, p.842)` |
| **Pie Chart** | Tổng hợp / tỷ trọng từng phần trên tổng thể | `(PDF1 p.837, p.843)` |
| **Donut Chart** | Tỷ lệ phần trăm trên tổng giá trị | `(PDF1 p.838, p.844)` |
| **Gauge Chart** | So sánh các giá trị của một thước đo đơn lẻ với thang/khoảng chuẩn | `(PDF1 p.838, p.845)` |
| **Tree Map** | Tổng hợp phân cấp (hierarchical aggregation) | `(PDF1 p.837, p.846)` |
| **Pivot Table** | Tóm tắt dữ liệu dạng bảng | `(PDF1 p.837, p.847)` |
| **KPI** | So sánh trực tiếp một giá trị chính với giá trị mục tiêu (target value) | `(PDF1 p.838, p.848)` |
| **Geospatial Chart** | Trực quan hóa địa lý / bản đồ | `(PDF1 p.838, p.849)` |
| **Word Cloud** | Tần suất xuất hiện của từ hoặc cụm từ | `(PDF1 p.838, p.850)` |

---

### 4. `[NEW MLA-C02]` Agent & FM Observability: AgentCore Evaluations `(PDF1 p.618-622)`

- **Mục đích & Tích hợp `(PDF1 p.618)`:** Đánh giá mức độ hoàn thành tác vụ của một AI agent, cách xử lý các trường hợp biên (edge cases), và duy trì tính nhất quán. Tích hợp với **Strands, LangGraph, OpenTelemetry, và OpenInference** `(PDF1 p.618)`.
- **Trực quan hóa trên CloudWatch `(PDF1 p.618-619)`:** Kết quả được hiển thị trong **CloudWatch AgentCore Observability Insights**, đi kèm các cảnh báo và alarms chuẩn của CloudWatch `(PDF1 p.618)`.
- **Cross-Region Inference `(PDF1 p.618)`:** Tự động chọn region tối ưu để xử lý; dữ liệu vẫn lưu trú tại region gốc (originating region) trong khi được truyền tải và xử lý **có mã hóa (encrypted)** ở các region khác `(PDF1 p.618)`.
- **Built-In Evaluations (Các bộ đánh giá tích hợp sẵn — Prompt Templates) `(PDF1 p.620)`:**
  - *Quality & Task (Chất lượng & Tác vụ):* **Correctness** (tính đúng đắn), **Helpfulness** (hữu ích theo góc nhìn người dùng), **Conciseness** (súc tích), **Instruction following** (tuân thủ chỉ dẫn), **Faithfulness** (trung thực — được hỗ trợ bởi ngữ cảnh/nguồn), **Response relevance** (độ liên quan của câu trả lời), **Coherence** (mạch lạc), **Refusal** (từ chối/né tránh trả lời), **Goal success rate** (tỷ lệ đạt mục tiêu), **Tool selection and parameter accuracy** (độ chính xác khi chọn tool và tham số) `(PDF1 p.620)`.
  - *Safety (An toàn):* **Harmfulness** (mức độ gây hại), **Stereotyping** (định kiến/rập khuôn) `(PDF1 p.620)`.
  - Phạm vi đánh giá có thể giới hạn thông qua các **filters và sampling rates** (tỷ lệ lấy mẫu) được chỉ định `(PDF1 p.620)`.
- **Custom Evaluators (Bộ đánh giá tùy chỉnh) `(PDF1 p.621)`:**
  - Chỉ định và cấu hình một **LLM-as-a-judge model** (LLM làm giám khảo) và định nghĩa prompt cho nó (có thể bắt đầu từ một built-in template).
  - Định nghĩa **scales** (thang đo) ánh xạ các khoảng kết quả dạng số sang nhãn (labels).
  - Định nghĩa **evaluation level (cấp độ đánh giá)**: **Session**, **Trace**, hoặc **Tool call** `(PDF1 p.621)`.

#### Xử lý các Failure Modes trong AgentCore `(PDF1 p.622)`

| Failure Mode (Dạng lỗi) | Triệu chứng (Symptom) | Biện pháp giảm thiểu / Mô hình khôi phục `(PDF1 p.622)` |
| :--- | :--- | :--- |
| **Coordination Failures** | Các luồng đa tác tử (multi-agent workflows) bị treo hoặc mất trạng thái giữa lúc chuyển giao (mid-handoff) | Lưu checkpoint trạng thái trong **AgentCore Memory**; thiết lập timeout & thử lại các bước chuyển giao có tính **Idempotency (tính lũy đẳng — thử lại không gây tác dụng phụ trùng lặp)**; supervisor agent phát hiện các worker bị treo |
| **Truncated Streaming** | Phản hồi dạng stream bị cắt ngang giữa quá trình sinh nội dung | Kiểm tra **stop reason** để phát hiện cắt cụt (truncation); đệm (buffer) các sự kiện & tiếp tục từ chunk cuối cùng; dự phòng (fallback) bằng cách thử lại ở chế độ non-streaming |
| **Tool Failures** | Các cuộc gọi tool qua Gateway báo lỗi hoặc hết thời gian chờ (time out) | Trả về **structured errors (lỗi có cấu trúc)** để LLM hiểu và xử lý tiếp được; thử lại với **exponential backoff**; dùng circuit breakers & các tool dự phòng (fallback tools) |

*Quy tắc vàng cho bài thi:* Truy vết (trace) mọi bước (CloudWatch / OpenTelemetry), đặt alarm theo tỷ lệ lỗi, và luôn giữ cho các tool có tính **idempotent** để việc thử lại luôn an toàn `(PDF1 p.622)`.

---

### 5. Responsible AI, Governance & MLOps Frameworks

- **8 Khía cạnh cốt lõi của Responsible AI `(PDF1 p.871)`:** Fairness (Công bằng), Explainability (Khả năng giải thích), Privacy and Security (Quyền riêng tư & Bảo mật), Safety (An toàn), Controllability (Khả năng kiểm soát), Veracity and Robustness (Tính xác thực & Bền vững), Governance (Quản trị), Transparency (Minh bạch).
- **Responsible AI cho Traditional ML `(PDF1 p.872)`:**
  - *Quy trình (Pipeline):* Các chỉ số Bias & fairness → **SHAP** (đóng góp của feature ở mức cá nhân/tổng thể) → **SageMaker AI MLflow** (theo dõi metrics của experiment/model & artifacts để đảm bảo tính tái lập và khả năng kiểm toán) → **Human review** (mô hình quy trình cho các dự đoán rủi ro cao/độ tin cậy thấp, không bị ràng buộc vào một dịch vụ duy nhất) → **Production monitoring** (CloudWatch, QuickSight, các giải pháp do AWS công bố) `(PDF1 p.872)`.
  - *Nhắc lại về Maintenance Mode:* SageMaker Clarify, Model Monitor, A2I, và Role Manager đang ở trạng thái maintenance mode `(PDF1 p.872)`.
- **Responsible AI cho Generative AI `(PDF1 p.873)`:**
  - **Evaluation (Đo lường Offline / Trước & Sau khi triển khai):** **Amazon Bedrock Model Evaluations** (đo lường tự động, đánh giá bởi con người, hoặc LLM-as-a-judge) để đo correctness, relevance, safety, và bias `(PDF1 p.873)`.
  - **Runtime Safeguards (Thực thi Online tại thời điểm chạy):** **Amazon Bedrock Guardrails** kiểm tra trực tiếp prompts và responses `(PDF1 p.873)`.
  - *Nguyên tắc trọng tâm trong đề thi:* **"Evaluation đo lường hành vi. Guardrails thực thi chính sách tại runtime. Responsible AI cần cả hai — cái này không thay thế được cái kia."** Sử dụng **Amazon Macie** để phát hiện dữ liệu nhạy cảm trong S3 `(PDF1 p.873)`.
- **Amazon SageMaker Clarify `(PDF2 p.82-87)`:**
  - **Bias Detection `(PDF2 p.85)`:** Phân tích bias trước khi train (pre-training) và sau khi train (post-training) không cần viết script kèm báo cáo trực quan; tích hợp với **SageMaker Data Wrangler** để cân bằng lớp (**Random Undersampling**, **Random Oversampling**, **SMOTE**).
  - **Explainability `(PDF2 p.86)`:** Giải thích toàn cục (global) và cục bộ (local) bằng **SHAP**, biểu đồ tầm quan trọng của feature tổng hợp, tích hợp với SageMaker Experiments.
  - **Transparency & Compliance `(PDF2 p.87)`:** Báo cáo tuân thủ quy định (y tế, tài chính, bảo hiểm), phù hợp chuẩn **ISO 42001**, đánh giá Foundation Model (accuracy, robustness, toxicity, human evaluation), và giám sát sau triển khai qua Model Monitor `(PDF2 p.87)`.
- **AWS Well-Architected Machine Learning (ML) Lens `(PDF1 p.874)`:** Một custom lens (dạng file JSON) trong **AWS Well-Architected Tool** giúp dẫn dắt các team đánh giá kiến trúc ML và đề xuất các best practices `(PDF1 p.874)`.
- **MLOps Workload Orchestrator `(PDF1 p.875-876)`:** Một **CloudFormation template** thuộc AWS Solutions Library cung cấp **12 pipelines dựng sẵn** (training với SageMaker + HPO hoặc Autopilot, BYOM real-time/batch inference, custom Docker/ECR algorithm pipeline, và các Model Monitor pipelines cho data quality, model quality, bias, và explainability) `(PDF1 p.875)`.

---

## Task Statement 4.2: Optimize and Manage ML and AI Solutions

### 1. Compute, Training & Inference Optimization `(PDF1 p.658-670, p.673)`

- **Lựa chọn Instance `(PDF1 p.658)`:** Huấn luyện deep learning cần các GPU instances đắt tiền (`P3`, `g4dn`); inference thường nhẹ hơn nhiều và thường có thể chạy trên các compute instances (`C5`) `(PDF1 p.658)`.
- **Managed Spot Training `(PDF1 p.659)`:** Chạy SageMaker training trên EC2 Spot instances để **tiết kiệm tới 90%** so với On-Demand. Vì Spot instances có thể bị ngắt giữa chừng, hãy **lưu checkpoints lên S3** để quá trình train tiếp tục mượt mà (lưu ý: thời gian chờ có Spot instance rảnh có thể làm tăng tổng thời gian training) `(PDF1 p.659)`.
- **Automatic Scaling & Multi-AZ HA (High Availability — Tính sẵn sàng cao) `(PDF1 p.660, p.670)`:**
  - Cấu hình scaling policy (target metrics, min/max capacity, cooldown periods) dựa trên CloudWatch; **luôn thực hiện load test** cấu hình trước khi đưa vào production `(PDF1 p.660)`.
  - Để đạt High Availability, SageMaker chỉ phân phối qua nhiều AZ **nếu bạn triển khai >1 instance** và cấu hình VPC có **ít nhất hai subnets ở hai AZ khác nhau** `(PDF1 p.670)`.
- **Các tùy chọn triển khai Inference `(PDF1 p.666-669, p.673)`:**
  - Công cụ triển khai: **SageMaker JumpStart** (các model đã huấn luyện sẵn), **`ModelBuilder`** (SageMaker Python SDK), **AWS CloudFormation** (`AWS::SageMaker::Model` cho IaC lặp lại nhất quán) `(PDF1 p.666)`.
  - **Real-time Inference:** Các workload tương tác, độ trễ thấp `(PDF1 p.667)`.
  - **Serverless Inference:** Traffic thưa thớt/khó dự đoán kèm các khoảng thời gian nhàn rỗi; **tự động scale về 0 (scales to zero)**, trả tiền theo mức sử dụng (pay-per-use), chấp nhận được cold starts; cần chỉ định container, memory, và concurrency; giám sát qua CloudWatch (`ModelSetupTime`, `Invocations`, `MemoryUtilization`) `(PDF1 p.667-668)`.
  - **Asynchronous Inference:** Đưa các payload lớn (**tối đa 1 GB**) với thời gian xử lý lâu vào hàng đợi và trả kết quả với độ trễ gần thời gian thực `(PDF1 p.667)`.
  - **SageMaker Neo:** Biên dịch/tối ưu hóa model cho phần cứng đích chẳng hạn như chip **AWS Inferentia** `(PDF1 p.667)`.
  - **Inference Pipelines `(PDF1 p.673)`:** Chuỗi tuyến tính gồm **2–15 containers** kết hợp tiền xử lý, dự đoán, và hậu xử lý (Spark ML qua Glue/EMR serialize sang **MLeap**, scikit-learn, built-in hoặc custom Docker containers) cho real-time hoặc batch transforms `(PDF1 p.673)`.
  - **SageMaker Inference Recommender `(PDF1 p.669)`:** Đăng ký model vào Model Registry và benchmark các cấu hình (`CostPerHour`, `CostPerInference`, `MaximumInvocations`, `ModelLatency`). **Instance Recommendations** (~45 phút) vs. **Endpoint Recommendations** (~2 giờ load test tùy chỉnh theo các ràng buộc traffic/latency/throughput) `(PDF1 p.669)`.
- **Tối đa hóa hiệu suất sử dụng tài nguyên `(PDF1 p.664-665)`:**
  - **Batching:** Gom lô (batch) khi tạo embeddings cho vector stores; dùng **Bedrock Batch Inference** (gửi prompts trong S3, nhận phản hồi trong S3) `(PDF1 p.664)`.
  - **Capacity Planning (Bedrock):** Tính toán **TPM (tokens per minute)** và **RPM (requests per minute)** mục tiêu; kiểm tra công cụ Bedrock trong **AWS Service Quotas**; gửi yêu cầu tăng quota hoặc mua **Provisioned Throughput**; dùng CloudFormation templates `(PDF1 p.664)`.
  - **Tensor Parallelism:** Chia nhỏ (shards) trọng số LLM trên nhiều GPU để tối ưu mức sử dụng bộ nhớ trên mỗi container `(PDF1 p.664)`.
  - **Bedrock Provisioned Throughput `(PDF1 p.665)`:** Cấp phát theo Tokens hoặc **Model Units (MUs)** để đảm bảo hiệu năng ổn định ở lưu lượng cao; **bắt buộc đối với các model tùy chỉnh (customized / fine-tuned models)**. Phải truyền **ARN** của provisioned model làm `modelID` khi gọi inference `(PDF1 p.665)`.

---

### 2. `[NEW MLA-C02]` GenAI & Token Cost Optimization `(PDF1 p.661-663, p.671)`

#### Các yếu tố làm tăng chi phí đặc thù của AI `(PDF1 p.671)`

| Yếu tố chi phí (Cost Driver) | Nguyên nhân đẩy chi phí lên cao | Chiến lược tối ưu hóa `(PDF1 p.671)` |
| :--- | :--- | :--- |
| **FM Inference** | Tính phí theo input + output token; lựa chọn model quyết định đơn giá; chế độ tính giá (on-demand vs. provisioned vs. batch) | Chọn kích thước model vừa đủ (right-size); chọn chế độ giá khớp với mô hình traffic (batch cho xử lý offline, provisioned cho lưu lượng cao liên tục) |
| **Token Usage** | System prompts, lịch sử hội thoại, ngữ cảnh RAG truy xuất được, câu trả lời sinh ra quá dài | Cắt tỉa prompts và context; giới hạn độ dài phản hồi; ước tính trước bằng `CountTokens` |
| **Embeddings** | Mỗi lệnh gọi embedding đều tiêu tốn tài nguyên; nhúng lại (re-embedding) thường xuyên và kích thước vector quá lớn | Chỉ embed một lần (tránh nhúng lại dư thừa); chạy batch embedding jobs; chọn số chiều vector vừa đủ (right-size vector dimensions) |
| **Vector Stores** | Dung lượng lưu trữ, số chiều vector, công suất index/query, lập chỉ mục quá nhiều nội dung thừa | Chỉ index đúng những nội dung mà bước retrieval thực sự cần |
| **Agents (Hệ số nhân / Multiplier)** | **Một yêu cầu của người dùng có thể kích hoạt nhiều cuộc gọi model, nhiều lần truy xuất và nhiều lần gọi tool** | Tối ưu chi phí **đồng thời với chất lượng và độ trễ** — rẻ nhất sẽ vô nghĩa nếu không giải quyết được bài toán |

#### Kỹ thuật tối ưu Token Efficiency `(PDF1 p.661-663)`
- **Ước tính trước khi chạy (`CountTokens` API) `(PDF1 p.661)`:** Trả về chính xác số lượng token của một request **mà không cần chạy inference** và **hoàn toàn miễn phí** (tùy thuộc từng model). Dùng để ước tính chi phí trước và giữ prompts nằm trong giới hạn context window `(PDF1 p.661)`.
- **CloudWatch Token & Performance Monitoring `(PDF1 p.661-662)`:** Theo dõi `InputTokenCount`, `outputTokenCount`, **TTFT (Time to First Token — thời gian chờ đến token đầu tiên)**, model latency, invocation count, throttles, và server/client errors `(PDF1 p.661-662)`.
- **Context Window Optimization / Pruning (Tối ưu / Cắt tỉa cửa sổ ngữ cảnh) `(PDF1 p.663)`:** Chia nhỏ (chunk) tài liệu RAG hợp lý, giới hạn số lượng chunks truy xuất về, lọc chunks bằng **metadata** để bỏ qua ngữ cảnh không liên quan, và tóm tắt hoặc loại bỏ các lượt hội thoại cũ hơn `(PDF1 p.663)`.
- **Response Size Controls / Limiting (Kiểm soát / Giới hạn kích thước đầu ra) `(PDF1 p.663)`:** Đặt tham số `maxTokens`, chỉ dẫn giới hạn độ dài ngay trong prompt (ví dụ: *"respond in 50 words or less"*), dùng few-shot examples minh họa sự súc tích mong muốn, và ép định dạng **JSON output** để ràng buộc cấu trúc và độ dài `(PDF1 p.663)`.
- **Prompt Compression (Nén Prompt) `(PDF1 p.663)`:** Dùng một **model nhỏ hơn** để tóm tắt các đoạn chat dài hoặc tài liệu lớn trước khi đưa sang model lớn hơn; dùng **Knowledge Bases** thay vì nhồi nhét toàn bộ tài liệu vào prompts `(PDF1 p.663)`.

---

### 3. Công cụ Quản trị Tài chính Cloud (Cloud Financial Management Tools) `(PDF1 p.863-869)`

| Công cụ | Mục đích cốt lõi | Tính năng chính, Giới hạn & Chi tiết thi |
| :--- | :--- | :--- |
| **AWS Budgets** `(PDF1 p.863)` | Theo dõi chi tiêu/mức sử dụng và kích hoạt cảnh báo khi vượt ngưỡng | **4 loại budget:** Usage, Cost, Reservation (tỷ lệ sử dụng RI cho EC2, ElastiCache, RDS, Redshift), Savings Plans.<br>Tối đa **5 thông báo SNS** cho mỗi budget; lọc theo Service, Linked Account, Tag, Purchase Option, Instance Type, Region, AZ, API Operation.<br>**Miễn phí 2 budgets đầu**, sau đó `\$0.02/day/budget`. |
| **AWS Cost Explorer** `(PDF1 p.864-868)` | Trực quan hóa, phân tích, phân bổ (attribute), và dự báo chi phí AWS lịch sử & tương lai | Độ chi tiết theo tháng, **theo giờ (hourly)**, và **theo cấp độ tài nguyên (resource-level)**; báo cáo tùy chỉnh.<br>Đề xuất **Savings Plan** tối ưu (thay thế cho RIs).<br>**Dự báo mức sử dụng lên tới 18 tháng** dựa trên lịch sử; phân bổ chi phí Bedrock/model theo các đơn vị nghiệp vụ (business functions) `(PDF1 p.665, p.864)`. |
| **AWS Trusted Advisor** `(PDF1 p.869)` | Đánh giá tổng quan tài khoản AWS không cần cài đặt agent (agentless) | **6 hạng mục:** Cost optimization, Performance, Security, Fault tolerance, Service limits, Operational Excellence.<br>**Bộ kiểm tra đầy đủ** và quyền truy cập **AWS Support API** theo chương trình yêu cầu gói **Business hoặc Enterprise Support plan**. |

---

## Task Statement 4.3: Secure ML and AI Workloads and Model Endpoints

### 1. IAM, Least Privilege & Quét lỗ hổng Workload

- **Kiến thức nền tảng IAM `(PDF1 p.764-772)`:**
  - **Global service (dịch vụ toàn cục)**; không bao giờ dùng hoặc chia sẻ Root account `(PDF1 p.764)`.
  - **Users & Groups:** Groups chỉ chứa users (không lồng group trong group / no nested groups); một user có thể thuộc 0 hoặc nhiều groups `(PDF1 p.764)`.
  - **JSON Policies `(PDF1 p.765-767)`:** Bao gồm `Version: "2012-10-17"`, tùy chọn `Id`, và bắt buộc `Statement` (`Sid`, `Effect` Allow/Deny, `Principal`, `Action`, `Resource`, tùy chọn `Condition`).
  - **Least Privilege (nguyên tắc đặc quyền tối thiểu) & IAM Access Analyzer `(PDF1 p.757)`:** Có thể bắt đầu với quyền rộng trong môi trường dev nếu cần, sau đó siết chặt lại; dùng **IAM Access Analyzer** để tự động sinh các chính sách least-privilege dựa trên hoạt động truy cập thực tế đã quan sát được `(PDF1 p.757)`.
  - **Password Policy & MFA `(PDF1 p.768-771)`:** Ép độ dài, loại ký tự, hết hạn mật khẩu, ngăn tái sử dụng mật khẩu cũ. Các tùy chọn MFA: **Virtual MFA** (Google Authenticator, Authy), **U2F Security Key** (YubiKey — hỗ trợ nhiều root/IAM users trên cùng một thiết bị khóa), **Hardware Key Fob** (Gemalto; SurePassID cho AWS GovCloud) `(PDF1 p.770-771)`.
  - **IAM Roles cho dịch vụ `(PDF1 p.772)`:** Cấp quyền cho EC2, Lambda, CloudFormation, và SageMaker `(PDF1 p.760, p.772)`.
- **SageMaker AI + IAM `(PDF1 p.762)`:** Phân quyền chi tiết (`CreateTrainingJob`, `CreateModel`, `CreateEndpointConfig`, `CreateTransformJob`, `CreateHyperParameterTuningJob`, `CreateNotebookInstance`, `UpdateNotebookInstance`) và các policy định nghĩa sẵn (`AmazonSageMakerReadOnly`, `AmazonSageMakerFullAccess`, `AdministratorAccess`, `DataScientist`) `(PDF1 p.762)`.
- **Amazon Inspector (Workload Vulnerability Scanning — Quét lỗ hổng) `(PDF1 p.783-784)`:** Quét tự động liên tục cho **EC2 instances** (qua SSM Agent — các lỗ hổng OS CVEs & khả năng truy cập mạng ngoài ý muốn / unintended network reachability), **ECR Container Images** (ngay khi push), và **Lambda Functions** (lỗ hổng code & package dependencies khi deploy); gán điểm rủi ro (risk scores) và tích hợp với **Security Hub** cùng **EventBridge** `(PDF1 p.783-784)`.

---

### 2. Mã hóa (Encryption), Quản lý bí mật (Secrets) & Phát hiện PII

- **Các mô hình mã hóa `(PDF1 p.773-775)`:**
  - **In-Flight (TLS/SSL):** Mã hóa đường truyền giữa client và server để chống tấn công Man-in-the-Middle (MITM) `(PDF1 p.773)`.
  - **Server-Side Encryption at Rest:** Server mã hóa ngay khi nhận dữ liệu và giải mã trước khi gửi đi bằng các data keys được quản lý `(PDF1 p.774)`.
  - **Client-Side Encryption:** Client tự mã hóa/giải mã (ví dụ: **Envelope Encryption**); server chỉ lưu bản mã (ciphertext) và không bao giờ có thể giải mã `(PDF1 p.775)`.
- **AWS KMS `(PDF1 p.776-781)`:**
  - **Symmetric (AES-256):** Một khóa duy nhất để mã hóa/giải mã; được dùng bởi các tích hợp dịch vụ AWS; khóa chưa mã hóa không bao giờ rời khỏi KMS `(PDF1 p.777)`.
  - **Asymmetric (RSA & ECC):** Cặp khóa Public/Private để Encrypt/Decrypt hoặc Sign/Verify; có thể tải public key về để mã hóa bên ngoài AWS mà không cần gọi KMS API `(PDF1 p.777)`.
  - **Các loại KMS Key & Cơ chế xoay khóa (Rotation) `(PDF1 p.778)`:**
    - *AWS Owned Keys* (miễn phí): SSE-S3, SSE-SQS, SSE-DDB.
    - *AWS Managed Keys* (miễn phí, dạng `aws/service-name`): Tự động xoay khóa **mỗi 1 năm**.
    - *Customer Managed Keys (CMKs)* (`\$1/mo` + `\$0.03/10,000` API calls): Hỗ trợ xoay khóa tự động (**phải chủ động bật**) & xoay theo yêu cầu (on-demand rotation).
    - *Imported CMKs* (`\$1/mo`): **Chỉ xoay khóa thủ công** (thông qua alias) `(PDF1 p.778)`.
  - **KMS Key Policies & Cross-Account/Region `(PDF1 p.779-781)`:** Khác với S3 bucket policies, **bạn không thể kiểm soát quyền truy cập vào một KMS key nếu không có KMS Key Policy** `(PDF1 p.780)`. Default key policy cấp toàn quyền cho root/toàn bộ account; Custom Key Policy chỉ định rõ admins/users/roles và cho phép **chia sẻ xuyên tài khoản (cross-account sharing)** (gắn cross-account KMS Key Policy → chia sẻ snapshot đã mã hóa → tài khoản đích copy & mã hóa lại bằng CMK của tài khoản đích) `(PDF1 p.780-781)`. Khi copy snapshot xuyên region (cross-region), dữ liệu được mã hóa lại bằng KMS key của region đích `(PDF1 p.779)`. Mọi lượt sử dụng KMS key đều được kiểm toán trong **CloudTrail** `(PDF1 p.776)`.
- **SageMaker AI Encryption `(PDF1 p.759-760)`:**
  - **At Rest:** Hỗ trợ KMS keys trên notebooks và mọi SageMaker jobs (training, tuning, batch transform, endpoints), mã hóa `/opt/ml/` và `/tmp`, cũng như các S3 buckets mã hóa bằng KMS cho dữ liệu training và model artifacts `(PDF1 p.759)`.
  - **In Transit:** Toàn bộ lưu lượng đều hỗ trợ TLS/SSL. **Inter-container Traffic Encryption (mã hóa lưu lượng giữa các container / inter-node khi train phân tán)** là tùy chọn trên training/tuning jobs — *lưu ý đề thi: bật tính năng này có thể làm tăng thời gian và chi phí training đối với deep learning* `(PDF1 p.760)`.
- **AWS Secrets Manager `(PDF1 p.785-786)`:** Lưu trữ các bí mật được mã hóa bằng KMS, hỗ trợ **ép xoay khóa tự động mỗi X ngày** (tạo thông qua Lambda), tích hợp sẵn với **Amazon RDS** (MySQL, PostgreSQL, Aurora), và **Multi-Region Replication** (các bản sao đọc luôn đồng bộ và có thể nâng cấp thành secret độc lập cho kịch bản DR — khôi phục thảm họa) `(PDF1 p.785-786)`.
- **Amazon Macie `(PDF1 p.782, p.873)`:** Dịch vụ bảo mật dữ liệu và quyền riêng tư được quản lý hoàn toàn, sử dụng ML và đối khớp mẫu (pattern matching) để **phát hiện và cảnh báo dữ liệu nhạy cảm (PII) trong các S3 buckets**, xuất kết quả phát hiện sang **Amazon EventBridge** `(PDF1 p.782)`.

---

### 3. Quản trị dữ liệu & Truy cập chi tiết: AWS Lake Formation `(PDF1 p.748-755)`

- **Tổng quan & Chi phí:** Xây dựng trên nền **AWS Glue** (crawlers, ETL, Data Catalog, S3/RDBMS/NoSQL → Athena, Redshift, EMR) để tạo data lakes an toàn `(PDF1 p.748-749)`. **Không tính phí riêng cho Lake Formation** — bạn chỉ trả tiền cho các dịch vụ nền tảng như Glue, S3, EMR, Athena, Redshift `(PDF1 p.750)`.
- **Quy tắc Cross-Account & KMS `(PDF1 p.752)`:** Bên nhận (recipient) cần có một data lake administrator; dùng **AWS Resource Access Manager (RAM)** cho các tài khoản bên ngoài; bắt buộc phải có quyền IAM trên **KMS key** đối với các data catalogs đã mã hóa; *không* hỗ trợ manifests trong các truy vấn Athena hoặc Redshift `(PDF1 p.752)`.
- **Governed Tables `(PDF1 p.753)`:** Loại bảng trên S3 hỗ trợ **ACID transactions** trên nhiều bảng (lựa chọn governed vs. standard không thể thay đổi về sau), hỗ trợ nạp luồng dữ liệu (Kinesis), truy vấn Athena, và **Automatic Compaction (tự động nén gộp file nhỏ)** (phát sinh thêm phí sử dụng) `(PDF1 p.753)`.
- **Data Permissions & Data Filters `(PDF1 p.754-755)`:** Cấp quyền qua IAM users/roles, SAML, external accounts, hoặc policy tags trên databases/tables/columns `(PDF1 p.754)`. Áp dụng **Data Filters** khi thực hiện `SELECT` (qua console hoặc API `CreateDataCellsFilter`) `(PDF1 p.755)`:
  - **Row-level security:** "All columns" + bộ lọc hàng (row filter).
  - **Column-level security:** "All rows" + các cột cụ thể.
  - **Cell-level security:** Các cột cụ thể + các hàng cụ thể `(PDF1 p.755)`.

---

### 4. Bảo mật mạng & Cô lập VPC cho SageMaker `(PDF1 p.761, p.787-797)`

- **Các thành phần VPC cốt lõi `(PDF1 p.787-789, p.796)`:** VPC (cấp region) được chia thành các **Subnets** (gắn với một AZ cụ thể); Route Tables điều hướng lưu lượng; **Internet Gateway (IGW)** cấp quyền truy cập internet cho public subnets; **NAT Gateway (AWS quản lý) / NAT Instance (tự quản lý)** cho phép các private subnets đi ra internet (outbound) trong khi vẫn giữ trạng thái private `(PDF1 p.787-789)`.
- **Security Groups vs. Network ACLs (Stateless vs. Stateful Firewall — tường lửa không lưu trạng thái vs. có lưu trạng thái kết nối) `(PDF1 p.790-791, p.796)`:**

| Đặc điểm | Security Group (SG) | Network ACL (NACL) |
| :--- | :--- | :--- |
| **Phạm vi / Cấp độ** | Cấp Instance / ENI | Cấp Subnet |
| **Trạng thái kết nối** | **Stateful** (lưu lượng phản hồi tự động được cho phép) | **Stateless** (phải mở luật cho cả chiều vào inbound & chiều ra outbound) |
| **Loại Rule** | **Chỉ hỗ trợ luật ALLOW** | **Hỗ trợ cả luật ALLOW và DENY** |
| **Đối tượng áp dụng** | Địa chỉ IP và **các Security Groups khác** | **Chỉ địa chỉ IP** |

- **VPC Flow Logs `(PDF1 p.792)`:** Ghi lại lưu lượng IP ở cấp VPC, Subnet, hoặc ENI (bao gồm cả ELB, ElastiCache, RDS, Aurora) và gửi về **S3, CloudWatch Logs, hoặc Kinesis Data Firehose** `(PDF1 p.792)`.
- **VPC Peering `(PDF1 p.793)`:** Kết nối mạng AWS riêng tư giữa hai VPC. Yêu cầu **dải CIDR không chồng lấn (non-overlapping CIDRs)** và **Non-transitive (không có tính bắc cầu)** (nối A↔B và B↔C *không* cho phép A↔C giao tiếp) `(PDF1 p.793)`.
- **Site-to-Site VPN vs. Direct Connect `(PDF1 p.795)`:** Site-to-Site VPN được mã hóa chạy qua **public internet**; **Direct Connect (DX)** là đường truyền vật lý riêng tư, tốc độ cao (**mất ít nhất một tháng để thiết lập**) `(PDF1 p.795)`.
- **VPC Endpoints & AWS PrivateLink `(PDF1 p.794, p.797)`:**

| Loại Endpoint | Dịch vụ được hỗ trợ | Cơ chế & Trường hợp sử dụng |
| :--- | :--- | :--- |
| **VPC Endpoint Gateway** `(PDF1 p.794)` | Chỉ **Amazon S3 và DynamoDB** | Là đích (target) trong route-table cung cấp truy cập VPC riêng tư không qua internet |
| **VPC Endpoint Interface / PrivateLink** `(PDF1 p.794, p.797)` | Hầu hết các dịch vụ AWS (**bao gồm cả S3 & DynamoDB**) và dịch vụ bên thứ 3/tùy chỉnh | Cấp phát một **ENI** trong Customer VPC (kết nối tới một **NLB** trong Service VPC). Mở rộng tới hàng nghìn VPCs mà không cần peering, IGW, NAT, hay sửa route tables |

- **SageMaker AI + VPC & Network Isolation `(PDF1 p.761)`:**
  - Training jobs chạy bên trong một VPC; đối với các private VPCs, hãy cấu hình **S3 VPC endpoints** kèm custom endpoint policies và S3 bucket policies `(PDF1 p.761)`.
  - Notebooks và các training/inference containers **mặc định có bật Internet (Internet-enabled by default)** (rủi ro bảo mật) `(PDF1 p.761)`.
  - Khi tắt quyền truy cập internet, VPC bắt buộc phải có **VPC Endpoint Interface / PrivateLink** hoặc **NAT Gateway** cho phép kết nối outbound thì quá trình training và hosting mới hoạt động được `(PDF1 p.761)`.
  - **Network Isolation:** Chặn toàn bộ quyền truy cập mạng của các containers — **bẫy cực kỳ quan trọng: Network Isolation cũng chặn luôn cả quyền truy cập S3** `(PDF1 p.761)`.

---

### 5. `[NEW MLA-C02]` GenAI & Agent Security `(PDF1 p.548-551, p.588-589, p.615-617)`

#### Bedrock API Endpoints, Model Access & IAM `(PDF1 p.548-550)`
- **4 Bedrock Endpoints `(PDF1 p.548)`:**
  - `bedrock`: Control plane — quản lý, triển khai, huấn luyện models.
  - `bedrock-runtime`: Inference — `Converse`, `ConverseStream`, `InvokeModel`, `InvokeModelWithResponseStream`, embeddings.
  - `bedrock-agent`: Control plane — quản lý, triển khai, huấn luyện agents và knowledge bases.
  - `bedrock-agent-runtime`: Inference — `InvokeAgent`, `Retrieve`, `RetrieveAndGenerate`.
- **IAM & Model Access `(PDF1 p.549-550)`:** Phải sử dụng IAM users/roles (không dùng root) với các quyền như `AmazonBedrockFullAccess` hoặc `AmazonBedrockReadOnly` `(PDF1 p.549)`. Trước khi gọi một base model, phải **yêu cầu quyền truy cập model (request model access)**: các model Amazon Titan được duyệt ngay lập tức; các model bên thứ 3 có thể yêu cầu thêm thông tin, mất vài phút để duyệt, và tính phí theo đơn giá bên thứ 3 thông qua hóa đơn AWS `(PDF1 p.550)`.

#### Amazon Bedrock Credentials: API Keys vs. IAM `(PDF1 p.551)`

| Tiêu chí | IAM Roles / Temporary Credentials | Amazon Bedrock API Keys |
| :--- | :--- | :--- |
| **Cơ chế** | Phân quyền AWS IAM chuẩn & thông tin xác thực STS tạm thời | Xác thực dạng bearer-token đơn giản hơn cho các Bedrock APIs |
| **Thời hạn / Phạm vi** | Tạm thời, hỗ trợ **Least Privilege** | **Ngắn hạn (Short-term):** kế thừa quyền của IAM principal tạo ra nó, hết hạn **tối đa 12 giờ**<br>**Dài hạn (Long-term):** chỉ dùng cho khám phá / dev |
| **Trường hợp dùng tốt nhất** | **Các workload AWS trong production** & ứng dụng đòi hỏi bảo mật cao | **Lập trình viên / thử nghiệm nhanh (quick experimentation)** |

*Quy tắc bảo mật:* Không bao giờ hard-code thông tin xác thực (credentials) trong mã nguồn `(PDF1 p.551)`.

#### Amazon Bedrock Guardrails `(PDF1 p.588-589, p.873)`
Cung cấp khả năng **lọc nội dung tại thời điểm chạy (runtime) trên cả prompts và responses** cho các text FMs, agents, và knowledge bases `(PDF1 p.588)`:
- **Content filters** (lọc nội dung độc hại) & **Profanities** (lọc từ ngữ thô tục)
- **Word filtering** (lọc từ khóa) & **Topic filtering** (chủ đề bị cấm / denied topics)
- **PII removal or masking** (xóa hoặc che giấu thông tin định danh cá nhân)
- **Contextual Grounding Check (kiểm tra độ bám sát ngữ cảnh truy xuất để chống bịa đặt):** Ngăn chặn hallucinations bằng cách đo lường **grounding** (mức độ tương đồng của câu trả lời với ngữ cảnh truy xuất được) và **relevance** (mức độ liên quan đến câu hỏi của người dùng) `(PDF1 p.588)`
- Có thể cấu hình câu thông báo phản hồi khi bị chặn (**blocked message**) `(PDF1 p.588)`

#### AgentCore Identity & Policy Enforcement `(PDF1 p.615-617)`
- **AgentCore Identity `(PDF1 p.615)`:** Kho lưu trữ định danh tập trung cho **định danh riêng của chính agent** (tương tự như một Cognito user pool, tách biệt với OAuth của người dùng cuối) nhằm truy cập an toàn tới các công cụ bên ngoài và dịch vụ AWS. Cung cấp khả năng lưu trữ credentials an toàn và **OAuth 2.0** với hỗ trợ tích hợp sẵn cho **Google, GitHub, Slack, Salesforce, và Atlassian** `(PDF1 p.615)`.
- **Policy trong AgentCore `(PDF1 p.616-617)`:**
  - Tích hợp với **AgentCore Gateways** để chặn (intercept) các cuộc gọi tool và đánh giá chính sách **nằm bên ngoài mã nguồn của agent** `(PDF1 p.616)`.
  - Viết bằng **ngôn ngữ Cedar (Cedar language)** (hoặc sinh tự động qua NLP / biểu mẫu) để kiểm soát chi tiết (`ai được làm gì dưới những điều kiện nào`) `(PDF1 p.616)`.
  - **Deny by default (mặc định từ chối):** Mọi hành động đều bị từ chối trừ khi được cho phép tường minh `(PDF1 p.617)`.
  - **Contextual validation (xác thực theo ngữ cảnh):** Xác thực toàn bộ ngữ cảnh, OAuth `sub`-claims, và các tham số cụ thể của tool `(PDF1 p.617)`.
  - **Hai chế độ hoạt động (Dual Modes):** **Enforce mode** (chủ động chặn các hành động gọi tool trái phép) vs. **Log-only mode** (kiểm thử và xác thực chính sách mà không chặn) `(PDF1 p.617)`.

---

## Quy tắc chọn đáp án & Bẫy đề thi thường gặp (Exam Decision Rules & Common Exam Traps)

### Quy tắc chọn đáp án điểm cao (High-Yield Exam Decision Rules — "Khi nào chọn X vs. Y")
1. **Xác thực Bedrock trong production vs. thử nghiệm cục bộ nhanh:** Chọn **IAM Roles / temporary credentials** cho các workload AWS production; chỉ chọn **Bedrock API Keys** cho lập trình viên thử nghiệm nhanh `(PDF1 p.551)`.
2. **Ngăn chặn tác hại/bịa đặt của FM tại runtime vs. đo lường chất lượng FM:** Chọn **Bedrock Guardrails** để thực thi chính sách tại runtime (che PII, chặn chủ đề cấm, kiểm tra Contextual Grounding Check); chọn **Bedrock Model Evaluations** để đo chất lượng/độ an toàn/thiên lệch trên một bộ dữ liệu đánh giá `(PDF1 p.588, p.873)`.
3. **Kiểm thử chính sách tool của AgentCore an toàn vs. chặn các cuộc gọi trái phép:** Bắt đầu ở chế độ **Log-only mode** để kiểm chứng các chính sách Cedar, sau đó chuyển sang **Enforce mode** `(PDF1 p.617)`.
4. **Ước tính chi phí token Bedrock mà không phát sinh tiền inference:** Gọi API **`CountTokens`** miễn phí trước khi chạy inference `(PDF1 p.661, p.671)`.
5. **Phục vụ một model Bedrock đã fine-tune / tùy chỉnh (customized):** Bạn **bắt buộc** phải mua **Bedrock Provisioned Throughput** (cấp phát theo Tokens hoặc Model Units) và truyền **ARN** của provisioned model làm `modelID` `(PDF1 p.665)`.
6. **Giảm chi phí training trên SageMaker tới 90%:** Sử dụng **Managed Spot Training** kết hợp **S3 checkpointing** `(PDF1 p.659)`.
7. **Chọn chế độ triển khai SageMaker:** Độ trễ thấp tương tác trực tiếp → **Real-time**; traffic đột biến/nhàn rỗi chấp nhận cold starts → **Serverless Inference**; payloads lên tới **1 GB** xử lý lâu → **Asynchronous Inference**; chuỗi nhiều bước tiền xử lý/dự đoán/hậu xử lý (2–15 containers) → **Inference Pipeline** `(PDF1 p.667, p.673)`.
8. **Xử lý CloudWatch Logs thời gian thực vs. lưu trữ S3 theo lô:** Dùng **CloudWatch Logs Subscriptions** (đẩy tới KDS/KDF/Lambda/OpenSearch) cho real-time/near-real-time; `CreateExportTask` sang S3 mất **tới 12 giờ** `(PDF1 p.804-805)`.
9. **Giám sát RAM / process metrics trên EC2:** Cài đặt **CloudWatch Unified Agent** (cấu hình qua SSM Parameter Store) — các EC2 metrics mặc định và Logs Agent cũ *không* thu thập RAM `(PDF1 p.798, p.809-810)`.
10. **CloudWatch vs. CloudTrail vs. Config:** Hiệu năng/độ trễ/metrics/logs → **CloudWatch**; *ai* đã gọi API hoặc xóa tài nguyên → **CloudTrail**; lịch sử cấu hình tài nguyên, các rule tuân thủ, và tự động khắc phục bằng SSM (AWS Config Remediation) → **AWS Config** `(PDF1 p.851, p.859, p.861-862)`.
11. **Truy cập riêng tư tới S3/DynamoDB vs. truy cập riêng tư tới API của SageMaker/Bedrock/CloudWatch:** Dùng **VPC Endpoint Gateway** cho S3 & DynamoDB; dùng **VPC Endpoint Interface / PrivateLink** cho hầu hết các dịch vụ AWS khác `(PDF1 p.794, p.797)`.
12. **Chặn các địa chỉ IP độc hại cụ thể tại ranh giới subnet vs. tường lửa cấp instance:** Dùng **NACLs** (Network ACLs — hỗ trợ luật **DENY** tường minh, stateless, chỉ lọc theo IP); **Security Groups** chỉ hỗ trợ luật ALLOW (stateful, cấp ENI) `(PDF1 p.790)`.
13. **Quản trị dữ liệu cấp hàng/cột/ô trên S3 data lakes:** Dùng **AWS Lake Formation Data Filters** (`CreateDataCellsFilter`) `(PDF1 p.755)`.
14. **Phát hiện PII trong S3 buckets vs. che giấu PII trong prompts/responses của LLM:** Dùng **Amazon Macie** cho S3 buckets; dùng **Bedrock Guardrails** để che giấu PII trong prompt/response của FM `(PDF1 p.588, p.782, p.873)`.

### Bẫy đề thi thường gặp (Common Exam Traps)
- **Bẫy 1: Mặc định Data Drift = Độ chính xác của Model đã giảm.** Data drift chỉ có nghĩa là phân phối dữ liệu đầu vào đã lệch khỏi baseline; để xác minh model quality drift thực sự đòi hỏi phải ghép (merge) các dự đoán với nhãn ground-truth thực tế (thường đến trễ) `(PDF1 p.674, p.677, PDF2 p.114)`.
- **Bẫy 2: Xây dựng các pipeline hoàn toàn mới trên SageMaker Model Monitor / Clarify / A2I.** Các slide `MLA-C02` chỉ rõ Model Monitor, Clarify, A2I, và Role Manager đang ở trạng thái **Maintenance Mode (chế độ bảo trì — không phát triển tính năng mới)**; hãy nắm 4 loại drift của Model Monitor và cơ chế Deequ/SHAP, nhưng nhận diện **MLflow + Evidently AI + CloudWatch + QuickSight** là khuyến nghị hiện đại của AWS `(PDF1 p.676, p.872)`.
- **Bẫy 3: Bật SageMaker Network Isolation khi các container vẫn cần dùng S3.** Bật **Network Isolation** sẽ chặn *toàn bộ* quyền truy cập mạng của container, **bao gồm cả quyền truy cập S3** `(PDF1 p.761)`. Để giữ training/hosting ở chế độ private mà vẫn truy cập được S3 và AWS APIs, hãy tắt truy cập internet và cấu hình **S3 VPC endpoints + Interface Endpoints (PrivateLink)** (hoặc NAT Gateway) `(PDF1 p.761)`.
- **Bẫy 4: Kỳ vọng AWS Config Rules sẽ chặn các lệnh gọi API không tuân thủ.** AWS Config Rules đánh giá tính tuân thủ và có thể kích hoạt **SSM Automation Remediation** hoặc cảnh báo EventBridge/SNS, **nhưng chúng KHÔNG ngăn chặn/từ chối (deny) hành động xảy ra** `(PDF1 p.857, p.859)`.
- **Bẫy 5: Nghĩ rằng CloudTrail tự động ghi log các lượt đọc object S3 (`GetObject`/`PutObject`).** CloudTrail mặc định ghi log **Management Events**; **CloudTrail Data Events** (cấp độ object trên S3 và Lambda `Invoke`) **KHÔNG được ghi log mặc định** và phải được bật tường minh `(PDF1 p.853)`. Cũng nhớ rằng CloudTrail chỉ lưu sự kiện trong **90 ngày** trừ khi đẩy sang S3 `(PDF1 p.855)`.
- **Bẫy 6: Dựa vào Multi-AZ HA khi chỉ chạy một instance SageMaker endpoint duy nhất.** SageMaker chỉ phân phối qua nhiều AZ khi bạn triển khai **nhiều hơn một instance** trên ít nhất hai subnets thuộc các AZ khác nhau `(PDF1 p.670)`.
- **Bẫy 7: Bật mã hóa lưu lượng liên container của SageMaker một cách mù quáng.** **Inter-container Traffic Encryption** (mã hóa giữa các node/container) bảo vệ dữ liệu truyền tải khi training phân tán, **nhưng có thể làm tăng thời gian và chi phí training đối với deep learning** `(PDF1 p.760)`.
- **Bẫy 8: Chia sẻ tài nguyên mã hóa KMS chỉ bằng IAM policies.** Khác với S3 bucket policies, **bạn không thể kiểm soát quyền truy cập vào một KMS key nếu thiếu KMS Key Policy** (ví dụ: khi chia sẻ snapshot xuyên tài khoản hoặc truy cập catalog được mã hóa trong Lake Formation) `(PDF1 p.752, p.780-781)`.
- **Bẫy 9: Cho rằng VPC Peering có tính bắc cầu.** Kết nối peering A↔B và B↔C *không* nối được A với C; bạn phải thiết lập trực tiếp A↔C (và các dải CIDR không được chồng lấn) `(PDF1 p.793)`.
- **Bẫy 10: Thử lại thao tác của Agent mà không có tính lũy đẳng (Idempotency).** Việc thử lại các bước chuyển giao đa tác tử bị treo hoặc các cuộc gọi Gateway tool bị lỗi mà không có **idempotent tools** và **AgentCore Memory checkpointing** có nguy cơ gây ra tác dụng phụ trùng lặp hoặc mất trạng thái `(PDF1 p.622)`.
