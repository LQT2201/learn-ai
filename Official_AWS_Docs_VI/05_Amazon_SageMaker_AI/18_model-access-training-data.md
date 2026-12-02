# Thiết lập Training Jobs truy cập tập dữ liệu / Setting up training jobs to access datasets - Amazon SageMaker AI

- **Source URL:** https://docs.aws.amazon.com/sagemaker/latest/dg/model-access-training-data.html

---

## Tổng quan & Quy tắc vùng (Overview & Region Rule)
SageMaker AI Training hỗ trợ 3 hệ thống lưu trữ dữ liệu: **Amazon S3**, **Amazon EFS**, và **Amazon FSx for Lustre**.
- **Quy tắc bắt buộc:** **Tập dữ liệu huấn luyện phải nằm trong cùng AWS Region với training job.**

---

## So sánh các chế độ đầu vào dữ liệu (Input Modes)

| Chế độ (Input Mode) | Cơ chế hoạt động | Đặc điểm, Lưu ý & Hạn chế (Exam Traps) |
| --- | --- | --- |
| **File mode** *(Mặc định)* | Tải **toàn bộ dữ liệu** từ S3 vào thư mục local trên container trước khi bắt đầu training. | - Ổ lưu trữ (EBS) của training instance **phải đủ lớn để chứa toàn bộ dataset**.<br>- Hỗ trợ S3 prefix, **manifest file**, và **augmented manifest file**.<br>- Tương thích **SageMaker AI local mode**.<br>- Hỗ trợ phân mảnh dữ liệu phân tán qua tùy chọn **`ShardedByS3Key`**. |
| **Fast file mode** *(Khuyến nghị cho streaming)* | Cung cấp giao diện hệ thống file chuẩn **POSIX** trỏ thẳng tới S3; chỉ xác định danh sách file lúc khởi tạo và **stream theo nhu cầu (*on-demand*)** khi script đọc dữ liệu. | - Không cần tải toàn bộ dữ liệu trước, không cần ổ đĩa chứa hết dataset.<br>- Hỗ trợ **truy cập ngẫu nhiên (*random access*)**, nhưng đạt hiệu năng tốt nhất khi **đọc tuần tự (*sequential*)**.<br>- **Chỉ hỗ trợ S3 prefixes** (**KHÔNG** hỗ trợ manifest hay augmented manifest files).<br>- Tương thích local mode.<br>- **Cảnh báo chi phí:** Có thể làm **tăng chi phí AWS CloudTrail** do phát sinh nhiều S3 data events và AWS KMS decryption/management events. |
| **Pipe mode** | Stream dữ liệu trực tiếp từ S3 vào một **named pipe (FIFO)** với độ đồng thời cao; đã phần lớn được thay thế bởi Fast file mode. | - Khởi động nhanh hơn File mode, giảm kích thước EBS volume (chỉ cần chỗ lưu model artifacts).<br>- Mỗi FIFO pipe **chỉ được đọc bởi một tiến trình duy nhất (*single process*)**.<br>- Hỗ trợ managed sharding & shuffling; có extension cho TensorFlow (text, TFRecords, RecordIO). |

---

## Các tùy chọn lưu trữ hiệu năng cao (High-Performance Storage Options)

1. **Amazon S3 Express One Zone:**
   - Lớp lưu trữ trong **một Availability Zone duy nhất** đạt độ trễ truy cập ở mức **một chữ số mili-giây (*single-digit millisecond*)** và hàng trăm nghìn RPS.
   - Dữ liệu lưu trong **Amazon S3 directory bucket**; hỗ trợ đặt máy chủ compute và storage trong cùng AZ để tối ưu tốc độ và chi phí.
   - Hoạt động được với cả **File mode, Fast file mode, và Pipe mode**.
   - **Giới hạn mã hóa (Encryption Trap):** Dữ liệu đầu ra của SageMaker AI lưu vào directory buckets **chỉ hỗ trợ mã hóa SSE-S3**; **KHÔNG hỗ trợ SSE-KMS**.
2. **Amazon FSx for Lustre:**
   - Thông lượng hàng trăm GB/s, hàng triệu IOPS; tốc độ mount gần như tức thì không phụ thuộc kích thước dataset.
   - **Yêu cầu VPC:** Training job **bắt buộc phải kết nối vào Amazon VPC**. Để tránh phí truyền dữ liệu liên AZ, phải chỉ định **VPC subnet khớp với Availability Zone ID** của hệ thống FSx for Lustre (single-AZ).
3. **Amazon EFS:**
   - Dữ liệu phải có sẵn trên EFS trước khi train; SageMaker AI mount trực tiếp EFS vào container.
   - **Yêu cầu VPC:** Training job **bắt buộc phải kết nối vào Amazon VPC** để truy cập Amazon EFS.
