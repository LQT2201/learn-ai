# Đồng bộ và nạp dữ liệu vào Amazon Bedrock Knowledge Base / Sync your data with your Amazon Bedrock knowledge base - Amazon Bedrock

- **Source URL:** https://docs.aws.amazon.com/bedrock/latest/userguide/kb-data-source-sync-ingest.html

---

## Tổng quan (Overview)

Sau khi tạo Knowledge Base, bạn phải chạy **ingestion / sync** để chuyển đổi dữ liệu thô thành vector embeddings và ghi vào vector store. Quá trình sync là **incremental** (gia tăng): Amazon Bedrock chỉ xử lý những tài liệu được thêm mới, chỉnh sửa hoặc xóa kể từ lần sync gần nhất.

---

## Điều kiện tiên quyết trước khi Ingestion (Prerequisites)

- Đã cấu hình kết nối data source, vector embeddings model và vector store.
- Định dạng file thuộc danh sách hỗ trợ và không vượt quá hạn mức **Ingestion job file size** trong Bedrock quotas.
- **Quy tắc cho file metadata (`.metadata.json`):**
  - Tên file metadata phải trùng khớp hoàn toàn tên file gốc kèm phần mở rộng (vd: `doc.pdf.metadata.json`).
  - **OpenSearch Serverless:** Vector index bắt buộc phải dùng engine **`faiss`** (nếu đang dùng `nmslib`, metadata sẽ bị bỏ qua và phải tạo index/KB mới với `faiss`).
  - **Amazon Aurora:** Khuyên dùng một cột **custom metadata field** để lưu toàn bộ metadata và đánh index cột này; nếu không dùng cột chung, bảng index phải có sẵn cột tương ứng cho từng thuộc tính metadata trước khi chạy ingestion.

---

## Cơ chế xử lý khi Resync (How Knowledge Base handles resyncs)

| Kịch bản (Scenario) | Hành vi xử lý |
| --- | --- |
| **Không phát hiện thay đổi** | Bỏ qua tài liệu (skipped). |
| **Nội dung hoặc metadata thay đổi** | Re-ingest toàn bộ tài liệu (re-parse, re-chunk, re-embed, re-index). |
| **Thêm tài liệu mới** | Chỉ ingest tài liệu mới. |
| **Xóa tài liệu** | Xóa tài liệu tương ứng khỏi vector store. |

### Tối ưu hóa chỉ cập nhật Metadata (Metadata-only optimization)
Amazon Bedrock có thể cập nhật metadata mà **không cần re-ingest tài liệu** (lấy vector cũ, gộp metadata mới, ghi lại vào vector store để tiết kiệm chi phí gọi embedding model) **chỉ khi thỏa mãn đồng thời cả 3 điều kiện**:
1. Chỉ có file `.metadata.json` thay đổi; file nội dung không đổi.
2. File nội dung liên kết **không phải là file CSV**.
3. Data source **không sử dụng custom transformation Lambda function**.

### Hành vi riêng với file CSV
File CSV dùng trường `documentStructureConfiguration` trong metadata để quy định các cột nào được lập chỉ mục. Vì Bedrock không thể biết cấu trúc cột có đổi hay không nếu không xử lý lại, **file CSV luôn bị re-ingest toàn bộ** mỗi khi file metadata của nó cập nhật.

---

## API vận hành & Độ trễ đồng bộ (APIs & Eventual Consistency)

Các thao tác build-time API thuộc **Agents for Amazon Bedrock** (`knowledgeBaseId`, `dataSourceId`):
- `StartIngestionJob`: Bắt đầu một job nạp/đồng bộ dữ liệu.
- `StopIngestionJob`: Dừng job đang chạy (`ingestionJobId`); có thể gọi lại `StartIngestionJob` để nạp tiếp phần còn lại.
- `GetIngestionJob`: Kiểm tra trạng thái (`COMPLETE` khi hoàn tất) và đối tượng `statistics` thống kê số tài liệu thành công/thất bại.
- `ListIngestionJobs`: Liệt kê lịch sử job, hỗ trợ `filters` (theo status), `sortBy` (theo thời gian bắt đầu hoặc status), `maxResults` và phân trang qua `nextToken`.

> **Lưu ý về độ trễ sau khi sync:** Sau khi ingestion báo `COMPLETE`, có thể mất **vài phút** để các vector mới thực sự khả dụng khi truy vấn nếu bạn dùng vector store **không phải Amazon Aurora (RDS)**.

---

## Điểm cần nhớ cho kỳ thi (Exam Takeaways)

- Dùng `.metadata.json` với **OpenSearch Serverless** yêu cầu engine **`faiss`** (không phải `nmslib`).
- **Metadata-only optimization** (tránh gọi lại embedding model) **không** hoạt động với **CSV files** hoặc khi có **custom transformation Lambda**.
- Sync là **incremental**; xóa file ở S3 rồi chạy sync sẽ xóa vector tương ứng khỏi vector store.
- Chỉ **Amazon Aurora** phản ánh ngay sau khi job hoàn tất; các vector store khác có độ trễ đồng bộ vài phút.
