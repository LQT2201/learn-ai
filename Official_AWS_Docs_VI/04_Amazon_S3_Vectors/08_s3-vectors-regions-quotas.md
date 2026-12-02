# AWS Regions, Endpoints và Service Quotas / AWS Regions, endpoints, and quotas for S3 Vectors

- **Source URL:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-regions-quotas.html

---

## 1. Đặc điểm Endpoints & Kết nối mạng

- **Mẫu Endpoint chuẩn:** `s3vectors.<region>.api.aws` (riêng `eusc-de-east-1` dùng `s3vectors.eusc-de-east-1.api.amazonwebservices.eu`).
- **Giao thức & Xác thực:** Chỉ dùng **HTTPS** với **Signature Version 4 (SigV4)**.
- **Dual-stack:** Hỗ trợ đồng thời **IPv6 và IPv4**.
- **Kết nối riêng tư (Private connectivity):** Hỗ trợ **AWS PrivateLink interface endpoints** (VPC endpoints).

## 2. Danh sách AWS Regions hỗ trợ (34 Regions)

- **US & Americas:**
  - `us-east-1` (N. Virginia), `us-east-2` (Ohio), `us-west-1` (N. California), `us-west-2` (Oregon)
  - `us-gov-east-1`, `us-gov-west-1` (AWS GovCloud US)
  - `ca-central-1` (Canada Central), `ca-west-1` (Calgary)
  - `mx-central-1` (Mexico Central), `sa-east-1` (Sao Paulo)
- **Europe & Africa:**
  - `eu-central-1` (Frankfurt), `eu-central-2` (Zurich), `eu-west-1` (Ireland), `eu-west-2` (London), `eu-west-3` (Paris), `eu-south-1` (Milan), `eu-south-2` (Spain), `eu-north-1` (Stockholm)
  - `eusc-de-east-1` (AWS European Sovereign Cloud - Germany)
  - `af-south-1` (Cape Town)
- **Asia Pacific:**
  - `ap-east-1` (Hong Kong), `ap-east-2` (Taipei)
  - `ap-south-1` (Mumbai), `ap-south-2` (Hyderabad)
  - `ap-northeast-1` (Tokyo), `ap-northeast-2` (Seoul), `ap-northeast-3` (Osaka)
  - `ap-southeast-1` (Singapore), `ap-southeast-2` (Sydney), `ap-southeast-3` (Jakarta), `ap-southeast-4` (Melbourne), `ap-southeast-5` (Malaysia), `ap-southeast-6` (New Zealand), `ap-southeast-7` (Thailand)

## 3. Service Quotas

- Mặc định mỗi quota được áp dụng **trên từng AWS Region** (per AWS Region) cho tài khoản AWS.
- Một số quota có thể gửi yêu cầu tăng qua **AWS Service Quotas**, trong khi một số giới hạn cứng khác không thể tăng.
- Chi tiết các con số định lượng xem tại [07_s3-vectors-limitations.md](file:///e:/Learning/AWS_MLA_C002/Official_AWS_Docs_VI/04_Amazon_S3_Vectors/07_s3-vectors-limitations.md).
