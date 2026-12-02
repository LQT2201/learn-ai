# Hạn mức dịch vụ (Quotas) cho Amazon Bedrock / Quotas for Amazon Bedrock - Amazon Bedrock

- **Source URL:** https://docs.aws.amazon.com/bedrock/latest/userguide/quotas.html

---

## Tổng quan (Overview)

Tài khoản AWS có các **service quotas** (trước đây gọi là limits) mặc định cho Amazon Bedrock, có thể xem qua bảng điều khiển **AWS Service Quotas** hoặc tài liệu AWS General Reference.

---

## Cơ chế giới hạn tốc độ & Tách biệt Endpoint (Throttling & Endpoint Isolation)

1. **Foundation Models (Text/Multimodal generation):**
   - Được kiểm soát bằng hạn mức sử dụng token (**Tokens Per Minute — TPM**).
   - Một số mô hình áp dụng hệ số tiêu thụ token (**token burndown rate**) cao hơn bình thường (tức 1 token thực tế có thể trừ nhiều hơn 1 đơn vị quota).
2. **Embedding Models (Ngoại lệ quan trọng):**
   - **Không** bị throttle theo TPM mà bị throttle theo **Requests Per Minute (RPM)**.
   - Khi lập kế hoạch công suất (capacity planning) hoặc gửi yêu cầu tăng hạn mức cho embedding models, phải dựa vào và xin tăng **RPM quota**.
3. **Tách biệt hạn mức theo Endpoint (`bedrock-runtime` vs. `bedrock-mantle`):**
   - Hai inference endpoints **`bedrock-runtime`** và **`bedrock-mantle`** duy trì **bộ phân bổ quota riêng biệt cho từng model**.
   - Lưu lượng gửi tới 2 endpoints này được **tính vào 2 hạn mức tách biệt nhau**, ngay cả khi cùng gọi một underlying model giống hệt nhau.

---

## Yếu tố ảnh hưởng & Yêu cầu tăng hạn mức (Dynamic Quotas & Increases)

- Quotas thực tế áp dụng cho một tài khoản cụ thể có thể **thấp hơn** giá trị mặc định công bố trong tài liệu, tùy thuộc vào: **yếu tố vùng (regional factors)**, **tuổi đời tài khoản (account age)**, **lịch sử sử dụng (usage history)**, **lịch sử thanh toán (payment history)**, dấu hiệu gian lận (**fraudulent usage**), và các yêu cầu tăng quota đã được duyệt.
- Cần kiểm tra trực tiếp trong dịch vụ **AWS Service Quotas** để biết giá trị chính xác đang áp dụng cho tài khoản của bạn.
- **Yêu cầu tăng quota không được duyệt tự động**; phải gửi yêu cầu và đáp ứng các điều kiện xét duyệt của AWS.

---

## Điểm cần nhớ cho kỳ thi (Exam Takeaways)

- **LLM / Generative models** bị giới hạn theo **TPM (Tokens Per Minute)** (chú ý *token burndown*), còn **Embedding models** là ngoại lệ bị giới hạn theo **RPM (Requests Per Minute)**.
- **`bedrock-runtime`** và **`bedrock-mantle`** có **quota độc lập** ngay cả khi gọi cùng một model.
- Hạn mức thực tế của tài khoản phụ thuộc vào tuổi tài khoản, lịch sử sử dụng/thanh toán và Region $\rightarrow$ luôn kiểm tra tại **Service Quotas**; việc tăng quota **không tự động**.
