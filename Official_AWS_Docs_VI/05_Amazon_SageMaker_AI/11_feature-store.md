# Tạo, lưu trữ và chia sẻ đặc trưng với Feature Store - Amazon SageMaker AI / Create, store, and share features with Feature Store - Amazon SageMaker AI

- **Source URL:** https://docs.aws.amazon.com/sagemaker/latest/dg/feature-store.html

---

## Tổng quan (Overview)
**Amazon SageMaker Feature Store** là kho lưu trữ tập trung để tạo, lưu trữ, chia sẻ và quản lý các đặc trưng (*features*) cho huấn luyện và suy luận ML.
- **Giảm thiểu Training-Serving Skew:** Đảm bảo cùng một logic xử lý đặc trưng (*feature processor*) được áp dụng nhất quán cho cả giai đoạn training và inference.
- **Khả năng khám phá & tái sử dụng:** Lưu metadata (mô tả, tác giả, nguồn dữ liệu, version, tags) giúp các nhóm trong cùng tài khoản hoặc tổ chức tìm kiếm và tái sử dụng features.
- **Kiến trúc Multi-AZ:** Feature Store được phân tán qua nhiều **Availability Zones (AZs)** để đảm bảo khả năng chịu lỗi (*resilience*).

---

## Khái niệm cốt lõi & Chế độ lưu trữ (Core Concepts & Storage Modes)
- **Feature Group (`FeatureGroup`):** Giống như một bảng gồm các cột là định nghĩa feature (*feature name* + *data type*) và mỗi hàng là một **`Record`** có **`RecordIdentifier`** duy nhất và **`EventTime`**.
  - **Schema có thể tiến hóa (*mutable schema*):** Có thể cập nhật/bổ sung schema sau khi đã tạo Feature Group. Tên Feature Group là duy nhất trong một AWS Region và AWS account.
  - **Cảnh báo bảo mật:** Không đưa thông tin định danh cá nhân (**PII**) hoặc thông tin mật vào tên `FeatureGroup`, mô tả hoặc tags.
- **Hai loại kho lưu trữ (Online vs. Offline Store):**
  1. **Online Store:** Chỉ giữ **bản ghi mới nhất (*latest records*)** cho mỗi `RecordIdentifier`. Tối ưu cho suy luận thời gian thực (*real-time predictions*) cần **độ trễ đọc ở mức mili-giây (*low millisecond latency*)** và thông lượng ghi cao (*high throughput writes*). Có thể truy vấn nối (*join*) nhiều `FeatureGroups` ngay trong ứng dụng client.
  2. **Offline Store:** Kho lưu trữ chỉ nối thêm (**append-only**) giữ **toàn bộ lịch sử (*historical database*)** các giá trị feature trong **Amazon S3 bucket** của bạn dưới định dạng **Parquet** (phân vùng prefix theo `event time`). Phục vụ khám phá dữ liệu, huấn luyện mô hình (*time-travel / point-in-time extraction*), và suy luận hàng loạt (*batch inference*), hỗ trợ truy vấn qua **Amazon Athena** và **SageMaker Data Wrangler**.
  3. **Online and Offline:** Kết hợp cả hai chế độ trên.

---

## Nạp dữ liệu & API (Data Ingestion & Operations)
1. **Streaming Ingestion (Nạp luồng / Đồng bộ):**
   - Dùng cho nguồn streaming (như Amazon MSK, Amazon Kinesis) hoặc cập nhật tức thời (*streaming features*).
   - Gọi API đồng bộ **`PutRecord`** để đẩy từng bản ghi hoặc lô nhỏ, đảm bảo độ tươi mới dữ liệu cao nhất (*high freshness*).
2. **Batch Ingestion (Nạp hàng loạt):**
   - Xử lý lô lớn (hàng triệu dòng trở lên) qua **SageMaker Processing job** (ví dụ notebook xuất từ Data Wrangler) hoặc truy vấn S3 bằng Athena để nạp vào Offline Store (và cả Online Store nếu bật chế độ kết hợp).
3. **Xóa bản ghi (`DeleteRecord`):**
   - Gọi API **`DeleteRecord`** để xóa một `Record` khỏi Online Store; thao tác này đồng thời **ghi thêm một bản ghi đánh dấu đã xóa vào Offline Store** (bảo toàn lịch sử append-only).
