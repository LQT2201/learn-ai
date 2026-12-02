# Quét Container Images trong Amazon ECR bằng Amazon Inspector / Scanning Amazon Elastic Container Registry container images with Amazon Inspector

- **Source URL:** https://docs.aws.amazon.com/inspector/latest/user/scanning-ecr.html

---

## Tổng quan (Overview)

Amazon Inspector quét các container images lưu trong **Amazon ECR** private registry để tạo **package vulnerability findings** (lỗ hổng hệ điều hành và thư viện ngôn ngữ lập trình).

### Basic Scanning vs. Enhanced Scanning (Exam-Critical)
| Tiêu chí | Basic Scanning | Enhanced Scanning (Amazon Inspector) |
| :--- | :--- | :--- |
| **Phạm vi quét** | Quét khi push (**on push**) hoặc thủ công ở cấp repository | Quét **lỗ hổng OS và programming language packages** ở cấp registry |
| **Thanh toán & Cung cấp** | Cung cấp và tính phí qua **Amazon ECR** | Cung cấp và tính phí qua **Amazon Inspector** |
| **Tích hợp Security Hub CSPM & EventBridge** | Không hỗ trợ đầy đủ như Enhanced | **Có hỗ trợ** |

> **Lưu ý cấu hình & IAM Registry Policy:**
> - Thiết lập chuyển đổi giữa basic và continuous scanning chỉ chỉnh được trong **Amazon ECR** (Inspector chỉ xem chứ không sửa trực tiếp).
> - Trong **ECR registry policy**, **không được** đưa `ecr:*` hoặc `PutRegistryScanningConfiguration` vào mệnh đề `Deny`, nếu không sẽ gây lỗi khi bật/tắt quét ở cấp registry.

---

## Hành vi quét & Thời gian quét lại (Scan Behaviors & Re-scan Duration)

- **Khi mới kích hoạt:** Inspector chỉ quét các image đang **ACTIVE** (`imageStatus = ACTIVE`) được push trong vòng **7 ngày** gần nhất. Các image ở trạng thái **ARCHIVED** (`imageStatus = ARCHIVED`) **không được quét**.
- **Kích hoạt quét lại (Continuous scanning):** Quét mới được kích hoạt khi:
  1. Có container image mới được **push**.
  2. Có **CVE mới** phù hợp được thêm vào cơ sở dữ liệu Amazon Inspector.
  3. Image chuyển từ trạng thái **ARCHIVED sang ACTIVE** trong ECR.
- **Thời hạn giám sát mặc định (Default Re-scan Duration) tùy theo ngày kích hoạt:**

| Ngày kích hoạt Amazon ECR scanning | Thời hạn push ban đầu | Thời hạn quét lại (Re-scan) | Căn cứ tính quét lại |
| :--- | :--- | :--- | :--- |
| **Từ 15/10/2026 trở đi** | 7 ngày | 7 ngày | **Last in use date** (ngày sử dụng cuối) |
| **16/05/2024 – 14/10/2026** | 14 ngày | 14 ngày | **Last in use date** |
| **Trước 16/05/2024** | 90 ngày | 90 ngày | **Last pull date** (ngày pull cuối) |

- **Image chuyển sang ARCHIVED:** Inspector **tự động đóng findings** ngay và **xóa vĩnh viễn findings sau 3 ngày**.

---

## Ánh xạ Container Images tới Running Containers (ECS / EKS / Fargate)

- Amazon Inspector liên kết lỗ hổng của image trong ECR với các container đang thực sự chạy trên **Amazon ECS**, **Amazon EKS**, và **AWS Fargate** (yêu cầu bật **continuous scanning** ở cấp ECR repository).
- **Quyền IAM cần thiết (Exam Trap):** Chỉ dùng managed policy `AWSReadOnlyAccess` là **không đủ** để xem ánh xạ giữa ECR image và running containers — bắt buộc phải có **cả `AWSReadOnlyAccess` và `AWSInspector2ReadOnlyAccess`**.
- **Bộ lọc API & Độ trễ cập nhật:**
  - Dùng `ecrImageInUseCount` và `ecrImageLastInUseAt` trong `FilterCriteria` để lọc image đang chạy trong 24 giờ qua.
  - Với image/account mới: mất tối đa **36 giờ** để dữ liệu xuất hiện lần đầu, sau đó cập nhật **24 giờ một lần**.

---

## Định dạng Media Type hỗ trợ & Không hỗ trợ

- **Hỗ trợ:** OCI manifest (`application/vnd.oci.image.manifest.v1+json`), Docker manifest v2 (`application/vnd.docker.distribution.manifest.v2+json`), các định dạng config và layers chuẩn OCI/Docker (`.tar`, `.tar.gzip`, `.tar+zstd`).
- **KHÔNG hỗ trợ:** **`"application/vnd.docker.distribution.manifest.list.v2+json"`** (multi-architecture manifest list v2).
