# AWS Lake Formation là gì? / What is AWS Lake Formation?

- **Source URL:** https://docs.aws.amazon.com/lake-formation/latest/dg/what-is-lake-formation.html

---

## Tổng quan (Overview)

**AWS Lake Formation** là dịch vụ giúp quản trị tập trung (**centrally govern**), bảo mật (**secure**) và chia sẻ dữ liệu toàn cầu (**globally share**) cho các tác vụ **analytics** và **machine learning**.
- Quản lý **fine-grained access control** (kiểm soát truy cập chi tiết) đối với dữ liệu data lake trên **Amazon S3**, metadata trong **AWS Glue Data Catalog**, cũng như các nguồn dữ liệu ngoài như **Amazon Redshift**, **Amazon DynamoDB**, và dữ liệu bên thứ ba.
- **Mô hình phân quyền (Permissions model):** Bổ sung cho IAM permissions model bằng cơ chế `GRANT` / `REVOKE` tương tự RDBMS ở cấp **database, table, column, row, và cell**.
- **Thực thi trên các dịch vụ tiêu thụ:** **Amazon Athena**, **AWS Quick** (QuickSight), **Amazon Redshift Spectrum**, **Amazon EMR** (Apache Spark), và **AWS Glue ETL**.

---

## Tính năng quản lý & Nạp dữ liệu (Data Ingestion & Federation)

- **Nạp từ Database trên AWS (RDS / EC2):** Hỗ trợ nạp dữ liệu toàn phần (**bulk**) và tăng dần (**incremental**) từ **MySQL, PostgreSQL, SQL Server, MariaDB, Oracle**.
- **Nạp từ nguồn On-premises:** Kết nối qua **JDBC** (hoặc viết custom ETL job bằng AWS Glue cho các nguồn khác).
- **Catalog & Label:** Dùng **AWS Glue crawlers** quét Amazon S3 để tạo schema trong Data Catalog, sau đó gắn nhãn bằng **LF-Tags**.
- **Federated Catalogs (Không cần di chuyển dữ liệu/metadata):**
  - **Amazon Redshift:** Đăng ký Redshift namespace/cluster với Data Catalog (hỗ trợ truy vấn qua engine chuẩn **Apache Iceberg REST catalog OpenAPI** như EMR Serverless, Athena) hoặc tạo AWS Glue managed catalog cho Redshift (`glue:CreateCatalog` với type `Managed`, source `Redshift`), và quản lý quyền tới cấp dòng/cột cho **Redshift datashares**.
  - **External data sources & metastores:** Kết nối qua **AWS Glue connections** hoặc kết nối external Hive metastores để áp dụng quyền Lake Formation mà không cần migrate metadata.
  - **Amazon S3 Table Buckets:** Xuất bản và catalog **Amazon S3 Tables** thành đối tượng Data Catalog và đăng ký làm data location trong Lake Formation.
  - **AWS Data Exchange:** Hỗ trợ cấp phép thương mại hóa dữ liệu Lake Formation qua AWS Data Exchange.

---

## Các tính năng bảo mật trọng tâm (Security Management — Exam Focus)

1. **Fine-grained Access Control:** Phân quyền ở cấp **database, table, column, row, và cell** cho IAM users/roles và người dùng liên kết qua **external identity provider (IdP)**.
2. **Row and Cell-level Security:** Tạo **data filters** để ẩn cột nhạy cảm (PII) và lọc dòng theo điều kiện.
3. **Tag-Based Access Control (TBAC / LF-Tags):** Tạo các nhãn logic (**LF-Tags**) gắn lên database, table, hoặc column để quản lý hàng nghìn quyền truy cập tập trung thay vì cấp quyền thủ công theo từng bảng/tài nguyên. Hỗ trợ tìm kiếm văn bản trên metadata.
4. **Attribute-Based Access Control (ABAC):** Cấp quyền trên đối tượng Data Catalog dựa trên **IAM tags**, **session tags**, hoặc **IdP attributes** truyền qua **IAM federation with trusted identity propagation** (áp dụng cả trong cùng account và cross-account).
5. **Hybrid Access Mode:** Cho phép bật quyền Lake Formation **chọn lọc và từng bước** (selectively and incrementally) trên database/table trong Data Catalog mà không làm gián đoạn các IAM policy và S3/Glue policy hiện có của những người dùng/workload khác.
6. **Cross-account Data Sharing:** Chia sẻ quyền truy cập metadata và dữ liệu S3 chi tiết giữa nhiều AWS accounts, trong **AWS Organizations**, hoặc trực tiếp với IAM principals ở account khác.
7. **Audit Logging:** Tích hợp chặt chẽ với **AWS CloudTrail** để ghi lại toàn bộ lịch sử truy cập dữ liệu (ai, dùng dịch vụ nào, truy cập dữ liệu gì, khi nào).
