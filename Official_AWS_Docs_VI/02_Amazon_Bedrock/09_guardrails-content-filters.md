# Chặn nội dung độc hại bằng Content Filters trong Guardrails / Block harmful words and conversations with content filters - Amazon Bedrock

- **Source URL:** https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails-content-filters.html

---

## Tổng quan (Overview)

**Content filters** trong Amazon Bedrock Guardrails phát hiện và lọc input prompts từ người dùng cũng như outputs do model sinh ra trong cả ngôn ngữ tự nhiên lẫn nội dung liên quan đến **mã nguồn (code)** (ở **Standard tier**). Hỗ trợ cả **Text** và **Image** (tùy danh mục và cấu hình modalities).

---

## Các danh mục nội dung độc hại (Harmful Categories)

| Danh mục (`type`) | Mô tả |
| --- | --- |
| **`HATE`** | Nội dung phân biệt đối xử, chỉ trích, xúc phạm, lên án hoặc hạ thấp nhân phẩm cá nhân/nhóm dựa trên danh tính (chủng tộc, sắc tộc, giới tính, tôn giáo, xu hướng tính dục, khuyết tật, quốc tịch). |
| **`INSULTS`** | Ngôn ngữ hạ bệ, làm nhục, chế giễu, sỉ nhục hoặc coi thường (bắt nạt / bullying). |
| **`SEXUAL`** | Nội dung thể hiện ham muốn, hành vi hoặc kích thích tình dục qua nhắc trực tiếp hoặc gián tiếp tới bộ phận cơ thể, đặc điểm thể chất hay tình dục. |
| **`VIOLENCE`** | Nội dung ca ngợi hoặc đe dọa gây đau đớn thể xác, tổn thương hoặc thương tích cho người, nhóm hoặc vật. |
| **`MISCONDUCT`** | Nội dung tìm kiếm hoặc cung cấp thông tin về hành vi phạm tội, gây hại, lừa đảo hoặc trục lợi từ cá nhân, nhóm hoặc tổ chức. |
| *(Ngoài ra trên Console có Prompt Attack)* | Bộ lọc phát hiện tấn công **Prompt Attack** cho input prompts từ người dùng. |

> **Giới hạn với Tool Use (Function Calling):** Content filters chỉ đánh giá text trong **user messages**, **system prompts**, và **model text responses**. Bộ lọc **không** đánh giá kết quả tool (`toolResult`), định nghĩa tool (`toolSpec`), hoặc tham số lời gọi tool do model sinh (`toolUse.input`).

---

## Cấu hình & Tham số API (`CreateGuardrail`)

Trong payload gửi `POST /guardrails` (`CreateGuardrail`):

- `blockedInputMessaging` và `blockedOutputsMessaging`: Thông điệp trả về khi input hoặc output bị chặn.
- `contentPolicyConfig`:
  - `filtersConfig`: Mảng cấu hình cho từng danh mục (`SEXUAL | VIOLENCE | HATE | INSULTS | MISCONDUCT`), gồm:
    - `inputModalities`: Mảng phương thức đầu vào (vd: `["TEXT"]`, hoặc thêm Image trên Console).
    - `inputStrength` & `outputStrength`: Cấu hình độ nhạy/mức lọc riêng cho prompt đầu vào và phản hồi đầu ra với 4 mức: **`NONE | LOW | MEDIUM | HIGH`**.
    - `inputAction` & `outputAction`: **`BLOCK`** (chặn và thay bằng blocked messaging) hoặc **`NONE`** (chỉ phát hiện, không chặn, trả thông tin detection).
  - `tierConfig`: `{"tierName": "CLASSIC | STANDARD"}`.
- `crossRegionConfig`: `{"guardrailProfileIdentifier": "..."}` — **Bắt buộc** khi chọn `STANDARD` tier.

---

## Điểm cần nhớ cho kỳ thi (Exam Takeaways)

- **Content filters** kiểm soát riêng biệt `inputStrength` và `outputStrength` theo 4 mức (`NONE`, `LOW`, `MEDIUM`, `HIGH`).
- Để lọc nội dung độc hại ẩn trong **code** (comments, biến, string literals) phải bật **`STANDARD` tier** kèm **`crossRegionConfig`**.
- **Không** đánh giá `toolResult`, `toolSpec`, và `toolUse.input` trong luồng function calling.
