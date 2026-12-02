# Đánh giá hiệu năng Agent với Amazon Bedrock AgentCore Evaluations / Evaluate agent performance with Amazon Bedrock AgentCore Evaluations

- **Source URL:** https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/evaluations.html

---

## 1. Tổng quan AgentCore Evaluations
**Amazon Bedrock AgentCore Evaluations** là dịch vụ đánh giá tự động giúp đo lường mức độ hoàn thành tác vụ, xử lý tình huống biên (edge cases) và tính nhất quán của agent hoặc tools cả trước và sau triển khai (pre/post-deployment).

## 2. Kiến trúc & Cơ chế hoạt động
- **Framework & Instrumentation được hỗ trợ:** Tích hợp với **Strands** và **LangGraph** thông qua thư viện **OpenTelemetry (OTEL)** và **OpenInference**.
- **Phương pháp chấm điểm:** Traces từ agent được chuẩn hóa về định dạng thống nhất, sau đó chấm điểm bằng kỹ thuật **LLM-as-a-Judge** (cho cả **built-in evaluators** và **custom evaluators**).
- **Các chế độ & mở rộng đánh giá:** Hỗ trợ Online evaluation (lấy mẫu liên tục trên traffic thật), On-demand evaluation, Batch evaluation, Dataset evaluation, Dataset generation, Simulation, Insight evaluators và Third-party evaluators.
- **Tích hợp giám sát:** Kết quả đánh giá tích hợp trực tiếp vào **AgentCore Observability** (trên Amazon CloudWatch).

## 3. Định danh ARN và Kiểm soát truy cập (Access Control)

| Loại Evaluator | Định dạng ARN | Quyền truy cập |
| --- | --- | --- |
| **Built-in evaluators** | `arn:aws:bedrock-agentcore:::evaluator/Builtin.Helpfulness` | Công khai (public), mọi user đều truy cập được. |
| **Custom evaluators** | `arn:aws:bedrock-agentcore:region:account:evaluator/my-evaluator-id` | Riêng tư (private), chỉ user được cấp quyền tường minh mới truy cập được. |

- Phân quyền qua **IAM resource-based policies** (cho evaluators và evaluation configurations) và **IAM identity-based policies** (cho users và roles).

## 4. Hạn mức dịch vụ mặc định (Service Quotas)
- **Số lượng Evaluation Configurations:** Tối đa **1,000 evaluation configurations** mỗi AWS Region trong một tài khoản (mặc định).
- **Thông lượng token đánh giá:** Hỗ trợ tối đa **1 triệu (1 million) input và output tokens mỗi phút** mỗi tài khoản ở các Region lớn.

> **Exam Tip (MLA-C02):**
> - AgentCore Evaluations dùng **LLM-as-a-Judge** trên dữ liệu trace/span (**OpenTelemetry / OpenInference**) từ **Strands** hoặc **LangGraph**.
> - Ghi nhớ 2 con số quota mặc định: **1,000 evaluation configs / Region / account** và **1M input + output tokens / phút / account** (tại các Region lớn).
> - Built-in evaluator ARN không chứa region/account (`arn:aws:bedrock-agentcore:::evaluator/Builtin.*`), còn Custom evaluator ARN có cả `region:account`.
