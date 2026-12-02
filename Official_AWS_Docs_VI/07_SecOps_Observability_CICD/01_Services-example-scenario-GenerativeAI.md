# Sử dụng Application Signals để xử lý sự cố ứng dụng GenAI tương tác với Amazon Bedrock / Example: Use Application Signals to troubleshoot generative AI applications interacting with Amazon Bedrock models

- **Source URL:** https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/Services-example-scenario-GenerativeAI.html

---

## Tổng quan (Overview)

**CloudWatch Application Signals** (khi bật cùng **LLM/GenAI Observability**) cung cấp dữ liệu **telemetry** (metrics và traces) tự động, theo thời gian thực cho các ứng dụng Generative AI tương tác với **Amazon Bedrock** — tự động tạo và tương quan hóa performance metrics và trace spans cho các lời gọi Bedrock API.

### 4 Use Cases chính giải quyết được:
1. Lỗi cấu hình model (**Model configuration issues**)
2. Chi phí sử dụng model (**Model usage costs**)
3. Độ trễ model (**Model latency**)
4. Lý do model dừng sinh phản hồi (**Model response generation stopped reasons**)

### Các họ LLM trên Amazon Bedrock được hỗ trợ:
- **AI21 Jamba**, **Amazon Titan**, **Anthropic Claude**, **Cohere Command**, **Meta Llama**, **Mistral AI**, **Nova**.

---

## Fine-grained Metrics & Correlated Traces

Với mỗi lời gọi Amazon Bedrock API, Application Signals tạo metrics chi tiết và trace spans tương quan theo từng **resource level**:
- **Model ID**
- **Guardrails ID**
- **Knowledge Base ID**
- **Bedrock Agent ID**

Giúp nhìn rõ toàn bộ luồng thực thi request và các thành phần phụ thuộc (dependencies).

---

## Thuộc tính OpenTelemetry GenAI (OpenTelemetry Semantic Convention)

Application Signals gắn các thuộc tính chuẩn OpenTelemetry sau cho mỗi Bedrock API call, có thể phân tích sâu qua **CloudWatch Transaction Search** (ví dụ: so sánh token usage và chi phí giữa nhiều LLM khác nhau cho cùng một prompt):

| Thuộc tính OpenTelemetry | Ý nghĩa |
| :--- | :--- |
| `gen_ai.system` | Hệ thống AI (Amazon Bedrock) |
| `gen_ai.request.model` | Tên/ID model được yêu cầu |
| `gen_ai.request.max_tokens` | Giới hạn token đầu ra cấu hình |
| `gen_ai.request.temperature` | Tham số temperature |
| `gen_ai.request.top_p` | Tham số top_p |
| `gen_ai.usage.input_tokens` | Số lượng input tokens tiêu thụ |
| `gen_ai.usage.output_tokens` | Số lượng output tokens sinh ra |
| `gen_ai.response.finish_reasons` | Lý do model kết thúc sinh phản hồi |
