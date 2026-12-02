# AWS Key Management Service (AWS KMS) là gì? / AWS Key Management Service

- **Source URL:** https://docs.aws.amazon.com/kms/latest/developerguide/overview.html

---

## Tổng quan (Overview)

**AWS Key Management Service (AWS KMS)** là dịch vụ được quản lý bởi AWS giúp tạo và kiểm soát các khóa mã hóa (**KMS keys**) dùng để **mã hóa (encrypt)** và **ký số (sign)** dữ liệu.

---

## Cơ chế bảo mật cốt lõi (Core Security Properties)

- **Bảo vệ bởi HSM đạt chuẩn FIPS 140-3 Security Level 3:** Các KMS keys được bảo vệ trong **Hardware Security Modules (HSM)** đạt chứng nhận **FIPS 140-3 Security Level 3**.
- **Khóa không bao giờ rời khỏi AWS KMS ở dạng chưa mã hóa (unencrypted):** Mọi KMS key (đóng vai trò **root key** trong phân cấp bảo vệ khóa) được tạo, quản lý, sử dụng và xóa hoàn toàn bên trong AWS KMS. Để sử dụng hoặc quản lý khóa, ứng dụng/dịch vụ phải gọi API của AWS KMS.
- **Kiểm soát truy cập chặt chẽ:** Sử dụng **Key policies** (chính sách khóa) để đảm bảo chỉ các định danh tin cậy mới có quyền truy cập và sử dụng KMS keys.

---

## Phạm vi vùng, Giá cả & SLA (Regions, Pricing & SLA)

- **Phạm vi vùng (Regional):** AWS KMS hoạt động theo từng **AWS Region** (không phải tất cả tính năng KMS đều giống nhau ở mọi Region — xem bảng Endpoints and Quotas).
- **Chi phí (Pricing):** Không yêu cầu hợp đồng hay cam kết tối thiểu (pay-as-you-go).
- **SLA:** Được bảo đảm bởi **AWS KMS Service Level Agreement (SLA)** về tính sẵn sàng của dịch vụ.
