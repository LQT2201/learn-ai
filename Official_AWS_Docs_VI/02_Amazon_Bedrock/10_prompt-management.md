# Xây dựng và lưu trữ Prompt tái sử dụng với Prompt Management / Construct and store reusable prompts with Prompt management in Amazon Bedrock - Amazon Bedrock

- **Source URL:** https://docs.aws.amazon.com/bedrock/latest/userguide/prompt-management.html

---

## Tổng quan (Overview)

**Prompt management** trong Amazon Bedrock cho phép tạo, chỉnh sửa, kiểm thử, quản lý phiên bản và lưu trữ các **prompts** tái sử dụng xuyên suốt nhiều workflows và ứng dụng, giúp tách biệt logic kỹ thuật prompt khỏi mã nguồn ứng dụng.

---

## Khái niệm cốt lõi (Key Definitions)

- **Prompt:** Đầu vào cung cấp cho model để hướng dẫn sinh ra phản hồi/kết quả mong muốn.
- **Variable (Biến):** Placeholder (phần giữ chỗ) nhúng trong prompt để truyền giá trị động khi kiểm thử hoặc lúc runtime khi gọi model.
- **Prompt variant (Biến thể prompt):** Các cấu hình thay thế của cùng một prompt, khác nhau về nội dung message, **model / inference profile / agent** được chọn, hoặc **inference parameters** (tham số suy luận như temperature, max tokens...). Cho phép chạy thử và so sánh song song các biến thể để chọn bản tối ưu nhất.
- **Prompt builder:** Công cụ giao diện trực quan trong Amazon Bedrock console để tạo, sửa và test các prompts cùng các variants.

---

## Quy trình sử dụng chung (General Workflow)

1. **Tạo Prompt & Biến:** Tạo prompt chuẩn hóa và chèn **variables** cho các phần thay đổi theo ngữ cảnh.
2. **Cấu hình Model & Inference:** Chọn foundation model, inference profile hoặc agent và tinh chỉnh các thông số inference.
3. **Kiểm thử & So sánh Variants:** Điền giá trị test cho variables, tạo nhiều **prompt variants**, chạy so sánh đầu ra để chọn phương án tốt nhất và **lưu thành version** cố định để triển khai (deploy).
4. **Tích hợp vào ứng dụng:**
   - Truyền trực tiếp prompt (ID/ARN/version) khi gọi **model inference API**.
   - Hoặc gắn thông qua **Prompt node** trong **Amazon Bedrock Flows**.

---

## Điểm cần nhớ cho kỳ thi (Exam Takeaways)

- Dùng **Prompt management** khi muốn quản lý tập trung, **versioning**, tái sử dụng prompt với **variables** và so sánh A/B nhiều **prompt variants** (khác model/hyperparameters/text) trước khi deploy vào **Bedrock Flows** hoặc inference API.
