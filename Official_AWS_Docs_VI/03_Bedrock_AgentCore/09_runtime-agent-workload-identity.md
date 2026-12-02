# Danh tính Agent và Workload cho AgentCore Runtime (Preview) / Agent and workload identity for AgentCore Runtime (preview)

- **Source URL:** https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/runtime-agent-workload-identity.html

---

## 1. Bài toán & Tổng quan (Preview)
Mặc định, mọi AgentCore Runtime dùng chung một IAM execution role sẽ trông giống hệt nhau với các dịch vụ AWS. Với tính năng **Agent and workload identity** (thuộc *IAM for agents*, đang ở trạng thái **Preview**), bạn gắn một **workload identity template** (`workloadIdentityTemplateArn`) khi tạo Runtime để mỗi agent mang một **danh tính SPIFFE** riêng biệt khi gọi AWS services:
- Chủ tài nguyên (như S3 bucket) có thể cho phép hoặc từ chối **từng agent cụ thể** dù dùng chung execution role.
- **AWS CloudTrail** ghi nhận danh tính agent trong `userIdentity.onBehalfOf` của sự kiện `sts:AssumeRole` để truy vết chính xác phiên nào gọi tài nguyên nào.

### So sánh AgentCore Identity vs. IAM for agents

| Tiêu chí | AgentCore Identity | IAM for agents (Agent & workload identity) |
| --- | --- | --- |
| **Mục đích** | Truy cập dịch vụ **bên ngoài AWS** (OAuth 2.0 tokens, API keys, payment tokens). | Định danh agent khi gọi **các dịch vụ AWS**. |
| **Cách khởi tạo** | AgentCore Runtime tự động tạo nếu Runtime không dùng template. | IAM cấp từ **workload identity template** gắn trên Runtime. |
| **Nơi sử dụng** | Workload access tokens và credential providers của AgentCore Identity. | IAM/resource policies (`aws:OriginIdentity/Subject`, `aws:OriginIdentity/Issuer`) và CloudTrail (`onBehalfOf`). |

> Lưu ý: Khi bật template, Runtime không tạo AgentCore Identity workload identity nữa (`GetAgentRuntime` không trả về `workloadIdentityDetails`), nhưng agent vẫn lấy được workload access token/OAuth2/API key bình thường **miễn là dùng AgentCore SDK mới nhất** (SDK cũ sẽ bị `AccessDeniedException` 403).

## 2. Cơ chế hoạt động (How it works)
1. Khi Runtime có template được gọi, AgentCore chứng thực (attest) Runtime với **AWS STS**, nhận về **signed context** chứa danh tính agent (chỉ dùng được với execution role của agent đó).
2. Trong code agent, bạn **bắt buộc import `bedrock_agentcore` trước khi tạo bất kỳ `boto3` client nào**. AgentCore SDK gọi AgentCore Identity kèm signed context để lấy execution role credentials có gắn danh tính và tự động refresh credentials (subprocess như AWS CLI cũng nhận qua `AWS_CONTAINER_CREDENTIALS_FULL_URI`).
3. Các AWS calls gửi đi mang danh tính này, cho phép resource policies kiểm tra qua 2 condition keys:
   - `aws:OriginIdentity/Subject` (định danh SPIFFE, ví dụ `spiffe://111122223333.aws.internal/us-east-1/bedrock-agentcore/runtime/agentA/agentA-a1b2c3d4e5`)
   - `aws:OriginIdentity/Issuer` (ARN của workload identity provider)

## 3. Yêu cầu tiên quyết & Thành phần cấu hình
- **Điều kiện nền tảng:** Chỉ hỗ trợ trên Runtime dùng **Platform Version V2** hoặc compute type **Instances** (không thể hạ về V1 nếu đã gắn template). Cần AWS CLI/SDK phát hành từ **01/12/2026** trở đi và bản AgentCore SDK mới nhất.
- **Provider (Nhà cung cấp danh tính):**
  - **Account-level provider:** Trust domain `<account-id>.aws.internal` (tên `default` nếu dùng Auto create trên console).
  - **Organization-level provider:** Tạo ở management/delegated admin account để thống nhất một trust domain (vd `corp.example.com`) cho toàn AWS Organizations.
- **Template & Attestation Policy:**
  - Dùng AWS-managed definitions (`runtime/account-provider-default:1`, `runtime/account-provider-session:1`, `runtime/org-provider-account-template-default:1`, `runtime/org-provider-account-template-session:1`) hoặc tự viết path pattern với các attestation keys (`RuntimeName`, `RuntimeId`, `RuntimeVersion`, `RuntimeSessionId`).
  - **Attestation policy** phải cho phép service principal `bedrock-agentcore.amazonaws.com` gọi `sts:IssueWorkloadIdentityContext` (thường kèm điều kiện `aws:SourceAccount`).
  - **Quyền tạo/gắn Runtime:** Người tạo/cập nhật Runtime cần `iam:PassWorkloadIdentityTemplate` kèm điều kiện `iam:PassedToService = bedrock-agentcore.amazonaws.com`. Không cần sửa execution role hiện tại.
- **Thay đổi/Thu hồi:**
  - `UpdateAgentRuntime` đổi được giữa các template, nhưng **không thể thêm mới hoặc gỡ bỏ hoàn toàn template** sau khi đã tạo (phải tạo Runtime mới).
  - Để **ngắt quyền khẩn cấp (Stop identity):** Xóa template $\rightarrow$ mọi lần gọi mới và gọi vào session hiện có đều lỗi `AccessDeniedException (403)`; kết hợp revoke active sessions của execution role để cắt ngay credential đang giữ.

## 4. Thực hành bảo mật & Giới hạn Preview (Quan trọng cho thi cử)
- **Luôn ghép cả `Allow` và `Deny` trong Resource Policy:**
  - Định danh chỉ duy nhất trong phạm vi provider $\rightarrow$ luôn khớp đồng thời **cả `aws:OriginIdentity/Subject` và `aws:OriginIdentity/Issuer`**.
  - **Cảnh báo Preview:** Trong bản preview, agent vẫn có sẵn credential gốc của execution role (không mang identity). Do đó, một lệnh `Allow` đơn thuần hoặc `Deny` chỉ nêu tên agent sẽ **không chặn được** lời gọi dùng credential gốc. Phải viết thêm statement `Deny` với `StringNotLike` trên `aws:OriginIdentity/Subject` và `StringNotEquals` trên `aws:OriginIdentity/Issuer` để chặn mọi lời gọi thiếu hoặc sai danh tính.
- **Không dùng per-session identity làm ranh giới bảo mật (security boundary):** Vì caller có thể tự truyền `runtimeSessionId` (qua header `X-Amzn-Bedrock-AgentCore-Runtime-Session-Id`).
- **Giới hạn độ dài 256 ký tự của AWS STS:** Toàn bộ chuỗi SPIFFE ID không được vượt quá **256 ký tự** (nếu vượt trả về `ValidationException` 400).
- **Trì hoãn lan truyền (Propagation) & Lỗi thường gặp:** `CreateAgentRuntime` không kiểm tra template có tồn tại hay không (nếu thiếu sẽ lỗi 403 lúc invoke). Sau khi tạo template/attestation policy mới, cần vài phút để lan truyền.

> **Exam Tip (MLA-C02):**
> 1. Để phân biệt nhiều agent dùng chung 1 IAM execution role khi gọi S3/DynamoDB và truy vết trên CloudTrail (`userIdentity.onBehalfOf`), dùng **IAM Agent and workload identity** kết hợp condition keys **`aws:OriginIdentity/Subject`** + **`aws:OriginIdentity/Issuer`**.
> 2. Trong code Python, **bắt buộc `import bedrock_agentcore` trước khi khởi tạo `boto3.client(...)`**.
> 3. Không dùng `*-session` identity làm ranh giới bảo mật giữa các caller vì caller tự chọn `runtimeSessionId`.
