# Truy cập AgentCore Memory thông qua Gateway / Access AgentCore Memory through a gateway

- **Source URL:** https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/memory-gateway-connector.html

---

## 1. Vấn đề của việc gọi trực tiếp Memory Data Plane
- Mặc định, ứng dụng gọi trực tiếp Memory data plane bằng **AWS SigV4** và kiểm soát bằng IAM policies.
- Khi backend gọi Memory cho nhiều end users, Memory chỉ thấy **IAM role của backend** chứ không xác minh được danh tính từng end user — buộc code ứng dụng phải tự gắn đúng `actorId` và `namespace` để tránh rò rỉ dữ liệu.
- **Giải pháp hạ tầng:** Đặt **AgentCore Gateway** (dùng `agentcore-memory` connector) phía trước Memory để chuyển việc xác thực và cô lập xuống tầng hạ tầng, mang lại 2 tính năng mới:
  1. **OAuth authentication (JWT)** cho end users (không cần cấp AWS credentials cho người dùng cuối).
  2. **Fine-grained access control (FGAC)** bằng chính sách **Cedar** (giới hạn caller chỉ truy cập `actorId`, `namespace`, hoặc tập thao tác Memory của riêng mình).

> **Giới hạn quan trọng:** FGAC **không hỗ trợ** các thao tác hàng loạt (batch operations): `BatchCreateMemoryRecords`, `BatchUpdateMemoryRecords`, và `BatchDeleteMemoryRecords` vì một request mang nhiều bản ghi nên policy engine không thể đánh giá từng bản ghi riêng lẻ.

## 2. AgentCore Memory Connector (`agentcore-memory`)
Là **managed gateway connector** (built-in target type) nối một gateway target thẳng tới Memory data plane mà không cần tự viết API schema hay endpoint wiring:
- **Tham số cung cấp:** `connector id = agentcore-memory` và `memoryId`.
- **Các Memory operations được ánh xạ thành Cedar actions:** `ListEvents`, `CreateEvent`, `GetEvent`, `DeleteEvent`, `ListSessions`, `ListActors`, `RetrieveMemoryRecords`, `ListMemoryRecords`, `GetMemoryRecord`, `DeleteMemoryRecord`, `ListMemoryExtractionJobs`, `StartMemoryExtractionJob`.

## 3. Luồng xử lý Request qua Gateway (4 bước)
1. **Inbound authentication:** Xác thực caller theo inbound authorizer (`CUSTOM_JWT`, `AWS_IAM`, `AUTHENTICATE_ONLY`, hoặc `NONE`).
2. **Action resolution:** Ánh xạ HTTP method/path sang Cedar action của Memory và trích xuất path parameters/body fields vào `context.input`.
3. **Policy evaluation:** Nếu có policy engine, đánh giá theo cơ chế **deny-by-default**.
4. **Outbound authentication:** Nếu hợp lệ, chuyển tiếp tới Memory data plane theo outbound credential mode của target.

## 4. Ma trận kết hợp Inbound Authorizer & Outbound Credential Mode

| Inbound Authorizer | Mô tả | `GATEWAY_IAM_ROLE` (dùng role của Gateway) | `CALLER_IAM_CREDENTIALS` (chuyển tiếp danh tính IAM của caller) |
| --- | --- | --- | --- |
| `CUSTOM_JWT` | OAuth/JWT — **đường chính cho FGAC** với end users | **Supported** | **Rejected** (bị từ chối khi tạo target) |
| `AWS_IAM` | SigV4 — backend IAM principals / central Cedar | **Supported** | **Supported** |
| `AUTHENTICATE_ONLY` | Request đã ký hợp lệ nhưng không truyền danh tính định kiểu vào policy | **Supported** | **Supported** |
| `NONE` | Không xác thực (chỉ dùng cho dev/test) | **Supported** | **Rejected** |

## 5. Ảnh hưởng của Outbound Mode tới Access Control & Resource Policy
- **Luôn có `aws:SourceArn`:** Trong cả 2 outbound modes, Gateway đều gắn condition key `aws:SourceArn` = Gateway ARN. Do đó Memory resource-based policy có thể dùng `aws:SourceArn` để chặn truy cập trực tiếp (bắt buộc đi qua Gateway).
- **`CALLER_IAM_CREDENTIALS`:** Memory nhìn thấy IAM identity thực của caller $\rightarrow$ Các IAM identity-based/resource-based policy tham chiếu caller (như `Deny` trên `actorId`, `bedrock-agentcore:namespace`, `bedrock-agentcore:namespacePath`) **có hiệu lực**.
- **`GATEWAY_IAM_ROLE`:** Memory **chỉ thấy Gateway execution role** dùng chung cho mọi caller $\rightarrow$ Các IAM policy lọc theo từng caller **không có hiệu lực** ở tầng Memory. Bắt buộc phải thực thi cô lập theo caller bằng **Cedar policies (FGAC)** trên Gateway.

> **Exam Tip (MLA-C02):**
> - Muốn cho phép end user xác thực **OAuth/JWT** truy cập Memory và cô lập theo từng user: dùng **`CUSTOM_JWT` inbound + `GATEWAY_IAM_ROLE` outbound + Cedar FGAC policy** trên Gateway.
> - Lưu ý **3 batch APIs** (`BatchCreateMemoryRecords`, `BatchUpdateMemoryRecords`, `BatchDeleteMemoryRecords`) **không hỗ trợ FGAC**.
> - Khi dùng `GATEWAY_IAM_ROLE`, **không thể** dựa vào IAM policy ở Memory để chặn theo `actorId` từng user — phải dùng Cedar trên Gateway.
