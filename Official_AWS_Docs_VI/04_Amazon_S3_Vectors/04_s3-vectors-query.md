# Truy vấn Vector trong Amazon S3 Vectors / Querying vectors

- **Source URL:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-query.html

---

## 1. API `QueryVectors` & Tham số chính

Sử dụng API **`QueryVectors`** để tìm các láng giềng gần nhất (**top K nearest neighbors**):

- **Tham số đầu vào:** `queryVector` (dạng `{"float32": [...]}`), `topK` (số lượng kết quả liên quan cần trả về), và `indexArn` (hoặc `vectorBucketName` + `indexName`).
- **Tùy chọn trả về:** Mặc định response chỉ trả về **vector keys**. Có thể bật `returnDistance=True` và `returnMetadata=True` để nhận thêm khoảng cách và metadata.
- **Metadata filter:** Có thể truyền `filter` để chỉ tìm trên các vector thỏa điều kiện.
  - **Lỗi cần nhớ:** Nếu lọc trên một **non-filterable metadata field**, API trả về lỗi **`400 Bad Request`**.
- **Tham số `queryMode`:** Trên một **`CLASSIC` index**, có thể truyền `queryMode="ENHANCED"` cho từng truy vấn đơn lẻ để chạy với hành vi `ENHANCED` mà không cần chuyển đổi chế độ của index. Nếu bỏ qua, truy vấn dùng index mode mặc định của index.

## 2. Phân trang kết quả (Pagination)

- Khi `topK` vượt quá kích thước trang (page size tối đa **100** kết quả/trang), response trả về **`nextToken`**.
- Gọi lặp lại `QueryVectors` với **cùng `queryVector`, `topK`, `filter`, và `queryMode`** kèm `nextToken` cho đến khi không còn `nextToken`, hoặc dùng **built-in paginators** của AWS SDK (ví dụ `s3vectors.get_paginator("query_vectors")`).
- **Hiệu lực token:** `nextToken` có hiệu lực trong **vài phút** (several minutes). Nếu hết hạn phải gửi lại truy vấn gốc để mở phiên mới.
- **Tính nhất quán trong phiên phân trang:** Các thao tác ghi (writes) vào index xảy ra *giữa* các lần lấy trang **sẽ không được phản ánh** trong phiên truy vấn đang phân trang đó.

## 3. Tính đồng nhất của Embedding Model & Công cụ hỗ trợ

- **Cùng một Embedding Model:** Luôn dùng **đúng vector embedding model** đã tạo ra vector lưu trong index để mã hóa câu truy vấn (ví dụ: cùng dùng `amazon.titan-embed-text-v2:0` trên Amazon Bedrock).
- **Công cụ tích hợp:**
  - **Amazon Bedrock Knowledge Bases:** Quy trình RAG end-to-end được quản lý hoàn toàn (tự động lấy dữ liệu từ S3, chia chunk, tạo embedding, lưu và truy vấn).
  - **`s3vectors-embed-cli`:** Công cụ CLI mã nguồn mở hỗ trợ tạo embedding với Amazon Bedrock và chạy semantic search trực tiếp từ dòng lệnh.

## 4. Độ trễ (Latency) & Độ phủ hồi (Recall)

- **Độ trễ:**
  - **Cold queries (truy vấn nguội/ít lặp lại):** dưới 1 giây (**sub-second**), tận dụng thông lượng đàn hồi của S3 để quét qua hàng tỷ vector.
  - **Warm queries (truy vấn nóng/lặp lại thường xuyên):** thấp tới **100ms**. Các trang tiếp theo khi phân trang được truy cập gần như tức thì.
- **Recall (Độ phủ hồi):**
  - Đạt **90%+ average recall** cho hầu hết các tập dữ liệu (tức trả về ít nhất 90% các vector gần nhất thực tế / ground truth).
  - Phụ thuộc vào embedding model, kích thước dữ liệu (số lượng vector & số chiều), phân phối truy vấn, độ chọn lọc của filter và index mode: chế độ **`ENHANCED`** lọc trước khi tìm (**pre-filtering**) nên giữ recall cao ngay cả khi rất ít vector khớp bộ lọc.
