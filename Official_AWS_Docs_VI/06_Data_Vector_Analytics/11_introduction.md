# Amazon Kinesis Data Streams là gì? / What is Amazon Kinesis Data Streams?

- **Source URL:** https://docs.aws.amazon.com/streams/latest/dev/introduction.html

---

## Tổng quan (Overview)

**Amazon Kinesis Data Streams (KDS)** là dịch vụ thu thập và xử lý các luồng dữ liệu (**streams of data records**) quy mô lớn theo **thời gian thực (real time)**.
- **Độ trễ cực thấp:** Dữ liệu khả dụng cho consumer đọc **thường dưới 1 giây** kể từ khi producer ghi vào stream.
- **Hệ sinh thái Kinesis:** Gồm Kinesis Data Streams, **Amazon Data Firehose**, **Kinesis Video Streams**, và **Amazon Managed Service for Apache Flink**.
- **Độ bền & Co giãn:** Lưu trữ dữ liệu bền vững cho tới khi hết hạn (expire) và tự động co giãn (elasticity) để không mất bản ghi.

---

## Hai loại Consumer & Chế độ giao dữ liệu không cần Consumer

Một data stream có thể phục vụ **đồng thời nhiều consumers** thực hiện các tác vụ độc lập trên cùng tập dữ liệu:

### 1. Stream Consumer (Đọc trực tiếp từ Shard)
- Đọc các bản ghi của một **shard theo đúng thứ tự (in order)**.
- Phù hợp cho xử lý **stateful** (trạng thái phụ thuộc vào các bản ghi trước đó): phân tích trực tiếp (live analytics), cá nhân hóa (personalization), phát hiện bất thường và mẫu hình (anomaly/pattern detection), tổng hợp lũy kế (running aggregates).
- **Cơ chế khóa shard:** Tại một thời điểm, mỗi shard chỉ do **một stream consumer instance** xử lý để bảo toàn thứ tự bản ghi.
- **Thư viện hỗ trợ:** Dùng **Kinesis Client Library (KCL)** để tiêu thụ dữ liệu có khả năng chịu lỗi (**fault-tolerant**) và hỗ trợ scaling.

### 2. Queue Consumer (Đọc qua Queue gắn với Stream)
- Nhận từng bản ghi độc lập, phù hợp cho xử lý **stateless**: tích hợp microservice, xử lý đơn hàng, **per-record inference** (suy luận ML trên từng bản ghi), hoặc phân phối tác vụ (work distribution) cho nhiều worker.
- **Đặc điểm kỹ thuật (Exam-Critical):**
  - **Không cần dùng KCL** và không thuê/khóa shard (queue server tự theo dõi trạng thái giao hàng của từng bản ghi) — chỉ cần thêm instance để tăng xử lý song song.
  - Giao hàng **at-least-once** (ít nhất một lần) và **không đảm bảo thứ tự** ghi từ producer -> **Bắt buộc thiết kế queue consumer có tính idempotent** (xử lý lặp lại cùng một bản ghi vẫn an toàn).
  - **Cô lập lỗi:** Một bản ghi xử lý thất bại không làm tắc nghẽn các bản ghi phía sau.

### 3. Managed Data Delivery (Không cần chạy Consumer)
- Kinesis Data Streams có thể tự động giao bản ghi trực tiếp tới **streaming tables trên Apache Iceberg** hoặc **Amazon S3 buckets** mà không cần vận hành consumer hay quản lý hạ tầng.

---

## Các kịch bản sử dụng điển hình (Typical Scenarios)

1. **Thu nhận log & feed tăng tốc:** Producer đẩy thẳng log vào stream (không cần batch trên server nguồn), tránh mất log nếu front-end/app server sập.
2. **Real-time metrics, reporting & analytics:** Phân tích clickstream, log hệ thống song song bằng nhiều consumer.
3. **Complex stream processing (DAGs):** Xây dựng đồ thị có hướng không chu trình (DAG) gồm nhiều stream và consumer nối tiếp nhau.
4. **Work distribution (qua Queue) & Continuous data lake delivery (Iceberg/S3).**
5. **Tích hợp EMR:** Cụm **Amazon EMR** có thể đọc/xử lý trực tiếp Kinesis data streams bằng **Kinesis Connector**.
