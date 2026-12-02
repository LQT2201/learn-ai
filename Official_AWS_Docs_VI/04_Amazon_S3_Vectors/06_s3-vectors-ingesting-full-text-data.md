# Nạp dữ liệu Full-text Searchable vào Vectors / Adding full-text searchable content to your vectors

- **Source URL:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-ingesting-full-text-data.html

---

## 1. Quy trình nạp dữ liệu (Ingestion Flow)

Nội dung phục vụ tìm kiếm toàn văn (full-text search) được lưu dưới dạng **metadata** gắn kèm vector thông qua API **`PutVectors`** (AWS SDK hoặc AWS CLI `aws s3vectors put-vectors`):

1. **Cấu hình trước trên index:** Khai báo các khóa metadata hỗ trợ tìm kiếm toàn văn trong `textSearchConfigurations` của index (khi tạo index hoặc cập nhật trên index hiện có).
2. **Ghi vector kèm metadata:** Mỗi vector gồm `key` duy nhất, `data` (`{"float32": [...]}`), và `metadata` (key-value pairs).
3. **Tự động tách từ & đánh chỉ mục (Tokenization & Indexing):** Khi ghi, S3 Vectors tự động phân tích văn bản của các trường thuộc `textSearchConfigurations` thành tokens bằng **standard analyzer** (mặc định) hoặc **language analyzer** đã cấu hình.
4. **Tính nhất quán & Tối ưu batch:** Thao tác ghi có tính **strongly consistent** (truy vấn thấy ngay dữ liệu mới nhất). Nên ghi theo lô lớn (**large batches**) tới mức tối đa cho phép mỗi request (tối đa 500 vectors/request, 20 MiB) để tối ưu chi phí và throughput.

## 2. Kết hợp Filterable và Non-filterable cho Full-text Search

Một trường metadata có thể vừa filterable vừa full-text searchable, hoặc chỉ full-text searchable:

- **Trường vừa lọc vừa full-text (ví dụ `title`):** Không đưa vào `nonFilterableMetadataKeys` → vừa dùng được trong `filter`, vừa chạy được full-text search (nhưng chịu giới hạn kích thước nhỏ hơn của filterable metadata).
- **Trường văn bản lớn chỉ dùng để full-text search (ví dụ `passage_body`):** Khai báo trong **`nonFilterableMetadataKeys`** khi tạo index → không lọc bằng metadata filter được, nhưng lưu được kích thước lớn hơn (tối đa **100 KB** trên `ENHANCED` index) để tìm kiếm toàn văn và trả về trong RAG.

## 3. Lưu ý kỹ thuật quan trọng (Considerations)

- **Kiểu dữ liệu hợp lệ:** S3 Vectors chỉ lập chỉ mục full-text cho kiểu **`string`** và **`list of string`**. Nếu ghi giá trị không phải chuỗi (non-string) vào trường cấu hình full-text, dữ liệu vẫn được lưu và truy xuất được, nhưng **bị loại khỏi chỉ mục tìm kiếm**.
- **Giới hạn độ dài token (255 bytes):** Bất kỳ từ (word/token) nào dài hơn **255 bytes** sẽ **bị loại khỏi full-text index và không tìm được qua full-text query** (dù vẫn được lưu trữ và đọc lại bình thường).
  - **Khuyến nghị thiết kế:** Đối với các mã định danh dài (long identifiers), hãy lưu dưới dạng **filterable metadata** và dùng exact-match filter (`$eq`) thay vì full-text search.
