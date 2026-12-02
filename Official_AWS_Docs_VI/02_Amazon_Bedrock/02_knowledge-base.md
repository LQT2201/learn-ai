# Truy xuất dữ liệu và tạo phản hồi AI với Amazon Bedrock Knowledge Bases / Retrieve data and generate AI responses with Amazon Bedrock Knowledge Bases - Amazon Bedrock

- **Source URL:** https://docs.aws.amazon.com/bedrock/latest/userguide/knowledge-base.html

---

## Tổng quan (Overview)

**Amazon Bedrock Knowledge Bases** cho phép triển khai **Retrieval Augmented Generation (RAG)** (tạo sinh tăng cường truy xuất) để tích hợp dữ liệu độc quyền (proprietary data) của doanh nghiệp vào ứng dụng generative AI mà không cần huấn luyện lại mô hình. Khi nhận query, Knowledge Base tìm thông tin liên quan trong data source và đưa vào prompt để cải thiện độ chính xác, tính cập nhật và cung cấp **citations** (trích dẫn nguồn).

---

## Hai loại Knowledge Base (Types of Knowledge Bases)

| Tiêu chí | Managed Knowledge Base (Khuyên dùng) | Customer-managed Knowledge Base |
| --- | --- | --- |
| **Quản lý hạ tầng** | Bedrock tự quản lý toàn bộ ingestion (nạp dữ liệu), indexing (lập chỉ mục), storage (lưu trữ, tự động auto-scale) và retrieval (truy xuất). | Khách hàng tự thiết lập và quản lý toàn bộ RAG pipeline và vector store (như **OpenSearch Serverless**, **Amazon Aurora**, **Amazon Neptune**). |
| **Models mặc định** | Dùng service-managed models mặc định cho embedding, re-ranking và reasoning (có thể tùy chọn model riêng). | Khách hàng tự cấu hình các thành phần xử lý, parser (bộ phân tích tài liệu) cho dữ liệu đa phương thức. |
| **Data Source Connectors** | Hỗ trợ **Amazon S3**, **SharePoint**, **Confluence**, **Google Drive**, **OneDrive**, **Web Crawler**. | Không hỗ trợ các third-party connectors tích hợp sẵn của Managed KB. |
| **Document-level Permissions** | Hỗ trợ lọc quyền ở cấp tài liệu bằng **Access Control Lists (ACLs)** tại thời điểm truy xuất *(ngoại trừ Web Crawler)*. | Không hỗ trợ sẵn tính năng này (chỉ có ở Managed KB). |
| **AgentCore Gateway** | Tích hợp gốc (native) với **AgentCore Gateway** để mọi agent framework tương thích **MCP** tự phát hiện và gọi KB như một tool không cần viết code. | Không hỗ trợ tích hợp gốc AgentCore Gateway. |
| **Tính năng thông minh** | **Smart Parsing** (tự chọn chiến lược parse cho PDF, PPTX, DOCX, tài liệu có hình ảnh nhúng, audio, video, tài liệu scan); **Agentic Retrieval** (suy luận multi-hop, phân rã query phức tạp thành sub-queries, truy xuất lặp qua nhiều KB và đánh giá độ đầy đủ); **AgentCore Observability** (theo dõi retrieval traces, agentic traces, metrics theo từng KB). | Tự cấu hình thủ công và kiểm soát chi tiết từng tham số chunking/parsing/index. |

---

## Khả năng chính (Key Capabilities)

- Trả về trực tiếp thông tin liên quan từ data sources hoặc dùng kết quả truy xuất để sinh câu trả lời tự nhiên.
- Chèn ngữ cảnh truy xuất vào prompt tùy biến (prompt augmentation).
- Kèm **citations** trỏ về nguồn gốc để kiểm chứng độ chính xác.
- **Multimodal RAG (RAG đa phương thức):** Trích xuất hình ảnh từ tài liệu có nhiều nội dung trực quan để đưa vào phản hồi cho model suy luận; tìm kiếm bằng hình ảnh hoặc kết hợp text + image với **multimodal embedding models**.
- Sử dụng **reranking models** (mô hình xếp hạng lại) để tinh chỉnh thứ tự kết quả truy xuất từ data source.
- Cũng hỗ trợ truy vấn tài liệu đơn lẻ không cần tạo KB (query a document without a knowledge base), hoặc kết nối tới **structured data store** (kho dữ liệu có cấu trúc), **Amazon Kendra GenAI index**, hay đồ thị **Amazon Neptune Analytics**.

---

## Điểm cần nhớ cho kỳ thi (Exam Takeaways)

- **Managed Knowledge Base** là lựa chọn ưu tiên khi cần: third-party SaaS connectors (SharePoint, Confluence, Google Drive, OneDrive), **document-level ACL permission filtering** (trừ Web Crawler), **Agentic Retrieval** (multi-hop reasoning), **Smart Parsing**, và tích hợp MCP qua **AgentCore Gateway**.
- **Customer-managed Knowledge Base** phù hợp khi bắt buộc tự kiểm soát vector store cụ thể (OpenSearch Serverless, Aurora, Neptune) và cấu hình pipeline chi tiết.
