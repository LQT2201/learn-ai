# Kiểm soát tương tác Agent với AgentCore Policy / Policy in Amazon Bedrock AgentCore: Control Agent Interactions

- **Source URL:** https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/policy.html

---

## 1. Tổng quan AgentCore Policy
**Policy in Amazon Bedrock AgentCore** cho phép thiết lập ranh giới bảo mật tất định (**deterministic security boundary**) nằm **ngoài mã nguồn agent** để kiểm soát mọi tương tác giữa AI agent và tools:
- Nhà phát triển tạo **Policy Engines**, lưu các chính sách trong đó và gắn Policy Engine vào **AgentCore Gateway**.
- Gateway **chặn và đánh giá mọi yêu cầu gọi tool (tool call)** trước khi cho phép thực thi, giúp loại bỏ nguy cơ agent diễn giải sai business rules hoặc bị thao túng (prompt injection) để vượt quyền.

## 2. Ngôn ngữ viết Policy & Công cụ xác minh
1. **Cedar:** Ngôn ngữ mã nguồn mở của AWS cho phân quyền chi tiết (fine-grained authorization) dựa trên principal, action, resource và input parameters.
2. **Natural Language Authoring (Viết bằng ngôn ngữ tự nhiên):** Mô tả quy tắc bằng tiếng Anh; hệ thống diễn giải ý định, sinh chính sách Cedar ứng viên, kiểm tra hợp lệ theo **tool schema**, và dùng **automated reasoning** (suy luận tự động) để phát hiện trước các lỗi:
   - Chính sách quá rộng (**overly permissive**)
   - Chính sách quá chặt (**overly restrictive**)
   - Điều kiện không bao giờ thỏa mãn (**unsatisfiable conditions**)
3. **Dogwood:** Ngôn ngữ chính sách mã nguồn mở (tương thích Cedar), cho phép kết hợp 3 loại điều kiện trong cùng một mô hình `permit` / `forbid`:
   - **Input-based rules:** Dựa trên principal, tool, resource và input parameters của request hiện tại.
   - **Temporal conditions (Session-aware):** Dựa trên **lịch sử hành động trước đó trong cùng phiên** (ví dụ: yêu cầu có bước phê duyệt trước khi chuyển tiền, chặn action sau khi đã chạy N lần, hoặc giữ tổng chi tiêu tích lũy dưới một ngân sách).
   - **Information provider signals (như Guardrails):** Lấy tín hiệu đánh giá tại thời điểm chạy (như điểm an toàn nội dung hoặc điểm tấn công prompt — content-safety / prompt-attack score) để quyết định cho phép hay chặn.

## 3. Lợi ích & Tính năng chính (Key Benefits & Features)
- **Deterministic Enforcement ngoài Agent Code:** Kiểm soát nhất quán tại ranh giới Gateway bất kể agent dùng framework hay LLM nào.
- **Fine-grained Access Control:** Kiểm soát theo user identity và tham số đầu vào của tool.
- **CloudWatch Monitoring & Audit Logging:** Mọi quyết định cho phép/từ chối được ghi nhận qua CloudWatch Metrics & Logs phục vụ kiểm toán (compliance) và gỡ lỗi.
- **Infrastructure Integration:** Tích hợp với VPC security groups và hạ tầng bảo mật AWS.

> **Exam Tip (MLA-C02):**
> - **AgentCore Policy** hoạt động **tại tầng AgentCore Gateway** (chặn trước khi tool thực thi), áp dụng **deterministic authorization** bằng **Cedar**, **Dogwood**, hoặc **Natural Language** (có automated reasoning kiểm tra quá rộng/quá chặt/vô nghiệm).
> - Khi cần quy tắc **theo chuỗi hành động trong phiên** (như "phải duyệt trước khi chuyển tiền" hoặc "giới hạn số lần/ngân sách trong phiên"), dùng **Temporal Policies (Dogwood)**.
