# Xác thực bằng Amazon Bedrock API Keys / API keys - Amazon Bedrock

- **Source URL:** https://docs.aws.amazon.com/bedrock/latest/userguide/api-keys.html

---

## Tổng quan (Overview)

**Amazon Bedrock API keys** cho phép xác thực các yêu cầu API tới Bedrock bằng **bearer token** (`Authorization: Bearer <token>`) thay vì ký request bằng AWS IAM credentials (SigV4) truyền thống. Mọi lệnh gọi API vẫn được ghi nhận trong **AWS CloudTrail** *(bản thân API key nằm trong authorization header nên không bị ghi vào log)*.

---

## So sánh Short-term vs. Long-term API Keys

| Tiêu chí | Short-term API Key (Khuyên dùng cho Production) | Long-term API Key (Chỉ dùng để thử nghiệm) |
| --- | --- | --- |
| **Thời hạn (Expiration)** | Tối đa **12 giờ** (hoặc hết hạn cùng session, tùy mốc nào ngắn hơn). | Tồn tại tới ngày hết hạn do người dùng cấu hình. |
| **Cơ chế quyền (IAM)** | Kế thừa trực tiếp quyền từ **IAM principal** tạo ra key đó. | Tạo một **IAM user** và gắn các IAM policies vào user đó. |
| **Phạm vi Region** | Nếu tạo từ Console, chỉ dùng được trong **AWS Region nơi tạo key**. | Phụ thuộc IAM policy gắn vào IAM user tương ứng. |
| **Cách tạo lập trình** | Thư viện `aws-bedrock-token-generator`: Python (`provide_token()`), JS (`getTokenProvider()`), Java (`BedrockTokenGenerator`). Hỗ trợ **tự động cache và refresh** khi gọi trước mỗi request. | `aws iam create-service-specific-credential --service-name bedrock.amazonaws.com --credential-age-days <N>` (trả về `ServiceApiKeyValue` và `ServiceSpecificCredentialId`). |
| **Thu hồi khi lộ key** | Hủy phiên (invalidate session) đã tạo key, hoặc gắn IAM policy **Deny** quyền `bedrock:CallWithBearerToken` / `bedrock-mantle:CallWithBearerToken`. | Vô hiệu hóa (`UpdateServiceSpecificCredential` với `Status=Inactive`), Reset (`ResetServiceSpecificCredential`), hoặc Xóa (`DeleteServiceSpecificCredential`). |

---

## Cách sử dụng & Quản trị IAM (Usage & IAM Governance)

### Sử dụng trong ứng dụng
- Gán biến môi trường **`AWS_BEARER_TOKEN_BEDROCK`** (hỗ trợ trực tiếp bởi `boto3` và SDK) hoặc truyền header HTTP `Authorization: Bearer <token>`.
- Với ứng dụng chạy dài (long-running apps), dùng `aws-bedrock-token-generator` gọi `provide_token()` trước mỗi request để tự động tận dụng token cache và tự động refresh trước khi hết hạn 12 giờ.

### Kiểm soát quyền tạo và sử dụng API Key qua IAM
- **`iam:CreateServiceSpecificCredential`:** Kiểm soát ai được phép tạo long-term API keys cho `bedrock.amazonaws.com`. Có thể giới hạn số ngày sống tối đa bằng condition key **`iam:ServiceSpecificCredentialAgeDays`** (vd: `NumericLessThanEquals: 90`) kết hợp **`iam:ServiceSpecificCredentialServiceName: bedrock.amazonaws.com`**.
- **`bedrock:CallWithBearerToken`:** Kiểm soát quyền dùng API key qua endpoint `bedrock-runtime`.
- **`bedrock-mantle:CallWithBearerToken`:** Kiểm soát quyền dùng API key qua endpoint `bedrock-mantle`.
- **Condition key phân biệt loại key:** Dùng **`bedrock:bearerTokenType`** hoặc **`bedrock-mantle:bearerTokenType`** với giá trị **`SHORT_TERM`** hoặc **`LONG_TERM`** để chỉ cho phép dùng short-term keys hoặc chặn hoàn toàn long-term keys.

---

## Điểm cần nhớ cho kỳ thi (Exam Takeaways)

- **Best practice bảo mật:** Dùng **Short-term API keys** (tối đa 12 giờ, kế thừa IAM role/principal, tự refresh qua `aws-bedrock-token-generator`) cho **production**; tuyệt đối không dùng Long-term keys cho production.
- Thu hồi/ngăn chặn bất kỳ identity nào dùng API key bằng cách `Deny` action **`bedrock:CallWithBearerToken`** (và `bedrock-mantle:CallWithBearerToken`), hoặc lọc theo **`bedrock:bearerTokenType = LONG_TERM`**.
- Biến môi trường chuẩn của Bedrock bearer token là **`AWS_BEARER_TOKEN_BEDROCK`**.
