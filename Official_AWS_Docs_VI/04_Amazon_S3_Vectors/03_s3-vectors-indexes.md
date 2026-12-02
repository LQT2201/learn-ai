# Vector Indexes trong Amazon S3 Vectors / Vector indexes

- **Source URL:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-indexes.html

---

## 1. Khái niệm & Lưu ý bất biến (Immutability)

**Vector indexes** là tài nguyên nằm trong vector bucket, dùng để lưu trữ và tổ chức dữ liệu vector phục vụ tìm kiếm tương đồng (similarity search), toàn văn (full-text) và kết hợp (hybrid).

> **Lưu ý quan trọng cho bài thi:** Sau khi tạo vector index, bạn **KHÔNG THỂ cập nhật** các tham số sau:
> - Vector index name (tên index)
> - Dimension (số chiều vector)
> - Distance metric (độ đo khoảng cách)
> - Non-filterable metadata keys (các khóa metadata không dùng để lọc)
>
> Để thay đổi bất kỳ giá trị nào trong số này, bạn bắt buộc phải **tạo một vector index mới**.

**Định dạng ARN của Vector Index:**

```text
arn:aws:s3vectors:region:account-id:bucket/bucket-name/index/index-name
```

## 2. Quy tắc đặt tên (Naming Requirements)

- Phải **duy nhất trong phạm vi vector bucket** (unique within the vector bucket).
- Độ dài từ **3 đến 63 ký tự**.
- Ký tự hợp lệ: chữ thường (`a-z`), chữ số (`0-9`), dấu gạch nối (`-`), và dấu chấm (`.`).
- Phải **bắt đầu và kết thúc** bằng một chữ cái hoặc chữ số.

## 3. Số chiều (Dimension Requirements)

- **Dimension** là số lượng giá trị (phần tử) trong một vector. Mọi vector thêm vào index phải có **đúng số chiều này**.
- Giá trị phải là số nguyên từ **1 đến 4,096** (`1` – `4096`).
- Số chiều càng lớn thì dung lượng lưu trữ yêu cầu càng nhiều.

## 4. Độ đo khoảng cách (Distance Metric Options)

Nên chọn distance metric theo khuyến nghị của **embedding model** đang dùng để đạt độ chính xác cao nhất:

| Distance Metric | Cách đo | Khi nào nên dùng |
| --- | --- | --- |
| **`Cosine`** | Đo cosin góc giữa hai vector | Tốt nhất cho các vector đã chuẩn hóa (**normalized vectors**) và khi **hướng (direction)** quan trọng hơn độ lớn (magnitude). |
| **`Euclidean`** | Đo khoảng cách đường thẳng giữa hai vector | Tốt nhất khi cả **hướng (direction)** và **độ lớn (magnitude)** đều quan trọng. |

## 5. Non-filterable Metadata Keys

Mặc định mọi metadata key đều có thể dùng để lọc (`filterable`). Bạn có thể khai báo một số key là **non-filterable** để lưu ngữ cảnh đi kèm (ví dụ: văn bản gốc / source text, timestamps, source URLs, mô tả) mà không tốn hạn mức dung lượng của filterable metadata.

- **Không thể lọc/tìm kiếm:** Chỉ có thể truy xuất (retrieve) sau khi truy vấn tìm thấy vector.
- **Ràng buộc:**
  - Tên key phải **duy nhất trong vector index**.
  - Độ dài tên key từ **1 đến 63 ký tự**.
  - **Không thể sửa đổi** sau khi tạo index.
  - Tối đa **10 non-filterable metadata keys** trên mỗi vector index.

## 6. Full-text Search Metadata Keys

Cho phép bật tìm kiếm toàn văn (tính điểm **BM25 — Best Matching 25**) trên một metadata key để chạy full-text và hybrid queries:

- **Điều kiện chế độ index:** Chỉ hỗ trợ trên **`ENHANCED` indexes** (nếu đang dùng `CLASSIC` thì phải nâng cấp lên `ENHANCED` trước).
- **Analyzer:** Mặc định dùng **standard analyzer**; có thể chọn **language-specific analyzer** (hỗ trợ **10 ngôn ngữ**).
- **Cập nhật cấu hình:** Có thể cấu hình lúc tạo index hoặc trên index đã tồn tại. Tuy nhiên **không thể sửa trực tiếp** cấu hình full-text đang có (như đổi analyzer) — muốn đổi phải **xóa key và thêm lại**.

## 7. Chế độ Index Mode (`ENHANCED` vs. `CLASSIC`)

Mỗi vector index có một `index mode` quyết định khả năng truy vấn và lọc:

- **`ENHANCED`** (khuyến nghị cho hầu hết mọi workload): Cho **recall cao hơn** trên filtered queries (nhờ pre-filtering) và hỗ trợ thêm toán tử lọc (như `$startsWith`) cũng như full-text search.
- **`CLASSIC`**: Đánh giá bộ lọc song song với tìm kiếm vector (tandem), giới hạn filterable metadata thấp hơn.
- **Quy tắc kế thừa mặc định theo ngày tạo bucket:**
  - Vector bucket tạo **từ ngày 30/09/2026 trở đi** có default index mode là **`ENHANCED`** và **không thể tạo index `CLASSIC`** bên trong.
  - Vector bucket tạo **trước ngày 30/09/2026** có default index mode là **`CLASSIC`** để giữ tính nhất quán cho các index cũ.
- **API quản lý:**
  - Đọc/đổi mode của index: `GetIndex`, `UpdateIndexMode`.
  - Đọc/đổi mode mặc định của bucket (chỉ áp dụng cho index tạo về sau): `GetVectorBucket`, `PutVectorBucketDefaultIndexMode`.
