# Quyền IAM Service Role cho Model Evaluation Job dùng Judge Model / Required service role permissions for creating a model evaluation job that uses a judge model - Amazon Bedrock

- **Source URL:** https://docs.aws.amazon.com/bedrock/latest/userguide/judge-service-roles.html

---

## Tổng quan (Overview)

Khi tạo một **model evaluation job** sử dụng mô hình **LLM-as-a-judge** (mô hình ngôn ngữ lớn làm giám khảo chấm điểm), bạn bắt buộc phải chỉ định một **IAM service role**. Role này cho phép Amazon Bedrock truy cập các tài nguyên S3 trong tài khoản và thay mặt bạn gọi các model được chỉ định.

---

## 1. Trust Policy (Chính sách tin cậy)

- Service principal trong Trust Policy phải là **`bedrock.amazonaws.com`**.

---

## 2. Quyền Amazon Bedrock bắt buộc (Required Amazon Bedrock IAM actions)

Policy gắn vào service role phải cho phép Bedrock gọi các evaluator models (ít nhất 1 supported evaluator model) và tạo/dừng batch inference job phục vụ đánh giá:

- **Actions bắt buộc:**
  - `bedrock:InvokeModel`
  - `bedrock:CreateModelInvocationJob`
  - `bedrock:StopModelInvocationJob`
- **Resources mẫu:** Bao gồm ARN của các loại tài nguyên model dự kiến dùng (foundation model, inference profile, provisioned model, hoặc imported model):
  - `arn:aws:bedrock:<region>::foundation-model/*`
  - `arn:aws:bedrock:<region>:<account-id>:inference-profile/*`
  - `arn:aws:bedrock:<region>:<account-id>:provisioned-model/*`
  - `arn:aws:bedrock:<region>:<account-id>:imported-model/*`
- **Lưu ý KMS:** Nếu dùng model mã hóa bằng **customer-managed KMS key**, phải thêm quyền KMS vào IAM service role policy **và** thêm service role này vào **AWS KMS key policy**.

---

## 3. Quyền Amazon S3 bắt buộc (Required Amazon S3 IAM actions)

Service role cần quyền đọc dataset prompt đầu vào (chỉ định trong `CreateEvaluationJob` hoặc Console) và ghi kết quả đánh giá vào S3 output bucket:

- **Actions bắt buộc:**
  - `s3:GetObject`
  - `s3:ListBucket`
  - `s3:PutObject`
  - `s3:GetBucketLocation`
  - `s3:AbortMultipartUpload`
  - `s3:ListBucketMultipartUploads`
- **Resources:** ARN của cả input dataset bucket/folder và output S3 bucket/folder.

---

## Điểm cần nhớ cho kỳ thi (Exam Takeaways)

- LLM-as-a-judge evaluation chạy ngầm các inference/batch invocation jobs nên service role (`bedrock.amazonaws.com`) cần bộ 3 quyền Bedrock: `InvokeModel`, `CreateModelInvocationJob`, `StopModelInvocationJob`, cùng quyền S3 đầy đủ (kể cả `AbortMultipartUpload` và `ListBucketMultipartUploads`).
- Nếu dùng customer-managed KMS key, phải cấp quyền ở **cả IAM role policy lẫn KMS key policy**.
