# Làm việc với Vector Search Collections / Working with vector search collections - Amazon OpenSearch Service

- **Source URL:** https://docs.aws.amazon.com/opensearch-service/latest/developerguide/serverless-vector-search.html

---

## Tổng quan (Overview)

**Vector search collection** trong Amazon OpenSearch Serverless sử dụng tính năng **k-nearest neighbor (k-NN)** của OpenSearch để thực hiện tìm kiếm tương đồng (**similarity search**) quy mô lớn cho ứng dụng **ML** và **Generative AI** (tìm ảnh, tài liệu, gợi ý sản phẩm, phát hiện gian lận/bất thường).
- **Thông số Vector Engine:**
  - Hỗ trợ lên tới **16.000 dimensions** (số chiều vector).
  - Các độ đo khoảng cách (**distance metrics**): **Euclidean distance (`l2`)**, **cosine similarity**, và **dot product similarity**.
  - Lưu trữ kết hợp vector (`knn_vector`) với các trường metadata (`text`, `long`, `date`, `keyword`, `boolean`, `geo_point`) trên cùng một index để hỗ trợ **filtered search** (lọc kết hợp full-text, khoảng giá, địa lý `geo_distance`...).

---

## NextGen Vector Search Collections (Thế hệ mới — Khuyên dùng)

NextGen vector search tối ưu chi phí và độ trễ bằng cách chỉ nạp vào bộ nhớ các khối dữ liệu cần cho truy vấn đang chạy, và hỗ trợ **scale to zero** (tự động giảm về 0 cả indexing và search khi nhàn rỗi).

### Tính năng nổi bật của NextGen:
- **Custom document ID:** Hỗ trợ cả `POST <index>/_doc` (tự sinh ID) và `PUT <index>/_doc/<id>` (ID người dùng cung cấp).
- **Nén 32x mặc định (32x compression):** Tất cả index mặc định dùng kỹ thuật nén **32x**. Có thể tùy chỉnh `compression_level` thành **`1x`, `2x`, `8x`, `16x`, hoặc `32x` (mặc định)**.
- **GPU Index Build Acceleration:** Mặc định bật **GPU acceleration** khi xây dựng vector index quy mô lớn (chỉ cấp phát GPU trong lúc build index). Có thể bật/tắt theo từng index bằng thiết lập `index.knn.remote_index_build.enabled`.
- **Simplified API:** Không cần khai báo `engine` và `mode` trong index mapping — hệ thống tự chọn cấu hình tối ưu.
- **Optimized Search Response:** Mặc định phản hồi truy vấn **loại bỏ vector gốc** khỏi `_source` để giảm payload và độ trễ. Để lấy cả vector, đặt `"_source": true` (hoặc dùng `includes`/`excludes`).
- **Độ trễ đọc sau khi ghi (`refresh_interval`):** **5 giây** (nhanh hơn nhiều so với 60 giây trên Classic).
- **Giới hạn của NextGen:** **Radial search** không được hỗ trợ trên NextGen vector index sử dụng mức nén **32x**.

---

## Quy trình thiết lập & Truy vấn mẫu (Workflow & API)

1. **Quyền IAM tối thiểu:** Cần các action `aoss:CreateCollection`, `aoss:ListCollections`, `aoss:BatchGetCollection`, `aoss:DeleteCollection`, `aoss:CreateAccessPolicy`, `aoss:ListAccessPolicies`, `aoss:UpdateAccessPolicy`, `aoss:CreateSecurityPolicy`, `iam:ListUsers`, `iam:ListRoles`.
2. **Tạo Collection:** Dùng luồng **NextGen Express Create** (tự động cấu hình encryption, network và data access policies).
3. **Tạo Index (Mapping):** Bật `"index.knn": true` trong `settings`; khai báo trường kiểu `"type": "knn_vector"` kèm `"dimension"` và `"space_type"` (ví dụ `"l2"`).
4. **Filtered Search:** Kết hợp truy vấn `knn` với mệnh đề `"filter"` (`bool` -> `must` -> `query_string`, `range`, `geo_distance`...).

---

## Classic Vector Collections (Thế hệ cũ)

- Sử dụng engine **`nmslib`** mặc định (hoặc `faiss` với thuật toán **`hnsw`**) và trả về cả vector gốc trong kết quả tìm kiếm.
- Hỗ trợ **Faiss 16-bit scalar quantization** (chuyển đổi 32-bit float sang 16-bit), **binary vectors**, và **disk-based vector search** để tiết kiệm RAM.
- **Hạn chế của Classic Vector Collections:**
  - Không hỗ trợ engine **Apache Lucene ANN**.
  - Với Faiss chỉ hỗ trợ thuật toán **HNSW** (không hỗ trợ **IVF** hoặc **IVFQ**).
  - Không hỗ trợ API `warmup`, `stats`, và model training APIs; không hỗ trợ inline/stored scripts.
  - Không hiển thị index count trên AWS Console.
  - **`refresh_interval` là 60 giây**.
- **Billion-scale workloads:** Hỗ trợ hàng tỷ vector nhờ auto scaling không cần reindex. Giới hạn mặc định **200 OCUs** (có thể liên hệ AWS Support để tăng hạn mức cho tải hàng triệu/tỷ vector nhiều chiều).
