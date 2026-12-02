# Amazon Bedrock AgentCore Gateway: AI Gateway bảo mật cho Agents, Tools và Models / Amazon Bedrock AgentCore Gateway

- **Source URL:** https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/gateway.html

---

## 1. Tổng quan AgentCore Gateway
**Amazon Bedrock AgentCore Gateway** là AI gateway được quản lý toàn phần (fully managed, serverless), đóng vai trò điểm truy cập bảo mật duy nhất (**single, secure entry point**) cho mọi lưu lượng agentic:
- Kết nối agent tới **Tools**, tới **các Agent khác (A2A)**, và tới **LLMs**.
- **Chuyển đổi tài nguyên thành công cụ chuẩn MCP:** Chuyển đổi APIs, AWS Lambda functions và dịch vụ hiện có thành **Model Context Protocol (MCP)-compatible tools** thông qua các định dạng đầu vào **OpenAPI**, **Smithy**, và **Lambda**.
- **Passthrough Targets & Model Routing:** Chuyển tiếp lưu lượng tới các agent khác và HTTP services qua passthrough targets (bao gồm **Agent-to-Agent / A2A**), đồng thời định tuyến yêu cầu suy luận (inference requests) qua nhiều nhà cung cấp mô hình (model providers) bằng một endpoint thống nhất.
- **1-click Integrations:** Hỗ trợ tích hợp nhanh với các ứng dụng phổ biến như Salesforce, Slack, Jira, Asana, Zendesk.
- **Dual Authentication (Ingress & Egress):** Là giải pháp duy nhất cung cấp trọn vẹn cả **ingress authentication** (xác thực đầu vào cho agent/user) và **egress authentication** (quản lý credential đầu ra tới tools) trong một dịch vụ managed.

## 2. Lợi ích và Năng lực cốt lõi (Key Benefits & Capabilities)

| Năng lực (Capability) | Mô tả chi tiết |
| --- | --- |
| **Security Guard** | Quản lý xác thực OAuth đầu vào để đảm bảo chỉ user và agent hợp lệ mới truy cập được tools/resources. |
| **Translation** | Chuyển đổi yêu cầu chuẩn giao thức như **MCP** từ agent thành lời gọi API hoặc Lambda invocations mà không cần tự xử lý tương thích phiên bản giao thức. |
| **Composition** | Gom nhiều APIs, Lambda functions, tools, agents và model providers sau một endpoint thống nhất (bao gồm model-based routing cho inference traffic). |
| **Secure Credential Exchange** | Tự động xử lý OAuth flows, token refresh, lưu trữ an toàn và **credential injection** (tiêm thông tin xác thực) riêng cho từng tool phía sau. |
| **Semantic Tool Selection** | Tích hợp tìm kiếm ngữ nghĩa (**semantic search**) giúp agent lọc ra đúng tool phù hợp ngữ cảnh trong kho **hàng nghìn tools**, nhờ đó giảm kích thước prompt (prompt size) và giảm độ trễ (latency). |
| **Infrastructure Manager** | Hạ tầng serverless tự động scale theo nhu cầu, đi kèm observability và audit logging (CloudTrail) tích hợp sẵn. |

## 3. Tương thích Framework
Tương thích với CrewAI, LangGraph, LlamaIndex, Strands Agents và mọi mô hình LLM.

> **Exam Tip (MLA-C02):** Nhớ 3 vai trò nổi bật của **AgentCore Gateway**:
> 1. Biến **OpenAPI / Smithy / Lambda** thành **MCP tools** và proxy **A2A / LLM routing** sau 1 endpoint.
> 2. Quản lý đồng thời **Inbound Auth** (xác thực caller) và **Outbound Auth / Credential Exchange** (OAuth, token refresh tới SaaS/API).
> 3. **Semantic Tool Selection** giải quyết giới hạn context window khi agent phải làm việc với hàng nghìn tools.
