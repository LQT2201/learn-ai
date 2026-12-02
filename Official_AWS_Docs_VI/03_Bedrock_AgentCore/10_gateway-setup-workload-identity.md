# Thiết lập Workload Identity cho AgentCore Gateway / Set up workload identity (Gateway)

- **Source URL:** https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/gateway-setup-workload-identity.html

---

## 1. Hai loại Workload Identity của Gateway
Mỗi AgentCore Gateway mang một trong hai loại workload identity để đại diện cho chính Gateway khi gọi tools và tài nguyên:

| Loại Identity | Cơ chế & Phạm vi sử dụng |
| --- | --- |
| **AgentCore Identity workload identity (Mặc định)** | AgentCore tự tạo và quản lý hoàn toàn; không cần tạo provider, template hay attestation policy trong IAM. |
| **IAM Agent and workload identity (Preview)** | Danh tính tùy chọn do IAM cấp dưới dạng SPIFFE ID (ví dụ `spiffe://111122223333.aws.internal/us-west-2/bedrock-agentcore/gateway/payments-tools/payments-tools-a1b2c3d4e5`). Khi bật, nó **thay thế** AgentCore Identity workload identity (nhưng **không thay thế** gateway service role — role quyết định *quyền được làm gì*, còn identity cho biết *gateway nào đang hành động*). |

### Khả năng bổ sung khi bật IAM Agent and workload identity cho Gateway
1. **Mang danh tính tới AWS Services:** Service role session của Gateway mang theo danh tính này khi gọi IAM-authorized targets, cho phép kiểm soát qua `aws:OriginIdentity/Subject` và `aws:OriginIdentity/Issuer` và ghi log trong CloudTrail.
2. **Xác thực tới targets không cần lưu secrets/credentials:** Gateway có thể xuất trình **JWT-SVID** (JSON Web Token SPIFFE Verifiable Identity Document) ngắn hạn tới các target loại MCP server, OpenAPI, AgentCore Runtime và HTTP passthrough.

> **Lưu ý giới hạn quan trọng:**
> - Chỉ bật được **tại thời điểm tạo Gateway** (`CreateGateway` với `workloadIdentityTemplateArn`). **Không thể bật thêm cho Gateway đã có và không thể tắt** sau khi đã bật (chỉ có thể đổi sang template khác bằng `UpdateGateway`).
> - Gateway chỉ hỗ trợ **JWT-SVIDs**, **không hỗ trợ X.509-SVIDs**.

## 2. Cấu hình Provider, Template và Attestation Policy
- **Workload Identity Provider:**
  - Đặt trust domain và JWKS (để target xác minh chữ ký JWT-SVID).
  - Để dùng JWT-SVID outbound authorization, provider **bắt buộc dùng scheme `SPIFFE`** (chọn lúc tạo và không thể đổi).
  - Hỗ trợ **Account-level provider** (`arn:aws:iam::111122223333:workload-identity-provider/name`) hoặc **Organization-level provider** (`arn:aws:iam::o-a1b2c3d4e5:workload-identity-provider/name`).
- **Workload Identity Template (AWS Definitions cho Gateway):**
  - Account-level: `gateway/account-provider-default:1` $\rightarrow$ `spiffe://<account-id>.aws.internal/<region>/bedrock-agentcore/gateway/<gateway-name>/<gateway-id>`
  - Organization-level: `gateway/org-provider-account-template-default:1` $\rightarrow$ `spiffe://<org-domain>/<account-id>/<region>/bedrock-agentcore/gateway/<gateway-name>/<gateway-id>`
  - Vì định danh chứa `<gateway-id>`, nếu xóa Gateway và tạo lại cùng tên, Gateway mới nhận ID khác nên **không vô tình kế thừa quyền của Gateway cũ**. Muốn cấp quyền cho mọi lần tái tạo theo tên, match theo prefix `<gateway-name>/*`.
- **Attestation Policy:** Cho phép `bedrock-agentcore.amazonaws.com` gọi `sts:IssueWorkloadIdentityContext` (có thể giới hạn thêm bằng `aws:SourceAccount` hoặc `aws:WorkloadAttestation/aws/bedrock-agentcore/GatewayId`). Nếu thiếu quyền attestation hoặc template/provider không tồn tại, các lệnh gọi tới targets (dùng gateway service role, AgentCore Identity, hoặc CMK AWS KMS) sẽ thất bại với lỗi access denied.

## 3. Quyền IAM cần thiết (Permissions)
- Người tạo/cập nhật Gateway: cần `iam:PassWorkloadIdentityTemplate` trên template với condition `iam:PassedToService = bedrock-agentcore.amazonaws.com`.
- Trust policy của Gateway service role: giữ nguyên không cần sửa.
- Để Gateway xác thực tới target bằng **JWT-SVID**: Gateway service role cần quyền **`sts:GetWebIdentityToken`**.

> **Exam Tip (MLA-C02):** Để Gateway xác thực tới backend MCP/OpenAPI/Runtime bằng **JWT-SVID** mà không cần lưu static secrets/API keys: (1) Bật IAM Agent & workload identity **ngay khi `CreateGateway`**, (2) Provider phải dùng scheme **`SPIFFE`**, và (3) Gateway service role phải có quyền **`sts:GetWebIdentityToken`**.
