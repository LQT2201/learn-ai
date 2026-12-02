# Triển khai mô hình với Amazon SageMaker Serverless Inference - Amazon SageMaker AI / Deploy models with Amazon SageMaker Serverless Inference - Amazon SageMaker AI

- **Source URL:** https://docs.aws.amazon.com/sagemaker/latest/dg/serverless-endpoints.html

---

## Tổng quan (Overview)
**Amazon SageMaker Serverless Inference** cho phép triển khai và mở rộng mô hình ML mà không cần cấu hình hay quản lý hạ tầng nền (không cần chọn instance type hay cấu hình scaling policy thủ công). Dịch vụ tích hợp với **AWS Lambda** để mang lại tính sẵn sàng cao (*high availability*), chịu lỗi (*fault tolerance*) và tự động mở rộng.

- **On-demand Serverless Inference:** Phù hợp cho lưu lượng không thường xuyên/khó dự đoán, có khoảng thời gian nhàn rỗi (*idle periods*) giữa các đợt truy cập và **chấp nhận được *cold starts***. Tự động **scale down về 0** khi không có request; mô hình trả phí theo lượt sử dụng (*pay-per-use*).
- **Provisioned Concurrency (Đồng thời dự phòng):** Phù hợp cho các đợt tăng lưu lượng **dự đoán trước được (*predictable bursts*)**. Giữ cho tài nguyên compute luôn ở trạng thái ấm (*warm*) và sẵn sàng phản hồi trong vài mili-giây (*milliseconds*), giảm thiểu *cold start*. Hỗ trợ tích hợp **Application Auto Scaling** theo target metric hoặc theo lịch (*schedule*). *(Lưu ý: Application Auto Scaling cho Serverless Inference với Provisioned Concurrency hiện không hỗ trợ trên AWS CloudFormation).*

---

## Thông số kỹ thuật & Giới hạn (Specifications, Quotas & Limits)

| Thông số | Giá trị / Quy tắc |
| --- | --- |
| **Kích thước container image tối đa** | **10 GB** |
| **Kích thước RAM (Memory size)** | Tối thiểu **1024 MB (1 GB)**, tối đa **6144 MB (6 GB)**. Các mức hợp lệ: `1024`, `2048`, `3072`, `4096`, `5120`, `6144` MB. Tài nguyên vCPU được cấp phát tỷ lệ thuận với RAM chọn; RAM nên lớn hơn hoặc bằng kích thước mô hình. |
| **Ephemeral disk storage** | Cố định **5 GB** bất kể mức RAM được chọn. |
| **Tổng Concurrency mỗi Region / Account** | **1000** tại các Region lớn (`us-east-1`, `us-east-2`, `us-west-2`, `ap-southeast-1`, `ap-southeast-2`, `ap-northeast-1`, `eu-central-1`, `eu-west-1`).<br>**500** tại các Region còn lại trong danh sách 21 Region hỗ trợ GA. |
| **Max concurrency mỗi endpoint** | Tối đa **200** cho một endpoint đơn lẻ (ngăn một endpoint chiếm hết quota của tài khoản; request vượt mức sẽ bị throttle). |
| **Tổng số serverless endpoints / Region** | Tối đa **50** endpoints trên một Region. |
| **Ràng buộc Provisioned Concurrency** | Giá trị `ProvisionedConcurrency` luôn phải **nhỏ hơn hoặc bằng (`<=`)** `MaxConcurrency` gán cho endpoint đó. |

---

## Quy trình & Lưu ý kỹ thuật (Workflow & Operational Details)
- **Container support:** Hỗ trợ container do SageMaker cung cấp (built-in algorithms, DLC cho MXNet, TensorFlow, PyTorch, Chainer) hoặc BYOC (tối đa 10 GB).
  - **Khuyến nghị quan trọng:** Chỉ tạo **1 worker** trong container và chỉ tải **1 bản sao mô hình** (khác với real-time endpoints nơi container có thể tạo 1 worker mỗi vCPU).
  - Nếu tái sử dụng container từ real-time endpoint, SageMaker AI sẽ lưu ký (*escrows*) một bản sao container image cho đến khi toàn bộ endpoint dùng image đó bị xóa, và mã hóa *at rest* bằng AWS KMS key thuộc sở hữu của SageMaker AI.
- **Theo dõi Cold Starts:** Sử dụng metric **`OverheadLatency`** trên Amazon CloudWatch để đo thời gian khởi tạo tài nguyên compute mới cho endpoint. Cold start phụ thuộc vào kích thước mô hình, thời gian tải mô hình và thời gian khởi động container.
- **Tính phí Provisioned Concurrency:** Trả phí theo thời gian compute xử lý request (tính theo mili-giây), lượng dữ liệu xử lý, cộng thêm chi phí Provisioned Concurrency (dựa trên memory cấu hình, thời lượng dự phòng và mức concurrency bật).
- **Tích hợp MLOps:** Có thể tích hợp với SageMaker Pipelines và triển khai trực tiếp mô hình đã đăng ký từ **SageMaker Model Registry**.

---

## Các tính năng KHÔNG hỗ trợ & Quy tắc chuyển đổi (Feature Exclusions & Transitions)
Serverless Inference **không hỗ trợ**:
- **GPUs**
- **AWS Marketplace model packages**
- **Private Docker registries**
- **Multi-Model Endpoints (MME)**
- **VPC configuration** & **Network isolation**
- **Data capture** & **Model Monitor**
- **Multiple production variants**
- **Inference pipelines**

**Quy tắc chuyển đổi Endpoint:**
- **Real-time -> Serverless:** **Không thể** chuyển đổi trực tiếp (gọi update sẽ trả về `ValidationError`).
- **Serverless -> Real-time:** **Có thể** cập nhật chuyển sang real-time, nhưng sau khi cập nhật thành công thì **không thể rollback** lại thành serverless.
