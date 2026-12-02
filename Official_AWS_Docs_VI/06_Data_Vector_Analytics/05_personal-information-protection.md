# Nhận diện và xử lý thông tin nhận dạng cá nhân (PII) / Identifying and handling personally identifiable information (PII)

- **Source URL:** https://docs.aws.amazon.com/databrew/latest/dg/personal-information-protection.html

---

## Tổng quan (Overview)

Khi xây dựng hàm phân tích hoặc mô hình **machine learning**, cần có cơ chế bảo vệ để tránh lộ **Personally Identifiable Information (PII)** (thông tin nhận dạng cá nhân như địa chỉ, số tài khoản ngân hàng, số điện thoại).
- **AWS Glue DataBrew** cung cấp khả năng phát hiện PII (thống kê hiển thị trong bảng điều khiển **Data Profile overview** hoặc qua **profile jobs** cấu hình `EntityDetectorConfiguration`) và các phép biến đổi **data masking / redaction** (che giấu/biên tập dữ liệu) trong quá trình chuẩn bị dữ liệu.
- Hỗ trợ cả hai hướng bảo vệ:
  - **Không thể đảo ngược (Irreversible):** Người dùng không thể khôi phục dữ liệu gốc.
  - **Có thể đảo ngược (Reversible):** Có thể giải mã lại bằng khóa mã hóa khi cần thiết.

---

## 8 Kỹ thuật Data Masking trong DataBrew (PII Transforms)

| Kỹ thuật (Technique) | Mô tả cơ chế hoạt động | Tính chất nổi bật |
| :--- | :--- | :--- |
| **Substitution** (Thay thế) | Thay thế giá trị PII bằng các giá trị giả nhưng trông giống thật (authentic-looking values) | Bảo toàn định dạng dữ liệu |
| **Shuffling** (Xáo trộn) | Xáo trộn các giá trị của cùng một cột giữa các hàng khác nhau | Giữ nguyên phân phối thống kê của cột |
| **Deterministic encryption** (Mã hóa tất định) | Mã hóa giá trị cột bằng thuật toán luôn sinh ra **cùng một ciphertext** cho cùng một giá trị đầu vào | Hữu ích khi cần **join/group** trên cột đã mã hóa; có thể giải mã |
| **Probabilistic encryption** (Mã hóa xác suất) | Mã hóa giá trị cột bằng thuật toán sinh ra **ciphertext khác nhau** mỗi lần áp dụng (dù cùng input) | Độ bảo mật cao hơn (chống phân tích tần suất); có thể giải mã |
| **Decryption** (Giải mã) | Giải mã các cột đã mã hóa dựa trên **encryption keys** | Phục hồi giá trị gốc cho người có quyền |
| **Nulling out or deletion** (Gán Null hoặc Xóa) | Thay giá trị trường bằng `null` hoặc xóa bỏ hoàn toàn cột | Loại bỏ triệt để PII |
| **Masking out** (Che ký tự) | Xáo trộn ký tự (character scrambling) hoặc che một phần chuỗi trong cột (ví dụ thay bằng `*`) | Giữ lại một phần cấu trúc hiển thị |
| **Hashing** (Băm) | Áp dụng hàm băm (hash function) lên giá trị cột | Một chiều (không đảo ngược được) |
