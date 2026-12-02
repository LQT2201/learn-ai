# Giới hạn và Hạn mức của Amazon S3 Vectors / Limitations and restrictions

- **Source URL:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-limitations.html

---

Tổng hợp toàn bộ giới hạn kỹ thuật (limitations & restrictions) cần nắm cho kỳ thi AWS MLA-C002:

## 1. Giới hạn Tài nguyên & Cấu trúc Vector (Storage & Schema Limits)

| Hạng mục | Giới hạn |
| --- | --- |
| **Vector buckets / AWS Region / tài khoản** | **10,000** |
| **Vector indexes / vector bucket** | **10,000** |
| **Vectors / vector index** | Tối đa **2 tỷ (2 billion)** |
| **Số chiều (Dimension) / vector** | **1 đến 4,096** |

## 2. Giới hạn Metadata (Metadata Limits)

| Hạng mục | `ENHANCED` Index | `CLASSIC` Index |
| --- | --- | --- |
| **Tổng metadata / vector** | Tối đa **100 KB** | Tối đa **40 KB** |
| **Tổng số metadata keys / vector** | Tối đa **50** | Tối đa **50** |
| **Filterable metadata / vector** | Tối đa **40 KB** | Tối đa **2 KB** |
| **Giá trị string trong filterable metadata** (gồm từng phần tử của string list) | Tối đa **2 KB** / giá trị | Tối đa **2 KB** / giá trị |
| **Non-filterable metadata keys / vector index** | Tối đa **10** | Tối đa **10** |
| **Kích thước tối đa 1 trường non-filterable metadata** | Tối đa **100 KB** | Tối đa **40 KB** |
| **Full-text searchable metadata keys / index** | Tối đa **10** | Không hỗ trợ (cần nâng cấp lên `ENHANCED`) |
| **Kích thước tối đa 1 trường full-text searchable metadata** | **100 KB** | Không hỗ trợ |

## 3. Giới hạn API, Thông lượng & Phân trang (API, Throughput & Pagination Limits)

| Hạng mục | Giới hạn |
| --- | --- |
| **Tổng số request `PutVectors` + `DeleteVectors` / giây / index** | Tối đa **1,000 req/s** |
| **Tổng số vector chèn + xóa / giây / index** | Tối đa **2,500 vectors/s** |
| **Thông lượng tối đa cho `PutVectors` và `DeleteVectors`** | Tối đa **140 MBps** |
| **Kích thước Request payload** | Tối đa **20 MiB** |
| **Số vectors / lời gọi `PutVectors`** | Tối đa **500** |
| **Số vectors / lời gọi `DeleteVectors`** | Tối đa **500** |
| **Số vectors / lời gọi `GetVectors`** | Tối đa **100** |
| **Top-K kết quả / request `QueryVectors`** | Tối đa **10,000** |
| **Filter constraints / request `QueryVectors` (`ENHANCED`)** | Tối đa **100** |
| **Số trường full-text metadata tìm kiếm / `QueryVectors`** | Tối đa **10** |
| **Độ dài query text mỗi phần tử `queryTexts`** | Tối đa **1,024 ký tự** |
| **Số kết quả / trang trong `QueryVectors` response** | Tối đa **100** |
| **Số vectors liệt kê / trang trong `ListVectors` response** | Tối đa **1,000** |
| **Số segments liệt kê song song trong `ListVectors`** | Tối đa **16** |
| **Số vector buckets liệt kê / trang trong `ListVectorBuckets`** | Tối đa **500** |
| **Số vector indexes liệt kê / trang trong `ListIndexes`** | Tối đa **500** |
