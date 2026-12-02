# Vector Buckets trong Amazon S3 Vectors / Vector buckets

- **Source URL:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-buckets.html

---

## 1. Khái niệm & Vai trò

**Vector buckets** là một loại Amazon S3 bucket chuyên dụng (purpose-built) để lưu trữ và truy vấn dữ liệu vector với các API riêng biệt nhằm giảm chi phí tải lên, lưu trữ và truy vấn vector embeddings.

- **Tối ưu cho lưu trữ dài hạn:** Đảm bảo độ bền, tính sẵn sàng và khả năng mở rộng của Amazon S3 với thời gian tìm kiếm dưới 1 giây (**sub-second search times**).
- **Phạm vi vùng (Regional):** Mỗi vector bucket tồn tại trong một **AWS Region** cụ thể và có thể chứa nhiều **vector indexes** bên trong.

## 2. Định dạng ARN (Amazon Resource Name)

Mỗi vector bucket có một ARN duy nhất và một resource-based policy gắn kèm:

```text
arn:aws:s3vectors:Region:OwnerAccountID:bucket/bucket-name
```

## 3. Đặc điểm kỹ thuật & Kiểm soát truy cập

- **Chuyên dụng (Purpose-built):** Tối ưu riêng cho lưu trữ vector và các tác vụ tìm kiếm tương đồng (similarity search).
- **Strongly consistent writes (ghi nhất quán mạnh):** Dữ liệu vector sau khi ghi có thể truy cập và truy vấn ngay lập tức.
- **Automatic optimization:** Tự động tối ưu dữ liệu vector để đạt hiệu quả chi phí/hiệu năng tốt nhất khi quy mô dữ liệu tăng lên.
- **Access control (kiểm soát truy cập):** Hỗ trợ cả **IAM identity-based policies** và **vector bucket policies** (cho phép cấp hoặc hạn chế quyền truy cập đến từng vector index cụ thể bên trong bucket).
- **Metadata đính kèm:** Hỗ trợ gắn metadata (như ngày tháng, danh mục, tùy chọn người dùng) để lọc kết quả trong các truy vấn tương đồng.
