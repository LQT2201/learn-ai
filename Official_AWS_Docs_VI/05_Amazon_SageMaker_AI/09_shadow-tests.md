# Kiểm thử bóng (Shadow tests) - Amazon SageMaker AI / Shadow tests - Amazon SageMaker AI

- **Source URL:** https://docs.aws.amazon.com/sagemaker/latest/dg/shadow-tests.html

---

## Tổng quan (Overview)
**Shadow testing** (Kiểm thử bóng) cho phép đánh giá thay đổi đối với hạ tầng phục vụ mô hình bằng cách so sánh hiệu năng thực tế với biến thể đang chạy production (**production variant**) **mà không gây bất kỳ ảnh hưởng nào đến người dùng cuối (*end users*)**.

---

## Use cases & Cơ chế hoạt động (How It Works)
- **Mục đích sử dụng:**
  - Thử nghiệm mô hình mới (đã đánh giá offline) để đo độ trễ (*latency*) và tỷ lệ lỗi (*error rate*) với traffic thật trước khi đưa lên production.
  - Đánh giá tác động khi thay đổi **serving container** (vá lỗ hổng bảo mật, nâng cấp phiên bản).
  - Kiểm tra hiệu năng khi đổi loại **ML instance** dưới tải thực tế.
- **Cách vận hành:**
  - SageMaker AI tự động triển khai biến thể mới ở chế độ bóng (**shadow variant**) trong **cùng một endpoint**.
  - Một bản sao (*copy*) của các request suy luận thời gian thực được định tuyến song song tới shadow variant.
  - **Chỉ phản hồi từ production variant được trả về cho ứng dụng gọi.** Phản hồi từ shadow variant có thể được ghi log lại để đối chiếu offline hoặc loại bỏ.
  - Quản lý trực quan qua SageMaker AI console: đặt thời lượng chạy thử nghiệm (*predefined duration*), theo dõi trên live dashboard và tự động dọn dẹp khi hoàn tất.

---

## Tính năng KHÔNG tương thích (Incompatible Features / Validation Errors)
Thiết lập shadow test sẽ trả về **validation errors** nếu endpoint sử dụng bất kỳ tính năng nào sau đây:
- **Serverless inference**
- **Asynchronous inference**
- **AWS Marketplace containers**
- **Multiple-container endpoints** (Endpoint nhiều container)
- **Multi-model endpoints (MME)**
- Endpoints sử dụng **Inf1 (AWS Inferentia-based)** instances
