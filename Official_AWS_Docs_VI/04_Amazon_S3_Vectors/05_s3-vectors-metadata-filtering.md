# Lọc Metadata trong Amazon S3 Vectors / Metadata filtering

- **Source URL:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-metadata-filtering.html

---

## 1. Phân loại Metadata & Cơ chế lọc theo Index Mode

S3 Vectors hỗ trợ 4 kiểu dữ liệu metadata: **`string`**, **`number`**, **`boolean`**, và **`list`**. Tất cả metadata đều mặc định là **filterable** trừ khi khai báo là **non-filterable** khi tạo index.

| Đặc điểm | `ENHANCED` Index | `CLASSIC` Index |
| --- | --- | --- |
| **Cơ chế lọc** | **Pre-filtering** (lọc trước, rồi chỉ chạy vector search trên tập vector khớp filter) | **Tandem evaluation** (tìm top-K tương đồng và kiểm tra điều kiện filter đồng thời) |
| **Recall khi ít kết quả khớp** | Cao nhờ pre-filtering | Dễ trả về ít hơn `topK` kết quả khi số vector khớp rất ít |
| **Giới hạn filterable metadata / vector** | Tối đa **40 KB** (mỗi giá trị `string` hoặc phần tử trong `string list` tối đa **2 KB**) | Tối đa **2 KB** |
| **Thời điểm áp dụng mặc định** | Bucket tạo từ **30/09/2026** trở đi | Bucket tạo **trước 30/09/2026** |

> Nếu metadata vượt giới hạn kích thước, API **`PutVectors`** trả về lỗi **`400 Bad Request`**.

## 2. Các toán tử lọc được hỗ trợ (Filter Operators)

| Toán tử | Kiểu đầu vào hợp lệ | Mô tả |
| --- | --- | --- |
| **`$eq`** | `String`, `Number`, `Boolean` | So khớp chính xác. Nếu metadata là array, trả về `true` khi giá trị khớp **bất kỳ phần tử nào** trong array. (Mặc định nếu viết `{"genre": "documentary"}` không ghi toán tử). |
| **`$ne`** | `String`, `Number`, `Boolean` | Khác (`!=`). |
| **`$gt`** | `Number` | Lớn hơn (`>`). |
| **`$gte`** | `Number` | Lớn hơn hoặc bằng (`>=`). |
| **`$lt`** | `Number` | Nhỏ hơn (`<`). |
| **`$lte`** | `Number` | Nhỏ hơn hoặc bằng (`<=`). |
| **`$startsWith`** | `String` | Khớp tiền tố (prefix match, ví dụ `{"s3_path": {"$startsWith": "/marketing/"}}`). **Yêu cầu hành vi `ENHANCED`** (trên `ENHANCED` index, hoặc `CLASSIC` index có truyền `queryMode="ENHANCED"`). |
| **`$in`** | Mảng nguyên thủy khác rỗng | Khớp bất kỳ giá trị nào trong mảng. |
| **`$nin`** | Mảng nguyên thủy khác rỗng | Không khớp giá trị nào trong mảng. |
| **`$exists`** | `Boolean` | Kiểm tra khóa metadata có tồn tại hay không (`true`/`false`). |
| **`$and`** | Mảng các bộ lọc khác rỗng | Kết hợp logic `AND` nhiều điều kiện. |
| **`$or`** | Mảng các bộ lọc khác rỗng | Kết hợp logic `OR` nhiều điều kiện. |

Có thể gộp nhiều điều kiện trên cùng một trường, ví dụ: `{"price": {"$gte": 10, "$lte": 50}}`.

## 3. Giới hạn Filter Constraints trên `ENHANCED` Index

- Trên `ENHANCED` index, một truy vấn tối đa **100 filter constraints**.
- **Cách đếm constraint:** Mỗi giá trị được đánh giá trong filter tính là 1 constraint:
  - `{"category": "electronics"}` = **1** constraint.
  - `{"region": {"$in": ["us-east-1", "us-west-2", "eu-west-1"]}}` = **3** constraints.
  - `{"$and": [{"category": "electronics"}, {"price": {"$lte": 500}}]}` = **2** constraints.
- Giới hạn này chỉ áp dụng cho `ENHANCED` indexes.

## 4. Non-filterable Metadata & Hiệu năng lọc

- **Non-filterable metadata:**
  - Phải khai báo lúc tạo index (không thể đổi thành filterable sau này); tên key tối đa **63 ký tự**.
  - Không thể dùng trong `filter`, nhưng trả về cùng kết quả qua `return-metadata` (`returnMetadata`) hoặc xuất ra bằng **`ListVectors`**.
  - Dùng để lưu đoạn văn bản lớn (text chunks), mô tả ảnh, thông số sản phẩm mà không làm phình hạn mức filterable metadata.
- **Yếu tố làm tăng độ trễ trên `ENHANCED` index:** (1) kích thước vector index lớn hơn, (2) filter khớp tỷ lệ vector lớn hơn trong index, và (3) filter có nhiều constraints hơn.
