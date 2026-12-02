# Theo dõi dữ liệu đã xử lý bằng Job Bookmarks / Tracking processed data using job bookmarks

- **Source URL:** https://docs.aws.amazon.com/glue/latest/dg/monitor-continuations.html

---

## Tổng quan (Overview)

**Job bookmark** là thông tin trạng thái (**persisted state**) do AWS Glue lưu lại giữa các lần chạy ETL job nhằm theo dõi dữ liệu đã được xử lý, ngăn việc xử lý trùng lặp (**duplicate processing**) và ghi trùng dữ liệu vào đích khi chạy job định kỳ (**scheduled incremental runs**).
- Job bookmark theo dõi trạng thái của các thành phần: **sources**, **transformations**, và **targets/sinks** được gắn kết qua **transformation context** (`transformation_ctx`).
- Lưu ý: **Chỉ source files mới được theo dõi** trong bookmark để lọc dữ liệu mới; target files **không** được tự động xóa khi rewind hoặc reset bookmark.

---

## Nguồn dữ liệu hỗ trợ (Supported Sources)

Job bookmarks hoạt động với **JDBC data sources**, transform **Relationalize**, và các định dạng **Amazon S3** sau:

| Phiên bản AWS Glue | Định dạng nguồn Amazon S3 hỗ trợ |
| :--- | :--- |
| **Version 0.9** | JSON, CSV, Apache Avro, XML |
| **Version 1.0 trở lên** | JSON, CSV, Apache Avro, XML, **Parquet, ORC** |

---

## Các tùy chọn tham số Job Bookmark (Job Bookmark Options)

Được truyền dưới dạng job parameter khi khởi chạy job:

1. **Enable:** Cập nhật trạng thái sau mỗi lần chạy thành công để ghi nhớ checkpoint; lần chạy sau chỉ xử lý dữ liệu mới kể từ checkpoint cuối.
2. **Disable (Mặc định):** Không sử dụng bookmark; job luôn xử lý **toàn bộ tập dữ liệu**.
3. **Pause:** Xử lý dữ liệu tăng dần (**incremental data**) kể từ lần chạy thành công cuối cùng (hoặc trong khoảng run ID chỉ định) **nhưng không cập nhật trạng thái bookmark**. Có 2 sub-options (nếu dùng phải truyền **cả hai**):
   - `job-bookmark-from <from-value>`: Run ID mốc đầu (dữ liệu đến hết run này bị bỏ qua).
   - `job-bookmark-to <to-value>`: Run ID mốc cuối (xử lý dữ liệu sau `from-value` cho tới hết run này; dữ liệu sau mốc này bị loại trừ).

---

## Quy tắc theo loại nguồn (Source-Specific Rules)

### Amazon S3 Sources
- AWS Glue kiểm tra **last modified time** (thời gian chỉnh sửa cuối cùng) của S3 object để xác định file mới hoặc file đã bị sửa đổi từ lần chạy trước (nếu file bị sửa đổi, nó sẽ được xử lý lại).

### JDBC Sources
- Dùng một hoặc nhiều cột làm **bookmark keys** (gộp thành compound key).
- Mặc định dùng **primary key** (khóa chính) với điều kiện nó **tăng hoặc giảm tuần tự không có khoảng trống** (sequentially increasing/decreasing with no gaps).
- Có thể chỉ định cột bookmark key trong script.
- **Hạn chế quan trọng:** Không hỗ trợ tên cột phân biệt hoa thường (**case-sensitive names**) làm bookmark keys.

---

## Quản lý vòng đời & Cơ chế vận hành (Lifecycle & Internals)

- **Rewind (Tua lại):** Có thể tua bookmark của Spark ETL job về bất kỳ run trước đó nào để phục vụ **data backfilling** (xử lý bù dữ liệu).
- **Reset:** Để xử lý lại toàn bộ dữ liệu từ đầu, reset bookmark qua Console, API `ResetJobBookmark` (`reset_job_bookmark`), hoặc CLI:
  ```bash
  aws glue reset-job-bookmark --job-name my-job-name
  ```
- **Xóa job:** Nếu xóa AWS Glue job, job bookmark gắn với job đó cũng bị xóa theo.
- **Vòng đời lưu trữ trạng thái (Atomic commit):**
  - `job.init`: Đọc trạng thái mới nhất (keyed by `job_name` + `version_number`).
  - `job.commit`: Lưu toàn bộ `states` theo từng `transformation_ctx` một cách **atomic** (nguyên tử).
  - Các chỉ số theo dõi: `run_number` (tăng đơn điệu theo mỗi lần chạy **thành công**), `attempt_number` (tăng khi chạy lại sau lần thất bại), `version_number` (tăng theo mỗi lần cập nhật bookmark).

---

## Best Practices (Thực hành tốt nhất cho bài thi)

1. **Không đổi đường dẫn nguồn mà giữ nguyên `transformation_ctx`:** Nếu đổi input S3 path từ A sang B mà không đổi `transformation_ctx`, Glue sẽ dùng state cũ và có thể bỏ sót file ở path B.
2. **Dùng Data Catalog table thay vì đọc trực tiếp từ options:** Giúp quản lý partition tự động tốt hơn khi kết hợp **crawlers** và lọc phân vùng bằng **pushdown predicate**.
3. **Tránh lỗi Driver OOM (Out-of-Memory) trên tập dữ liệu lớn:** Bookmark mặc định liệt kê toàn bộ file dưới mỗi partition trong bộ nhớ driver. Nếu một partition có quá nhiều file, hãy bật **AWS Glue Amazon S3 file lister** để tránh tràn bộ nhớ Java heap.
