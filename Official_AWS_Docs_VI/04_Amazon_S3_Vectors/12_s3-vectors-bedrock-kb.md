# Tích hợp S3 Vectors với Amazon Bedrock Knowledge Bases / Using S3 Vectors with Amazon Bedrock Knowledge Bases

- **Source URL:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-bedrock-kb.html

---

## 1. Tổng quan tích hợp & Trường hợp sử dụng

S3 Vectors tích hợp với **Amazon Bedrock Knowledge Bases** và **Amazon SageMaker AI Unified Studio** để cung cấp quy trình **RAG end-to-end được quản lý hoàn toàn** (Bedrock tự động lấy dữ liệu từ S3 data source -> chia text blocks -> tạo embeddings -> lưu vào S3 vector index -> truy xuất và sinh câu trả lời kèm trích dẫn).

- **Hiệu năng & Lợi ích:** Độ trễ dưới 1 giây cho cold query và thấp tới **100 ms** cho warm query; quản lý vector tự động mà không cần gọi trực tiếp S3 Vectors APIs.
- **Khi nào nên dùng:**
  - Cần lưu trữ vector tối ưu chi phí cho tập dữ liệu lớn (văn bản và hình ảnh như tài liệu hướng dẫn, chính sách) và chấp nhận độ trễ dưới 1 giây thay vì yêu cầu độ trễ cực thấp.
  - Muốn dùng giao diện quen thuộc của Bedrock (`Retrieve`, `RetrieveAndGenerate`, `IngestKnowledgeBaseDocuments`) và hưởng độ bền dài hạn của S3.

## 2. Quyền IAM, Mã hóa & Cách khởi tạo

- **IAM Service Role:** Có thể để Bedrock tự tạo service role hoặc dùng **custom role**. Custom role bắt buộc phải có quyền gọi API của cả **S3 Vectors** và **AWS KMS**; nên kết hợp thêm **vector bucket policy** để giới hạn quyền truy cập bucket/index chỉ cho custom role đó.
- **2 cách tạo Knowledge Base với S3 Vectors:**
  1. **Amazon Bedrock Console:** Chọn `"S3 vector bucket"` làm vector store:
     - *Quick create a new vector store:* Bedrock tự tạo vector bucket và vector index. Mặc định mã hóa bằng **SSE-S3** (server-side encryption with Amazon S3 managed keys), tùy chọn chuyển sang **AWS KMS**.
     - *Choose a vector store you have created:* Chọn vector bucket và vector index đã tạo sẵn trong tài khoản.
  2. **Amazon SageMaker AI Unified Studio:** Tạo và quản lý Knowledge Base dùng S3 Vectors trong môi trường notebook tích hợp cùng các dịch vụ ML & analytics khác.

## 3. Đồng bộ dữ liệu & Chính sách xóa (Data Deletion Policies)

- **Best practice:** Tạo một **vector store riêng cho mỗi knowledge base** để đảm bảo đồng bộ dữ liệu chính xác (ingestion job sync hoặc `IngestKnowledgeBaseDocuments`).
- **Chính sách xóa khi xóa Knowledge Base hoặc Data Source:**
  - **`Delete` (mặc định):** Tự động xóa toàn bộ vectors trong vector index và vector bucket.
  - **`Retain`:** Giữ lại dữ liệu vector sau khi xóa tài nguyên Knowledge Base.

## 4. Các giới hạn quan trọng khi dùng với Bedrock Knowledge Bases (Exam Traps)

| Giới hạn | Chi tiết kỹ thuật |
| --- | --- |
| **Chỉ hỗ trợ Semantic Search** | **Không hỗ trợ hybrid search** khi tích hợp qua Amazon Bedrock Knowledge Bases (dù S3 Vectors gốc có hỗ trợ). |
| **Giới hạn Custom Metadata chặt hơn** | Tối đa **1 KB custom metadata** và tối đa **35 metadata keys** cho mỗi vector (thấp hơn mức 40 KB/100 KB và 50 keys của S3 Vectors thuần). |
| **Ràng buộc chiến lược Chunking** | Nếu dùng **hierarchical chunking** với số lượng token quá lớn, mối quan hệ parent-child và ngữ cảnh phân cấp (được lưu vào non-filterable metadata) có thể **vượt quá giới hạn kích thước metadata**. |
| **Chỉ hỗ trợ Floating-point Vectors** | **Không hỗ trợ binary vector embeddings**. |
