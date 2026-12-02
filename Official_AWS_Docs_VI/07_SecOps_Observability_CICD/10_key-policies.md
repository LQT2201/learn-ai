# Chính sách khóa trong AWS KMS / Key policies in AWS KMS

- **Source URL:** https://docs.aws.amazon.com/kms/latest/developerguide/key-policies.html

---

## Tổng quan (Overview)

**Key policy** là một **resource policy** (chính sách gắn trực tiếp vào tài nguyên) cho một AWS KMS key, và là **cách thức chính (primary way)** để kiểm soát quyền truy cập vào KMS key đó.
- **Bắt buộc phải có:** Mọi KMS key đều phải có ít nhất một key policy (mặc định được tạo với `default` key policy).
- **AWS RAM:** Nếu chia sẻ KMS key thông qua **AWS Resource Access Manager (AWS RAM)**, khóa sẽ có thêm một key policy riêng tên là `AWS_RAM` do AWS RAM tạo và quản lý.

---

## Quy tắc phân quyền cốt lõi (Authorization Rules — Exam-Critical)

### 1. Nguyên tắc từ chối ngầm định tuyệt đối (Explicit Allow Required)
- **Không một AWS principal nào — kể cả `root user` của tài khoản hay người tạo khóa (key creator) — có quyền trên KMS key** trừ khi được cấp quyền **explicitly allowed** (cho phép tường minh) và không bị **denied** trong **key policy**, **IAM policy**, hoặc **grant**.

### 2. Mối quan hệ giữa Key Policy và IAM Policy (Exam Trap!)
- **IAM policy không thể tự mình cấp quyền (`Allow`) cho KMS key:** Trừ khi **key policy cho phép tường minh** việc ủy quyền cho IAM policies (bằng cách thêm statement cho phép root account quản lý và bật IAM policies), mọi statement `Allow` trong IAM policy sẽ **hoàn toàn không có hiệu lực**.
- *(Lưu ý: `default` key policy có bật sẵn hỗ trợ IAM policies. Nếu bạn viết custom key policy và bỏ sót statement bật IAM policies, toàn bộ IAM permissions tới key đó sẽ mất tác dụng).*
- **Ngược lại với `Deny`:** Bạn **có thể** dùng IAM policy để **từ chối (`Deny`)** quyền truy cập KMS key mà **không cần** sự cho phép từ key policy.

### 3. Phạm vi Regional (Khác với IAM Global)
- Khác với IAM policies (có phạm vi **global**), **key policies có phạm vi Regional**: một key policy chỉ kiểm soát quyền truy cập cho KMS key nằm trong **cùng AWS Region**, không có tác dụng lên KMS keys ở các Region khác.

---

## 3 Cơ chế kiểm soát truy cập KMS Key
1. **Key policies** (Resource policy — bắt buộc, là nguồn thẩm quyền gốc)
2. **IAM policies** (Identity policy — chỉ có hiệu lực `Allow` khi được key policy cho phép)
3. **Grants** (Cơ chế cấp quyền tạm thời/theo chương trình cho phép người được ủy quyền dùng KMS key không cần sửa key policy)
