# Giám sát vận hành và Kiểm soát chi phí cho AgentCore Harness / Observability and cost controls (Harness)

- **Source URL:** https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/harness-operations.html

---

## 1. Observability (Giám sát & Truy vết)
Mỗi lần gọi Harness tự động sinh **traces, logs và metrics** gửi về Amazon CloudWatch qua **harness execution role** (bao gồm model calls, tool invocations, memory operations, shell commands kèm timing và payload).
- **Điều kiện tiên quyết bắt buộc:** Phải bật **CloudWatch Transaction Search** trong account và Region trước khi xem trace. Nếu chưa bật, Harness không gửi được span và runtime logs sẽ báo lỗi **`Failed to export span batch`**.
  - `agentcore deploy` tự động bật Transaction Search; để tắt dùng `agentcore config transactionSearch false`.
- **Nơi xem dữ liệu:** Trang AgentCore observability, CloudWatch Generative AI observability console, hoặc truy vấn qua CloudWatch Logs / AWS X-Ray APIs.

## 2. AWS CloudTrail Logging
Harness là lớp trừu tượng quản lý trên AgentCore Runtime, nên mọi sự kiện CloudTrail của Harness đều dùng `resources.type = AWS::BedrockAgentCore::Runtime`:
- **Management events (Control plane):** `CreateHarness`, `UpdateHarness`, `DeleteHarness`, `GetHarness`, `ListHarnesses` (`resources.ARN` chứa **harness ARN**).
- **Data events (Data plane):** `InvokeAgentRuntime`, `InvokeAgentRuntimeCommand`, `InvokeAgentRuntimeCommandShell` (`resources.ARN` chứa **runtime ARN**).

## 3. Cấu trúc chi phí (Understand Harness Costs)
Không thu phí riêng cho Harness — bạn trả phí theo mức tiêu thụ của từng dịch vụ nền tảng bên dưới:
- **AgentCore Runtime:** Tính theo giây sử dụng thực tế cho CPU và peak memory từ lúc microVM khởi động đến khi kết thúc. **Không tính phí CPU trong lúc chờ I/O** của model hoặc tool (nếu không có tiến trình nền dùng CPU), nhưng **vẫn tính phí Memory** khi session còn sống.
  - Công thức: `CPU cost = consumed vCPU-seconds / 3,600 * vCPU-hour rate`; `Memory cost = sum of peak GB per second / 3,600 * GB-hour rate`.
  - Giảm `idleRuntimeSessionTimeout` giúp giảm chi phí memory khi nhàn rỗi, nhưng đánh đổi bằng tần suất cold start cao hơn.
- **Model Inference:** Tính theo input + output tokens (input gồm system prompt, lịch sử hội thoại, memory truy xuất, skill instructions, và định nghĩa các tool được phép dù có gọi hay không).
- **AgentCore Memory:** Tính phí trên STM events mới, LTM records lưu trữ và LTM retrieval requests (Managed Memory bật mặc định).
- **Browser, Code Interpreter, Gateway, Web Search, Web Answer, CloudWatch, ECR/S3/EFS/Network:** Tính phí riêng theo mức dùng từng dịch vụ.
- **Đo lường chi phí:** Đọc sự kiện `metadata` trong invocation stream để lấy model token usage; dùng AWS Cost Explorer / CUR với cost allocation tags.

## 4. Kiểm soát chi phí bằng Hard Limits & Lifecycle
Thiết lập giới hạn cứng để tránh runaway agent đốt tài nguyên:

| Tham số | Ý nghĩa | Mặc định | Khoảng hợp lệ / Ghi chú |
| --- | --- | --- | --- |
| `maxIterations` | Số vòng lặp suy luận/hành động tối đa mỗi lần gọi | `75` | Ghi đè được theo từng lần gọi qua `invoke_harness`. |
| `timeoutSeconds` | Wall-clock timeout cho một lần gọi (invocation) | `3600` (1 giờ) | Ghi đè được qua `invoke_harness`. |
| `maxTokens` | Ngân sách token tối đa mỗi lần gọi | `N/A` (không đặt) | Ghi đè được theo từng lần gọi qua `invoke_harness`. |
| `idleRuntimeSessionTimeout` | Thời gian microVM rảnh (idle) giữ ấm trước khi tắt | `900` (15 phút) | **60 – 28,800 giây**; bắt buộc `<= maxLifetime`. |
| `maxLifetime` | Tuổi thọ tối đa của một microVM session | `28800` (8 giờ) | **60 – 28,800 giây**. |

## 5. Quản lý Tags cho Cost Allocation
- AgentCore **chỉ sao chép tags tại thời điểm tạo (`CreateHarness`)** xuống managed Runtime, `DEFAULT` Runtime endpoint và managed Memory (bỏ qua các tag bắt đầu bằng `aws:` như `aws:cloudformation:*`).
- Thay đổi tag sau này bằng `TagResource`/`UntagResource` hoặc `UpdateHarness` **không tự cập nhật xuống tài nguyên con đã tạo**. Custom harness endpoint (`CreateHarnessEndpoint`) chỉ nhận tags truyền trong chính request đó. Tài nguyên ngoài (Gateway, BYO Memory, S3, EFS) phải gắn tag độc lập.

> **Exam Tip (MLA-C02):**
> 1. Nếu log báo **`Failed to export span batch`**, nguyên nhân là chưa bật **CloudWatch Transaction Search**.
> 2. Để tránh runaway agent loop và giới hạn chi phí: đặt **`maxIterations` (default 75)**, **`maxTokens`**, **`timeoutSeconds` (default 3600s)**, và rút ngắn **`idleRuntimeSessionTimeout` (60–28,800s, default 900s)** để ngừng tính tiền RAM khi session rảnh.
> 3. Cost allocation tags phải truyền ngay lúc **`CreateHarness`** mới được copy xuống managed Runtime và managed Memory.
