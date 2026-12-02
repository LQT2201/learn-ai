# Amazon Managed Workflows for Apache Airflow (MWAA) là gì? / What Is Amazon Managed Workflows for Apache Airflow?

- **Source URL:** https://docs.aws.amazon.com/mwaa/latest/userguide/what-is-mwaa.html

---

## Tổng quan (Overview)

**Amazon Managed Workflows for Apache Airflow (MWAA)** là dịch vụ được quản lý hoàn toàn (**managed service**) cho **Apache Airflow** giúp thiết lập, lập lịch và vận hành các **data & ML pipelines (workflows)** bằng **Python** và **DAGs (Directed Acyclic Graphs)** ở quy mô lớn trên AWS mà không cần quản lý hạ tầng về độ sẵn sàng, bảo mật hay mở rộng.

---

## Kiến trúc hệ thống (Architecture — Exam-Critical)

Một môi trường Amazon MWAA hoạt động trong tài khoản của bạn với kiến trúc cô lập và bảo mật cao:
- **Scheduler & Workers:** Chạy dưới dạng các container **AWS Fargate** kết nối vào **private subnets** trong **Amazon VPC** của bạn. *(Hỗ trợ multiple schedulers từ Apache Airflow v2 trở lên).*
- **Metadatabase:** Mỗi môi trường có một Apache Airflow metadatabase do **AWS quản lý**, mà scheduler và workers truy cập thông qua **VPC endpoint bảo mật riêng tư**.
- **Webserver Access Modes (2 chế độ truy cập):**
  - **Public network:** Truy cập Airflow UI qua internet thông qua VPC endpoint công khai.
  - **Private network:** Chỉ truy cập Airflow UI **từ bên trong VPC của bạn** thông qua private VPC endpoint.
  - *(Lưu ý: Với Apache Airflow v3 trở lên, MWAA webserver còn host cả execution API server của Airflow).*
- **Kết nối dịch vụ ngoài:** Các container Fargate của scheduler/worker cần có đường truy cập tới **Amazon S3** (lưu DAGs và file hỗ trợ), **Amazon CloudWatch**, **Amazon SQS**, và **AWS KMS**.

---

## Tính năng cốt lõi & Tích hợp (Features & Integrations)

- **Automatic Scaling:** Tự động thêm/bớt **Apache Airflow workers** dựa trên tải thực tế trong khoảng giới hạn **min và max** bạn cấu hình.
- **Worker Fleets & Containers:** Hỗ trợ mở rộng worker linh hoạt trên **Amazon ECS on AWS Fargate** và chạy pod thông qua các **ECS/Kubernetes operators**.
- **Bảo mật & Phân quyền tích hợp sẵn:**
  - **Authentication/Authorization:** Kiểm soát truy cập Airflow webserver và quyền của worker bằng **AWS IAM** (role-based) hoặc tích hợp **AWS IAM Identity Center** (cho định danh theo từng người dùng và phân quyền IAM-native).
  - **Encryption:** Dữ liệu được tự động mã hóa mặc định bằng **AWS KMS**.
- **Giám sát (Monitoring):** Tự động gửi environment metrics và (khi bật) Apache Airflow logs về **Amazon CloudWatch** để phát hiện chậm trễ hoặc lỗi task.
- **Streamlined Upgrades & Patches:** AWS định kỳ cung cấp các phiên bản Apache Airflow mới và tự vá lỗi image.
- **Tích hợp rộng rãi:** Có sẵn operators/sensors cho **Amazon SageMaker AI**, **AWS Glue**, **Amazon EMR**, **Amazon Athena**, **AWS Batch**, **AWS Lambda**, **Amazon Redshift**, **Amazon S3**, **Amazon EKS**, **Amazon Data Firehose**, **DynamoDB**, **SQS/SNS**, cũng như **Apache Spark, Hive, Presto, Hadoop**.
