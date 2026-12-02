# Triển khai mô hình cho suy luận - Amazon SageMaker AI / Deploy models for inference - Amazon SageMaker AI

- **Source URL:** https://docs.aws.amazon.com/sagemaker/latest/dg/deploy-model.html

---

## Tổng quan (Overview)
Amazon SageMaker AI cung cấp hạ tầng ML và nhiều tùy chọn triển khai mô hình (*model deployment options*) để lấy dự đoán (*inferences*), tối ưu hóa khả năng mở rộng (*scaling*), quản lý production và giảm gánh nặng vận hành.

---

## Lựa chọn tính năng triển khai (Choosing a feature)

### 3 Use case chính & tính năng khuyến nghị (Recommended features)

| Tiêu chí | Use case 1: Low-code / No-code | Use case 2: Linh hoạt bằng Code | Use case 3: Quy mô lớn (At scale / Production) |
| --- | --- | --- | --- |
| **Tính năng SageMaker AI** | **JumpStart** trong **Amazon SageMaker Studio** | Class **`ModelBuilder`** trong **SageMaker AI Python SDK** | **AWS SDK for Python (Boto3)** + **AWS CloudFormation** (IaC & CI/CD) |
| **Mô tả** | Dùng giao diện Studio UI để triển khai nhanh các *pre-trained models* / *foundational models* từ catalog lên *pre-configured inference endpoints*. | Dùng `ModelBuilder` để triển khai mô hình tự huấn luyện với cấu hình tinh chỉnh chi tiết (*fine-grained control*): instance types, network isolation, resource allocation. | Dùng IaC (CloudFormation) và công cụ CI/CD để tự động hóa cấp phát và quản lý tài nguyên nhất quán, lặp lại được. |
| **Tối ưu cho** | Triển khai nhanh, tinh gọn các mô hình mã nguồn mở phổ biến | Triển khai mô hình tự xây dựng (*own models*) | Quản lý liên tục (*ongoing management*) các mô hình trên production |
| **Hạn chế / Cân nhắc** | Thiếu tùy biến cấu hình container và nhu cầu ứng dụng đặc thù | Không có UI; yêu cầu thành thạo phát triển và bảo trì mã Python | Yêu cầu quản lý hạ tầng, nguồn lực tổ chức; cần quen thuộc với Boto3 hoặc CloudFormation templates |
| **Môi trường khuyến nghị** | SageMaker AI domain | Môi trường Python có AWS credentials + SageMaker Python SDK, hoặc IDE như **SageMaker JupyterLab** | AWS CLI, môi trường local, công cụ IaC và CI/CD |

---

## Các tùy chọn suy luận và tối ưu chi phí (Additional options)

### 1. Tùy chọn Endpoint suy luận (Deploying a model to an endpoint)
- **Real-time inference (Suy luận thời gian thực):** Phù hợp cho workload tương tác, yêu cầu độ trễ thấp (*low latency*).
- **Serverless Inference (Suy luận phi máy chủ):** Triển khai không cần cấu hình/quản lý hạ tầng nền; tự động scale. Phù hợp cho lưu lượng có khoảng thời gian nhàn rỗi (*idle periods*) xen kẽ các đợt tăng đột biến (*traffic spurts*) và **chấp nhận được *cold starts*** (khởi động nguội).
- **Asynchronous inference (Suy luận bất đồng bộ):** Đưa request vào hàng đợi (*queues*) và xử lý bất đồng bộ. Phù hợp cho:
  - Kích thước payload lớn: **lên đến 1 GB**.
  - Thời gian xử lý dài: **lên đến 1 giờ (1 hour)**.
  - Yêu cầu độ trễ gần thời gian thực (*near real-time latency*).

### 2. Tùy chọn tối ưu chi phí (Cost optimization)
- **SageMaker Neo:** Tối ưu hóa hiệu năng và hiệu quả thực thi mô hình trên phần cứng đích như chip **AWS Inferentia**, giúp giảm chi phí compute.
- **Automatic scaling (Tự động mở rộng):** Tự động điều chỉnh tài nguyên compute của endpoint theo mẫu lưu lượng (*traffic patterns*), chỉ trả tiền cho tài nguyên đang sử dụng tại một thời điểm.
