# Giám sát chất lượng dữ liệu và mô hình với Amazon SageMaker Model Monitor / Data and model quality monitoring with Amazon SageMaker Model Monitor - Amazon SageMaker AI

- **Source URL:** https://docs.aws.amazon.com/sagemaker/latest/dg/model-monitor.html

---

## Lưu ý tình trạng dịch vụ (Availability Note)
> **Lưu ý quan trọng:** Amazon SageMaker Model Monitor **không còn mở cho khách hàng mới (*no longer open to new customers*)**. Khách hàng hiện hữu vẫn tiếp tục sử dụng bình thường (chỉ cập nhật bảo mật/sẵn sàng, không thêm tính năng mới). Đối với mô hình Generative AI trên real-time endpoints, sử dụng *Generative AI model monitoring*.

---

## Tổng quan & Bốn loại giám sát (Overview & 4 Monitoring Types)
**SageMaker Model Monitor** tự động phát hiện sự trôi dạt (*drift*) trên production và gửi cảnh báo (**Amazon CloudWatch**) để chủ động retrain hoặc kiểm tra hệ thống thượng nguồn. Hỗ trợ giám sát liên tục (*continuous*) cho real-time endpoint / batch transform job định kỳ, và giám sát theo lịch (*on-schedule*) cho asynchronous batch transform jobs.

**4 loại giám sát chính:**
1. **Data quality:** Giám sát sự thay đổi phân phối dữ liệu đầu vào (*drift in data quality*).
2. **Model quality:** Giám sát sự suy giảm các chỉ số chất lượng mô hình (như *accuracy*, *RMSE*... cần ground truth).
3. **Bias drift for models in production** (tích hợp SageMaker Clarify): Phát hiện thiên lệch (*bias*) trong dự đoán của mô hình.
4. **Feature attribution drift for models in production** (tích hợp SageMaker Clarify): Giám sát sự dịch chuyển trong mức độ đóng góp của từng đặc trưng (*feature attribution*).

---

## Quy trình 5 bước vận hành (Workflow)
1. **Bật Data Capture:** Bật thu thập dữ liệu đầu vào (requests) và đầu ra (predictions) trên real-time endpoint hoặc batch transform job.
2. **Tạo Baseline:** Chạy baseline job trên tập dữ liệu huấn luyện để tính thống kê (*statistics*) và đề xuất các ràng buộc (*constraints*).
3. **Thiết lập Monitoring Schedule:** Cấu hình lịch chạy, tần suất thu thập, phương thức phân tích (prebuilt container không cần code hoặc custom script) và loại báo cáo.
4. **Phân tích & So sánh:** Định kỳ so sánh dữ liệu mới thu thập với baseline; ghi nhận các vi phạm (*violations*) nếu vượt ngưỡng constraint.
5. **Cảnh báo & Trực quan hóa:** Nhận thông báo/metrics qua **Amazon CloudWatch** và xem báo cáo trực quan trên **SageMaker Studio**.

---

## Ràng buộc & Giới hạn kỹ thuật (Technical Constraints & Exam Traps)
- **Chỉ tính toán thống kê trên dữ liệu dạng bảng (*tabular data only*):** Ví dụ với mô hình phân loại ảnh (đầu vào là ảnh, đầu ra là nhãn), Model Monitor chỉ tính được metrics/statistics cho phần **đầu ra**, không tính được cho đầu vào dạng ảnh.
- **Không hỗ trợ Multi-Model Endpoints (MME):** Chỉ hỗ trợ endpoint host một mô hình đơn lẻ.
- **Inference Pipelines:** Có hỗ trợ, nhưng việc thu thập và phân tích dữ liệu được thực hiện trên **toàn bộ pipeline**, không tách riêng cho từng container bên trong pipeline.
- **Ngưỡng sử dụng ổ đĩa (*Disk Utilization*):** Để tránh ảnh hưởng tới request suy luận, **Data Capture sẽ tự động ngừng ghi nhận request khi mức sử dụng ổ đĩa quá cao**. AWS khuyến nghị giữ mức sử dụng ổ đĩa **dưới 75%**.
- **Yêu cầu VPC cho SageMaker Studio:** Nếu chạy Studio trong custom Amazon VPC, **bắt buộc phải tạo VPC endpoints** để Model Monitor giao tiếp được với **Amazon S3** và **Amazon CloudWatch**.
