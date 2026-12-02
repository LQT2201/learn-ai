# Amazon Macie là gì? / What is Amazon Macie?

- **Source URL:** https://docs.aws.amazon.com/macie/latest/user/what-is-macie.html

---

## Tổng quan (Overview)

**Amazon Macie** là dịch vụ bảo mật dữ liệu sử dụng **machine learning (ML)** và **pattern matching** (khớp mẫu) để tự động phát hiện dữ liệu nhạy cảm (**sensitive data** như PII, thông tin tài chính, credentials) lưu trữ trong **Amazon S3**, đồng thời giám sát trạng thái bảo mật và quyền truy cập của các S3 buckets.

---

## Các tính năng cốt lõi (Key Features — Exam Focus)

### 1. Hai phương thức phát hiện dữ liệu nhạy cảm trong S3
- **Automated sensitive data discovery (Phát hiện tự động liên tục):**
  - Đánh giá liên tục toàn bộ danh mục S3 buckets và dùng kỹ thuật **sampling** (lấy mẫu đại diện) để kiểm tra các object nhằm cung cấp cái nhìn toàn cảnh nơi có thể chứa dữ liệu nhạy cảm với chi phí tối ưu.
- **Sensitive data discovery jobs (Tác vụ quét chuyên sâu theo mục tiêu):**
  - Cho phép chỉ định cụ thể các S3 buckets, độ sâu lấy mẫu (**sampling depth**), tiêu chí lọc S3 object; chạy **một lần (on-demand)** hoặc **định kỳ (recurring)** để kiểm tra sâu và tuân thủ.

### 2. Bộ nhận diện & Tinh chỉnh độ chính xác
- **Managed data identifiers:** Tập hợp các tiêu chí ML và pattern matching dựng sẵn của AWS để phát hiện đa dạng loại **PII**, dữ liệu tài chính, khóa bí mật/credentials theo nhiều quốc gia.
- **Custom data identifiers:** Tự định nghĩa bằng biểu thức chính quy (**regex**), kết hợp **character sequences** và **proximity rule** (quy tắc khoảng cách từ khóa) để phát hiện dữ liệu đặc thù doanh nghiệp / tài sản trí tuệ.
- **Allow lists:** Định nghĩa danh sách văn bản/mẫu ngoại lệ cần **bỏ qua** (ví dụ: tên/số điện thoại công khai của công ty, dữ liệu mẫu test) nhằm giảm false positives.

### 3. Kiểm kê & Đánh giá bảo mật S3 Bucket (Security Posture & Policy Findings)
- Ngay khi bật Macie, dịch vụ tự động tạo **S3 bucket inventory** (cho S3 general purpose buckets) và giám sát quyền truy cập/mã hóa.
- Nếu phát hiện rủi ro như **bucket bị public access** hoặc chia sẻ ngoài tài khoản ngoài ý muốn, Macie tạo **policy finding** (khác với **sensitive data finding** khi phát hiện PII trong object).
- **Dashboard & Inventory:** Thống kê tổng hợp số bucket public, trạng thái encryption, kích thước/số lượng object có thể phân tích.

### 4. Tích hợp & Quản trị tập trung đa tài khoản
- **Amazon EventBridge & Security Hub CSPM:** Đẩy findings sang EventBridge (kích hoạt Lambda/SNS xử lý tự động gần thời gian thực) và **AWS Security Hub CSPM** (hỗ trợ tổng hợp findings từ nhiều AWS Regions về một Region duy nhất).
- **Quản trị đa tài khoản (Multi-account):** Tích hợp **AWS Organizations** (hoặc gửi lời mời membership) để một tài khoản Macie administrator quản lý, bật Macie, xem policy findings và quét S3 buckets cho toàn bộ các member accounts.

---

## Chi phí & Dùng thử (Pricing & Free Trial — Exam Notes)

- **30-day free trial:** Khi bật Macie lần đầu trong một Region, tài khoản được tự động dùng thử miễn phí **30 ngày** cho việc đánh giá/giám sát bảo mật S3 buckets và có thể bao gồm **automated sensitive data discovery** (tùy cài đặt).
- **Lưu ý bẫy thi:** **30-day free trial KHÔNG bao gồm chi phí chạy Sensitive data discovery jobs** (các job quét theo lịch/chỉ định sẽ tính phí riêng, ngoài ra còn có thể phát sinh phí lấy dữ liệu S3 hoặc dùng customer-managed KMS keys để giải mã object).
- **Related Services:** Kết hợp **AWS Security Hub CSPM** (quản lý security posture tổng thể) và **Amazon GuardDuty** (phân tích CloudTrail data/management logs và threat intelligence để phát hiện hành vi xâm nhập/độc hại).
