# Quản lý Vector Bucket Policies / Managing vector bucket policies

- **Source URL:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-bucket-policy.html

---

## 1. Khái niệm & Mục đích

**Vector bucket policies** là các **resource-based policies** gắn trực tiếp vào vector bucket để kiểm soát quyền truy cập vào bucket và các vector index bên trong.

- **Cross-account access:** Hữu ích để cấp quyền cho các principals (tài khoản/role) thuộc tài khoản AWS khác.
- **Công cụ quản lý:** Amazon S3 Console (tab **Permissions** -> **Vector bucket policy**), AWS CLI (`aws s3vectors`), AWS SDKs, và Amazon S3 REST API.

## 2. Các API & Lệnh CLI quản lý Policy

| API Operation | Lệnh AWS CLI (`aws s3vectors`) | Chức năng |
| --- | --- | --- |
| **`PutVectorBucketPolicy`** | `aws s3vectors put-vector-bucket-policy` | Thêm mới hoặc cập nhật bucket policy |
| **`GetVectorBucketPolicy`** | `aws s3vectors get-vector-bucket-policy` | Xem bucket policy hiện tại |
| **`DeleteVectorBucketPolicy`** | `aws s3vectors delete-vector-bucket-policy` | Xóa bucket policy |

## 3. Cấu trúc Policy mẫu

Vector bucket policy sử dụng service namespace **`s3vectors`** và định dạng ARN của vector bucket:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Principal": {
        "AWS": "arn:aws:iam::111122223333:root"
      },
      "Action": "s3vectors:*",
      "Resource": "arn:aws:s3vectors:aws-region:111122223333:bucket/amzn-s3-demo-vector-bucket"
    }
  ]
}
```

Ví dụ lệnh CLI áp dụng policy:

```bash
aws s3vectors put-vector-bucket-policy \
  --vector-bucket-name "amzn-s3-demo-vector-bucket" \
  --policy '{"Version": "2012-10-17","Statement":[{"Effect":"Allow","Principal":{"AWS":"arn:aws:iam::111122223333:root"},"Action":"s3vectors:*","Resource":"arn:aws:s3vectors:aws-region:111122223333:bucket/amzn-s3-demo-vector-bucket"}]}'
```
