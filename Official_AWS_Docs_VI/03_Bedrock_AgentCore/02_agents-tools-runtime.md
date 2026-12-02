# Lưu trữ Agent và Tool với Amazon Bedrock AgentCore Runtime / Host agent or tools with Amazon Bedrock AgentCore Runtime

- **Source URL:** https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/agents-tools-runtime.html

---

## 1. Tổng quan AgentCore Runtime
**Amazon Bedrock AgentCore Runtime** là môi trường hosting **serverless**, bảo mật và chuyên dụng để triển khai và mở rộng (scale) AI agents hoặc tools (MCP/A2A/AG-UI servers) từ mã cục bộ thành dịch vụ cloud-native chỉ với vài dòng code.

## 2. Các năng lực và lợi ích cốt lõi (Key Capabilities)
- **Framework & Model Agnostic:** Hoạt động với LangGraph, Strands, CrewAI hoặc custom code không dùng framework; hỗ trợ mọi LLM (Amazon Bedrock, Anthropic Claude, Google Gemini, OpenAI).
- **Protocol Support (Hỗ trợ giao thức):**
  - **HTTP:** REST API chuẩn cho request/response và streaming.
  - **MCP (Model Context Protocol):** Triển khai MCP servers (kể cả stateful MCP server features).
  - **A2A (Agent-to-Agent):** Giao tiếp và khám phá giữa nhiều agent.
  - **AG-UI:** Triển khai AG-UI servers cho giao diện tương tác agent.
- **True Session Isolation (Cô lập phiên tuyệt đối):**
  - Mỗi phiên người dùng chạy trong một **dedicated microVM** với CPU, bộ nhớ (memory) và filesystem tách biệt hoàn toàn.
  - Ngăn chặn rò rỉ dữ liệu xuyên phiên (**cross-session data contamination**).
  - Khi kết thúc phiên, toàn bộ microVM bị hủy và bộ nhớ được làm sạch (**sanitized**), đảm bảo bảo mật tất định (deterministic security) ngay cả với tiến trình AI phi tất định.
- **Lựa chọn loại Compute (Compute Type Choice):**
  1. **microVMs:** Serverless, quản lý toàn phần, khởi động tức thì, scale theo nhu cầu, trả tiền theo mức sử dụng. Thời gian chạy tối đa **8 giờ (8 hours)**.
  2. **Instances:** Chạy agent trên hạ tầng Amazon EC2 do AWS quản lý trong tài khoản của bạn (thông qua capacity providers). Hỗ trợ phiên bền vững nhiều ngày lên tới **14 ngày (14 days)**, workload tăng tốc **GPU**, nhiều agent cộng tác trên cùng instance, và **nested virtualization** (chạy VM bên trong agent).
- **Persistent Filesystems:** Hỗ trợ lưu trạng thái filesystem (file, package đã cài, build artifacts) qua các chu kỳ dừng/tiếp tục phiên (session stop/resume) mà không cần tích hợp lưu trữ ngoài thủ công.
- **Consumption-based Pricing Model (Tính phí theo tiêu thụ):**
  - Cấp phát tài nguyên động (không cần right-sizing trước).
  - **CPU billing gắn với xử lý chủ động (active processing):** Thường **không tính phí CPU trong thời gian chờ I/O** (khi agent đang đợi LLM phản hồi), trong khi vẫn duy trì trạng thái session.
- **Built-in Authentication (Inbound & Outbound Auth):** Tích hợp **AgentCore Identity** cho Inbound Auth (IAM SigV4 hoặc OAuth 2.0 với Okta, Microsoft Entra ID, Amazon Cognito) và Outbound Auth (ủy quyền thay mặt người dùng hoặc tự chủ qua OAuth / API keys tới Slack, Zoom, GitHub).
- **Agent-specific Observability:** Tracing tích hợp sẵn ghi nhận các bước suy luận (reasoning steps), lời gọi tool và tương tác model.
- **Enhanced Payload & Bidirectional Streaming:**
  - Hỗ trợ payload lên tới **100 MB** cho đa phương thức (text, images, audio, video) và dữ liệu lớn.
  - Hỗ trợ cả HTTP streaming và kết nối **WebSocket** bền vững cho **bidirectional streaming** (truyền dữ liệu hai chiều thời gian thực).
- **Platform Version V2 (Ghi chú quan trọng):**
  - Phiên bản nền tảng **V2** khởi tạo agent từ **snapshot**, giúp cold start nhanh và đồng nhất bất kể concurrency hay kích thước container image, đồng thời giảm chi phí cho agent chạy thường xuyên hoặc có tải đột biến (bursty).

> **Exam Tip (MLA-C02):** Phân biệt 2 chế độ compute của Runtime: **microVMs** (serverless, cô lập tuyệt đối từng session, tối đa **8 giờ**, miễn phí CPU khi chờ I/O) vs. **Instances** (EC2-managed trong account, tối đa **14 ngày**, hỗ trợ **GPU** và nhiều agent dùng chung). Payload tối đa của Runtime là **100 MB**.
