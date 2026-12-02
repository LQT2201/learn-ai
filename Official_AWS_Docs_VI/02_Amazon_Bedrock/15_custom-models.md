# Tùy chỉnh mô hình (Model Customization) trong Amazon Bedrock / Customize your model to improve its performance for your use case - Amazon Bedrock

- **Source URL:** https://docs.aws.amazon.com/bedrock/latest/userguide/custom-models.html

---

## Tổng quan (Overview)

**Model customization** là quá trình cung cấp dữ liệu huấn luyện hoặc tín hiệu phản hồi để điều chỉnh tham số của một foundation model trên Amazon Bedrock nhằm tối ưu hiệu năng cho các bài toán chuyên biệt.

---

## Ba phương pháp tùy chỉnh mô hình (Customization Methods)

| Phương pháp | Đầu vào yêu cầu | Cơ chế hoạt động | Khi nào sử dụng |
| --- | --- | --- | --- |
| **Supervised fine-tuning (SFT)** | **Labeled data** (tập dữ liệu có nhãn gồm cặp input–output). | Điều chỉnh trọng số model để học cách ánh xạ từ input sang định dạng/kiểu output mong muốn. | Khi đã có sẵn bộ ví dụ chuẩn (prompt–completion pairs) cho tác vụ cụ thể. |
| **Reinforcement fine-tuning (RFT)** | **Prompt datasets** hoặc **Bedrock invocation logs** + **Reward functions** (viết bằng **AWS Lambda**). | Không cần cặp nhãn input–output; model học lặp dựa trên điểm phản hồi (feedback scores) từ reward function đánh giá chất lượng câu trả lời; theo dõi metrics thời gian thực. | Khi khó tạo nhãn tuyệt đối nhưng có thể viết hàm chấm điểm (vd: code unit test, rule-based/verifier Lambda) để đánh giá chất lượng phản hồi. |
| **Distillation (Chưng cất mô hình)** | Use-case **prompts** (tùy chọn thêm ít cặp prompt–response làm ví dụ mẫu). | Chuyển giao tri thức từ mô hình lớn thông minh (**Teacher model**) sang mô hình nhỏ, nhanh, rẻ (**Student model**). Bedrock tự động sinh dữ liệu tổng hợp chất lượng cao từ Teacher và fine-tune Student. | Khi cần độ chính xác tiệm cận model lớn nhưng đòi hỏi **latency thấp** và **chi phí inference thấp** ở production. |

---

## Chi phí & Hạn mức (Pricing & Quotas)

- **Chi phí huấn luyện (Training cost):** Tính theo tổng số tokens được mô hình xử lý:
  $$\text{Tokens processed} = (\text{Number of tokens in training data corpus}) \times (\text{Number of epochs})$$
- **Chi phí lưu trữ (Storage cost):** Tính phí lưu trữ theo tháng cho mỗi custom model.
- *(Lưu ý từ tài liệu Provisioned Throughput: sử dụng custom model yêu cầu cấu hình inference phù hợp như Provisioned Throughput hoặc on-demand tùy loại customization).*

---

## Điểm cần nhớ cho kỳ thi (Exam Takeaways)

- **Supervised Fine-Tuning:** Cần dữ liệu có nhãn (input–output pairs).
- **Reinforcement Fine-Tuning:** Không cần output nhãn; dùng **AWS Lambda làm reward function** chấm điểm chất lượng phản hồi, nhận đầu vào từ prompt dataset hoặc Bedrock invocation logs.
- **Model Distillation:** Dùng **Teacher** sinh synthetic data để fine-tune **Student** nhằm giảm chi phí và độ trễ inference.
- Công thức tính phí training: $\text{Số token trong corpus} \times \text{Số epochs}$ (+ phí lưu trữ hàng tháng theo từng model).
