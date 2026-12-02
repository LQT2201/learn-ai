# Giám sát, Nhật ký kiểm toán và Truy vết Agent với AgentCore Observability / Observability, audit logging, and tracing for your agents

- **Source URL:** https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/observability.html

---

## 1. Ba trụ cột của AgentCore Observability
**Amazon Bedrock AgentCore Observability** giúp theo dõi, gỡ lỗi và kiểm toán agent ở môi trường production qua 3 trụ cột chính:

| Trụ cột (Pillar) | Cơ chế & Khả năng chi tiết |
| --- | --- |
| **1. Tracing & Telemetry** | Trực quan hóa chi tiết từng bước trong quy trình agent (execution path, intermediate outputs, bottlenecks, failures). Xuất dữ liệu theo chuẩn **OpenTelemetry (OTEL)** để tích hợp dễ dàng với Amazon CloudWatch hoặc các hệ thống observability sẵn có của doanh nghiệp. |
| **2. Metrics & Monitoring** | Theo dõi thời gian thực qua dashboard trên **Amazon CloudWatch**: **session count, latency, duration, token usage, error rates**, kèm gắn thẻ metadata và lọc theo quy mô lớn. Mặc định AgentCore tự xuất built-in metrics cho **agents**, **gateway**, và **memory** (Memory có thêm spans & logs nếu bật). Có thể instrument thêm code để thu thập custom spans/metrics/logs. |
| **3. Audit Logging (AWS CloudTrail)** | Ghi nhận lịch sử gọi API (ai làm gì, khi nào) vào **AWS CloudTrail**. Hiện tại độ phủ CloudTrail gồm các dịch vụ hỗ trợ như **AgentCore Gateway** (management + data events) và **Agent Registry** (API calls), bên cạnh Runtime/Harness. |

## 2. Lưu trữ và Hiển thị dữ liệu (CloudWatch Integration)
- Toàn bộ metrics, spans và logs của AgentCore được lưu trong **Amazon CloudWatch**.
- Có thể xem trực tiếp tại trang **AgentCore observability**, **CloudWatch console**, hoặc tải về/truy vấn qua AWS CLI và AWS SDKs.
- Riêng dữ liệu **Agent Runtime**, CloudWatch console cung cấp **observability dashboard chuyên biệt** hiển thị trace visualizations, biểu đồ custom span metrics và phân tích lỗi (error breakdowns).
- Hỗ trợ các khả năng nâng cao: giám sát xuyên tài khoản (**cross-account monitoring**), theo dõi chi phí theo từng agent (**per-agent cost monitoring** và **agent cost visibility**).

> **Exam Tip (MLA-C02):**
> - **AgentCore Observability** sử dụng chuẩn mở **OpenTelemetry (OTEL)** và lưu trữ toàn bộ telemetry (traces, spans, logs, metrics) tập trung tại **Amazon CloudWatch** (có dashboard riêng cho Runtime).
> - Phân biệt rõ mục đích: **CloudWatch** dùng cho hiệu năng, traces từng bước suy luận, token usage và chi phí ước lượng; **AWS CloudTrail** dùng cho **audit logging** (kiểm toán ai đã gọi API control/data plane nào).
