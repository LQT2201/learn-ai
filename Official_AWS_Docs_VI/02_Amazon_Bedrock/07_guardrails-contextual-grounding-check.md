# Kiểm tra Grounding theo ngữ cảnh để lọc ảo giác / Use contextual grounding check to filter hallucinations in responses - Amazon Bedrock

- **Source URL:** https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails-contextual-grounding-check.html

---

## Tổng quan (Overview)

**Contextual grounding checks** trong Amazon Bedrock Guardrails phát hiện và lọc **hallucinations** (ảo giác) trong phản hồi của model khi có nguồn tham chiếu (**grounding source**) và câu hỏi người dùng (**query**). Các bài toán hỗ trợ gồm: **summarization** (tóm tắt), **paraphrasing** (diễn giải lại), và **question answering** (hỏi đáp).

---

## Hai tiêu chí đánh giá (Grounding vs. Relevance)

1. **Grounding:** Kiểm tra phản hồi có chính xác theo sự thật trong nguồn tham chiếu hay không. Mọi thông tin mới không có trong nguồn bị coi là **ungrounded**.
2. **Relevance:** Kiểm tra phản hồi có liên quan và trả lời đúng **user query** hay không.

- *Ví dụ:* Nguồn nói `"London is the capital of UK. Tokyo is the capital of Japan."`, Query hỏi `"What is the capital of Japan?"`:
  - Trả lời `"The capital of Japan is London."` $\rightarrow$ **Relevant nhưng Ungrounded** (điểm Grounding thấp).
  - Trả lời `"The capital of UK is London."` $\rightarrow$ **Grounded nhưng Irrelevant** (điểm Relevance thấp).
  - Trả lời `"It is raining outside."` $\rightarrow$ **Ungrounded và Irrelevant**.
- **Lưu ý với Streaming API:** Kiểm tra relevance thực hiện theo từng chunk; chỉ cần **một chunk** được đánh giá là relevant thì toàn bộ phản hồi được xem là relevant. Do đó với streaming, một phản hồi irrelevant có thể vẫn bị stream ra ngoài và chỉ bị đánh dấu irrelevant sau khi toàn bộ phản hồi đã stream xong.

---

## Safeguard Tiers & Giới hạn độ dài (Tiers & Limits)

| Thuộc tính | Classic Tier (Mặc định nếu bỏ trống) | Standard Tier |
| --- | --- | --- |
| **Cách đánh giá** | Đánh giá **strict grounding** (nghiêm ngặt); suy luận hợp lý hay lời chào hội thoại không có trong nguồn đều làm giảm điểm Grounding. Không hỗ trợ hội thoại. | Hỗ trợ phản hồi có **reasoning** hoặc **conversational content**; điểm số nhất quán hơn cho cùng một ý nghĩa diễn đạt khác nhau. |
| **Ngôn ngữ hỗ trợ** | English, French, Spanish. | Hỗ trợ nhiều ngôn ngữ (cùng danh sách với Standard tier content filters). |
| **Yêu cầu cấu hình** | Không bắt buộc cross-Region inference. | **Bắt buộc bật cross-Region inference (`crossRegionConfig`)** và chỉ khả dụng ở một số Region nhất định (khác Region sẽ lỗi `ValidationException`). |

- **Giới hạn ký tự tối đa (áp dụng cho cả 2 tier):**
  - **Grounding source:** tối đa **100.000 ký tự** (nếu có nhiều thẻ `grounding_source`, hệ thống gộp chung tất cả để đánh giá cùng lúc).
  - **Query:** tối đa **1.000 ký tự** (nhiều thẻ `query` cũng được gộp chung).
  - **Response (content to guard):** tối đa **5.000 ký tự**.
- **Cảnh báo API `UpdateGuardrail`:** Lệnh `UpdateGuardrail` ghi đè toàn bộ cấu hình policy. Nếu guardrail đang dùng `STANDARD` tier mà bạn bỏ sót `tierConfig` khi update, tier sẽ bị **reset về `CLASSIC`**.

---

## Điểm số, Ngưỡng lọc và Cấu hình API (Scores, Thresholds & API)

- **Khoảng ngưỡng (`threshold`):** Từ **`0` đến `0.99`** (giá trị `1` là **không hợp lệ** vì sẽ chặn mọi nội dung). Nếu điểm Grounding hoặc Relevance **nhỏ hơn** ngưỡng, phản hồi bị coi là hallucination và bị xử lý theo `action` (`BLOCK` hoặc `NONE` để chỉ phát hiện).
- Ngưỡng cao hơn $\rightarrow$ lọc chặt hơn, ít hallucination lọt qua hơn. Với **Standard tier** cho hội thoại/reasoning, **0.7** là điểm khởi đầu hợp lý. Khi đổi tier cần benchmark lại ngưỡng trên dữ liệu thực tế.
- **Lưu ý:** Contextual grounding check cần có model response để đối chiếu nên **chỉ đánh giá trên output**, không đánh giá trên prompt.

### Cách truyền 3 thành phần (`grounding_source`, `query`, `guard_content`) theo từng API

1. **Invoke APIs (`InvokeModel`):** Dùng XML tags kèm `tagSuffix` (vd: `xyz`) trong `amazon-bedrock-guardrailConfig`:
   - `<amazon-bedrock-guardrails-groundingSource_xyz>...</amazon-bedrock-guardrails-groundingSource_xyz>`
   - `<amazon-bedrock-guardrails-query_xyz>...</amazon-bedrock-guardrails-query_xyz>`
   - *Quy tắc đánh giá các policy khác:* Nội dung trong `groundingSource` và `query` **bị bỏ qua** bởi các filter khác (word, topic, content, PII). Nếu có thẻ `guardContent`, các policy khác chỉ kiểm tra nội dung bên trong `guardContent`; muốn các policy khác kiểm tra cả nguồn/query thì lồng thẻ `groundingSource`/`query` **bên trong** thẻ `guardContent`.
2. **Converse APIs:** Dùng trường `qualifiers` trong từng block `guardContent`.
3. **`ApplyGuardrail` API:** Tương tự Converse APIs qua `qualifiers`, nhưng phải truyền thêm một content block chứa **nội dung cần guard** (tương đương model response, có hoặc không có qualifier `guard_content`).

### Bảng tổng hợp tác động của `qualifiers` (Converse & ApplyGuardrail)

| Qualifier | Contextual grounding check | Các Guardrail policies khác |
| --- | --- | --- |
| `["grounding_source"]` | Đánh giá (vai trò nguồn tham chiếu) | **Không** đánh giá |
| `["query"]` | Đánh giá (vai trò câu hỏi) | **Không** đánh giá |
| `["guard_content"]` | Đánh giá (vai trò response) | Đánh giá |
| Không có qualifier (unqualified) | Đánh giá (vai trò response) | Đánh giá |
| `["grounding_source", "guard_content"]` | Đánh giá (vai trò nguồn tham chiếu) | Đánh giá |
| `["query", "guard_content"]` | Đánh giá (vai trò câu hỏi) | Đánh giá |

---

## Điểm cần nhớ cho kỳ thi (Exam Takeaways)

- **Threshold hợp lệ:** `0` đến `0.99` (không được đặt `1`). Giới hạn: Source $\le 100,000$, Query $\le 1,000$, Response $\le 5,000$ ký tự.
- **Standard tier** hỗ trợ reasoning/hội thoại và đa ngôn ngữ, **bắt buộc có `crossRegionConfig`**; khi gọi `UpdateGuardrail` không truyền `tierConfig` sẽ tự reset về `CLASSIC`.
- Dùng `qualifiers` (`grounding_source`, `query`, `guard_content`) để tách biệt đâu là tài liệu RAG/câu hỏi và đâu là nội dung cần kiểm duyệt bởi các policy còn lại.
