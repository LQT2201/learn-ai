# Huấn luyện Spot được quản lý trong Amazon SageMaker AI / Managed Spot Training in Amazon SageMaker AI - Amazon SageMaker AI

- **Source URL:** https://docs.aws.amazon.com/sagemaker/latest/dg/model-managed-spot-training.html

---

## Tổng quan (Overview)
**Managed Spot Training** cho phép huấn luyện mô hình ML trên **Amazon EC2 Spot instances** giúp **tiết kiệm chi phí lên đến 90%** so với On-Demand instances. SageMaker AI tự động xử lý gián đoạn Spot (*Spot interruptions*), thu thập log/metric qua CloudWatch, và hỗ trợ dùng chung với **Automatic Model Tuning (AMT)**.

---

## Cấu hình bắt buộc & Checkpointing (Configuration & Checkpointing)
Để bật Managed Spot Training trên Training Job:
1. Đặt **`EnableManagedSpotTraining = True`**.
2. Chỉ định **`MaxWaitTimeInSeconds`** (thời gian tối đa SageMaker AI chờ để chạy bằng Spot instances).
   - **Ràng buộc bắt buộc:** **`MaxWaitTimeInSeconds` phải lớn hơn (`>`) `MaxRuntimeInSeconds`**.
3. **Checkpointing (Lưu điểm kiểm tra):**
   - Khi Spot bị gián đoạn, SageMaker AI sao chép checkpoint từ đường dẫn local lên **Amazon S3**; khi khởi động lại sẽ tải từ S3 về local để huấn luyện tiếp thay vì chạy lại từ đầu.
   - **Giới hạn quan trọng:** Các thuật toán built-in và Marketplace **không hỗ trợ checkpointing** hiện bị giới hạn **`MaxWaitTimeInSeconds` tối đa là 3600 giây (60 phút)**.

---

## Công thức tính tiết kiệm & Quy tắc thanh toán (Billing & Savings Rules — Exam Traps)
- **Công thức tính phần trăm tiết kiệm (*Savings percentage*):**
  - `Savings (%) = (1 - (BillableTimeInSeconds / TrainingTimeInSeconds)) * 100`
  - *Ví dụ:* `BillableTimeInSeconds = 100`, `TrainingTimeInSeconds = 500` -> Tiết kiệm `(1 - 100/500) * 100 = 80%`.
- **Định nghĩa các biến thời gian (trả về từ `DescribeTrainingJob`):**
  - **`TrainingTimeInSeconds`:** Thời gian compute **hữu ích được giữ lại** (*productive training time*), bao gồm lần tải image đầu tiên và các khoảng thời gian train thành công; **loại trừ** các khoảng thời gian bị mất do Spot interruption trong giờ chạy đầu tiên, thời gian cấp phát lại instance hoặc thời gian chờ Spot capacity.
  - **`BillableTimeInSeconds`:** Thời gian thực tế bị tính phí (chi phí Spot của các khoảng thời gian hữu ích quy đổi thành số giây tương đương theo giá On-Demand của SageMaker AI).
  - **Wall-clock duration (`TrainingEndTime - TrainingStartTime`):** Bao gồm cả thời gian gián đoạn, khởi động lại và chờ Spot capacity — **KHÔNG phải là thời gian bị tính phí**.

### Lưu ý bẫy thi (Important Exam Notes)
1. **Không tự động fallback sang On-Demand:** Khi `EnableManagedSpotTraining = True`, job **chỉ chạy trên Spot capacity**. Nếu không có Spot capacity, job sẽ chờ cho đến khi chạm ngưỡng `MaxWaitTimeInSeconds` rồi **dừng lại**, tuyệt đối không tự chuyển sang On-Demand.
2. Mức tiết kiệm phản ánh tỷ lệ giảm giá giữa SageMaker AI Spot price và SageMaker AI On-Demand price (không so sánh trực tiếp với giá EC2 Spot thô trên EC2 console).
