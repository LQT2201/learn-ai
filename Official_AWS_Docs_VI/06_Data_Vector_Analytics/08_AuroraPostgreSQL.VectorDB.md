# Sử dụng Aurora PostgreSQL làm Knowledge Base cho Amazon Bedrock / Using Aurora PostgreSQL as a Knowledge Base for Amazon Bedrock

- **Source URL:** https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/AuroraPostgreSQL.VectorDB.html

---

## Tổng quan kiến trúc (RAG Workflow)

**Amazon Aurora PostgreSQL** có thể đóng vai trò là **vector store** cho **Knowledge Base for Amazon Bedrock** trong kiến trúc **Retrieval Augmented Generation (RAG)**:
- Knowledge Base tự động lấy dữ liệu văn bản phi cấu trúc từ **Amazon S3**, chia nhỏ thành **chunks**, tạo **vector embeddings**, và lưu vào Aurora PostgreSQL.
- **Agents for Amazon Bedrock** (hoặc ứng dụng GenAI) truy vấn vector store để bổ sung ngữ cảnh cho Foundation Models (FMs).

---

## Điều kiện tiên quyết bắt buộc (Prerequisites — Exam-Critical)

1. **Phiên bản Aurora PostgreSQL hỗ trợ `pgvector` >= 0.5.0** (hỗ trợ **HNSW indexing**):
   - Aurora PostgreSQL **16 trở lên** (tất cả phiên bản)
   - Aurora PostgreSQL **15**: `15.4` trở lên
   - Aurora PostgreSQL **14**: `14.9` trở lên
   - Aurora PostgreSQL **13**: `13.12` trở lên
2. **Bật RDS Data API:** Bắt buộc bật **RDS Data API** trên DB cluster để Amazon Bedrock có thể truy vấn trực tiếp qua HTTP API (cũng cho phép dùng RDS console query editor).
3. **AWS Secrets Manager:** Lưu thông tin đăng nhập DB user trong **AWS Secrets Manager** (lấy **Secret ARN**).

---

## Các bước cấu hình cơ sở dữ liệu (Database Setup Steps)

### 1. Cài đặt extension `pgvector`
Đăng nhập bằng master user và chạy:
```sql
CREATE EXTENSION IF NOT EXISTS vector;
SELECT extversion FROM pg_extension WHERE extname='vector';
```

### 2. Tạo Schema và Role cho Bedrock
```sql
CREATE SCHEMA bedrock_integration;
CREATE ROLE bedrock_user WITH PASSWORD 'password' LOGIN;
GRANT ALL ON SCHEMA bedrock_integration TO bedrock_user;
```

### 3. Tạo Bảng (Table Schema chuẩn)
Đăng nhập bằng `bedrock_user` và tạo bảng (4 cột đầu là **bắt buộc**, cột `custom_metadata` là **tùy chọn** nhưng khuyên dùng cho **metadata filtering**):
```sql
CREATE TABLE bedrock_integration.bedrock_kb (
  id uuid PRIMARY KEY,
  embedding vector(n),
  chunks text,
  metadata json,
  custom_metadata jsonb
);
```
- **Chọn số chiều `vector(n)` theo Embedding Model:**
  - **Amazon Titan Text Embeddings v2:** `vector(1024)`, `vector(512)`, hoặc `vector(256)`
  - **Amazon Titan Multimodal Embeddings G1 (v1.2):** `vector(1536)`
  - **Cohere Embed** & **Cohere Embed Multilingual v3:** `vector(1024)`
- Lưu ý: Nếu không tạo cột `custom_metadata` (`jsonb`), bạn phải tự tạo cột riêng cho từng thuộc tính metadata trước khi ingest dữ liệu.

### 4. Tạo các Index bắt buộc (Required Indexes)
- **HNSW Vector Index (dùng cosine operator):**
  ```sql
  CREATE INDEX ON bedrock_integration.bedrock_kb USING hnsw (embedding vector_cosine_ops);
  ```
  *(Với `pgvector` >= 0.6.0 hỗ trợ build index song song, AWS khuyến nghị thêm `WITH (ef_construction=256)`).*
- **Full-text Index trên `chunks` (GIN index):**
  ```sql
  CREATE INDEX ON bedrock_integration.bedrock_kb USING gin (to_tsvector('simple', chunks));
  ```
- **Metadata Index trên `custom_metadata` (GIN index, nếu có cột này):**
  ```sql
  CREATE INDEX ON bedrock_integration.bedrock_kb USING gin (custom_metadata);
  ```

---

## Thông tin cần cung cấp cho Amazon Bedrock Console

Khi tạo Knowledge Base trên Bedrock, cần chuẩn bị:
1. **Amazon Aurora DB cluster ARN**
2. **AWS Secrets Manager Secret ARN**
3. **Database name** (ví dụ: `postgres`)
4. **Schema-qualified Table name** (ví dụ: `bedrock_integration.bedrock_kb`) và ánh xạ tên các cột (`id`, `chunks`, `embedding`, `metadata`, `custom_metadata`).
