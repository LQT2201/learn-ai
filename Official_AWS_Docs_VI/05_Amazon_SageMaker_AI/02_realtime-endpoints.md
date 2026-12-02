# Suy luận thời gian thực - Amazon SageMaker AI / Real-time inference - Amazon SageMaker AI

- **Source URL:** https://docs.aws.amazon.com/sagemaker/latest/dg/realtime-endpoints.html

---

## Tổng quan (Overview)
**Real-time inference** (Suy luận thời gian thực) là lựa chọn tối ưu cho các workload suy luận tương tác trực tiếp và yêu cầu **độ trễ thấp (*low latency*)**. Mô hình được triển khai lên dịch vụ hosting được quản lý hoàn toàn (*fully managed*) của SageMaker AI dưới dạng một endpoint.

---

## Đặc điểm và Khả năng cốt lõi (Core Capabilities)
- **Fully managed hosting:** Tự động quản lý hạ tầng máy chủ cho endpoint.
- **Autoscaling (Tự động mở rộng):** Hỗ trợ tự động điều chỉnh số lượng instance theo tải truy cập (*Automatic scaling of Amazon SageMaker AI models*).
- **Enhanced metrics (Chỉ số giám sát nâng cao):** Cho phép theo dõi chi tiết từng instance và từng container trên endpoint thông qua Amazon CloudWatch.

---

## Các chủ đề và tính năng liên quan (Related Topics & Features)
- **Triển khai & Gọi endpoint:**
  - Triển khai mô hình lên real-time endpoints (bao gồm **Inference Components**).
  - Gọi endpoint để suy luận thời gian thực (*Invoke models*).
  - Hỗ trợ gọi endpoint bằng **OpenAI-compatible APIs**.
- **Quản lý & Tối ưu hạ tầng:**
  - Quản lý vòng đời endpoints và các tùy chọn hosting (*Hosting options*).
  - Cấu hình **Instance storage volumes** (ổ lưu trữ của instance).
  - **Instance pools (Heterogeneous):** Triển khai trên nhiều loại instance khác nhau cho một endpoint.
  - **Adapter inference components:** Tinh chỉnh/phục vụ mô hình với các adapter (ví dụ LoRA adapters).
  - **GPU partitioning:** Phân vùng GPU vật lý (dùng NVIDIA MIG) trên real-time endpoints để chạy nhiều mô hình trên một GPU.
- **Giám sát, Xác thực & Giải thích mô hình (Validation, Monitoring & Explainability):**
  - Theo dõi endpoint với các khuyến nghị suy luận (*improvement notifications*).
  - **Validation of models in production:** Kiểm thử mô hình trên production (như shadow tests, A/B testing).
  - **Online explainability với SageMaker Clarify:** Giải thích đóng góp đặc trưng (*feature attributions*) theo thời gian thực ngay trên endpoint.
