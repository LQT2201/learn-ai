# Tổng quan về Amazon S3 Vectors và Vector Buckets / Working with S3 Vectors and vector buckets

- **Source URL:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors.html

---

## 1. Amazon S3 Vectors là gì?

**Amazon S3 Vectors** là dịch vụ lưu trữ vector chuyên dụng và tối ưu chi phí (cost-optimized, purpose-built vector storage) tích hợp sẵn trong Amazon S3, phục vụ cho **AI agents**, **inference** (suy luận), **RAG (Retrieval Augmented Generation)** và **semantic search** (tìm kiếm ngữ nghĩa).

- **Tìm kiếm đa chế độ:** Ngoài vector similarity search (tìm kiếm tương đồng vector), S3 Vectors còn hỗ trợ **full-text search** (tìm kiếm toàn văn dựa trên **BM25 — Best Matching 25**) và **hybrid search** (tìm kiếm kết hợp giữa khớp từ khóa chính xác và tương đồng ngữ nghĩa trong một truy vấn duy nhất, trả về một danh sách xếp hạng chung).
- **Hiệu năng & kiến trúc Serverless:** Kế thừa elasticity (tính co giãn), durability (độ bền) và availability (tính sẵn sàng) của Amazon S3; không cần cấp phát hạ tầng (no infrastructure provisioning).
  - **Cold / infrequent queries (truy vấn ít thường xuyên):** độ trễ dưới 1 giây (**sub-second latency**).
  - **Warm / frequent queries (truy vấn thường xuyên):** độ trễ thấp tới **100 milliseconds**.
- **Strongly consistent writes (ghi nhất quán mạnh):** Dữ liệu vector vừa ghi, cập nhật hoặc xóa có thể được truy vấn ngay lập tức. Hệ thống tự động tối ưu hóa dữ liệu vector theo thời gian để đạt price-performance (hiệu suất trên chi phí) tốt nhất khi tập dữ liệu mở rộng.

## 2. Các thành phần cốt lõi (Core Components)

1. **Vector buckets:** Một loại S3 bucket mới được thiết kế riêng để lưu trữ và truy vấn vector, sử dụng bộ API chuyên biệt (`s3vectors`). Trả phí theo mức sử dụng (pay-for-what-you-use).
2. **Vector indexes:** Nằm bên trong vector bucket, dùng để tổ chức dữ liệu vector và chạy các truy vấn similarity, full-text hoặc hybrid.
3. **Vectors:** Các vector embeddings (biểu diễn số học bảo toàn ngữ nghĩa cho văn bản, hình ảnh, âm thanh, video, mã nguồn) kèm **metadata** (siêu dữ liệu) để lọc kết quả hoặc phục vụ full-text search.

## 3. Use cases phổ biến (Similarity Search)

- **Medical imaging (chẩn đoán hình ảnh y tế):** Tìm điểm tương đồng trên hàng triệu ảnh y khoa để hỗ trợ chẩn đoán và phác đồ điều trị.
- **Copyright infringement (phát hiện vi phạm bản quyền):** Nhận diện nội dung phái sinh trong kho media lớn.
- **Image deduplication (khử trùng lặp ảnh):** Phát hiện và loại bỏ ảnh trùng hoặc gần trùng.
- **Video understanding (hiểu nội dung video):** Tìm kiếm cảnh quay hoặc nội dung cụ thể trong video.
- **Enterprise document search (tìm kiếm tài liệu doanh nghiệp):** Tìm thông tin theo ngữ nghĩa thay vì chỉ khớp từ khóa.
- **Personalization (cá nhân hóa):** Gợi ý sản phẩm/nội dung tương đồng.

## 4. Tính năng chính & Bảo mật

- **Metadata filtering:** Hỗ trợ gắn metadata dạng key-value với các kiểu `string`, `number`, `boolean`, và `list`. Mặc định mọi metadata đều là **filterable** (có thể lọc) trừ khi được chỉ định rõ là **non-filterable** (không lọc được).
- **Full-text & Hybrid search:** Bật trên các trường metadata kiểu `string` hoặc `string-list` (thường là các trường lớn như title, description hoặc source text được cấu hình là non-filterable metadata).
- **Access management & Security:**
  - Sử dụng service namespace riêng là **`s3vectors`** (khác với `s3` thông thường) trong chính sách **IAM**, **Bucket policies** và **SCPs (Service Control Policies)** của AWS Organizations.
  - Có thể cấp quyền chi tiết đến từng vector index, toàn bộ index trong một bucket, hoặc toàn bộ vector buckets trong tài khoản.
  - **Quan trọng cho bài thi:** Tất cả cài đặt **Amazon S3 Block Public Access** luôn được bật cho vector buckets và **không thể tắt** (cannot be disabled).

## 5. Tích hợp với các dịch vụ AWS khác

- **Amazon OpenSearch Service:** Tiếp tục dùng OpenSearch APIs để tối ưu chi phí lưu trữ vector (hỗ trợ hybrid search, aggregations, advanced filtering, faceted search) hoặc xuất snapshot sang **Amazon OpenSearch Serverless** cho nhu cầu QPS cao và độ trễ cực thấp.
- **Amazon Bedrock Knowledge Bases:** Chọn vector index trong S3 Vectors làm vector store giúp tiết kiệm chi phí lưu trữ cho ứng dụng RAG.
- **Amazon Bedrock in SageMaker Unified Studio:** Phát triển và kiểm thử knowledge bases dùng S3 Vectors làm vector store.
