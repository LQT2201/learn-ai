# Tăng tốc phát triển GenAI bằng MLflow được quản lý trên Amazon SageMaker AI / Accelerate generative AI development using managed MLflow on Amazon SageMaker AI - Amazon SageMaker AI

- **Source URL:** https://docs.aws.amazon.com/sagemaker/latest/dg/mlflow.html

---

## Tổng quan (Overview)
**Fully managed MLflow on Amazon SageMaker AI** giúp theo dõi thử nghiệm (*experiment tracking*), ghi vết (*tracing* đầu vào/đầu ra/metadata từng bước của ứng dụng GenAI), đánh giá và quản lý vòng đời mô hình từ thử nghiệm đến production.

---

## Kiến trúc & Thông số kỹ thuật (Architecture & Specifications)
Một **MLflow Tracking Server** gồm 3 thành phần:
1. **Compute & Backend Metadata Storage:** Chạy và được quản lý an toàn trong **tài khoản dịch vụ SageMaker AI** (*SageMaker AI service account*), lưu trữ run ID, thời gian, parameters, metrics. *(Tracking server được khởi chạy trong **một Availability Zone duy nhất**).*
2. **Artifact Storage:** Nằm trong **Amazon S3 bucket thuộc tài khoản AWS của bạn** (lưu model weights, images, model files). Cần cấp quyền IAM cho MLflow truy cập S3 bucket này.
- **Giới hạn tải xuống (Download limit):** SageMaker AI MLflow có giới hạn kích thước download là **200 MB**.
- Kết nối từ MLflow SDK qua **ARN** của Tracking Server.

### Kích thước Tracking Server (Server Sizes & TPS)
Chỉ định qua Studio UI hoặc tham số CLI `--tracking-server-size` (mặc định là `"Small"`):

| Kích thước | Số người dùng khuyến nghị | Sustained TPS | Burst TPS |
| --- | --- | --- | --- |
| **Small** (mặc định) | Tối đa 25 users | Lên đến **25** | Lên đến **50** |
| **Medium** | Tối đa 50 users | Lên đến **50** | Lên đến **100** |
| **Large** | Tối đa 100 users | Lên đến **100** | Lên đến **200** |

### Phiên bản hỗ trợ (Supported Versions)
- **MLflow Apps:** **MLflow 3.16** (yêu cầu Python 3.10+); tự động cập nhật lên bản mới nhất khi tạo app mới.
- **MLflow Tracking Servers:** **MLflow 3.0** (Python 3.9+), **MLflow 2.16** (Python 3.8+), **MLflow 2.13** (Python 3.8+). Dùng semantic versioning (`major.minor.patch`).

---

## Tích hợp AWS & Bảo mật / Giám sát (Integrations, Security & Auditing)
- **SageMaker Model Registry & Inference:** Tự động đăng ký mô hình từ MLflow Model Registry sang **SageMaker Model Registry** và triển khai lên endpoint bằng **`ModelBuilder`**.
- **IAM (RBAC):** Kiểm soát quyền gọi REST API của MLflow thông qua IAM actions dưới prefix **`sagemaker-mlflow`**.
- **AWS CloudTrail:**
  - *MLflow App:* Control plane (`CreateMlflowApp`, `DescribeMlflowApp`, `UpdateMlflowApp`, `DeleteMlflowApp`, `ListMlflowApps`, `CreatePresignedMlflowAppUrl`) được ghi mặc định là management events. Data plane REST calls được ghi dưới dạng **data events** (không bật mặc định, cần thêm advanced event selector cho resource type `AWS::SageMaker::MlflowApp`) với tên sự kiện chung là **`CallMlflowApp`** (phân biệt thao tác qua `resourcePath` và `httpMethod`; không ghi request body/response).
  - *MLflow Tracking Server:* Tự động ghi cả control plane (`CreateMlflowTrackingServer`, `StartMlflowTrackingServer`, `StopMlflowTrackingServer`,...) và data plane (có tiền tố `Mlflow`, ví dụ `MlflowCreateExperiment`, `MlflowLogMetric`, `MlflowTransitionModelVersionStage`).
- **Amazon EventBridge:** Phát sự kiện trạng thái Tracking Server (`Creating`, `Created`, `Maintenance Complete`, `Starting`, `Stopped`,...) và sự kiện MLflow (`Creating Run`, `Creating RegisteredModel`, `Transitioning ModelVersion Stage`, `Setting Registered Model Alias`).
