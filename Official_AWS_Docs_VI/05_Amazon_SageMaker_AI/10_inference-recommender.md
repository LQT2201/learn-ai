# Bộ đề xuất suy luận Amazon SageMaker / Amazon SageMaker Inference Recommender - Amazon SageMaker AI

- **Source URL:** https://docs.aws.amazon.com/sagemaker/latest/dg/inference-recommender.html

---

## Tổng quan (Overview)
**Amazon SageMaker Inference Recommender** tự động hóa việc kiểm thử tải (*load testing*) và tinh chỉnh cấu hình trên nhiều loại ML instance của SageMaker AI để tìm ra cấu hình endpoint mang lại **hiệu năng tốt nhất với chi phí thấp nhất**.

- **Phạm vi tối ưu:** Áp dụng cho cả **Real-time inference** và **Serverless inference** endpoints.
- **Các yếu tố được đánh giá & đề xuất:**
  - Instance type & Instance count
  - Container parameters
  - Model optimizations (tối ưu hóa mô hình)
  - Max concurrency & Memory size (cho Serverless Inference)
- **Chi phí:** Chỉ tính phí cho các instances được sử dụng trong thời gian chạy benchmark/recommendation jobs.

---

## Quy trình hoạt động (How It Works)
1. **Chuẩn bị mô hình:** Tạo mô hình qua API **`CreateModel`** hoặc đăng ký mô hình vào **SageMaker Model Registry** cùng model artifacts.
2. **Chạy Recommendation Job:** Dùng **AWS SDK for Python (Boto3)** hoặc **SageMaker AI console** để chạy các bài benchmark qua nhiều cấu hình endpoint khác nhau.
3. **Phân tích & Quyết định:** Thu thập và trực quan hóa các chỉ số hiệu năng (*performance*) và mức sử dụng tài nguyên (*resource utilization* / CloudWatch metrics) để chọn loại endpoint và cấu hình tối ưu nhất cho workload.
