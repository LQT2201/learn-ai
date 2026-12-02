# AWS Glue Data Quality / AWS Glue Data Quality

- **Source URL:** https://docs.aws.amazon.com/glue/latest/dg/glue-data-quality.html

---

## Tổng quan (Overview)

**AWS Glue Data Quality** là tính năng **serverless** giúp đo lường và giám sát chất lượng dữ liệu, được xây dựng trên framework mã nguồn mở **DeeQu** (tránh vendor lock-in).
- Sử dụng ngôn ngữ **Data Quality Definition Language (DQDL)** để định nghĩa các **data quality rules** (quy tắc chất lượng dữ liệu).
- Cung cấp **hơn 25 quy tắc dựng sẵn** (out-of-the-box rules), khả năng **Recommend rules** (tự động đề xuất quy tắc sau 2 cú click), tính **Data Quality score** (tỷ lệ % rule đạt `true`), và phát hiện bất thường bằng **Machine Learning (ML-based anomaly detection)**.
- Hỗ trợ đánh dấu/cô lập các bản ghi lỗi (**zero in on bad data**) trong ETL jobs.

---

## Hai điểm tích hợp chính (Two Entry Points)

### 1. Data Quality for AWS Glue Data Catalog
- Đánh giá các **tables** và **Amazon Athena views** (tạo bằng `CREATE VIEW`) đã được lưu trong **AWS Glue Data Catalog**.
- Phù hợp cho **data stewards**, **business analysts** (không cần viết code), phục vụ quản trị dữ liệu (**data governance**) hoặc giám sát ở cấp **catalog/database** (tự động áp dụng cho cả các bảng mới thêm sau này thông qua **data quality evaluation configuration**).

### 2. Data Quality for AWS Glue ETL Jobs
- Thực hiện kiểm tra chất lượng dữ liệu **chủ động (proactive)** để lọc bỏ dữ liệu xấu *trước khi* nạp vào data lake.
- Giao diện: **AWS Glue Studio**, notebooks, interactive sessions, thư viện Glue ETL và APIs.

### Bảng so sánh Data Catalog vs. ETL Jobs (Exam-Critical)

| Tính năng (Feature) | Data Catalog | ETL Jobs |
| :--- | :--- | :--- |
| **Nguồn dữ liệu (Data sources)** | Amazon S3, Amazon Redshift, JDBC tương thích Data Catalog, **Apache Iceberg, Apache Hudi, Delta Lake**, Athena views (`CREATE VIEW`), S3 Tables, Lake Formation managed OTF (có giới hạn; không hỗ trợ multi-dialect protected views) | **Mọi nguồn** AWS Glue hỗ trợ, gồm custom & third-party connectors |
| **Rule recommendations** (Đề xuất rule) | **Có hỗ trợ** (gồm `BASIC` mặc định và `ADVANCED` qua Amazon Bedrock) | Không hỗ trợ |
| **Author & run DQDL rules** | Có hỗ trợ | Có hỗ trợ |
| **Auto scaling & AWS Glue Flex** | Không hỗ trợ | **Có hỗ trợ** |
| **Lập lịch (Scheduling)** | Step Functions, Data quality evaluation configurations | Step Functions, AWS Glue Workflows |
| **Giám sát cấp Catalog / Database** | **Có hỗ trợ** (qua evaluation configurations) | Không hỗ trợ |
| **Xác định bản ghi lỗi (Failed records)** | Không hỗ trợ | **Có hỗ trợ** |
| **Incremental data quality** | Qua **pushdown predicates** | Qua **AWS Glue job bookmarks** |
| **ML-based anomaly detection & Dynamic rules** | Có hỗ trợ (Data Catalog dùng `ObservationScope=ALL`) | Có hỗ trợ |
| **Tích hợp EventBridge, CloudWatch, S3, CloudFormation** | Có hỗ trợ | Có hỗ trợ |

---

## Giới hạn kỹ thuật & Lưu ý quan trọng (Limits & Considerations)

- **Giới hạn cấu trúc dữ liệu:** Các data quality rules **không thể** đánh giá trực tiếp dữ liệu dạng **nested** (lồng nhau) hoặc **list-type** — phải làm phẳng (**flatten nested structs**) trước.
- **Giới hạn Ruleset:**
  - Tối đa **2.000 rules** trong một **ruleset**.
  - Kích thước tối đa của một ruleset là **65 KB**. (Nếu lớn hơn cần tách thành nhiều ruleset).
- **Giới hạn Thống kê (Statistics):**
  - Tối đa **100.000 statistics** trên mỗi AWS account (lưu trữ miễn phí).
  - Thời gian lưu giữ tối đa: **2 năm** (two years).

---

## Thuật ngữ & Tính năng DQDL mới đáng chú ý (Terminology & Key Capabilities)

- **Rule:** Biểu thức DQDL kiểm tra một đặc tính dữ liệu và trả về giá trị Boolean (`true`/`false`).
- **Analyzer:** Biểu thức DQDL thu thập thống kê dữ liệu (**statistics**) theo thời gian để phục vụ thuật toán ML phát hiện bất thường.
- **Observation:** Nhận định chưa xác nhận (unconfirmed insight) do AWS Glue sinh ra khi phân tích thống kê từ rules/analyzers theo thời gian.
- **Data Quality Score:** Tỷ lệ phần trăm các rule đạt (`true`) khi đánh giá ruleset.
- **Dynamic Rules:** Hỗ trợ ngưỡng động dựa trên lịch sử (ví dụ: `RowCount > avg(last(10))`).
- **DQDL Syntax nâng cao:** Hỗ trợ từ khóa `NULL`, `BLANKS`, `WHITESPACES_ONLY`; toán tử `NOT`; mệnh đề `WHERE` để lọc trước khi kiểm tra; **Composite rules** lồng nhau; **Constants**; **Rule labeling**; và các rule kiểm tra file (`FileFreshness`, `FileSize`, `FileUniqueness`, `FileMatch`).
- **Distribution Analyzer & Iceberg Output (2026):** Tính phân phối tần suất cột số (binned histograms) / phân loại; ghi kết quả chất lượng dữ liệu ra bảng **Apache Iceberg** trong Data Catalog; hỗ trợ **ADVANCED rule recommendations** sử dụng **Amazon Bedrock** dựa trên metadata và mẫu dòng (sampled rows).
