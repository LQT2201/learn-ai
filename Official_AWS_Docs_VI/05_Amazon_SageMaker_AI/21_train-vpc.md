# Cấp quyền cho SageMaker AI Training Jobs truy cập tài nguyên trong Amazon VPC / Give SageMaker AI Training Jobs Access to Resources in Your Amazon VPC - Amazon SageMaker AI

- **Source URL:** https://docs.aws.amazon.com/sagemaker/latest/dg/train-vpc.html

---

## Tổng quan & Quy tắc Tenancy (Overview & Tenancy Rule)
Để kiểm soát truy cập mạng, bạn có thể chạy SageMaker AI Training Jobs trong **private subnets không có truy cập internet** của một Amazon VPC.
- **Lưu ý quan trọng về Tenancy:** Đối với training jobs, **chỉ hỗ trợ cấu hình các subnets thuộc VPC có tenancy mặc định (`default tenancy`)** — nơi instance chạy trên phần cứng chia sẻ (không hỗ trợ Dedicated Tenancy VPC).
- **Cơ chế gắn kết mạng:** Truyền **`VpcConfig`** (`Subnets` và `SecurityGroupIds`) vào API **`CreateTrainingJob`**. SageMaker AI tự động tạo các Elastic Network Interfaces (ENIs) và gắn vào training containers. *(Lưu ý: SageMaker AI tự động kéo training container image từ Amazon ECR mà không cần chỉ định subnet riêng cho bước pull container).*

---

## Quy tắc cấu hình Private VPC (VPC Configuration Rules — Exam Checklist)

### 1. Đảm bảo đủ địa chỉ IP riêng trong Subnets (Private IP Addresses)
- Training instance **không dùng** Elastic Fabric Adapter (EFA): Cần **tối thiểu 2 private IP addresses** mỗi instance.
- Training instance **có dùng EFA**: Cần **tối thiểu 5 private IP addresses** mỗi instance.

### 2. Truy cập Amazon S3 khi không có Internet (S3 VPC Endpoint)
- Tạo **Gateway VPC Endpoint** cho dịch vụ `com.amazonaws.<region>.s3` và gắn vào **route tables** của private subnets.
- **Giữ nguyên cấu hình DNS mặc định** trên endpoint route table để các URL chuẩn của S3 tự động phân giải.
- **Hạn chế truy cập & Chặn cài đặt gói (Custom Endpoint Policy):**
  - Mặc định, endpoint policy cho phép cài đặt gói từ các kho Amazon Linux / Amazon Linux 2 trên S3. Để chặn cài package ngoài ý muốn trên training container, dùng **custom endpoint policy** với lệnh **`Deny`** hành động `s3:GetObject` tới `arn:aws:s3:::packages.*.amazonaws.com/*`, `arn:aws:s3:::repo.*.amazonaws.com/*` và `arn:aws:s3:::amazonlinux.*.amazonaws.com/*`.
  - Kết hợp thêm **S3 bucket policy** để chỉ cho phép truy cập từ VPC/VPC endpoint của bạn.

### 3. Cấu hình Security Group cho Distributed Training & EFA
- **Distributed training (huấn luyện phân tán):** Security group bắt buộc phải có rule cho phép **inbound connections từ chính các thành viên trong cùng security group** (self-referencing rule) để các container trao đổi dữ liệu với nhau.
- **EFA-enabled instances:** Phải cho phép **cả inbound và outbound all traffic** từ/đến **cùng security group** đó.

### 4. Kết nối tài nguyên bên ngoài VPC (Resources Outside VPC)
Nếu private VPC không có internet access nhưng training job cần truy cập dịch vụ bên ngoài:
- **Dịch vụ AWS có hỗ trợ PrivateLink:** Tạo **Interface VPC Endpoint (AWS PrivateLink)**.
- **Dịch vụ AWS không hỗ trợ Interface Endpoint hoặc tài nguyên ngoài AWS:** Thiết lập **NAT Gateway** (trên public subnet) và cấu hình route table / security group cho phép outbound connections.

### 5. Giám sát (Monitoring)
- Theo dõi training jobs qua **Amazon CloudWatch Logs & Metrics** (CPU, GPU, memory, GPU memory, disk metrics và event logging).
