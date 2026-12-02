# Khả năng quan sát Generative AI trong CloudWatch / Generative AI observability - Amazon CloudWatch

- **Source URL:** https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/GenAI-observability.html

---

## Tổng quan (Overview)

**Amazon CloudWatch Generative AI observability** cho phép giám sát hiệu năng, trạng thái hoạt động (health) và độ chính xác (accuracy) của các workload GenAI, bao gồm **Amazon Bedrock AgentCore agents**.
- **Framework hỗ trợ:** Tương thích với **AWS Strands**, **LangChain**, và **LangGraph**.
- **Theo dõi mô hình bên thứ ba:** Có thể xem prompt traces trên Amazon Bedrock hoặc gửi structured traces từ mô hình bên thứ ba về CloudWatch thông qua **ADOT (AWS Distro for OpenTelemetry) SDK**.

---

## Khả năng & Công cụ tích hợp (Capabilities)

- **Đánh giá chất lượng & độ chính xác ở quy mô lớn:** Thu thập output của model, response quality metrics và tương tác người dùng cuối.
- **Giám sát toàn diện:** Theo dõi **model invocations**, **Agents** (managed, self-hosted, third-party), **knowledge bases**, **guardrails**, và **tools**.
- **End-to-end prompt tracing:** Truy vết từ đầu đến cuối qua prompt, knowledge base, tool và model để tìm nhanh điểm lỗi.
- **Tận dụng hệ sinh thái CloudWatch:** Kết hợp trực tiếp với **Application Signals**, **Alarms**, **Dashboards**, **Sensitive data protection** (bảo vệ dữ liệu nhạy cảm trong CloudWatch Logs), và **Logs Insights**.

---

## 2 Bảng điều khiển dựng sẵn (Pre-built Capabilities)

1. **Model Invocations:**
   - Dashboard chi tiết về mức sử dụng model, tiêu thụ token, kèm bảng **invocation logs** để xem chi tiết nội dung input/output của các lần inference trên Amazon Bedrock.
2. **Amazon Bedrock AgentCore agents:**
   - Đo lường hiệu năng và chỉ số ra quyết định cho các thành phần cốt lõi (primitives) của AgentCore: **Agents**, **Memory**, **Built-in Tools**, **Gateways**, và **Identity**.

### Các Key Metrics được cung cấp sẵn:
- **Total and average invocations** (Tổng số và trung bình lượt gọi)
- **Token usage** (Tổng, trung bình mỗi truy vấn, input tokens, output tokens)
- **Latency** (Trung bình, **P90**, **P99**)
- **Error rates** và **throttling events** (tỷ lệ lỗi và sự kiện điều tiết/giới hạn tốc độ)
- **Cost attribution** (Phân bổ chi phí theo ứng dụng, user role, hoặc user cụ thể)
