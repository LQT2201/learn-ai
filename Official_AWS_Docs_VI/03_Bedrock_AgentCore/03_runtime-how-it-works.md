# Kiến trúc microVMs và Cơ chế hoạt động của AgentCore Runtime / microVMs - Amazon Bedrock AgentCore

- **Source URL:** https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/runtime-how-it-works.html

---

## 1. Thành phần cốt lõi (Key Components)
1. **AgentCore Runtime:** Thành phần chứa mã nguồn agent/tool dạng container (ECR) hoặc direct code deployment (`.zip`). Mỗi Runtime có danh tính riêng và được quản lý phiên bản (versioned). Triển khai qua AgentCore CLI, AgentCore SDK (Python/TypeScript/Rust) hoặc AWS SDK (`bedrock-agentcore-control`).
2. **Versions (Phiên bản bất biến - Immutable Versions):**
   - Tạo Runtime lần đầu tự động sinh **Version 1 (V1)**.
   - Mỗi lần cập nhật cấu hình (container image, protocol, network settings) tạo ra một version mới bất biến, hỗ trợ lịch sử triển khai và rollback.
3. **Endpoints (Điểm truy cập):**
   - Mỗi endpoint có ARN riêng để gọi (`InvokeAgentRuntime` hoặc `InvokeAgentRuntimeWithWebSocketStream`) và trỏ tới một version cụ thể.
   - Endpoint **`DEFAULT`** tự động tạo khi gọi `CreateAgentRuntime` và tự động cập nhật trỏ vào version mới nhất khi update Runtime.
   - Có thể tạo custom endpoints (`CreateAgentRuntimeEndpoint`) cho các môi trường (`dev`, `test`, `prod`) và cập nhật không gián đoạn (zero-downtime).
   - **Trạng thái vòng đời Endpoint:** `CREATING`, `CREATE_FAILED`, `READY`, `UPDATING`, `UPDATE_FAILED`.
4. **Sessions (Phiên tương tác):**
   - Định danh bởi `runtimeSessionId` (do ứng dụng truyền vào hoặc Runtime tự sinh ở lần gọi đầu nếu bỏ trống).
   - Chạy trong một **dedicated microVM** (CPU, RAM, filesystem cô lập).
   - **Thời gian sống tối đa:** **8 giờ** tổng thời gian chạy; tự động chấm dứt nếu **không hoạt động 15 phút** (inactivity timeout mặc định) hoặc khi bị đánh dấu không khỏe mạnh (unhealthy).
   - **Trạng thái Session:** `Active` (đang xử lý/chạy nền), `Idle` (chờ lượt tiếp theo), `Terminated`.
   - Sau khi `Terminated`, toàn bộ microVM bị hủy và bộ nhớ được làm sạch (**sanitized**). Gọi lại cùng `runtimeSessionId` sau khi terminate sẽ tạo môi trường mới hoàn toàn. Trạng thái session là **ephemeral (tạm thời)** — dùng **AgentCore Memory** cho lưu trữ bền vững.

## 2. Platform Versions: V1 vs. V2

| Thuộc tính | Platform Version V1 (Mặc định) | Platform Version V2 (Snapshot-based) |
| --- | --- | --- |
| **Cơ chế khởi tạo** | Khởi tạo môi trường từ đầu ở mỗi lần start | Tạo sẵn môi trường, chụp **snapshot** 1 lần và khôi phục từ snapshot (giữ cold start nhanh & đồng nhất bất kể concurrency/image size). |
| **Kích thước Container Image** | Tối đa **2 GB** (compressed) | Tối đa **10 GB** (compressed); nếu > 2 GB cần tăng `minimumMemoryInMiB`. |
| **Kiến trúc CPU (`cpuConfigurations`)** | Chỉ **ARM64** (Graviton) | **ARM64** (mặc định) hoặc **x86_64** (`linux/amd64` - immutable sau khi tạo). |
| **Session Pinning** | Không hỗ trợ | **Bật mặc định** trên microVMs: session tạo với danh tính user nào sẽ bị gắn chặt với user đó, từ chối request từ user khác. |
| **Lifecycle Hooks** | Không | Hỗ trợ (ví dụ **build warmup hook** để khởi tạo memory/disk trước khi chụp snapshot). |
| **Thời gian Create/Update** | Đạt `READY` trong vài giây | Mất **vài phút** để chuẩn bị và chụp snapshot. Gọi update/delete khi đang `CREATING`/`UPDATING` trả về `ConflictException` (cần poll `get_agent_runtime`). |

### Quy trình Snapshot & Lifecycle trên V2
- **Thời điểm chụp snapshot:** Khi health check (ví dụ `GET /ping`) trả về thành công lần đầu, hoặc sau khi `memory` call trong build warmup hook hoàn tất.
- **Vòng đời Snapshot:** Được quản lý tự động theo mỗi version đang có endpoint trỏ tới. Khi không còn endpoint nào trỏ vào version cũ, snapshot được đánh dấu xóa và bị gỡ bỏ sau khi các session đang chạy kết thúc (tối đa 8 giờ).

### Cấu hình tài nguyên & Thanh toán trên V2 (`resourceConfigurations`)
1. **Consumption-based pricing (Mặc định khi không set `resourceConfigurations`):**
   - Cấp phát mặc định **2 vCPU và 8 GB RAM** (không thể burst vượt mức này). Tính phí theo giây dựa trên CPU và RAM thực tế sử dụng. Phù hợp khi chưa rõ nhu cầu hoặc agent rảnh (idle) phần lớn thời gian.
2. **Committed baseline (Đặt `resourceConfigurations` với `minimumMemoryInMiB`):**
   - Đơn giá thấp hơn consumption-based; trả phí cho mức baseline suốt vòng đời session và **cho phép burst lên tới 4x baseline** (tối đa **8 vCPU và 32 GB RAM**), phần vượt baseline tính phí theo giây sử dụng thực tế.
   - Tỉ lệ cố định: **1 vCPU cho mỗi 4 GB RAM**. Áp dụng cho các session mới tạo sau khi update.

| `minimumMemoryInMiB` | Baseline | Peak (4x) | Disk |
| --- | --- | --- | --- |
| `1024` | 1 GB RAM, 0.25 vCPU | 4 GB RAM, 1 vCPU | 10 GB |
| `2048` | 2 GB RAM, 0.5 vCPU | 8 GB RAM, 2 vCPU | 10 GB |
| `4096` | 4 GB RAM, 1 vCPU | 16 GB RAM, 4 vCPU | 16 GB |
| `8192` | 8 GB RAM, 2 vCPU | 32 GB RAM, 8 vCPU | 32 GB |

## 3. Xác thực (Inbound & Outbound Auth) và Giao thức
- **Inbound Auth:** Hỗ trợ **AWS IAM (SigV4)** hoặc **OAuth 2.0** (cấu hình `Discovery URL` chuẩn OIDC / RFC 8414, `Allowed Audiences`, `Allowed Clients`). Runtime tự động xác thực bearer token trước khi chuyển vào agent.
- **Outbound Auth:** Powered by AgentCore Identity — hỗ trợ **OAuth** và **API Keys** theo 2 chế độ: **User-delegated** (thay mặt user cuối) hoặc **Autonomous** (tự chủ ở cấp dịch vụ), ngăn lộ credential trong code/log.
- **Tác vụ bất đồng bộ & Streaming:** Theo dõi trạng thái tác vụ nền qua `/ping` (chạy tới 8 giờ), hỗ trợ HTTP response streaming và WebSocket bidirectional streaming.

> **Exam Tip (MLA-C02):** Nắm vững thông số microVM: tối đa **8 giờ** chạy, terminate sau **15 phút idle**, và **V2** giải quyết bài toán container lớn (tới **10 GB**), cold start nhanh nhờ **snapshot**, hỗ trợ **x86_64**, **Session Pinning** (chống truy cập chéo session giữa các user), và **Committed baseline** cho agent giữ index/cache trong RAM.
