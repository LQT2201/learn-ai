# Bảo mật trong Amazon S3 Vectors / Security in S3 Vectors

- **Source URL:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-security.html

---

## 1. Độ bền dữ liệu (Data Durability)

- Dữ liệu ghi vào Amazon S3 Vectors được lưu trên Amazon S3, được thiết kế với độ bền dữ liệu **99.999999999% (11 nines)**.

## 2. Các trụ cột bảo mật cốt lõi

S3 Vectors cung cấp các lớp kiểm soát bảo mật nhằm đáp ứng yêu cầu tuân thủ (compliance) và bảo vệ dữ liệu cho hệ thống ML và semantic search:

1. **Encryption at rest & in transit (Mã hóa khi lưu trữ và khi truyền tải):**
   - Toàn bộ dữ liệu được mã hóa khi lưu trữ (encryption at rest — theo tài liệu tích hợp Bedrock KB của S3 Vectors, mặc định dùng **SSE-S3** và tùy chọn **AWS KMS**) và truyền qua kênh bảo mật (**HTTPS** với **SigV4**).
2. **Identity and Access Management (IAM & Policies):**
   - Kiểm soát truy cập thông qua IAM policies, vector bucket policies (sử dụng namespace `s3vectors`), và Service Control Policies (SCPs).
   - **Block Public Access:** Luôn bật và không thể tắt trên mọi vector bucket (theo tài liệu tổng quan S3 Vectors).
3. **Private Network Connectivity (Kết nối mạng riêng tư):**
   - Hỗ trợ **VPC endpoints (AWS PrivateLink)** cho S3 Vectors để lưu lượng truy cập giữa VPC và S3 Vectors không đi qua internet công cộng.
