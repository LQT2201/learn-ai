# Quy trình điều phối ML (Pipelines) - Amazon SageMaker AI / Pipelines - Amazon SageMaker AI

- **Source URL:** https://docs.aws.amazon.com/sagemaker/latest/dg/pipelines.html

---

## Tổng quan (Overview)
**Amazon SageMaker Pipelines** là dịch vụ điều phối quy trình công việc (*workflow orchestration*) chuyên biệt để tự động hóa vòng đời phát triển machine learning (MLOps).

---

## Lợi thế cốt lõi (Key Advantages)
1. **Hạ tầng Serverless tự động mở rộng (*Auto-scaling serverless infrastructure*):** Không cần quản lý máy chủ điều phối; SageMaker AI tự động cấp phát, mở rộng và tắt tài nguyên điều phối theo nhu cầu thực thi pipeline.
2. **Trải nghiệm đa giao diện (*Intuitive user experience*):** Hỗ trợ xây dựng và quản lý qua giao diện kéo-thả trực quan (**Amazon SageMaker Studio visual editor**), **SageMaker Python SDK**, APIs hoặc JSON.
3. **Tích hợp sâu với AWS & SageMaker AI:** Tự động hóa chuỗi các bước: xử lý dữ liệu (**SageMaker Processing**), huấn luyện/tinh chỉnh (**SageMaker Training**), đánh giá (*evaluation*), triển khai (**SageMaker AI Inference**) và giám sát (*monitoring*) với liên kết sâu (*deep links*) để debug và theo dõi ở quy mô lớn.
4. **Tối ưu chi phí (*Reduced costs*):** Không tính phí riêng cho hạ tầng điều phối; bạn **chỉ trả tiền cho môi trường SageMaker Studio và các job/lưu trữ thực sự được Pipelines chạy** (Training, Processing, Inference, Amazon S3).
5. **Khả năng kiểm toán & Truy xuất nguồn gốc (*Auditability and lineage tracking*):** Có sẵn cơ chế quản lý phiên bản (*built-in versioning*) cho lịch sử cập nhật và thực thi pipeline, kết hợp **Amazon SageMaker ML Lineage Tracking** để phân tích nguồn gốc dữ liệu (*data sources*) và đối tượng tiêu thụ (*data consumers*) xuyên suốt vòng đời ML.
