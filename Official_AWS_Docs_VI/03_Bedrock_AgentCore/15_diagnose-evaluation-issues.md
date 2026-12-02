# Chẩn đoán sự cố AgentCore Evaluation bằng Trợ lý Lập trình AI / Diagnose AgentCore Evaluation issues with an AI coding assistant

- **Source URL:** https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/diagnose-evaluation-issues.html

---

## 1. Tổng quan AgentCore Evaluation Diagnostic Skill
Khi cấu hình đánh giá không ra điểm hoặc gặp lỗi runtime/mapping, AWS cung cấp **AgentCore Evaluation Diagnostic Skill** — một tệp hướng dẫn Markdown chuẩn mở **[Agent Skills](https://agentskills.io)** (`agentcore-eval-diagnostic/SKILL.md`) để nhúng vào các AI coding assistant (Kiro CLI, Claude Code, OpenAI Codex CLI, Gemini CLI, hoặc Cursor Rules `.cursor/rules/agentcore-eval-diagnostic.md`).
- **Phạm vi hỗ trợ:** Hoạt động cho cả agent chạy trên **AgentCore Runtime** (`agentcore-runtime`) lẫn agent tự host trên hạ tầng bên thứ 3 (`3p-managed` như Amazon ECS, Amazon EKS, AWS Lambda).
- **Bảo mật dữ liệu:** Chỉ chứa thông tin công khai và chạy truy vấn trực tiếp trên **CloudWatch log groups trong chính tài khoản của bạn** (không truy cập log nội bộ phía dịch vụ AWS).

## 2. Các lỗi phổ biến được chẩn đoán

| Triệu chứng / Mã lỗi | Ý nghĩa |
| --- | --- |
| **Empty evaluation results** | Đã bật cấu hình đánh giá nhưng không có điểm nào xuất hiện (ví dụ lệch `serviceNames` giữa span phát ra như `my_agent.DEFAULT` và cấu hình kỳ vọng `wrong_name.DEFAULT`). |
| **`LogEventMissingException`** | Span bị thiếu log event tương ứng trong CloudWatch. |
| **`AgentSpanMappingException` / `ToolSpanMappingException`** | Evaluation không trích xuất được câu truy vấn người dùng (user query) hoặc đầu ra công cụ (tool output) từ span. |
| **`SpanEventParsingException`** | Không phân tích cú pháp (parse) được phần body của sự kiện. |
| **`Gateway Timeout (504)`** | Quá trình đánh giá bị quá thời gian chờ (timeout). |
| **`ValidationException` trên `evaluatorId`** | Định dạng `evaluatorId` truyền vào không hợp lệ. |
| **Multi-agent evaluation scoping issues** | Evaluator nhắm sai agent trong một trace có nhiều agent tham gia. |

## 3. Điều kiện tiên quyết & Quyền IAM tối thiểu
1. **IAM Permissions:**
   - CloudWatch Logs: `logs:DescribeLogGroups`, `logs:DescribeLogStreams`, `logs:StartQuery`, `logs:GetQueryResults`.
   - Đọc cấu hình online evaluation (nếu dùng online evaluation): `bedrock-agentcore:GetOnlineEvaluationConfig`, `bedrock-agentcore:ListOnlineEvaluationConfigs`.
2. **Môi trường:** Python 3.9+ kèm `boto3` (khuyến nghị) hoặc chạy trực tiếp qua AWS CLI.
3. **Dữ liệu đầu vào:** Agent đã được gọi ít nhất 1 lần (trong vòng 24 giờ gần nhất khi kiểm tra phiên mặc định) với **observability đã bật**.
4. **Thông tin cần cung cấp khi chẩn đoán:** AWS Region, deployment type (`agentcore-runtime` hoặc `3p-managed`), evaluation type (`online` hoặc `on-demand`), và tùy chọn `session.id` (nếu bỏ qua, assistant có thể tự dò các session gần đây).

> **Exam Tip (MLA-C02):** Nhớ nguyên nhân kinh điển gây **Empty evaluation results** trong Online Evaluation: **Service name mismatch** (tên service trong span `serviceNames` không khớp với tên cấu hình trong Evaluation config), hoặc thiếu log event tương ứng (`LogEventMissingException`), hoặc observability chưa bật.
