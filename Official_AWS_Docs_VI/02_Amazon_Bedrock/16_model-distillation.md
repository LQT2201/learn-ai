# Tùy chỉnh mô hình bằng Model Distillation trong Amazon Bedrock / Customize a model with distillation in Amazon Bedrock - Amazon Bedrock

- **Source URL:** https://docs.aws.amazon.com/bedrock/latest/userguide/model-distillation.html

---

## Tổng quan (Overview)

**Model Distillation** là quá trình chuyển giao tri thức từ một mô hình lớn, thông minh (**Teacher model**) sang một mô hình nhỏ hơn, nhanh hơn và tiết kiệm chi phí hơn (**Student model**). Amazon Bedrock tự động hóa quy trình này bằng các kỹ thuật **data synthesis** (tổng hợp dữ liệu) để tạo câu trả lời chất lượng cao từ Teacher và dùng chúng để fine-tune Student.

- **Quyền riêng tư:** Chỉ bạn có quyền truy cập mô hình đã chưng cất (distilled model). Amazon Bedrock không sử dụng dữ liệu của bạn để huấn luyện Teacher hay Student cho mục đích công cộng.

---

## Quy trình 3 bước sử dụng Model Distillation

1. **Chọn Teacher model và Student model:** Tuân theo các cặp/điều kiện tương thích của Bedrock.
2. **Chuẩn bị dữ liệu huấn luyện (`.jsonl`):** Có 2 nguồn đầu vào chính:
   - **Tự cung cấp Prompts (Option 1):** Chuẩn bị file `.jsonl` chứa prompts đã tối ưu cho use case; có thể kèm một số cặp prompt–response có nhãn làm **golden examples** để định hướng Teacher sinh dữ liệu chuẩn xác hơn.
   - **Sử dụng Invocation Logs (Option 2):** Tận dụng dữ liệu production đã bật **CloudWatch Logs / S3 invocation logging** từ các lệnh gọi `InvokeModel` hoặc `Converse`.
3. **Tạo Distillation Job:** Hệ thống tự động chia dữ liệu tăng cường thành tập **training** và **validation** (chỉ tập training được dùng để cập nhật trọng số Student model). Sau khi hoàn tất, thiết lập inference (vd: on-demand hoặc provisioned tùy model) cho custom model mới.

---

## Hai chế độ khi dùng Invocation Logs (quan trọng cho chi phí & kiến trúc)

Khi thu thập logs qua `InvokeModel` hoặc `Converse`, bạn có thể đính kèm **`requestMetadata`** để lọc chính xác các bản ghi thuộc use case cần distill:

| Chế độ chọn từ Invocation Logs | Hành vi của Amazon Bedrock | Lưu ý quan trọng |
| --- | --- | --- |
| **Prompts only** *(Chỉ lấy prompts)* | Dùng các prompts từ log để gọi **Teacher model** sinh ra câu trả lời mới (có thể áp dụng thêm kỹ thuật data synthesis), rồi fine-tune Student. | Phát sinh chi phí gọi Teacher model. |
| **Prompt-response pairs** *(Lấy cả cặp prompt–response)* | **Không gọi lại Teacher model**; dùng trực tiếp các câu trả lời có sẵn trong log để fine-tune Student. | **Teacher model** cấu hình trong Distillation job **bắt buộc phải khớp** với model đã sinh ra response trong log; nếu không khớp, các invocation logs đó sẽ bị bỏ qua. |

---

## Lưu ý về Data Synthesis & Chi phí

- Khi Bedrock áp dụng kỹ thuật **data synthesis** độc quyền (như tạo prompts tương tự để tăng độ đa dạng hoặc sinh phản hồi từ Teacher):
  - Tài khoản AWS của bạn sẽ **chịu thêm chi phí inference cho Teacher model**, tính theo giá **on-demand inference** của Teacher model.
  - Kỹ thuật data synthesis có thể mở rộng kích thước tập dữ liệu fine-tuning lên **tối đa 15.000 cặp prompt–response** (15k pairs).

---

## Điểm cần nhớ cho kỳ thi (Exam Takeaways)

- Muốn **tránh tốn phí gọi lại Teacher model** khi đã có logs từ Teacher trên production $\rightarrow$ Dùng **Invocation logs ở chế độ Prompt-response pairs** kèm **`requestMetadata`** để lọc theo use case (và đảm bảo Teacher model khai báo trong job khớp với model trong log).
- Giới hạn mở rộng dữ liệu của kỹ thuật data synthesis: tối đa **15.000 prompt–response pairs**, và phí sinh dữ liệu từ Teacher tính theo **on-demand inference rate**.
- Dữ liệu input yêu cầu định dạng **`.jsonl`**.
