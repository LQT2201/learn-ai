# Amazon OpenSearch Serverless là gì? / What is Amazon OpenSearch Serverless?

- **Source URL:** https://docs.aws.amazon.com/opensearch-service/latest/developerguide/serverless-overview.html

---

## Tổng quan (Overview)

**Amazon OpenSearch Serverless** là tùy chọn **on-demand, serverless** của Amazon OpenSearch Service giúp loại bỏ việc cấp phát, cấu hình và tinh chỉnh cụm (cluster) thủ công.
- **Collection (Bộ sưu tập):** Đơn vị quản lý gồm một nhóm các OpenSearch indexes phục vụ cùng một workload.
- **Bảo mật & Tương thích:**
  - Mọi giao tiếp với endpoint và giữa các thành phần nội bộ đều mã hóa truyền tải bằng **TLS 1.2**.
  - Hỗ trợ **OpenSearch Dashboards** và tự động nâng cấp phiên bản OpenSearch (client phải tương thích với **OpenSearch 3.x**).

---

## Kiến trúc tách rời (Decoupled Architecture) & OCUs

Khác với cụm OpenSearch truyền thống (compute và storage gắn chặt trên cùng instance), OpenSearch Serverless **tách rời hoàn toàn** các thành phần:
1. **Indexing (Ingest) compute units:** Tiếp nhận dữ liệu ghi vào và đẩy các index xuống lưu trữ chính trên **Amazon S3**.
2. **Search (Query) compute units:** Tải dữ liệu index trực tiếp từ **Amazon S3** (nếu chưa có trong local cache) để thực hiện tìm kiếm và tổng hợp (**aggregations**).
3. **Lợi ích:** Scale độc lập giữa **search**, **indexing** và **storage (S3)**; cô lập tài nguyên để hoạt động ghi (ingest) và truy vấn (query) chạy đồng thời không tranh chấp tài nguyên.

- **Đơn vị năng lực tính toán — OCU (OpenSearch Compute Unit):**
  - **1 OCU = 6 GiB RAM + vCPU tương ứng + băng thông truyền dữ liệu tới Amazon S3**.
  - OCU được cấp phát riêng biệt cho search và indexing, tự động scale up/down trong giới hạn (**capacity limits**) bạn cấu hình.

---

## 3 Loại Collection (Collection Types)

> **Lưu ý quan trọng:** Bạn phải chọn loại collection khi tạo và **không thể thay đổi loại collection sau khi đã tạo**.

| Loại Collection | Mục đích sử dụng (Use Case) | Tầng lưu trữ (Storage) | Khác biệt / Hạn chế kỹ thuật |
| :--- | :--- | :--- | :--- |
| **Time series** | Phân tích log (Log analytics) dữ liệu chuỗi thời gian bán cấu trúc theo thời gian thực | **Hot + Warm storage** (dữ liệu mới nhất ở Hot để truy vấn nhanh) | Không cho phép index bằng **custom document ID** hoặc cập nhật bằng **upsert** (chỉ update theo document ID có sẵn); không dùng được `k-NN` index |
| **Search** | Tìm kiếm toàn văn (**Full-text search**) cho hệ thống nội bộ hoặc e-commerce | **100% Hot storage** | Không dùng được `k-NN` index |
| **Vector search** | Tìm kiếm ngữ nghĩa (**Semantic search**) trên vector embeddings cho **GenAI** (chatbots, RAG, fraud detection) | **100% Hot storage** | Hỗ trợ `k-NN` index để tìm kiếm tương đồng vector |

---

## Giới hạn & Hạn chế quan trọng (Limitations — Exam Traps)

- **Không hỗ trợ di chuyển tự động:** Không có cơ chế migrate tự động từ managed OpenSearch domain sang serverless collection — bắt buộc phải **reindex** dữ liệu.
- **Không hỗ trợ Cross-account access:** Không thể đưa collection của AWS account khác vào encryption policy hoặc data access policy.
- **Không hỗ trợ Cross-Region search và replication.**
- **Snapshots:** Chỉ hỗ trợ **automated snapshots**, **không hỗ trợ manual snapshots**.
- **Plugins & API:** Không hỗ trợ custom OpenSearch plugins; một số API và plugin open-source bị giới hạn.
- **Refresh interval & Sharding:** Không thể tự chỉnh số lượng shards hay **refresh interval** (khoảng **~10 giây** cho collection search và time series; OpenSearch Serverless tự động quản lý chiến lược sharding).
