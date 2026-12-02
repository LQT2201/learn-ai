# Điều kiện tiên quyết cho Automatic Model Evaluation Job / Required steps before creating your first automatic model evaluation job - Amazon Bedrock

- **Source URL:** https://docs.aws.amazon.com/bedrock/latest/userguide/model-evaluation-type-automatic.html

---

## Tổng quan (Overview)

Trước khi tạo một **automatic model evaluation job** (công việc đánh giá mô hình tự động), bạn cần chuẩn bị đầy đủ quyền truy cập model, S3 cùng vùng, và IAM service role.

---

## 6 Yêu cầu tiên quyết cấp dịch vụ (Service-level Prerequisites)

1. **Quyền truy cập Foundation Model:** Cần quyền truy cập tối thiểu một Amazon Bedrock foundation model.
2. **Quyền thao tác Console / CLI / SDK:** IAM identity của người tạo job phải có quyền gọi các API đánh giá và liệt kê tài nguyên Bedrock.
3. **IAM Service Role:** Amazon Bedrock sử dụng service role để thay mặt bạn thực thi job (đọc input dataset, gọi model, ghi output vào S3).
4. **Amazon S3 cùng Region (Same AWS Region):** **Tất cả dữ liệu đầu vào và kết quả đầu ra** của automatic model evaluation job bắt buộc phải nằm trong S3 bucket thuộc **cùng một AWS Region** với nơi chạy job.
5. **CORS (Cross-Origin Resource Sharing):** **KHÔNG bắt buộc** cấu hình CORS trên S3 output bucket cho **automatic model evaluation jobs**. Cấu hình CORS **chỉ bắt buộc** đối với **human-based model evaluation jobs** (để trình duyệt của người đánh giá đọc dữ liệu trực tiếp từ S3).

---

## Quyền IAM tối thiểu cho người dùng Console (Console Permissions)

Policy gắn cho IAM user/group/role tạo job qua Console gồm 3 nhóm quyền:

1. **Truyền Service Role (`iam:PassRole`):**
   - Resource: `arn:aws:iam::<account-id>:role/service-role/Amazon-Bedrock-IAM-Role-*`
   - Condition bắt buộc: `"StringEquals": {"iam:PassedToService": "bedrock.amazonaws.com"}`
2. **Quyền Bedrock Evaluation & Model Discovery:**
   - Job lifecycle: `bedrock:CreateEvaluationJob`, `bedrock:GetEvaluationJob`, `bedrock:ListEvaluationJobs`, `bedrock:StopEvaluationJob`
   - Liệt kê/đọc thông tin các loại model: `GetCustomModel`, `ListCustomModels`, `Create/Update/Get/ListProvisionedModelThroughput`, `GetImportedModel`, `ListImportedModels`, `ListMarketplaceModelEndpoints`, và tagging (`ListTagsForResource`, `TagResource`, `UntagResource`).
   - Resource: giới hạn theo ARN của `foundation-model`, `inference-profile`, `provisioned-model`, `imported-model`.
3. **Quyền S3 cho Console:**
   - `s3:GetObject`, `s3:GetBucketCORS`, `s3:ListBucket`, `s3:ListBucketVersions`, `s3:GetBucketLocation` trên output bucket và file input dataset (vd: `prompts.jsonl`).

---

## Điểm cần nhớ cho kỳ thi (Exam Takeaways)

- **Bẫy thi kinh điển về CORS:** **Human-based evaluation** $\rightarrow$ Bắt buộc cấu hình **CORS** trên S3 bucket; **Automatic evaluation** $\rightarrow$ **Không** cần CORS.
- **Ràng buộc Region:** Input dataset S3 và Output S3 bucket phải nằm **cùng AWS Region** với evaluation job.
- Người tạo job cần quyền `iam:PassRole` kèm điều kiện `iam:PassedToService = bedrock.amazonaws.com`.
