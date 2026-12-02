# Khả năng giải thích trực tuyến với SageMaker Clarify / Online explainability with SageMaker Clarify - Amazon SageMaker AI

- **Source URL:** https://docs.aws.amazon.com/sagemaker/latest/dg/clarify-online-explainability.html

---

## Tổng quan (Overview)
**SageMaker Clarify Online Explainability** cho phép phân tích khả năng giải thích mô hình (*explainability* / *feature attributions*) theo thời gian thực và liên tục ngay trên **SageMaker AI real-time inference endpoints**.

---

## Kiến trúc & Cơ chế hoạt động (Architecture & Workflow)
1. Ứng dụng client gửi REST request **`InvokeEndpoint`** đến **SageMaker AI Runtime Service**.
2. Runtime Service định tuyến request tới endpoint (SageMaker AI tự động cố gắng phân bổ các instance của endpoint qua **nhiều Availability Zones** theo số lượng instance cấu hình để tăng tính sẵn sàng).
3. Trên endpoint instance, **SageMaker Clarify explainer** tiếp nhận request, gọi sang **model container** để lấy kết quả dự đoán (*predictions*), sau đó tính toán mức độ đóng góp của từng đặc trưng (*feature attributions*) và trả về đồng thời cả **predictions và explanations** cho client.

---

## 4 bước thiết lập (Setup Steps)
1. **Kiểm tra tương thích (*Pre-check*):** Xác nhận mô hình pre-trained tương thích với Clarify online explainability.
2. **Tạo cấu hình endpoint (`CreateEndpointConfig`):** Chỉ định **SageMaker Clarify explainer configuration** trong cấu hình endpoint.
3. **Tạo endpoint (`CreateEndpoint`):** Cung cấp endpoint config vừa tạo để SageMaker AI khởi chạy ML compute instance và triển khai mô hình kèm explainer.
4. **Gọi endpoint (`InvokeEndpoint`):** Sau khi endpoint ở trạng thái `InService`, gọi API Runtime **`InvokeEndpoint`** để nhận về cả dự đoán và giải thích đặc trưng trong phản hồi.
