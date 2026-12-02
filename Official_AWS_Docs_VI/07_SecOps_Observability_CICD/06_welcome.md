# AWS Step Functions là gì? / What is Step Functions?

- **Source URL:** https://docs.aws.amazon.com/step-functions/latest/dg/welcome.html

---

## Tổng quan (Overview)

**AWS Step Functions** là dịch vụ điều phối quy trình (**workflow orchestration**) dựa trên **state machines** (máy trạng thái) và **tasks** (tác vụ) giúp xây dựng ứng dụng phân tán, điều phối microservices và tạo **data & machine learning pipelines**.
- Mỗi bước trong workflow gọi là một **state** (ví dụ `Task`, `Choice`, `Parallel`, `Map`); một phiên bản đang chạy của workflow gọi là **execution**.
- Hỗ trợ **Activities** (worker chạy bên ngoài Step Functions), truyền dữ liệu giữa các state bằng **variables** và biến đổi dữ liệu bằng **JSONata**.

---

## Standard Workflows vs. Express Workflows (Exam-Critical)

| Tiêu chí | Standard Workflows | Express Workflows |
| :--- | :--- | :--- |
| **Mục đích phù hợp** | Tác vụ chạy lâu, cần kiểm toán (**auditable**), ML training/ETL pipelines, quy trình cần duyệt thủ công | Tải sự kiện tần suất cực cao (**high-event-rate**): streaming data, IoT ingestion, xử lý API ngắn |
| **Thời lượng chạy tối đa** | **Lên tới 1 năm** (one year) | **Tối đa 5 phút** (five minutes) |
| **Ngữ nghĩa thực thi** | **Exactly-once** (mỗi bước chạy đúng 1 lần) | **At-least-once** (một số bước có thể chạy > 1 lần) |
| **Tốc độ khởi tạo (Execution rate)** | **2.000 / giây** | **100.000 / giây** |
| **Tốc độ chuyển trạng thái (State transition)** | **4.000 / giây** | **Gần như không giới hạn** (nearly unlimited) |
| **Cách tính phí** | Theo số lần **state transition** | Theo **số lượng và thời lượng execution** |
| **Lịch sử thực thi & Debug** | Xem trực tiếp trong Step Functions console (visual debugging) | Đẩy lịch sử thực thi sang **Amazon CloudWatch** (dựa trên **log level**) |
| **Service Integration Patterns hỗ trợ** | Cả 3: Request Response, **Run a Job (`.sync`)**, **Wait for Callback (`.waitForTaskToken`)** | **Chỉ hỗ trợ Request Response** |

---

## Kiểu tích hợp & 3 Mẫu tích hợp dịch vụ (Service Integration Patterns)

### Hai kiểu tích hợp:
- **AWS SDK integrations:** Gọi trực tiếp hàng nghìn API từ hơn 200 dịch vụ AWS (hỗ trợ Request Response cho Standard & Express; `.waitForTaskToken` cho Standard; không hỗ trợ `.sync`).
- **Optimized integrations:** Tích hợp tối ưu với các dịch vụ trọng điểm (như **Amazon SageMaker AI**, **AWS Glue**, **AWS Glue DataBrew**, **Amazon EMR**, **Amazon Athena**, **AWS Batch**, **Amazon Bedrock**, **Amazon ECS/Fargate**, **Amazon EKS**, **AWS Lambda**, **SQS/SNS**, **EventBridge**, **Step Functions**...).

### 3 Mẫu tích hợp (Integration Patterns):
1. **Request Response (mặc định):** Gọi dịch vụ và chuyển ngay sang state tiếp theo ngay khi nhận được HTTP response (hỗ trợ cả Standard & Express).
2. **Run a Job (`.sync`):** Gọi dịch vụ (ví dụ SageMaker training job, Glue job, EMR, Bedrock, Batch) và **chờ cho tới khi job hoàn thành** mới đi tiếp (*chỉ Standard*).
3. **Wait for a callback with a task token (`.waitForTaskToken`):** Gửi kèm một **task token** tới dịch vụ/hệ thống ngoài và **tạm dừng chờ** cho tới khi nhận được callback trả task token về (*chỉ Standard* — dùng cho **Human-in-the-loop** hoặc quy trình bất đồng bộ với Lambda, SQS, SNS, Bedrock, ECS/EKS, API Gateway).

---

## 6 Mẫu Use Case điều phối cốt lõi

1. **Orchestrate tasks:** Chạy tuần tự nhiều bước (Task A -> Task B).
2. **Branching (`Choice` state):** Rẽ nhánh logic dựa trên dữ liệu đầu vào.
3. **Error handling (`Retry` / `Catch`):** Tự động thử lại khi lỗi tạm thời hoặc bắt lỗi để chuyển sang nhánh xử lý thay thế.
4. **Human in the loop:** Tạm dừng chờ phê duyệt của con người qua `.waitForTaskToken` (kết hợp SQS/SNS/Lambda).
5. **Xử lý song song cố định (`Parallel` state):** Thực thi đồng thời các nhánh tác vụ khác nhau trên cùng input.
6. **Xử lý song song động (`Map` state):** Lặp và chạy song song cùng một tập các bước cho từng phần tử trong một dataset.
