# Ví dụ chính sách Cedar cho AgentCore Memory / Policy examples for Memory

- **Source URL:** https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/memory-gateway-fgac-policy-examples.html

---

## 1. Tổng quan triển khai Cedar FGAC cho Memory
Khi đặt AgentCore Gateway (với `agentcore-memory` connector) phía trước AgentCore Memory, bạn thêm từng Cedar policy vào policy engine của Gateway bằng API **`CreatePolicy`** (truyền câu lệnh Cedar vào trường `definition`).
- **Cấu trúc thực thể trong Cedar:**
  - `principal`: Ví dụ `AgentCore::OAuthUser` (mang các JWT claims được ánh xạ thành principal tags như `sub`, `namespace`).
  - `action`: `AgentCore::Action::"<target-name>___<HTTP_METHOD>:<path>"`
  - `resource`: `AgentCore::Gateway::"<gw-arn>"`
  - `context.input`: Chứa path parameters và body fields của Memory request (như `actorId`, `namespacePath`).

## 2. Ba mẫu chính sách Cedar cốt lõi (Core Cedar Patterns)

### Mẫu 1: Per-user Isolation (`actorId` phải khớp JWT `sub`)
Cho phép người dùng OAuth truy cập phiên chỉ khi `actorId` trong request bằng đúng claim `sub` trong JWT:
```cedar
permit(
  principal is AgentCore::OAuthUser,
  action == AgentCore::Action::"<target-name>___POST:/memories/{memoryId}/actor/{actorId}/sessions/{sessionId}",
  resource == AgentCore::Gateway::"<gw-arn>"
) when {
  principal.hasTag("sub") &&
  context has input && context.input has actorId &&
  context.input.actorId == principal.getTag("sub")
};
```

### Mẫu 2: Namespace Isolation (`namespacePath` khớp claim của caller)
Giới hạn caller chỉ truy xuất bản ghi thuộc đúng `namespacePath` của họ.
- **Lưu ý cú pháp Cedar cực kỳ quan trọng:**
  - Cedar **không hỗ trợ nối chuỗi (string concatenation)** — toán tử `+` chỉ dùng cho số nguyên (`integer`).
  - Mẫu wildcard `like` bắt buộc phải là **string literal** (chuỗi hằng).
  - Do đó, không thể ghép `("/actors/" + principal.getTag("sub") + "/")` ngay trong Cedar policy. **Giải pháp:** Cấu hình Identity Provider (IdP) phát hành sẵn một JWT claim chứa đầy đủ đường dẫn namespace (ví dụ `namespace = "/actors/<sub>/"`), ánh xạ thành principal tag rồi so sánh trực tiếp `context.input.namespacePath == principal.getTag("namespace")`.

### Mẫu 3: Action Scoping (Chỉ cho phép một tập thao tác cố định)
Cấp quyền theo danh sách hành động cho phép bằng toán tử `action in [...]`:
- **Lưu ý:** **Không hỗ trợ wildcard trong `action` ID** (`action-id wildcards are not supported`), phải liệt kê tường minh các action trong mảng `[...]`.

## 3. Bảo vệ đầu cuối (End-to-end Enforcement)
Để đảm bảo Memory không bị truy cập vòng qua Gateway (direct data-plane calls), phải kết hợp với **Memory resource-based policy** chặn truy cập trực tiếp (chỉ cho phép qua `aws:SourceArn` của Gateway).

> **Exam Tip (MLA-C02):** Hai bẫy kỹ thuật Cedar hay gặp:
> 1. Cedar **không hỗ trợ nối chuỗi bằng `+`** và **`like` không nhận biến động** $\rightarrow$ Nếu cần khớp `namespacePath` theo user, IdP phải phát hành sẵn full namespace string trong JWT claim.
> 2. Cedar **không hỗ trợ wildcard trong `action` ID** $\rightarrow$ Phải gom nhóm tường minh bằng `action in [...]`.
