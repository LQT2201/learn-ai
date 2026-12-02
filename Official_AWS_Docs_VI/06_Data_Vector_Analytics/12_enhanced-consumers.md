# Phát triển Enhanced Fan-Out Consumers với thông lượng riêng / Develop enhanced fan-out consumers with dedicated throughput

- **Source URL:** https://docs.aws.amazon.com/streams/latest/dev/enhanced-consumers.html

---

## Tổng quan (Overview)

**Enhanced fan-out (EFO)** là tính năng của Amazon Kinesis Data Streams giúp mỗi stream consumer đăng ký nhận được **thông lượng đọc riêng biệt (dedicated throughput)** lên tới **2 MB/giây trên mỗi shard**, không phải chia sẻ hay tranh chấp băng thông với các consumer khác.
- Sử dụng **mô hình đẩy (Push model)** qua giao thức **HTTP/2** với API `SubscribeToShard`, thay vì consumer phải liên tục **poll** bằng `GetRecords`.
- Nếu dùng **Kinesis Client Library (KCL) v2.0 trở lên**, KCL tự động cấu hình consumer dùng enhanced fan-out để đăng ký nhận dữ liệu từ tất cả các shard. Nếu dùng API trực tiếp, có thể đăng ký theo từng shard riêng lẻ.

---

## Giới hạn Registered Consumers (Exam-Critical Quotas)

Để dùng enhanced fan-out, phải đăng ký consumer trên stream (**registered consumer**). Lưu ý: **Enhanced fan-out stream consumers và Queues dùng chung một hạn mức** (mỗi queue tính là 1 registered consumer):

| Chế độ Stream (Stream Mode) | Giới hạn tối đa Registered Consumers / Stream |
| :--- | :--- |
| **On-demand Advantage** | **Tối đa 50 consumers** *(chỉ hỗ trợ tại một danh sách Region nhất định, gồm các Region phổ biến như `us-east-1`, `us-west-2`, `ap-southeast-1`...)* |
| **On-demand Standard** & **Provisioned** | **Tối đa 20 consumers** |

---

## So sánh Shared Throughput Consumer vs. Enhanced Fan-Out Consumer

| Đặc điểm (Characteristics) | Shared Throughput Consumers (Mặc định) | Enhanced Fan-Out Consumers |
| :--- | :--- | :--- |
| **Thông lượng đọc (Read throughput)** | **Cố định tổng 2 MB/giây / shard** dùng chung cho mọi consumer (tổng băng thông tất cả consumer trên 1 shard không vượt quá 2 MB/s) | **Riêng biệt 2 MB/giây / shard cho mỗi consumer** đã đăng ký; tự scale theo số consumer |
| **Độ trễ lan truyền (Message propagation delay)** | Trung bình **~200 ms** với 1 consumer; tăng lên **~1000 ms (1 giây)** nếu có 5 consumers | Trung bình **~70 ms** bất kể có 1 hay 5 consumers |
| **Mô hình giao nhận (Delivery model)** | **Pull model** qua HTTP dùng `GetRecords` | **Push model** qua **HTTP/2** dùng `SubscribeToShard` |
| **Chi phí bổ sung** | Không áp dụng phí EFO | Có tính phí **data retrieval** (truy xuất dữ liệu) và **consumer-shard hour** |
