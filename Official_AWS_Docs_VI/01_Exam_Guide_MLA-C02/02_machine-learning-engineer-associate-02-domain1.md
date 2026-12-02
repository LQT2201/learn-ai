# Content Domain 1: Chuẩn bị dữ liệu cho ML và AI / Content Domain 1: Data Preparation for ML and AI

- **Source URL:** https://docs.aws.amazon.com/aws-certification/latest/machine-learning-engineer-associate-02/machine-learning-engineer-associate-02-domain1.html

---

## Các tác vụ (Tasks)

- **Task 1.1:** Thu thập và lưu trữ dữ liệu (Collect and store data).
- **Task 1.2:** Thực hiện chuyển đổi dữ liệu, kỹ thuật đặc trưng và tiền xử lý (Perform data transformation, feature engineering, and pre-processing).
- **Task 1.3:** Kiểm định chất lượng dữ liệu và quản lý thiên lệch (Validate data quality and manage bias).

## Task 1.1: Thu thập và lưu trữ dữ liệu (Collect and store data)

- **Skill 1.1.1:** Trích xuất dữ liệu từ các nguồn dữ liệu (ví dụ: Amazon S3, Amazon EBS, Amazon EFS, Amazon RDS, Amazon DynamoDB, Amazon OpenSearch Service).
- **Skill 1.1.2:** Đưa ra quyết định lưu trữ và cấu hình các dịch vụ lưu trữ dựa trên chi phí, hiệu năng, cấu trúc dữ liệu (data structure) và yêu cầu tuân thủ dữ liệu (data compliance).
- **Skill 1.1.3:** Khắc phục sự cố và gỡ lỗi (troubleshoot and debug) các vấn đề về thu nạp (ingestion) và lưu trữ dữ liệu liên quan đến dung lượng (capacity) và khả năng mở rộng (scalability).
- **Skill 1.1.4:** Sử dụng các nguồn dữ liệu luồng (streaming data sources) của AWS để thu nạp dữ liệu (ví dụ: sử dụng Amazon Kinesis, Apache Flink, Apache Kafka).
- **Skill 1.1.5:** Thu nạp từ và ghi dữ liệu bằng các định dạng dữ liệu phù hợp (ví dụ: Apache Parquet, JSON, CSV, ORC) dựa trên mẫu truy cập dữ liệu (data access patterns).
- **Skill 1.1.6:** Hợp nhất (merge) dữ liệu từ nhiều nguồn (ví dụ: sử dụng kỹ thuật lập trình, AWS Glue, Apache Spark).
- **Skill 1.1.7:** Cấu hình cơ sở dữ liệu vector có khả năng mở rộng (scalable vector databases) cho các ứng dụng AI (ví dụ: OpenSearch Service, Amazon RDS with pgvector, Amazon S3) dựa trên các thông số kỹ thuật (specifications).
- **Skill 1.1.8:** Thu nạp và lưu trữ các loại dữ liệu đa dạng (ví dụ: văn bản, hình ảnh, âm thanh) cho các ứng dụng AI và ML.
- **Skill 1.1.9:** Thu nạp dữ liệu vào SageMaker Feature Store.

## Task 1.2: Thực hiện chuyển đổi dữ liệu, kỹ thuật đặc trưng và tiền xử lý (Perform data transformation, feature engineering, and pre-processing)

- **Skill 1.2.1:** Chuyển đổi dữ liệu bằng các công cụ AWS (ví dụ: AWS Glue, AWS Glue DataBrew, Spark trên Amazon EMR, SageMaker Data Wrangler).
- **Skill 1.2.2:** Tạo và quản lý các đặc trưng (features) bằng các công cụ AWS (ví dụ: SageMaker Feature Store).
- **Skill 1.2.3:** Chuyển đổi dữ liệu luồng (streaming data) (ví dụ: sử dụng AWS Lambda, Spark).
- **Skill 1.2.4:** Thực hiện kỹ thuật đặc trưng (feature engineering) (ví dụ: scaling [co giãn thang đo], standardization [chuẩn hóa theo phân phối chuẩn], feature splitting [tách đặc trưng], binning [chia giỏ/rời rạc hóa], log transformation [biến đổi logarit], normalization [chuẩn hóa về khoảng giá trị]).
- **Skill 1.2.5:** Cấu hình và sử dụng các embedding models (mô hình nhúng) để chuyển đổi dữ liệu văn bản và hình ảnh thành biểu diễn số học (numerical representations).
- **Skill 1.2.6:** Áp dụng các kỹ thuật tiền xử lý văn bản nâng cao (ví dụ: tokenization [tách token], domain-specific augmentation [tăng cường dữ liệu theo miền chuyên biệt]).
- **Skill 1.2.7:** Chuẩn bị tài liệu cho các ứng dụng Retrieval Augmented Generation (RAG - Tạo sinh tăng cường truy xuất) (ví dụ: chunking strategies [chiến lược chia đoạn], metadata extraction [trích xuất siêu dữ liệu]).
- **Skill 1.2.8:** Che dấu (mask), biên tập ẩn (redact) và ẩn danh hóa (anonymize) dữ liệu.
- **Skill 1.2.9:** Chuẩn bị dữ liệu cho FM fine-tuning (tinh chỉnh mô hình nền tảng), continuous pre-training (huấn luyện tiền kỳ liên tục) và model distillation (chưng cất mô hình).

## Task 1.3: Kiểm định chất lượng dữ liệu và quản lý thiên lệch (Validate data quality and manage bias)

- **Skill 1.3.1:** Kiểm định chất lượng dữ liệu (validate data quality) (ví dụ: sử dụng DataBrew, AWS Glue Data Quality).
- **Skill 1.3.2:** Gán nhãn (label) và chú thích (annotate) dữ liệu.
- **Skill 1.3.3:** Xác định và giảm thiểu các nguồn gây thiên lệch (bias) trong dữ liệu bằng các công cụ và kỹ thuật của AWS (ví dụ: dataset splitting [chia tập dữ liệu], shuffling [xáo trộn], augmentation [tăng cường dữ liệu]).
- **Skill 1.3.4:** Tối ưu hóa phân phối dữ liệu đa phương thức (multimodal data distributions) bằng cách áp dụng các thước đo thiên lệch (bias metrics) trên tài nguyên số, văn bản và hình ảnh.
- **Skill 1.3.5:** Xử lý mất cân bằng lớp (class imbalance) trong các tập dữ liệu số, văn bản và hình ảnh.
- **Skill 1.3.6:** Kiểm định tính toàn vẹn của dữ liệu huấn luyện AI (ví dụ: prompt-response pair validation [kiểm tra tính hợp lệ cặp prompt-câu trả lời], content safety screening [sàng lọc an toàn nội dung]).
- **Skill 1.3.7:** Làm sạch dữ liệu (clean data) (ví dụ: phát hiện giá trị ngoại lai [detecting outliers], điền khuyết dữ liệu thiếu [imputing missing data], khử trùng lặp [deduplication]).
