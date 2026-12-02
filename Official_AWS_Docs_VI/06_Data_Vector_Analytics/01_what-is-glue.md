# AWS Glue là gì? / What is AWS Glue?

- **Source URL:** https://docs.aws.amazon.com/glue/latest/dg/what-is-glue.html

---

## Tổng quan (Overview)

**AWS Glue** là dịch vụ **serverless data integration** (tích hợp dữ liệu không máy chủ) giúp khám phá, chuẩn bị, di chuyển và tích hợp dữ liệu từ nhiều nguồn phục vụ **analytics** (phân tích), **machine learning (ML)** và phát triển ứng dụng.

- **Khả năng kết nối & danh mục:** Khám phá và kết nối tới **hơn 70 nguồn dữ liệu** (cả on-premises và trên AWS); quản lý metadata tập trung trong **AWS Glue Data Catalog**.
- **Truy vấn trực tiếp:** Dữ liệu đã được catalog có thể tìm kiếm và truy vấn ngay bằng **Amazon Athena**, **Amazon EMR**, và **Amazon Redshift Spectrum**.
- **Mô hình xử lý linh hoạt:** Hỗ trợ **ETL**, **ELT**, và **streaming** trong một dịch vụ duy nhất; tự động scale theo nhu cầu (**on demand**), có **high availability** (tính sẵn sàng cao) tích hợp sẵn và thanh toán **pay-as-you-go** (trả theo mức sử dụng).
- **AWS Glue Studio:** Giao diện đồ họa (graphical interface) để tạo, chạy, giám sát và chỉnh sửa/gỡ lỗi script cho các ETL job chạy trên engine **Apache Spark** serverless.

---

## Các nhóm tính năng chính (AWS Glue Features)

### 1. Khám phá và tổ chức dữ liệu (Discover and organize data)
- **Unify and search:** Lưu trữ, lập chỉ mục (index) và tìm kiếm trên nhiều data source và data sink bằng cách catalog toàn bộ dữ liệu.
- **AWS Glue crawlers:** Tự động quét dữ liệu để suy luận **schema** (lược đồ) và đưa thông tin bảng/CSDL vào **AWS Glue Data Catalog**.
- **Quản lý schema & quyền:** Xác thực (validate) và kiểm soát quyền truy cập vào database và table.
- **AWS Glue connections:** Kết nối tới đa dạng nguồn dữ liệu on-premises và trên AWS để xây dựng **Amazon S3 data lake**.

### 2. Chuyển đổi, chuẩn bị và làm sạch dữ liệu (Transform, prepare, and clean data)
- **Visual job canvas:** Thiết kế quy trình ETL trực quan và tự động sinh code.
- **Lập lịch linh hoạt (Job scheduling):** Kích hoạt AWS Glue job theo **schedule** (lịch định kỳ), **on demand** (theo yêu cầu), hoặc **event-based** (theo sự kiện).
- **Streaming ETL:** Làm sạch và chuyển đổi **streaming data in transit** (dữ liệu luồng đang truyền) liên tục để sẵn sàng phân tích trong vài giây tại đích lưu trữ.
- **Deduplication với ML (`FindMatches`):** Tính năng ML tích hợp giúp khử trùng lặp (**deduplicate**) và tìm các bản ghi khớp không hoàn toàn (imperfect matches) mà không cần kiến thức chuyên sâu về ML.
- **AWS Glue job notebooks & interactive sessions:**
  - **Built-in job notebooks:** Notebook serverless thiết lập tối thiểu.
  - **AWS Glue interactive sessions:** Khám phá, thử nghiệm và gỡ lỗi code ETL tương tác bằng IDE hoặc notebook tự chọn.
- **Sensitive data detection:** Định nghĩa, phát hiện và xử lý dữ liệu nhạy cảm (**sensitive data**) trong pipeline và data lake.

### 3. Xây dựng và giám sát pipeline (Build and monitor data pipelines)
- **Auto scaling:** Tự động cấp phát và thu hồi **workers** theo khối lượng công việc (workload).
- **Event-based triggers:** Khởi chạy crawler hoặc job dựa trên sự kiện, thiết kế chuỗi phụ thuộc giữa các job và crawler.
- **Engine & Monitoring:**
  - Hỗ trợ chạy job bằng **Spark** hoặc **Ray** *(Lưu ý: AWS có tài liệu về việc ngừng hỗ trợ AWS Glue for Ray — xem link end of support trong docs)*.
  - Giám sát qua **AWS Glue job run insights**, **AWS CloudTrail**, và **Apache Spark UI** (cho job Spark).
- **Workflows:** Định nghĩa luồng công việc (**workflows**) điều phối nhiều crawlers, jobs và triggers.

---

## Giao diện truy cập & Dịch vụ liên quan (Access & Related Services)

- **Cách truy cập:** AWS Glue console, AWS Glue Studio, AWS CLI (`aws glue`), AWS Glue API.
- **Dịch vụ bổ trợ quan trọng cho bài thi:**
  - **AWS Lake Formation:** Lớp phân quyền (**authorization layer**) cung cấp **fine-grained access control** (kiểm soát truy cập chi tiết) tới tài nguyên trong AWS Glue Data Catalog.
  - **AWS Glue DataBrew:** Công cụ chuẩn bị dữ liệu trực quan (**visual data preparation**), làm sạch và chuẩn hóa dữ liệu không cần viết code (**no-code**).
