# Suy luận bất đồng bộ - Amazon SageMaker AI / Asynchronous inference - Amazon SageMaker AI

- **Source URL:** https://docs.aws.amazon.com/sagemaker/latest/dg/async-inference.html

---

## Tổng quan (Overview)
**Amazon SageMaker Asynchronous Inference** là tùy chọn suy luận đưa các request đến vào hàng đợi nội bộ (*internal queue*) và xử lý bất đồng bộ. Đây là giải pháp lý tưởng cho các workload có:
- **Kích thước payload lớn:** Lên đến **1 GB**.
- **Thời gian xử lý dài:** Lên đến **1 giờ (1 hour)**.
- **Yêu cầu độ trễ:** Gần thời gian thực (*near real-time latency*).
- **Tối ưu chi phí:** Hỗ trợ **autoscaling số lượng instance về 0** khi không có request cần xử lý (chỉ trả phí khi endpoint thực sự xử lý request).

---

## Kiến trúc & Quy trình hoạt động (How It Works)
1. **Cấu hình Endpoint (`CreateEndpointConfig`):**
   - Tương tự real-time endpoint, chỉ cần truyền thêm object **`AsyncInferenceConfig`** vào trường `EndpointConfig` của API `CreateEndpointConfig`.
   - **Lưu ý quan trọng:** Khi `AsyncInferenceConfig` xuất hiện trong cấu hình endpoint, endpoint đó **chỉ có thể nhận lời gọi bất đồng bộ** (không thể gọi đồng bộ như real-time).
2. **Chuẩn bị Input & Gọi Endpoint (`InvokeEndpointAsync`):**
   - Client tải payload request lên **Amazon S3** trước.
   - Client gọi API **`InvokeEndpointAsync`** kèm con trỏ (*pointer* / S3 URI) trỏ tới payload trên S3.
   - SageMaker AI đưa request vào hàng đợi và trả về ngay cho client một **request identifier** và **output S3 location**.
3. **Xử lý & Nhận kết quả:**
   - Khi xử lý xong, SageMaker AI ghi kết quả dự đoán vào vị trí Amazon S3 đã định sẵn.
   - Có thể cấu hình tùy chọn gửi thông báo thành công hoặc lỗi qua **Amazon SNS** (*SuccessTopic* / *ErrorTopic*).

---

## Hạn chế & Ngoại lệ (Exclusions)
- Nếu endpoint sử dụng bất kỳ tính năng nào nằm trong danh sách **Exclusions** (loại trừ của deployment guardrails / async inference), không thể sử dụng Asynchronous Inference.
