# Cách hoạt động của Amazon Bedrock Knowledge Bases / How Amazon Bedrock knowledge bases work - Amazon Bedrock

- **Source URL:** https://docs.aws.amazon.com/bedrock/latest/userguide/kb-how-it-works.html

---

## Tổng quan (Overview)

**Amazon Bedrock Knowledge Bases** tự động hóa quy trình **Retrieval Augmented Generation (RAG)**, loại bỏ công sức tự xây dựng pipeline từ đầu và giảm chi phí vì không cần **continual training** (huấn luyện liên tục) model chỉ để nạp dữ liệu riêng tư (private data).

---

## Giai đoạn tiền xử lý dữ liệu phi cấu trúc (Pre-processing unstructured data)

1. **Chuyển đổi & chia nhỏ (Convert & Chunk):** Dữ liệu phi cấu trúc (không nằm trong structured data store) được chuyển thành văn bản và tách thành các đoạn nhỏ gọi là **chunks**.
2. **Tạo vector nhúng (Vector Embeddings):** Embedding model chuyển từng text chunk thành chuỗi số học (vector) để có thể so sánh độ tương đồng ngữ nghĩa (**semantic similarity**).
3. **Ghi vào Vector Index:** Các vectors được lưu vào **vector index** kèm ánh xạ (mapping) trỏ về tài liệu gốc.

### So sánh định dạng Vector (Floating-point vs. Binary Vectors)

| Đặc điểm | Floating-point vector (`float32`) | Binary vector |
| --- | --- | --- |
| **Mức lưu trữ** | **32 bits** mỗi chiều (dimension) — tốn chi phí lưu trữ hơn. | **1 bit** mỗi chiều — tiết kiệm chi phí lưu trữ đáng kể. |
| **Độ chính xác** | Cao hơn trong việc biểu diễn sắc thái văn bản. | Kém chính xác hơn `float32`. |
| **Hỗ trợ mặc định** | Mặc định cho hầu hết embedding models trên Bedrock. | Chỉ một số model hỗ trợ; bắt buộc cả **embedding model** và **vector store** đều phải hỗ trợ binary vectors. |
| **Ví dụ minh họa** | `[0.041..., 0.056..., -0.018..., ...]` | `[1, 1, 0, 0, 0, ...]` |

---

## Giai đoạn thực thi lúc chạy (Runtime execution)

1. **Nhúng câu truy vấn:** Embedding model chuyển user query thành vector tại runtime.
2. **Tìm kiếm tương đồng ngữ nghĩa:** Vector index được truy vấn để tìm các document chunks có vector gần nhất về mặt ngữ nghĩa với vector của user query.
3. **Tăng cường prompt & sinh phản hồi:** Các chunks truy xuất được ghép làm ngữ cảnh bổ sung vào user prompt và gửi tới foundation model để tạo câu trả lời chính xác cho người dùng (hoặc trả về trực tiếp trích dẫn từ nguồn).

---

## Điểm cần nhớ cho kỳ thi (Exam Takeaways)

- **Binary embeddings** giúp giảm mạnh chi phí bộ nhớ/lưu trữ vector index (1 bit/chiều so với 32 bits/chiều của `float32`) nhưng đánh đổi độ chính xác, và đòi hỏi **cả embedding model lẫn vector store** phải hỗ trợ.
- RAG giải quyết bài toán sử dụng dữ liệu riêng tư cập nhật liên tục với chi phí thấp hơn và thời gian triển khai nhanh hơn so với fine-tuning hay pre-training.
