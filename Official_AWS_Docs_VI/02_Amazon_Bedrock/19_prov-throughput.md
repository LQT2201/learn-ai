# Tăng công suất gọi mô hình với Provisioned Throughput trong Amazon Bedrock / Increase model invocation capacity with Provisioned Throughput in Amazon Bedrock - Amazon Bedrock

- **Source URL:** https://docs.aws.amazon.com/bedrock/latest/userguide/prov-throughput.html

---

## Tổng quan (Overview)

**Throughput** là số lượng và tốc độ input/output mà model xử lý và trả về. **Provisioned Throughput** cho phép bạn mua trước mức thông lượng cao hơn và ổn định cho một model với **chi phí cố định theo giờ**.

> **Quy tắc bắt buộc với Custom Models:** Nếu bạn đã tùy chỉnh một model (**custom model**), bạn **bắt buộc phải mua Provisioned Throughput** để có thể chạy inference trên model đó *(theo tài liệu Provisioned Throughput)*.

---

## Cấu trúc tính phí & Các yếu tố ảnh hưởng (Billing & Pricing Factors)

Provisioned Throughput được **tính phí theo giờ** và việc tính phí **tiếp tục cho đến khi bạn xóa (delete) Provisioned Throughput đó**. Giá mỗi giờ phụ thuộc vào 3 yếu tố:

1. **Model được chọn:** Đối với custom model, mức giá giống với base model gốc tạo ra nó.
2. **Số lượng Model Units (MUs):** Một **MU** cung cấp mức thông lượng cố định cho model đã chọn, được định nghĩa bởi:
   - Số lượng **input tokens** mà một MU xử lý được trên tất cả requests trong khoảng **1 phút**.
   - Số lượng **output tokens** mà một MU sinh ra được trên tất cả requests trong khoảng **1 phút**.
3. **Thời hạn cam kết (Commitment duration):** Cam kết càng dài, giá theo giờ càng được chiết khấu cao:
   - **No commitment:** Có thể xóa Provisioned Throughput bất cứ lúc nào.
   - **1 month:** Không thể xóa trước khi hết kỳ hạn cam kết 1 tháng.
   - **6 months:** Không thể xóa trước khi hết kỳ hạn cam kết 6 tháng.

---

## Quy trình thiết lập (Setup Workflow)

1. Xác định số lượng **MUs** cần thiết dựa trên lưu lượng input/output tokens/phút và chọn thời hạn cam kết phù hợp.
2. Mua Provisioned Throughput cho **base model** hoặc **custom model**.
3. Dùng ARN/ID của provisioned model tạo được để gọi model inference APIs.

---

## Điểm cần nhớ cho kỳ thi (Exam Takeaways)

- Chọn **Provisioned Throughput** khi cần: (1) thông lượng ổn định/đảm bảo (guaranteed throughput) cho workload lớn, dự đoán được, hoặc (2) chạy inference cho **fine-tuned / custom models**.
- Đơn vị đo lường là **Model Units (MUs)** (quy định input tokens/phút và output tokens/phút).
- Có 3 mức cam kết: **No commitment**, **1 month**, **6 months** (cam kết 1 hoặc 6 tháng không thể xóa giữa chừng; tính phí theo giờ cho tới khi bị xóa).
