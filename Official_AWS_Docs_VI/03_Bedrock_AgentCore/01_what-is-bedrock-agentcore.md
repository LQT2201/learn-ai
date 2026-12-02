# Tổng quan Amazon Bedrock AgentCore / Overview - Amazon Bedrock AgentCore

- **Source URL:** https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/what-is-bedrock-agentcore.html

---

## 1. Amazon Bedrock AgentCore là gì?
Amazon Bedrock AgentCore là **agentic platform** (nền tảng tác tử AI) được quản lý toàn phần (fully managed) giúp xây dựng, triển khai (deploy) và vận hành AI agents an toàn ở quy mô lớn (at scale) mà không cần quản lý hạ tầng.
- **Framework-agnostic (Không phụ thuộc framework):** Tương thích với mọi open-source framework như CrewAI, LangGraph, LlamaIndex, Strands Agents, Google ADK, OpenAI Agents SDK hoặc custom framework.
- **Model-agnostic (Linh hoạt mô hình):** Hỗ trợ mọi foundation model (FM) trong và ngoài Amazon Bedrock (Anthropic Claude, Amazon Nova, Meta Llama, Mistral, OpenAI, Google Gemini).
- **Modular design (Thiết kế mô-đun):** Các dịch vụ có thể hoạt động kết hợp hoặc độc lập.

## 2. Các dịch vụ cốt lõi (Core Services)

| Dịch vụ | Chức năng chính | Tích hợp nổi bật |
| --- | --- | --- |
| **Harness** | **Managed agent loop** (vòng lặp agent được quản lý): định nghĩa và gọi agent qua 1 API call (model, system prompt, tools inline). Mỗi session chạy trong isolated microVM có filesystem và shell access; hỗ trợ custom container image. | Bedrock, OpenAI, Gemini, OpenAI-compatible; Memory, Gateway, Browser, Code Interpreter, Observability, remote MCP servers. |
| **Runtime** | Môi trường serverless, bảo mật để host & scale agent/tool động; cold start nhanh, hỗ trợ tác vụ bất đồng bộ dài hạn, true session isolation, built-in identity, multi-modal & multi-agent. | CrewAI, LangGraph, LlamaIndex, Strands, Google ADK, OpenAI Agents SDK; giao thức **MCP**, **A2A**, **AG-UI**. |
| **Memory** | Cung cấp ngữ cảnh cho agent: **Short-term memory** (bộ nhớ ngắn hạn đa lượt trong session) và **Long-term memory** (bộ nhớ dài hạn xuyên suốt nhiều session, chia sẻ giữa các agent). | LangGraph, LangChain, Strands, LlamaIndex. |
| **Gateway** | Chuyển đổi API, AWS Lambda, và dịch vụ hiện có thành **MCP-compatible tools**; kết nối tới MCP servers có sẵn qua Gateway endpoint; hỗ trợ passthrough A2A và định tuyến inference. | OpenAPI, Smithy, Lambda, MCP tools; tích hợp sẵn Salesforce, Zoom, Jira, Slack, Asana, Zendesk. |
| **Identity** | Quản lý danh tính, xác thực & phân quyền cho agent tương thích IdP hiện có (không cần migrate user). Lưu trữ credentials cho cả **Payments** (ví và payment service provider). | Amazon Cognito, Okta, Microsoft Entra ID, Auth0; Coinbase CDP, Stripe, PayPal, Amazon Pay. |
| **Code Interpreter** | **Isolated sandbox environment** (môi trường hộp cát cô lập) để agent viết và chạy code an toàn nhằm tính toán chính xác và phân tích dữ liệu. | Python, JavaScript, TypeScript. |
| **Browser** | **Cloud-based browser runtime** an toàn để agent tương tác ứng dụng web, điền form, điều hướng và trích xuất dữ liệu. | Mọi FM; Playwright, BrowserUse. |
| **Observability** | Theo dõi (trace), gỡ lỗi (debug) và giám sát hiệu năng production theo chuẩn **OpenTelemetry (OTEL)**; kiểm toán các bước suy luận và đầu ra trung gian. | CloudWatch và mọi hệ thống giám sát chuẩn OTEL. |
| **Payments** | Cho phép agent thực hiện & nhận thanh toán vi mô qua giao thức **x402** và **Machine Payments Protocol (MPP)**, có spending limits, buyer approval. | Ví nhúng Coinbase CDP, Privy, AWS Billing; nhận thanh toán qua Amazon Pay, Stripe, PayPal; tích hợp Gateway, Strands, Identity, CloudWatch. |
| **Evaluations** | Đánh giá tự động, nhất quán bằng **LLM-as-a-Judge** trên sessions, traces, spans trước và sau triển khai. | Strands, LangGraph; OpenTelemetry / OpenInference; tích hợp CloudWatch Observability. |
| **Optimization** | Cải thiện liên tục dùng AI recommendations, versioned config bundles và **A/B testing** (traffic splitting qua Gateway) cho system prompt & tool descriptions dựa trên traces. | Xây dựng trên Evaluations và Observability (OTEL) + Gateway. |
| **Policy** | Kiểm soát tất định (**deterministic control**) qua Policy Engine gắn với Gateway, chặn và đánh giá mọi tool call trước khi thực thi. Viết bằng ngôn ngữ tự nhiên, **Cedar** hoặc **Dogwood**. | Tích hợp trực tiếp AgentCore Gateway. |
| **Registry** | Danh mục tập trung (**centralized catalog**) để khám phá, phê duyệt và quản trị MCP servers, Agents, Skills, Custom Resources với hybrid semantic & keyword search. | Tài nguyên triển khai trên AWS, On-Premises hoặc Multi-cloud. |

## 3. Mô hình sử dụng & Chi phí (Use Cases & Pricing)
- **3 nhóm ứng dụng chính:**
  1. **Agents:** Agent tự chủ cho CSKH, tự động hóa quy trình, phân tích dữ liệu, hỗ trợ lập trình với serverless session isolation và persistent memory.
  2. **Tools & MCP Servers:** Bọc Lambda hoặc OpenAPI specs sau Gateway để tạo công cụ chuẩn MCP mà không phải viết lại backend.
  3. **Agent Platforms:** Cung cấp "paved path" nội bộ với approved tools, shared memory, xác thực và tuân thủ tập trung.
- **Pricing:** Mô hình **consumption-based pricing** (trả tiền theo mức tiêu thụ thực tế), không cam kết trả trước (no upfront commitments) hay phí tối thiểu (no minimum fees).

> **Exam Tip (MLA-C02):** AgentCore là nền tảng **modular & framework-agnostic**. Nhớ rõ ranh giới từng dịch vụ: **Runtime** (host & cô lập microVM/Instances), **Gateway** (chuẩn hóa API/Lambda thành MCP & kiểm soát ingress/egress), **Policy** (chặn trước tool call bằng Cedar/Dogwood), **Memory** (lưu ngữ cảnh STM/LTM), **Evaluations** (chấm điểm LLM-as-a-Judge), **Observability** (OTEL + CloudWatch).
