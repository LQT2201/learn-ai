# Tích hợp S3 Vectors với Amazon OpenSearch Service / Using S3 Vectors with OpenSearch Service

- **Source URL:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-opensearch.html

---

S3 Vectors cung cấp **2 mô hình tích hợp** với Amazon OpenSearch để cân bằng giữa **chi phí lưu trữ** và **hiệu năng/tính năng tìm kiếm nâng cao**:

## 1. Xuất dữ liệu sang OpenSearch Serverless (Export to OpenSearch Serverless)

Sao chép vector index từ S3 Vectors sang các collections của **Amazon OpenSearch Serverless** (thao tác trong S3 Console: chọn vector index -> **Advanced search export** -> **Export to OpenSearch**).

- **Khi nào nên dùng:**
  - Cần **hybrid search** kết hợp vector similarity và keyword search.
  - Cần **high query throughput** (lưu lượng truy vấn QPS cao).
  - Cần **low-latency responses** (độ trễ mức millisecond cho ứng dụng real-time).
  - Cần **advanced analytics**: aggregations, faceted search, và complex filtering.
- **Lưu ý quan trọng cho bài thi:**
  - **Chi phí song song:** Dữ liệu được *sao chép* sang OpenSearch Serverless nhưng vẫn *nằm lại* trên S3 Vectors → bạn phải **trả phí cho cả hai dịch vụ** trong thời gian đó.
  - **Point-in-time export:** Chỉ chụp dữ liệu tại thời điểm bắt đầu export; các cập nhật xảy ra trong lúc đang nạp sang OpenSearch có thể không được phản ánh đầy đủ.
  - **One-time operation (không tự đồng bộ):** Export chỉ chạy một lần và **không tự động đồng bộ** với các thay đổi sau này trên S3 Vectors — phải **re-export thủ công** để cập nhật dữ liệu mới.

## 2. Dùng S3 Vectors làm Storage Engine cho OpenSearch Managed Clusters (OpenSearch with S3 Vectors engine)

Sử dụng S3 Vectors làm tầng lưu trữ nền tối ưu chi phí cho **Amazon OpenSearch Managed clusters (managed domains)** trong khi vẫn giữ nguyên các tính năng tìm kiếm của OpenSearch.

- **Cách cấu hình:** Khi tạo index trong một OpenSearch managed domain hiện có, đặt thuộc tính engine thành **`S3_Vectors`**.
- **Khi nào nên dùng:**
  - Cần **hybrid search** và **advanced analytics** (aggregations, faceted search, complex filtering) trên quy trình OpenSearch sẵn có.
  - **Lower query throughput:** Tần suất truy vấn thấp, không liên tục (sporadic).
  - **Higher latency tolerance:** Chấp nhận độ trễ cao hơn để đổi lấy **tiết kiệm chi phí lưu trữ**.

## 3. Bảng so sánh nhanh chọn kiến trúc

| Tiêu chí | Export sang OpenSearch Serverless | OpenSearch Managed với engine `S3_Vectors` |
| --- | --- | --- |
| **Nơi lưu vector phục vụ truy vấn** | Bản sao tại OpenSearch Serverless (bản gốc vẫn ở S3 Vectors) | S3 Vectors (làm storage engine cho OpenSearch Managed domain) |
| **QPS & Độ trễ** | QPS cao, độ trễ rất thấp (millisecond / real-time) | QPS thấp/không đều, chấp nhận độ trễ cao hơn |
| **Đồng bộ dữ liệu** | One-time snapshot export, không tự sync | Đọc/ghi trực tiếp qua OpenSearch index dùng engine `S3_Vectors` |
| **Tối ưu ưu tiên** | Hiệu năng truy vấn tối đa | Tiết kiệm chi phí lưu trữ tối đa trong hệ sinh thái OpenSearch |
