# Amazon CloudWatch là gì? / What is Amazon CloudWatch?

- **Source URL:** https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/WhatIsCloudWatch.html

---

## Tổng quan (Overview)

**Amazon CloudWatch** là dịch vụ giám sát thời gian thực cho các tài nguyên AWS và ứng dụng chạy trên AWS (hoặc on-premises), cung cấp khả năng quan sát toàn hệ thống (**system-wide observability**) về hiệu năng, tình trạng vận hành và mức sử dụng tài nguyên.

---

## Các trụ cột tính năng chính (Core Capabilities)

### 1. CloudWatch Omni (AI-powered Observability)
- Trải nghiệm observability tích hợp AI cho ứng dụng và **AI agents**, xây dựng trên CloudWatch và **OpenTelemetry**.
- Tự động khám phá dịch vụ/phụ thuộc từ telemetry; hỗ trợ hỏi đáp bằng ngôn ngữ tự nhiên để tự sinh truy vấn **SQL** hoặc **PromQL**.
- **Đánh giá AI Agent:** Dùng **evaluators** chấm điểm chất lượng phản hồi (response quality) — phát hiện lỗi mà tỷ lệ lỗi HTTP không thấy (ví dụ agent trả về JSON hợp lệ nhưng nội dung sai), hiển thị điểm chất lượng ngay trên trace cùng latency, errors và token usage. Có extension cho VS Code, Kiro, Cursor.

### 2. Metrics, Alarms & Dashboards
- **Metrics:** Hỗ trợ 2 loại: **OpenTelemetry Metrics** (khuyên dùng) và **CloudWatch Metrics (Classic)**. Gửi custom metrics qua **OTLP** hoặc **`PutMetricData` API**.
- **Dashboards:** Trực quan hóa metrics/logs tập trung, có **automatic dashboards** dựng sẵn và hỗ trợ chia sẻ **cross-account / cross-Region**.
- **Alarms:** Theo dõi metrics theo ngưỡng và kích hoạt hành động tự động (**automated actions**) khi vượt ngưỡng.

### 3. Application Performance Monitoring (APM)
- **Application Signals:** Tự động phát hiện và giám sát KPI (latency, error rate, request rate) mà không cần chỉnh sửa code/instrumentation thủ công.
- **CloudWatch Synthetics:** Dùng kịch bản cấu hình gọi là **canaries** để giả lập hành vi người dùng, kiểm tra chủ động endpoint/API trước khi ảnh hưởng người dùng thật.
- **CloudWatch RUM (Real User Monitoring):** Thu thập hiệu năng từ phiên người dùng thật.
- **Service Level Objectives (SLOs):** Định nghĩa mục tiêu độ tin cậy, thiết lập **error budgets** và cảnh báo tuân thủ SLO.

### 4. Infrastructure Monitoring & CloudWatch Agent
- **Database Insights:** Giám sát tải CSDL và hiệu năng truy vấn SQL thời gian thực.
- **Lambda Insights:** Theo dõi CPU, RAM và phát hiện/phân tích **cold start** của Lambda.
- **Container Insights:** Giám sát container trên **Amazon ECS**, **Amazon EKS**, và Kubernetes tự quản lý trên EC2.
- **CloudWatch Agent:** Cài đặt trên EC2 (Windows/Linux) và on-premises để thu thập system metrics (CPU, RAM, disk, network), **NVIDIA GPU metrics**, custom metrics và logs; tích hợp **AWS Systems Manager** để quản lý cấu hình tập trung.

### 5. CloudWatch Logs
- Lưu trữ theo **log groups** và **log streams**.
- **CloudWatch Logs Insights:** Truy vấn log nhanh bằng 3 ngôn ngữ (bao gồm **SQL** và **PPL**).
- **Log anomaly detection:** Dùng ML tự động phát hiện mẫu bất thường trong log events.
- **Metric filters:** Trích xuất giá trị số từ log để tạo CloudWatch metrics/alarms.
- **Subscription filters:** Xử lý/định tuyến log theo thời gian thực tới dịch vụ khác (như **Amazon S3**, **Amazon Data Firehose**).

### 6. Cross-Account Observability & OpenTelemetry
- **Cross-account observability:** Thiết lập **central monitoring account** liên kết nhiều source accounts (riêng lẻ hoặc tự động qua **AWS Organizations**) để xem metrics, logs, traces tập trung.
- **Native OTLP endpoints:** Nhận trực tiếp metrics, logs, traces chuẩn **OpenTelemetry**; hỗ trợ truy vấn OpenTelemetry metrics bằng **PromQL**.

### 7. Network & Internet Monitoring
- **Internet Monitor:** Phân tích **VPC flow logs** kết hợp dữ liệu mạng toàn cầu AWS để phát hiện độ trễ/gián đoạn theo khu vực giữa ứng dụng và người dùng cuối.
- **Network Flow Monitor:** Dùng agent nhẹ trên instance đo packet loss, latency và tạo chỉ số **Network Health Indicator (NHI)** để xác định lỗi có phải do mạng AWS hay không.
- **Network Synthetic Monitor:** Kiểm tra kết nối chủ động giữa VPC subnet và on-premises IP qua **AWS Direct Connect** (đo round-trip time, packet loss, DNS).
