# Chiến lược chia nhỏ nội dung (Chunking) trong Knowledge Bases / How content chunking works for knowledge bases - Amazon Bedrock

- **Source URL:** https://docs.aws.amazon.com/bedrock/latest/userguide/kb-chunking.html

---

## Tổng quan (Overview)

Khi ingest dữ liệu, Amazon Bedrock chia tài liệu thành các **chunks** trước khi tạo embeddings và ghi vào vector index. Các chiến lược chunking văn bản chỉ áp dụng cho tài liệu text; nội dung đa phương thức (audio, video, image) có cơ chế riêng.

---

## Xử lý bảng và hình ảnh trong nội dung đã parse (Tables and figures in parsed content)

Khi tài liệu được xử lý dưới dạng markdown (`.md`, nội dung parse bởi **advanced parser** / **foundation model parser**, hoặc chuyển đổi từ HTML) và trang có chứa bảng (table) hoặc hình minh họa (figure):

- Bedrock có thể đính kèm **broader context** (ngữ cảnh rộng hơn — toàn bộ văn bản của trang hoặc toàn bộ bảng) vào mỗi chunk của trang đó.
- Khi truy xuất, chunk khớp sẽ được **thay thế bằng broader context** này; các chunks dùng chung một ngữ cảnh sẽ được gộp trả về thành **một kết quả duy nhất**.
- **Áp dụng cho:** Mọi chiến lược có đặt giới hạn token tối đa (`fixed-size`, `default`, `semantic`, `hierarchical`). **Không áp dụng** cho `no chunking`.
- **Giới hạn & lưu ý quan trọng:**
  - Vì nhiều chunks được gộp lại, số lượng kết quả trả về có thể **ít hơn** giá trị yêu cầu trong `numberOfResults`.
  - Broader context chỉ được đính kèm khi toàn bộ văn bản trang hoặc toàn bộ bảng có độ dài **tối đa 10.000 ký tự** ($\le 10,000$ characters). Vượt quá ngưỡng này, chunk khớp được trả về nguyên trạng.
  - Khi dùng **S3 vector bucket** làm vector store, ngữ cảnh này tính vào giới hạn kích thước metadata của mỗi vector; khi tạo vector index cần thêm `AMAZON_BEDROCK_TEXT` và `AMAZON_BEDROCK_METADATA` làm **non-filterable metadata keys**.
  - Nếu muốn trả kết quả ở mức chunk cho nội dung bảng, chọn **no chunking** và tự chunk bằng **custom transformation Lambda function**.

---

## Các chiến lược Chunking văn bản (Text Chunking Strategies)

### 1. Standard Chunking
- **Default chunking:** Chia văn bản thành các chunks khoảng **300 tokens**, tôn trọng ranh giới câu (**sentence boundaries**) để giữ nguyên câu hoàn chỉnh.
- **Fixed-size chunking:** Cấu hình số token tối đa mỗi chunk và phần trăm chồng lấn (**overlap percentage**) giữa các chunks liên tiếp.
  - *Lưu ý với parsed content:* Chunker tôn trọng ranh giới logic của tài liệu (trang, mục) và **không gộp nội dung xuyên qua ranh giới** ngay cả khi max token cho phép lớn hơn.
- **No chunking:** Coi toàn bộ mỗi tài liệu là một chunk duy nhất (thích hợp khi bạn tự tiền xử lý/tách file trước hoặc tự chunk qua Lambda).
  - *Hạn chế:* Không xem được số trang trong citation và không lọc được theo thuộc tính metadata `x-amz-bedrock-kb-document-page-number`.

### 2. Hierarchical Chunking (Phân cấp)
- Tổ chức dữ liệu thành **2 cấp lồng nhau**: **Parent chunks** (ngữ cảnh rộng) và **Child chunks** (ngữ cảnh chi tiết).
- Cấu hình: kích thước tối đa của **Parent**, kích thước tối đa của **Child**, và số lượng tuyệt đối **overlap tokens** giữa các parent liên tiếp và giữa các child liên tiếp.
- **Cơ chế truy xuất:** Hệ thống tìm kiếm chính xác trên **child chunks**, sau đó **thay thế bằng parent chunk tương ứng** để cấp ngữ cảnh đầy đủ hơn cho FM.
- **Lưu ý & giới hạn:**
  - Số kết quả trả về có thể ít hơn số lượng yêu cầu do nhiều child chunks ánh xạ về cùng một parent chunk.
  - **Không khuyến nghị** dùng Hierarchical chunking với **S3 vector bucket**: khi tổng số token chunking lớn (**trên 8.000 tokens** kết hợp) có thể chạm giới hạn kích thước metadata.

### 3. Semantic Chunking (Theo ngữ nghĩa)
- Dùng kỹ thuật NLP và **foundation model** để tách văn bản dựa trên sự tương đồng ngữ nghĩa thay vì độ dài cố định.
- **Các hyperparameter cần cấu hình:**
  - **Maximum tokens:** Số token tối đa trong một chunk (vẫn tôn trọng ranh giới câu).
  - **Buffer size:** Số câu xung quanh được ghép vào cùng câu hiện tại để tạo embedding xét ngữ cảnh (vd: `buffer size = 1` ghép 3 câu: trước + hiện tại + sau). Buffer lớn giữ nhiều ngữ cảnh hơn nhưng dễ nhiễu; nhỏ thì tách sát hơn nhưng dễ thiếu ngữ cảnh.
  - **Breakpoint percentile threshold:** Ngưỡng phân vị về khoảng cách/độ khác biệt ngữ nghĩa giữa các câu để đặt điểm cắt. Ngưỡng càng cao $\rightarrow$ đòi hỏi câu phải khác biệt rõ rệt mới tách $\rightarrow$ ít chunks hơn và kích thước trung bình mỗi chunk lớn hơn.
- **Chi phí:** Phát sinh **chi phí bổ sung** do gọi foundation model để phân tích ngữ nghĩa trong quá trình chunking.

---

## Multimodal Content Chunking (Dữ liệu đa phương thức)

- **Nova multimodal embeddings:** Chunking diễn ra ở tầng embedding model. Cấu hình thời lượng chunk cho audio và video từ **1–30 giây (mặc định: 5 giây)**.
  - Với file video (kể cả có kèm audio), chỉ áp dụng `video chunk duration`; `audio chunk duration` chỉ áp dụng cho file audio độc lập.
  - Chiến lược text chunking cấu hình trong KB không ảnh hưởng tới file audio, video hoặc image.
- **Bedrock Data Automation (BDA) parser:** Chuyển đổi nội dung đa phương thức thành văn bản (transcripts và scene summaries), sau đó áp dụng các chiến lược text chunking tiêu chuẩn.

---

## Điểm cần nhớ cho kỳ thi (Exam Takeaways)

- Cần giữ ngữ cảnh rộng cho LLM nhưng vẫn tìm kiếm chính xác đoạn nhỏ $\rightarrow$ **Hierarchical chunking** (tìm child, trả parent).
- Tài liệu có ngữ nghĩa thay đổi phức tạp cần tách theo chủ đề $\rightarrow$ **Semantic chunking** (lưu ý tốn thêm phí FM; tăng `breakpoint percentile threshold` làm giảm số chunk và tăng kích thước chunk).
- Chọn **No chunking** khi dùng custom Lambda chunking, nhưng mất metadata `x-amz-bedrock-kb-document-page-number` và số trang trong citation.
- Với **S3 vector bucket**: tránh Hierarchical chunking (> 8.000 tokens dễ vượt giới hạn metadata) và nhớ khai báo `AMAZON_BEDROCK_TEXT`, `AMAZON_BEDROCK_METADATA` là non-filterable metadata keys.
