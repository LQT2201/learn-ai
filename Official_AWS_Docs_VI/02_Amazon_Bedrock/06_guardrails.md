# Bảo vệ và lọc nội dung độc hại với Amazon Bedrock Guardrails / Detect and filter harmful content by using Amazon Bedrock Guardrails - Amazon Bedrock

- **Source URL:** https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails.html

---

## Tổng quan (Overview)

**Amazon Bedrock Guardrails** cung cấp các rào chắn bảo mật và quyền riêng tư có thể cấu hình nhất quán trên mọi **foundation models (FMs)** để phát hiện và lọc nội dung không mong muốn hoặc thông tin nhạy cảm trong user inputs và model responses *(lưu ý: loại trừ các khối **reasoning content blocks**)*.

---

## 6 loại bộ lọc / chính sách trong Guardrails (Safeguards & Filters)

1. **Content filters:** Phát hiện và lọc văn bản hoặc hình ảnh độc hại ở input và output theo 6 danh mục định sẵn: **Hate**, **Insults**, **Sexual**, **Violence**, **Misconduct**, và **Prompt Attack**. Hỗ trợ cấu hình mức độ lọc riêng cho từng danh mục.
   - Hỗ trợ **Classic tier** và **Standard tier**; riêng **Standard tier** mở rộng khả năng phát hiện nội dung độc hại ẩn trong các thành phần code (comments, tên biến/hàm, string literals).
2. **Denied topics:** Định nghĩa các chủ đề bị cấm trong ngữ cảnh ứng dụng (vd: tư vấn đầu tư trái phép trong app ngân hàng) để chặn ở cả truy vấn và phản hồi. Standard tier cũng mở rộng kiểm tra vào trong code elements.
3. **Word filters:** Chặn danh sách từ/cụm từ tùy chỉnh (vd: tên đối thủ) và tùy chọn chặn **profanity** (từ ngữ thô tục) dựng sẵn. Sử dụng so khớp toàn từ/toàn cụm từ **không phân biệt hoa thường** (case-insensitive whole-word and whole-phrase matching).
4. **Sensitive information filters:** Chặn (`BLOCK`) hoặc che/ẩn danh (`MASK` / `ANONYMIZE`) thông tin nhạy cảm như **PII** (SSN, ngày sinh, địa chỉ...) dựa trên mô hình ML xác suất kết hợp với **custom regex** (biểu thức chính quy).
5. **Contextual grounding checks:** Phát hiện **hallucinations** (ảo giác) khi phản hồi của model không bám sát nguồn tham chiếu (**Grounding**) hoặc không trả lời đúng câu hỏi người dùng (**Relevance**). **Standard tier** hỗ trợ thêm nội dung có reasoning/hội thoại, điểm số ổn định hơn và nhiều ngôn ngữ hơn.
6. **Automated Reasoning checks:** Xác thực tính chính xác của phản hồi FM dựa trên tập **logical rules** (luật logic) để phát hiện hallucination, đề xuất chỉnh sửa và chỉ ra các giả định ngầm (**unstated assumptions**).

Ngoài ra, bạn có thể tùy chỉnh thông điệp trả về (**blocked messaging**) khi input hoặc output vi phạm chính sách.

---

## Vòng đời triển khai & Cách tích hợp (Lifecycle & Integration)

- **Working draft & Versioning:** Khi tạo guardrail, hệ thống tạo sẵn một **working draft** để thử nghiệm và tinh chỉnh; khi đạt yêu cầu, bạn xuất bản một **version** cố định để gắn vào ứng dụng.
- **Hai cách gọi Guardrail:**
  1. **Gọi kèm inference API:** Truyền `guardrailId` và `version` trực tiếp trong các lệnh gọi FM (`InvokeModel`, `Converse`).
  2. **Gọi độc lập qua `ApplyGuardrail` API:** Đánh giá input/output dựa trên các filter đã cấu hình **mà không cần gọi FM** (hữu ích để kiểm tra prompt trước, kiểm tra output từ model ngoài Bedrock, hoặc tích hợp pipeline riêng).
- **Đánh giá chọn lọc theo thẻ (Input Tagging):** Trong ứng dụng RAG hoặc hội thoại, bạn có thể dùng SDK gắn tags để guardrail **chỉ đánh giá phần user prompt**, bỏ qua system instructions, kết quả tìm kiếm hoặc lịch sử hội thoại *(tính năng này chỉ có qua AWS SDK, không có trên Console/Playground)*.

---

## Điểm cần nhớ cho kỳ thi (Exam Takeaways)

- Dùng **`ApplyGuardrail` API** khi muốn kiểm tra an toàn nội dung độc lập (không gọi FM, hoặc bảo vệ LLM tự host/bên thứ ba).
- Phân biệt rõ 6 bộ lọc: **Automated Reasoning checks** dùng luật logic toán học; **Contextual grounding checks** dùng để chống hallucination trong RAG/tóm tắt; **Word filters** khớp toàn từ/cụm từ không phân biệt hoa thường; **Standard tier** bảo vệ thêm nội dung ẩn trong mã nguồn (comments, tên biến, string literals).
- Guardrails **không** áp dụng lên khối **reasoning content blocks**.
