# Domain 1: Data Preparation for ML and AI (28%) — Tài Liệu Ôn Thi AWS MLA-C02

**Kỳ thi:** AWS Certified Machine Learning Engineer – Associate (`MLA-C02`)  
**Tỷ trọng Domain:** **28%** nội dung tính điểm của bài thi  
**Phạm vi:** Data ingestion (thu thập dữ liệu), storage architectures (kiến trúc lưu trữ), streaming, `[NEW MLA-C02]` vector databases và multimodal/RAG pipelines, data transformation, feature engineering, `[NEW MLA-C02]` GenAI text/embedding prep, các dịch vụ dữ liệu SageMaker AI, AWS Glue, Amazon Athena, data quality validation (kiểm định chất lượng dữ liệu), `[NEW MLA-C02]` AI training-data integrity (tính toàn vẹn dữ liệu huấn luyện AI), và pre-training bias metrics & explainability (các chỉ số thiên lệch tiền huấn luyện & khả năng giải thích mô hình).

### Các Thay Đổi Trọng Tâm Của `MLA-C02` Trong Domain 1
- **Generative AI, RAG & Vector Databases `[NEW MLA-C02]`:** Mở rộng trọng tâm sang Amazon Bedrock Knowledge Bases, vector stores (**Amazon OpenSearch Service**, **Amazon S3 Vectors**, **Amazon Aurora `pgvector`**), dense vs. sparse embeddings, metadata filtering (lọc theo siêu dữ liệu), các chiến lược pre-retrieval chunking (chia nhỏ văn bản trước khi truy xuất: Standard, Hierarchical, Semantic), re-ranker models, và chuẩn bị multimodal embedding (ví dụ: mã hóa base64 cho Titan Multimodal Embeddings G1) (PDF1 p.560–587).
- **AI Training-Data Integrity & Text Pre-Processing `[NEW MLA-C02]`:** Kiểm định cặp JSONL `prompt`–`completion`, deduplication (loại bỏ bản ghi trùng lặp), sàng lọc an toàn/PII trước khi fine-tuning (khác biệt với Amazon Bedrock Guardrails chạy ở thời điểm runtime), word vs. subword tokenization, domain-specific augmentation (tăng cường dữ liệu theo miền nghiệp vụ), và PII masking/anonymization (che giấu/ẩn danh hóa dữ liệu định danh cá nhân) (PDF1 p.195–199, 244).
- **Chuyển Dịch Chiến Lược Gán Nhãn (Labeling Strategy Shift):** `MLA-C02` nhấn mạnh *kỹ năng* gán nhãn và chú thích dữ liệu (dữ liệu nghiệp vụ sẵn có, human annotation, model-assisted active learning, quality control) và quy trình GenAI human-in-the-loop (đánh giá/red-teaming, xếp hạng câu trả lời, dữ liệu huấn luyện FM), đồng thời lưu ý rằng SageMaker Ground Truth và Amazon Mechanical Turk đang ở chế độ bảo trì / deprecated (ngừng phát triển) như các dịch vụ gán nhãn cũ (PDF1 p.214–215; PDF2 p.36–40).
- **Công Cụ Chuẩn Bị Dữ Liệu (Data Preparation Tooling):** Tập trung vào khái niệm chuẩn bị dữ liệu (SageMaker Processing, SageMaker Canvas, AWS Glue, Glue DataBrew, EMR/EMR Serverless, Athena) thay vì các bước thao tác UI cũ của SageMaker Studio Classic Data Wrangler (PDF1 p.195, 208, 216, 235).

---

## Task Statement 1.1: Collect and Store Data (Thu Thập và Lưu Trữ Dữ Liệu)

### 1.1.1 Data Types, Properties (3 V's), và Storage Architectures

#### Data Types (Các Loại Dữ Liệu)
| Loại Dữ Liệu | Định Nghĩa & Đặc Điểm | Ví Dụ | Slide Ref |
| :--- | :--- | :--- | :--- |
| **Structured** (Có cấu trúc) | Tổ chức theo schema định nghĩa trước (dòng & cột); cấu trúc nhất quán; dễ truy vấn | Bảng Relational DB, file CSV có các cột nhất quán, bảng tính Excel | (PDF1 p.19) |
| **Semi-Structured** (Bán cấu trúc) | Không theo dạng bảng cứng nhắc, nhưng dùng thẻ (tags), phân cấp hoặc cặp key-value; linh hoạt hơn structured data | XML, JSON, email headers (trường có cấu trúc + nội dung không cấu trúc), các file log đa dạng | (PDF1 p.21) |
| **Unstructured** (Phi cấu trúc) | Không có cấu trúc hoặc schema định nghĩa trước; khó truy vấn nếu chưa tiền xử lý | Văn bản tự do, hình ảnh, video, âm thanh, email, tài liệu Word | (PDF1 p.20) |

#### The 3 V's of Data (3 Chữ V Của Dữ Liệu)
- **Volume** (Khối lượng): Kích thước/lượng dữ liệu (từ gigabytes đến petabytes+), đặt ra thách thức về lưu trữ và xử lý phân tán (PDF1 p.23).
- **Velocity** (Tốc độ): Tốc độ dữ liệu được tạo ra, thu thập và xử lý; velocity cao (ví dụ: cảm biến IoT, giao dịch tần suất cao) đòi hỏi streaming ingestion (thu thập luồng) theo thời gian thực hoặc gần thời gian thực (PDF1 p.24).
- **Variety** (Đa dạng): Sự đa dạng về kiểu dữ liệu (structured, semi-structured, unstructured) và nguồn dữ liệu (relational DBs, emails, JSON logs, wearable sensors) (PDF1 p.25).

#### Data Warehouse vs. Data Lake vs. Data Lakehouse vs. Data Mesh

| Tiêu Chí | Data Warehouse | Data Lake | Data Lakehouse | Slide Ref |
| :--- | :--- | :--- | :--- | :--- |
| **Schema** | **Schema-on-write** (áp schema định nghĩa trước khi ghi) | **Schema-on-read** (áp schema khi đọc) | Hỗ trợ cả **schema-on-write và schema-on-read** | (PDF1 p.30, 32) |
| **Mô Hình Pipeline** | **ETL** (Extract – Transform – Load); star hoặc snowflake schema | **ELT** (Extract – Load – Transform) hoặc nạp dữ liệu thô (raw Load) | Hợp nhất analytics + ML trên cùng lớp lưu trữ dùng chung | (PDF1 p.27, 30, 32) |
| **Loại Dữ Liệu** | Chủ yếu là dữ liệu **structured** | Dữ liệu thô **structured, semi-structured, và unstructured** | Dữ liệu **structured và unstructured** | (PDF1 p.29–32) |
| **Độ Linh Hoạt & Chi Phí** | Kém linh hoạt hơn; chi phí cao hơn (tối ưu cho truy vấn BI phức tạp, đọc nhiều) | Rất linh hoạt; lưu trữ thô chi phí thấp (chi phí tính toán tăng khi scan dữ liệu lớn) | Kết hợp độ tin cậy/ACID của warehouse với quy mô & chi phí thấp của lake | (PDF1 p.27, 30–32) |
| **Ví Dụ AWS / Công Nghệ** | **Amazon Redshift** | **Amazon S3** (+ Athena, AWS Glue), HDFS | **AWS Lake Formation** (với S3 & Redshift Spectrum), Delta Lake (ACID trên Spark) | (PDF1 p.27, 29, 32) |

- **Data Mesh:** Là một **mô hình tổ chức và quản trị dữ liệu** (organizational and governance paradigm, ra đời năm 2019), *không phải* một công nghệ cụ thể. Từng domain team sở hữu các **"data products"** phục vụ nhiều use case khác nhau, dựa trên **quản lý dữ liệu theo domain (domain-based data management)**, **quản trị liên kết với tiêu chuẩn tập trung (federated governance with central standards)**, và **công cụ/hạ tầng tự phục vụ (self-service tooling/infrastructure)** (có thể dùng data lake hoặc data warehouse bên dưới) (PDF1 p.33).

#### ETL Pipelines & Data Sources
- **Extract:** Trích xuất dữ liệu thô từ DBs, CRMs, flat files, APIs, streams theo batch hoặc real time mà vẫn đảm bảo tính toàn vẹn (PDF1 p.34).
  - **JDBC (Java Database Connectivity):** Độc lập nền tảng (platform-independent), phụ thuộc ngôn ngữ (Java) (PDF1 p.38).
  - **ODBC (Open Database Connectivity):** Phụ thuộc nền tảng (cần driver theo OS), độc lập ngôn ngữ (language-independent) (PDF1 p.38).
- **Transform:** Làm sạch dữ liệu (deduplication — loại bỏ bản ghi trùng lặp, sửa lỗi), làm giàu dữ liệu (enrichment), chuẩn hóa định dạng ngày/chuỗi, tổng hợp (aggregations), encoding/decoding, xử lý giá trị thiếu (missing value handling) (PDF1 p.35).
- **Load:** Nạp theo batch hoặc streaming vào warehouse/lake đích (PDF1 p.36).
- **Automation / Orchestration:** AWS Glue, Glue Workflows, Amazon EventBridge, Amazon MWAA (Managed Workflows for Apache Airflow), AWS Lambda (PDF1 p.37).

#### So Sánh Các Định Dạng Dữ Liệu (Data Formats Comparison)

| Định Dạng | Cấu Trúc / Loại | Đặc Điểm Chính & Trường Hợp Dùng Tốt Nhất | Hệ Thống Tiêu Biểu | Slide Ref |
| :--- | :--- | :--- | :--- | :--- |
| **CSV** | Dạng text, hướng dòng (row-oriented) | Con người đọc/sửa được; phù hợp cho dataset nhỏ đến vừa và trao đổi đơn giản | SQL DBs, Excel, Pandas, R, công cụ ETL | (PDF1 p.39) |
| **JSON** | Dạng text, key-value | Con người đọc được; hỗ trợ schema linh hoạt và cấu trúc lồng nhau (nested); web/REST APIs, configs | Trình duyệt, REST APIs, NoSQL (MongoDB), Bedrock multimodal requests | (PDF1 p.40, 572) |
| **Avro** | Nhị phân (Binary), hướng dòng (row-based) | Lưu **cả dữ liệu và schema** cùng nhau; **splittable** (chia nhỏ để xử lý song song được); lý tưởng cho **schema evolution** (tiến hóa schema) và tuần tự hóa nhanh trong streaming | Apache Kafka, Spark, Flink, Hadoop, Athena | (PDF1 p.41; PDF2 p.246) |
| **Parquet** | Nhị phân (Binary), **columnar** (hướng cột) | Nén/mã hóa cực kỳ hiệu quả; **splittable**; lý tưởng cho truy vấn phân tích chỉ đọc **một số cột cụ thể** (tiết kiệm **30–90%** chi phí trên Athena) | Spark, Hive, Impala, Redshift Spectrum, Athena, Glue | (PDF1 p.42, 250; PDF2 p.246) |
| **ORC** | Nhị phân (Binary), **columnar** (hướng cột) | Định dạng hướng cột splittable được tối ưu cho big data / phân tích Athena & nén dữ liệu | Hive, Presto/Athena, chuyển đổi qua Data Firehose | (PDF1 p.113, 246, 250) |
| **RecordIO / Protobuf** | Nhị phân (Binary) | Thường là **định dạng lý tưởng cho các built-in algorithms của SageMaker AI** để nạp dữ liệu huấn luyện hiệu quả | Amazon SageMaker AI | (PDF1 p.207) |

---

### 1.1.2 Amazon S3

#### Buckets, Objects, và Naming
- **Buckets:** Được tạo ở **cấp Region** (dù giao diện console trông như toàn cầu) (PDF1 p.46).
  - **Shared Global Namespace:** Tên bucket phải là duy nhất trên toàn cầu qua tất cả các region và account (PDF1 p.46).
  - **Account Regional Namespace:** Cho phép dùng lại cùng tên bucket ở các region khác nhau (PDF1 p.46).
  - **Ràng buộc đặt tên (Naming Constraints):** Không chữ hoa, không dấu gạch dưới (`_`), không phải địa chỉ IP, phải bắt đầu bằng chữ thường hoặc số, **không** được bắt đầu bằng `xn--` hoặc kết thúc bằng `-s3alias` (PDF1 p.46).
- **Objects & Keys:** Không có thư mục thật sự—key là toàn bộ đường dẫn (`prefix + object name`) chứa dấu gạch chéo `/` (PDF1 p.47).
  - **Kích thước Object tối đa:** **50 TB** (50,000 GB). Upload file **> 5 GB BẮT BUỘC dùng Multi-Part Upload** (khuyến nghị dùng khi > 100 MB) (PDF1 p.48, 76).
  - **Metadata & Tags:** System/user metadata dạng key-value; tối đa **10 Unicode tags** cho mỗi object (hữu ích cho bảo mật/lifecycle); có Version ID nếu bật versioning (PDF1 p.48).

#### Security, Bucket Policies, Block Public Access, và Access Points
- **Quy Tắc Đánh Giá Quyền (Evaluation Rule):** Một IAM principal có thể truy cập S3 object nếu **IAM permissions ALLOW nó HOẶC resource policy ALLOW nó, VÀ không có bất kỳ explicit DENY nào** (PDF1 p.49).
- **User-Based (IAM Policies):** Gắn vào IAM users/roles (ví dụ: EC2 Instance Role) (PDF1 p.49, 52–53).
- **Resource-Based (Bucket Policies & ACLs):** Bucket Policies dạng JSON kiểm soát hành động trên bucket/object, cấp quyền public access, ép buộc mã hóa khi upload, hoặc cho phép **Cross-Account access**; có thể vô hiệu hóa Object/Bucket ACLs (PDF1 p.49–50, 54).
- **Block Public Access:** Lớp bảo vệ (guardrails) ở cấp account hoặc bucket để ngăn rò rỉ dữ liệu ngoài ý muốn (PDF1 p.55).
- **S3 Access Points:** Đơn giản hóa bảo mật ở quy mô lớn bằng cách cấp cho các team/ứng dụng khác nhau các tên DNS riêng (**Internet Origin** hoặc **VPC Origin**) và **Access Point Policies** riêng (ví dụ: `/finance` R/W vs. `/sales` R/W) (PDF1 p.88).
  - **VPC Origin:** Giới hạn truy cập bên trong VPC qua **VPC Endpoint** (Gateway hoặc Interface Endpoint); cả VPC Endpoint Policy, Access Point Policy, và Bucket Policy đều phải cho phép truy cập (PDF1 p.89).
- **S3 Object Lambda:** Dùng một AWS Lambda function gắn phía trên S3 Access Point và S3 Object Lambda Access Point để biến đổi object động khi đọc (on read) từ một S3 bucket duy nhất (ví dụ: **ẩn/xóa PII (redacting PII)** cho analytics/non-prod, chuyển XML sang JSON, resize/gắn watermark ảnh theo từng caller) (PDF1 p.90).

#### Versioning & Replication (CRR / SRR)
- **Versioning:** Bật ở cấp bucket; ghi đè sẽ tạo phiên bản mới (`1, 2, 3...`). Object có trước khi bật versioning mang version `null`. Tạm dừng (Suspending) versioning vẫn giữ nguyên các version đã có. Xóa object sẽ đặt một **delete marker** giúp khôi phục dễ dàng (PDF1 p.56, 70).
- **Replication (CRR & SRR):**
  - Bắt buộc **bật Versioning trên cả bucket nguồn và bucket đích** cùng quyền IAM role phù hợp; quá trình sao chép diễn ra **bất đồng bộ (asynchronous)** trong cùng hoặc khác AWS account (PDF1 p.57).
  - **CRR (Cross-Region Replication):** Đáp ứng tuân thủ (compliance), giảm độ trễ truy cập theo vùng địa lý, sao chép cross-account (PDF1 p.57).
  - **SRR (Same-Region Replication):** Gom log (log aggregation), sao chép trực tiếp giữa tài khoản production và test (PDF1 p.57).
  - **Các Quy Tắc Quan Trọng:** Mặc định chỉ sao chép **object mới** (dùng **S3 Batch Replication** cho các object đã tồn tại hoặc bị lỗi). Có thể tùy chọn sao chép delete markers, nhưng **các thao tác xóa chỉ định Version ID cụ thể sẽ KHÔNG được sao chép** (bảo vệ chống xóa phá hoại). **Không bắc cầu / nối chuỗi (No chaining — Non-transitive)**: Bucket 1 → Bucket 2 → Bucket 3 sẽ *không* sao chép object từ Bucket 1 sang Bucket 3 (PDF1 p.58).

#### So Sánh Các S3 Storage Classes
Tất cả các S3 storage classes đều cung cấp độ bền **99.999999999% (11 số 9) durability** (PDF1 p.60, 65).

| Storage Class | Availability (SLA) | Số AZ | Thời Gian Lưu Tối Thiểu | Kích Thước Tính Phí Tối Thiểu | Phí & Độ Trễ Truy Xuất | Trường Hợp Sử Dụng Tiêu Biểu | Slide Ref |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **S3 Standard** | 99.99% (99.9%) | ≥ 3 | Không | Không | Không phí truy xuất; tức thì | Truy cập thường xuyên, Big Data analytics, ML training | (PDF1 p.61, 65–66) |
| **S3 Intelligent-Tiering** | 99.9% (99%) | ≥ 3 | Không | Không | **Không phí truy xuất**; phí giám sát nhỏ hàng tháng (\$0.0025/1k objects) | Mẫu truy cập không xác định/thay đổi thất thường (tự chuyển tầng: Frequent → IA 30 ngày → Archive Instant 90 ngày; tùy chọn Archive 90–700+ ngày & Deep Archive 180–700+ ngày) | (PDF1 p.64–66) |
| **S3 Standard-IA** | 99.9% (99%) | ≥ 3 | **30 ngày** | **128 KB** | Tính theo GB truy xuất; tức thì | Dữ liệu ít truy cập nhưng cần lấy lại nhanh, DR, backups | (PDF1 p.62, 65–66) |
| **S3 One Zone-IA** | 99.5% (99%) | **1** | **30 ngày** | **128 KB** | Tính theo GB truy xuất; tức thì (mất dữ liệu nếu AZ bị phá hủy) | Dữ liệu có thể tạo lại được, secondary backups, ảnh thumbnail được sinh ra | (PDF1 p.62, 65–66, 69) |
| **S3 Glacier Instant Retrieval** | 99.9% (99%) | ≥ 3 | **90 ngày** | **128 KB** | Tính theo GB truy xuất; **mili-giây** | Dữ liệu truy cập ~1 lần mỗi quý | (PDF1 p.63, 65–66) |
| **S3 Glacier Flexible Retrieval** | 99.99% (99.9%) | ≥ 3 | **90 ngày** | **40 KB** | Tính theo GB truy xuất; **Expedited (1–5 phút)**, **Standard (3–5 giờ)**, **Bulk (5–12 giờ, miễn phí)** | Lưu trữ dài hạn chấp nhận độ trễ truy xuất từ vài phút đến vài giờ | (PDF1 p.63, 65–66) |
| **S3 Glacier Deep Archive** | 99.99% (99.9%) | ≥ 3 | **180 ngày** | **40 KB** | Tính theo GB truy xuất; **Standard (12 giờ)**, **Bulk (48 giờ)** | Lưu trữ tuân thủ dài hạn (rẻ nhất: \$0.00099/GB/tháng tại `us-east-1`) | (PDF1 p.63, 65–66) |

#### Lifecycle Rules, Storage Class Analysis, và Event Notifications
- **Lifecycle Rules:** Tự động hóa **Transition Actions** (ví dụ: Standard → Standard-IA → Glacier) và **Expiration Actions** (xóa log sau 365 ngày, hết hạn các noncurrent versions, dọn dẹp **incomplete Multi-Part uploads**). Có thể lọc theo **prefix** hoặc **object tags** (PDF1 p.68–70).
- **S3 Analytics – Storage Class Analysis:** Tạo báo cáo `.csv` hàng ngày (cần 24–48 giờ để bắt đầu) khuyến nghị chuyển đổi lifecycle cho **S3 Standard và Standard-IA** (**KHÔNG** hoạt động cho One Zone-IA hoặc Glacier) (PDF1 p.71).
- **S3 Event Notifications:** Kích hoạt khi có `S3:ObjectCreated`, `S3:ObjectRemoved`, `S3:ObjectRestore`, `S3:Replication` (hỗ trợ bộ lọc prefix/suffix như `*.jpg`) gửi tới **Lambda**, **SQS**, hoặc **SNS** (cần resource/access policies trên đích nhận). Thường chuyển phát trong vài giây (đôi khi ≥ 1 phút) (PDF1 p.72–73).
- **S3 Events with Amazon EventBridge:** Gửi **toàn bộ sự kiện** sang EventBridge để lọc theo JSON rule nâng cao (metadata, kích thước, tên), gửi tới **18+ AWS destinations** (ví dụ: Kinesis Data Streams, Data Firehose), cộng thêm tính năng **lưu trữ (archiving) và phát lại (replay)** sự kiện (PDF1 p.74).

#### Tối Ưu Hiệu Năng S3 (S3 Performance Optimization)
- **Mức mở rộng cơ bản (Baseline Scaling):** Độ trễ **100–200 ms**; tối thiểu **3,500 PUT/COPY/POST/DELETE** và **5,500 GET/HEAD requests/giây trên mỗi prefix** (không giới hạn số lượng prefix—trải đều qua 4 prefix sẽ đạt 22,000 GET/HEAD req/s) (PDF1 p.75).
- **Multi-Part Upload:** Khuyến nghị cho file **> 100 MB**, **bắt buộc cho file > 5 GB**; tải lên song song nhiều phần (PDF1 p.76).
- **S3 Transfer Acceleration:** Upload lên AWS Edge Location gần nhất qua internet công cộng, sau đó đi qua mạng xương sống riêng tốc độ cao của AWS tới bucket đích; tương thích với Multi-Part Upload (PDF1 p.76).
- **S3 Byte-Range Fetches (tải song song theo khoảng byte):** Song song hóa lệnh GET bằng cách yêu cầu các khoảng byte cụ thể (tăng khả năng phục hồi lỗi + tốc độ) hoặc chỉ tải một phần dữ liệu (ví dụ: phần header của file) (PDF1 p.77).

#### Mã Hóa S3 (At Rest & In Transit)

| Chế Độ Mã Hóa | Quản Lý Khóa (Key Management) | HTTP Header / Cơ Chế | Ghi Chú Thi Quan Trọng | Slide Ref |
| :--- | :--- | :--- | :--- | :--- |
| **SSE-S3** | Khóa do AWS S3 quản lý | `"x-amz-server-side-encryption": "AES256"` | **Bật mặc định** trên các bucket & object mới; AES-256 | (PDF1 p.78–79, 87) |
| **SSE-KMS** | Khóa AWS KMS | `"x-amz-server-side-encryption": "aws:kms"` | Người dùng kiểm soát + **CloudTrail audit** lịch sử dùng khóa; gọi `GenerateDataKey` (khi upload) & `Decrypt` (khi download), tính vào **KMS regional quota (5,500 / 10,000 / 30,000 req/s)** | (PDF1 p.80–81) |
| **DSSE-KMS** | AWS KMS (lớp 1) + S3 key (lớp 2) | `"x-amz-server-side-encryption": "aws:kms:dsse"` | Mã hóa phía server hai lớp cho yêu cầu tuân thủ nghiêm ngặt; chi phí & độ trễ cao hơn SSE-KMS | (PDF1 p.82) |
| **SSE-C** | Khóa do khách hàng cung cấp ngoài AWS | Khóa được gửi trong HTTP header ở mỗi request | S3 **không** lưu trữ khóa; **HTTPS là bắt buộc** | (PDF1 p.83, 85) |
| **Client-Side Encryption** | Khóa & thư viện client do khách hàng quản lý | Mã hóa trước khi upload, giải mã sau khi download | Khách hàng tự quản lý toàn bộ vòng đời mã hóa & khóa | (PDF1 p.84) |

- **Encryption in Transit (SSL/TLS):** S3 cung cấp cả endpoint HTTP và HTTPS; ép buộc HTTPS bằng điều kiện trong Bucket Policy **`aws:SecureTransport`** (`false` → Deny) (PDF1 p.85–86).
- **Bẫy Thứ Tự Đánh Giá (Evaluation Order Trap):** **Bucket Policies được đánh giá TRƯỚC Default Encryption**—nếu một bucket policy từ chối (deny) lệnh PUT thiếu encryption header, các request không có header đó sẽ thất bại dù SSE-S3 Default Encryption đang bật (PDF1 p.87).

---

### 1.1.3 Block & File Storage (EBS, EFS, FSx)

#### Amazon EBS (Elastic Block Store)
- Lưu trữ dạng block gắn qua mạng ("ổ USB qua mạng"), bị khóa vào **một AZ duy nhất** và tại một thời điểm chỉ gắn vào **một EC2 instance** (trừ tính năng multi-attach trên `io1`/`io2`) (PDF1 p.92–93, 101).
- Để di chuyển sang AZ khác: **tạo snapshot rồi restore ở AZ đích**. Tính phí theo dung lượng cấp phát (provisioned capacity: GB & IOPS). Quá trình backup tiêu tốn I/O (tránh chạy vào giờ cao điểm) (PDF1 p.93, 101).
- **Delete on Termination:** Mặc định bật cho **root** EBS volumes; mặc định tắt cho các volume gắn thêm (**non-root**) (PDF1 p.95).
- **Elastic Volumes:** Thay đổi dung lượng (**chỉ được tăng, không bao giờ giảm**), loại volume (ví dụ: `gp2` → `gp3`), hoặc IOPS/throughput (**tăng hoặc giảm**) mà không cần detach/restart (`gp2` có I/O tỷ lệ theo dung lượng ổ; `gp3` & `io1` mở rộng I/O độc lập) (PDF1 p.96, 101).

#### Amazon EFS vs. Amazon FSx Family

| Dịch Vụ | Giao Thức / Hệ Điều Hành | Tính Năng Hiệu Năng & Lưu Trữ Chính | Trường Hợp ML / Compute Tốt Nhất | Slide Ref |
| :--- | :--- | :--- | :--- | :--- |
| **Amazon EFS** | **NFSv4.1** (chỉ Linux POSIX; *không* hỗ trợ Windows) | Multi-AZ (hàng trăm/ngàn EC2, 10+ GB/s, quy mô PB); trả tiền theo mức dùng thực tế (chi phí ~3x `gp2`). **Performance Modes** (chọn lúc tạo): **General Purpose** (mặc định, độ trễ thấp) vs. **Max I/O** (song song cao cho big data/media). **Throughput Modes:** **Bursting**, **Provisioned**, **Elastic** (tải khó đoán, tối đa 3 GiB/s đọc, 1 GiB/s ghi). **Tiers:** Standard, IA, Archive (rẻ hơn 50%), One Zone / One Zone-IA | Thư mục home dùng chung cho SageMaker Domain, huấn luyện Linux đa-AZ/CMS/chia sẻ dữ liệu | (PDF1 p.97–102, 205) |
| **FSx for Lustre** | Hệ thống file phân tán song song Lustre (Linux + cluster) | **Hàng trăm GB/s, hàng triệu IOPS, độ trễ dưới 1 ms (sub-ms)**. **SSD** (IOPS ngẫu nhiên nhỏ) vs. **HDD** (throughput tuần tự lớn). **Tích hợp mượt mà với S3** (đọc S3 như hệ thống file, ghi output ngược lại S3). **Scratch** (tạm thời, burst 6x lên 200 MB/s/TiB, không sao chép) vs. **Persistent** (sao chép dự phòng trong cùng AZ) | **Machine Learning, HPC**, xử lý video, mô hình tài chính | (PDF1 p.105–106) |
| **FSx for Windows File Server** | **SMB & NTFS** (tích hợp AD, ACLs, DFS) | Gắn được trên EC2 Windows & Linux; SSD hoặc HDD; Multi-AZ HA; backup S3 hàng ngày; hàng chục GB/s, hàng trăm PB | Ổ chia sẻ Windows doanh nghiệp, media/analytics cần AD/SMB | (PDF1 p.104) |
| **FSx for NetApp ONTAP** | **NFS, SMB, iSCSI** | Hoạt động với Linux, Windows, macOS, VMware, ECS, EKS; tự động co/giãn dung lượng; nén, deduplication, clone tức thời tại mốc thời gian (point-in-time instantaneous cloning) | Di trú workload ONTAP/NAS; clone dataset nhanh cho thử nghiệm | (PDF1 p.107) |
| **FSx for OpenZFS** | **NFS (v3, v4, v4.1, v4.2)** | Lên tới **1,000,000 IOPS (độ trễ < 0.5 ms)**; snapshots, nén, point-in-time instantaneous cloning | Di trú workload ZFS; clone dataset nhanh cho thí nghiệm ML | (PDF1 p.108) |

---

### 1.1.4 Streaming Ingestion & Replayability (Thu Thập Luồng & Khả Năng Phát Lại)

#### Replayability (Khả Năng Phát Lại Dữ Liệu)
- **Định nghĩa:** Khả năng xử lý lại hoặc nạp lại dữ liệu đã xử lý trước đó nhằm phục hồi lỗi, đảm bảo tính nhất quán, cập nhật schema/logic, hoặc kiểm thử/backfill an toàn (PDF2 p.252).
- **Chiến lược:** **Idempotent operations** (thao tác lũy đẳng — chạy nhiều lần cho cùng một kết quả), **logging & auditing**, **checkpointing** (đánh dấu vị trí tiếp tục xử lý), và **cơ chế backfilling** (PDF2 p.253).

#### Amazon Kinesis Data Streams (KDS)
- **Đặc điểm:** Thu thập thời gian thực, **stateful** (có trạng thái); dữ liệu là **immutable** (bất biến) và được sao chép qua nhiều AZ; thời gian lưu giữ **24 giờ (mặc định) tối đa 365 ngày**; hỗ trợ **replay**; kích thước record lên tới **1 MB** (PDF2 p.259–260) / tối đa **10 MiB** (PDF1 p.110, 136); đảm bảo thứ tự theo từng **Partition Key** (khóa quyết định shard); mã hóa KMS at-rest & HTTPS/TLS in-flight (PDF1 p.110, 136; PDF2 p.259–260).
- **Chế độ dung lượng (Capacity Modes):**
  - **Provisioned Mode:** Chỉ định số shard. **1 shard = 1 MB/s (hoặc 1,000 records/s) IN** và **2 MB/s OUT**. Mở rộng/thu gọn bằng cách tách (split) hoặc gộp (merge) shard (PDF1 p.111, 136; PDF2 p.260–261).
  - **On-Demand Mode:** Dung lượng mặc định **4 MB/s (hoặc 4,000 records/s)**; tự động mở rộng dựa trên đỉnh throughput trong **30 ngày gần nhất** (PDF1 p.111; PDF2 p.261).
- **Producers & Consumers:**
  - **Producers:** AWS SDK, **Kinesis Producer Library (KPL)** (gom nhóm/tổng hợp records để tối ưu), Kinesis Agent (PDF1 p.110, 115; PDF2 p.259).
  - **Consumers:** AWS SDK, **Kinesis Client Library (KCL)** (poll các shard—mặc định mỗi 1 giây để độ trễ lan truyền < 1 giây—theo dõi checkpoints trong DynamoDB), AWS Lambda, Data Firehose, Managed Apache Flink (PDF1 p.110, 117; PDF2 p.262, 267).
- **Enhanced Fan-Out (EFO):** Các consumer tiêu chuẩn phải *chia sẻ* giới hạn đọc 2 MB/s/shard. EFO đẩy dữ liệu qua **HTTP/2**, cấp cho **tối đa 20 consumers đã đăng ký** băng thông riêng **2 MB/s cho mỗi shard** và độ trễ **~70 ms** (chi phí cao hơn; dùng khi có nhiều consumer đọc đồng thời hoặc yêu cầu độ trễ thấp nghiêm ngặt) (PDF2 p.270–272).
- **Xử lý sự cố KDS (Troubleshooting KDS):**
  - **Hot Shards / Producer Throttling (bị giới hạn tốc độ ghi):** Tăng cardinality/tính ngẫu nhiên của partition key, gom batch qua KPL / `PutRecords`, dùng exponential backoff; các control API cấp stream (`CreateStream`, `ListStreams`, `DescribeStreams`) có giới hạn 5–20 calls/s (PDF1 p.115–116; PDF2 p.274).
  - **Lỗi 500 / 503:** Báo hiệu tỷ lệ `AmazonKinesisException` > 1% → triển khai cơ chế retry (PDF1 p.116, 119).
  - **Consumer Lag / `ReadProvisionedThroughputExceeded`:** Theo dõi **`IteratorAgeMilliseconds`** / **`MillisBehindLatest`** và `GetRecords.Latency`; chia thêm shard (reshard), bật **Enhanced Fan-Out**, tối ưu `processRecords`, tăng `maxLeasesPerWorker`, mở rộng DynamoDB write capacity cho bảng KCL shard, xử lý tắt `ZOMBIE`, hoặc tăng Lambda timeout/concurrency (PDF1 p.117–119; PDF2 p.275).

#### Amazon Data Firehose (trước đây là Kinesis Data Firehose)
- Chuyển phát **quản lý hoàn toàn (fully managed), serverless, stateless, tự động mở rộng, gần thời gian thực (near real-time)** (đệm theo **kích thước hoặc thời gian**), **không lưu trữ dữ liệu** và **không hỗ trợ replay** (PDF1 p.113–114; PDF2 p.221).
- **Đích đến (Destinations):** **S3, Redshift, OpenSearch Service**, bên thứ 3 (Splunk, MongoDB, Datadog, NewRelic), custom HTTP endpoints; có **S3 backup bucket** cho toàn bộ dữ liệu hoặc chỉ các bản ghi lỗi (PDF1 p.112–113).
- **Biến đổi & Định dạng:** Hỗ trợ CSV, JSON, Parquet, Avro, raw text, binary; tích hợp sẵn **chuyển đổi sang Parquet / ORC** và **nén (`gzip`, `snappy`)**; biến đổi tùy chỉnh trực tiếp qua **AWS Lambda** (ví dụ: CSV → JSON) (PDF1 p.113).

#### Managed Service for Apache Flink (trước đây là Kinesis Data Analytics)
- Apache Flink serverless hỗ trợ **Java, Python, Scala**, DataStream API, và Table/SQL API (`SELECT STREAM`) (PDF1 p.122, 125).
- Đọc từ Kinesis Data Streams hoặc **Amazon MSK**; ghi ra KDS, Firehose, S3, hoặc **Lambda** (giúp ghi tiếp sang DynamoDB, Aurora, Redshift, SNS, SQS); hỗ trợ **S3 Reference Tables** chi phí rẻ để join làm giàu luồng dữ liệu (PDF1 p.123–125).
- Tính phí theo **Kinesis Processing Unit (KPU)** mỗi giờ (**1 KPU = 1 vCPU + 4 GB bộ nhớ**) (PDF1 p.127).
- **`RANDOM_CUT_FOREST`:** Hàm SQL tích hợp sẵn để **phát hiện bất thường/ngoại lai số học (anomaly/outlier detection)** theo thời gian thực trên luồng dữ liệu (PDF1 p.128).

#### Amazon MSK (Managed Streaming for Apache Kafka)
- Quản lý các Apache Kafka brokers + Zookeeper trong VPC của bạn trên **2 hoặc 3 AZs (khuyến nghị 3)** với lưu trữ EBS (1 GB–16 TB) (PDF1 p.129–131).
- **MSK Connect:** Các worker Kafka Connect tự động mở rộng được quản lý sẵn cho plugins (S3, Redshift, OpenSearch, Debezium) (PDF1 p.134).
- **MSK Serverless:** Tự động cấp phát compute/storage (chỉ cần định nghĩa topics/partitions); dùng **IAM Access Control** (PDF1 p.135).

#### So Sánh Dịch Vụ Streaming: KDS vs. Data Firehose vs. MSK vs. Managed Flink

| Tính Năng | Kinesis Data Streams | Amazon Data Firehose | Amazon MSK | Managed Apache Flink | Slide Ref |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Chuyển Phát / Độ Trễ** | Thời gian thực (sub-sec; ~70 ms EFO) | Gần thời gian thực (buffer theo size/time) | Thời gian thực | Xử lý luồng thời gian thực | (PDF1 p.114, 125; PDF2 p.271) |
| **Lưu Trữ & Replay** | **Tối đa 365 ngày**; hỗ trợ **replay** | **Không lưu trữ**; **không replay** | Lưu trên EBS; replay qua offsets | Các toán tử luồng có trạng thái (stateful) | (PDF1 p.114, 129) |
| **Đơn Vị Mở Rộng** | **Shards** (tách & gộp) | Hoàn toàn tự động / serverless | **Topic Partitions** (**chỉ thêm được** partitions, không gộp được) | Tự động mở rộng **KPUs** (1 vCPU + 4 GB) | (PDF1 p.113, 127, 136) |
| **Kích Thước Tin Nhắn Tối Đa** | Lên tới **10 MB** (slides ghi 1–10 MiB) | Lên tới **1 MB** mỗi record | **1 MB mặc định**, cấu hình cao hơn được (ví dụ: **10 MB**) | Phụ thuộc vào nguồn/đích | (PDF1 p.110, 112, 129, 136) |
| **Bảo Mật / Xác Thực** | TLS in-flight, KMS at-rest; **IAM policies** | IAM, mã hóa S3/đích đến | **PLAINTEXT hoặc TLS** in-flight, KMS EBS; **mTLS + Kafka ACLs**, **SASL/SCRAM + ACLs**, hoặc **IAM Access Control** | IAM roles cho nguồn/đích | (PDF1 p.132, 136) |

---

### 1.1.5 `[NEW MLA-C02]` Vector Databases & Multimodal Data cho RAG

- **Retrieval Augmented Generation (RAG):** Truy vấn kho tri thức bên ngoài để chèn ngữ cảnh liên quan vào prompt của LLM ("thi mở tài liệu"). Nhanh và rẻ hơn fine-tuning đối với dữ liệu mới/độc quyền, giảm thiểu hallucinations (ảo giác mô hình), và cập nhật kiến thức đơn giản chỉ bằng cách cập nhật database—tuy nhiên nhạy cảm với prompt templates và chất lượng truy xuất (PDF1 p.561–562).
- **Chọn Kho Dữ Liệu Cho RAG:** Graph DB (Neo4j/Neptune) cho dữ liệu quan hệ; tìm kiếm từ khóa/TF-IDF (OpenSearch) cho văn bản truyền thống; **Vector Databases** cho tìm kiếm tương đồng ngữ nghĩa (semantic similarity search — K-Nearest Neighbor / KNN) (PDF1 p.564, 566).
- **Embeddings (Dense vs. Sparse) & Độ Tương Đồng:**
  - **Dense Embeddings:** Vector liên tục kích thước nhỏ hơn (ví dụ: **Amazon Titan mặc định 1,024+ chiều**) nén nhiều ý nghĩa ngữ nghĩa; hiệu quả bộ nhớ/tính toán vượt trội (PDF1 p.567–568). Giảm số chiều vector giúp tiết kiệm chi phí lưu trữ/tính toán nhưng đánh đổi bằng độ tinh tế khi truy xuất (PDF1 p.567).
  - **Sparse Embeddings:** Vector rất lớn, phần lớn giá trị bằng 0 (ví dụ: one-hot / khớp từ vựng lexical matching); phân biệt chính xác từ khóa tốt hơn nhưng chi phí lưu trữ cao hơn trừ khi được nén (PDF1 p.568).
  - **Thước Đo Tương Đồng (Similarity Metric):** **Cosine similarity** (góc giữa các vector—mượt mà và bất biến theo tỷ lệ độ lớn) là chuẩn phổ biến (PDF1 p.568).
- **Metadata Filtering & Giữ Knowledge Base Luôn Cập Nhật:**
  - Truyền kèm file `metadata.json` cùng tài liệu để Bedrock Knowledge Bases lưu các thuộc tính (ngày tạo, mục, chủ đề, từ khóa, quyền truy cập, data lineage) **tách biệt với nội dung đã chia chunk**, phục vụ **hybrid search / metadata filtering và xếp hạng độ liên quan** (PDF1 p.569, 577).
  - **Đồng bộ cập nhật:** Kích hoạt **AWS Lambda** từ sự kiện S3 object (hoặc chạy theo **lịch trình**) để gọi Bedrock **`StartIngestionJob`** và tạo lại embeddings theo batch (PDF1 p.570).

#### So Sánh Các Lựa Chọn Vector Store Trên AWS `[NEW MLA-C02]`

| Vector Store | Kiến Trúc & Tính Năng Cốt Lõi | Hiệu Năng, Giới Hạn & Hồ Sơ Chi Phí | Trường Hợp Thi Tốt Nhất | Slide Ref |
| :--- | :--- | :--- | :--- | :--- |
| **Amazon OpenSearch Service** | Vector store mặc định chính cho **Bedrock Knowledge Bases** (cũng hoạt động với SageMaker/HuggingFace). Hỗ trợ tìm kiếm **Semantic** (vector) VÀ **Hybrid** (vector + từ khóa lọc theo metadata). Có tùy chọn Serverless | **"Serverless" KHÔNG tự thu hẹp về 0 (does NOT scale to zero)** — cần tắt/xóa các serverless collections không dùng để tránh bị tính phí liên tục | Production RAG cần **độ trễ thấp**, **tìm kiếm hybrid (semantic + keyword)**, hoặc cấu hình Bedrock KB mặc định | (PDF1 p.574, 577) |
| **Amazon S3 Vectors** | Lưu trữ vector gốc ngay trong S3: tạo **S3 vector bucket** → **vector index** (số chiều + distance metric) → `put_vectors` (kèm metadata) / `query_vectors`. **Strongly consistent** (truy vấn được ngay sau khi ghi) | **Rẻ hơn tới 90%**; tối đa **10,000 indices/bucket**, **2 tỷ (2B) vectors/index**; độ trễ truy vấn **100 ms – 1 s**. Có thể ghép thành **chiến lược tìm kiếm phân tầng (tiered search strategy)** với OpenSearch (export sẽ sao chép dữ liệu → tốn gấp đôi chi phí lưu trữ nếu không quản lý) hoặc cluster OpenSearch managed dùng engine S3 Vectors | Kho lưu trữ vector lớn **tối ưu chi phí** hoặc **ít truy vấn**, chấp nhận độ trễ 100 ms–1 s | (PDF1 p.578–579) |
| **Amazon Aurora (`pgvector`)** | Extension `pgvector` của PostgreSQL bổ sung kiểu cột `vector`, các khoảng cách **cosine / L2 / inner product**, tìm kiếm tương đồng IVF, và các toán tử vector trong SQL | Lưu **dữ liệu quan hệ có cấu trúc + vectors cùng một chỗ**; hỗ trợ **logic lọc SQL phức tạp** | Workload **RAG quy mô nhỏ đến vừa** với dữ liệu phần lớn có cấu trúc hoặc cần bộ lọc SQL quan hệ phức tạp | (PDF1 p.580) |

- *(Lưu ý: Amazon Bedrock Knowledge Bases cũng hỗ trợ **MemoryDB** có khả năng vector, MongoDB Atlas, Pinecone, và Redis Enterprise Cloud, đồng thời thu thập dữ liệu từ S3, web crawlers, Confluence, Salesforce, và SharePoint bằng các mô hình embedding **Amazon Titan** hoặc **Cohere**.)* (PDF1 p.574)

#### Multimodal Models & Pipelines `[NEW MLA-C02]`
- Các mô hình đa phương thức (ví dụ: **Claude, Nova, Titan** trên Bedrock) và **multimodal embedding models** ánh xạ văn bản, hình ảnh, âm thanh, video, và PDF vào một **không gian vector dùng chung tương thích** nhờ các encoder chuyên biệt (PDF1 p.571).
- **Chuẩn Bị Pipeline:** Các data pipeline (SageMaker/Glue) phải định dạng đầu vào thành JSON có cấu trúc—ví dụ, **`amazon.titan-embed-image-v1`** (Titan Multimodal Embeddings G1) yêu cầu JSON chứa `inputText`, **`inputImage` được mã hóa `base64`**, hoặc cả hai (PDF1 p.572).

---

## Task Statement 1.2: Perform Data Transformation, Feature Engineering, and Pre-processing (Biến Đổi Dữ Liệu, Tạo Đặc Trưng và Tiền Xử Lý)

### 1.2.1 Amazon EMR, Apache Spark & EMR Serverless

- **Amazon EMR:** Hệ sinh thái Hadoop được quản lý (HDFS, YARN, MapReduce, **Spark**, HBase, Presto, Flink, Hive) chạy trên EC2; tích hợp với S3 (**EMRFS** coi S3 như HDFS; tùy chọn **EMRFS Consistent View** dùng DynamoDB), VPC, CloudWatch, IAM, CloudTrail, Data Pipeline (PDF1 p.139, 142–143, 151).
- **Các Loại Node EMR & Lựa Chọn Instance:**
  - **Master Node:** Một EC2 instance duy nhất điều phối cluster (`m4.large` nếu < 50 nodes, `m4.xlarge` nếu > 50 nodes) (PDF1 p.140, 161).
  - **Core Nodes:** Lưu trữ dữ liệu HDFS **và** chạy tasks; có thể resize, nhưng thu hẹp (scaling down) hoặc dùng Spot có rủi ro mất một phần dữ liệu (PDF1 p.140, 144, 161).
  - **Task Nodes:** Chỉ chạy tasks (**không chứa dữ liệu HDFS**); **an toàn khi gỡ bỏ** mà không mất dữ liệu → **lý tưởng cho Spot Instances** (PDF1 p.140, 161).
  - **Kích Thước / Loại Cluster:** Transient/tạm thời (Spot task nodes) vs. chạy dài hạn (Reserved Instances); GPU instances (`g3`, `g4`, `p2`, `p3`) cho tăng tốc AI/ML; high-CPU/memory/cluster compute cho NLP/ML/caching (PDF1 p.141, 161).
- **Apache Spark trên EMR:** Xử lý phân tán trong bộ nhớ (Driver + Cluster Manager + Executors kèm cache & tasks) gồm Spark Core, **Spark SQL**, **Spark MLlib** (classification, regression, decision trees, ALS recommendations, K-Means, LDA, PCA, SVD, pipelines), **Spark Structured Streaming** (tích hợp với Kinesis qua KCL), và GraphX (PDF1 p.152–157).
- **Tương Tác & Bảo Mật:** **EMR Notebooks** (chạy trong VPC, backup lên S3, chỉ dùng trên console, tự cấp phát cluster; tương tự Apache Zeppelin) (PDF1 p.158–159). Bảo mật qua IAM, Kerberos, SSH, cấu hình bảo mật Lake Formation, và **Apache Ranger** (Hadoop/Hive) (PDF1 p.160).
- **EMR Serverless:** Chạy các job Spark/Hive/Presto mà không cần quản lý cluster trên nhiều AZ trong một region (PDF1 p.145).
  - **Bẫy Vòng Đời (Lifecycle Trap):** Phải quản lý tường minh `CreateApplication` → `StartApplication` → `StopApplication` → **`DeleteApplication`** để tránh phát sinh chi phí thừa (PDF1 p.147).
  - **Quy Tắc Dung Lượng Khởi Tạo Sẵn (Pre-Initialized Capacity Rule):** Spark cộng thêm **10% memory overhead** vào drivers & executors—đảm bảo dung lượng khởi tạo ban đầu phải **lớn hơn ít nhất 10%** so với lượng bộ nhớ mà job yêu cầu (PDF1 p.148).
  - **Bảo mật:** EMRFS SSE/CSE, TLS in transit (bao gồm cả giao tiếp driver–executor & Hive–Glue Metastore), mã hóa ổ đĩa cục bộ (local disk encryption), `aws:SecureTransport` trên S3 (PDF1 p.149).
- **EMR on EKS:** Gửi job Spark lên các cluster Amazon EKS để dùng chung tài nguyên compute Kubernetes mà không cần cụm EMR riêng (PDF1 p.150).

---

### 1.2.2 Core Feature Engineering & Classical Pre-Processing (Tạo Đặc Trưng Cốt Lõi & Tiền Xử Lý Cổ Điển)

- **Curse of Dimensionality (lời nguyền số chiều):** Quá nhiều đặc trưng tạo ra không gian dữ liệu thưa thớt khiến mô hình khó học; giảm thiểu bằng chọn lọc đặc trưng theo miền kiến thức, **Recursive Feature Elimination (RFE)**, hoặc giảm chiều không giám sát (**PCA**, **K-Means**) (PDF1 p.164; PDF2 p.31).
- **TF-IDF & N-Grams:** $\text{TF-IDF} = \text{Term Frequency} \times \log(\text{Inverse Document Frequency})$ đo lường mức độ quan trọng của từ trong tài liệu đồng thời giảm trọng số các từ xuất hiện khắp nơi ("a", "the"); dùng log IDF vì tần suất từ tuân theo phân phối hàm mũ. Mở rộng sang **unigrams, bigrams, n-grams** và word hashing trên Spark (PDF1 p.166–171).
- **Xử Lý Dữ Liệu Thiếu (Imputing Missing Data):**
  - **Mean / Median / Mode (Cấp cột):** Nhanh, giữ nguyên kích thước mẫu, nhưng **bỏ qua tương quan giữa các đặc trưng**; ưu tiên **median** hơn mean khi có outliers; dùng **most frequent value (mode)** cho đặc trưng phân loại (categorical) (PDF1 p.174; PDF2 p.31).
  - **Xóa dòng (Dropping Rows):** Chỉ chấp nhận được nếu rất ít dòng bị thiếu và việc xóa **không** gây thiên lệch (bias); không bao giờ là đáp án "tốt nhất" (hoặc có thể thay bằng một trường có tương quan như tóm tắt đánh giá thay cho toàn bộ nội dung) (PDF1 p.175).
  - **Điền khuyết bằng ML (ML-Based Imputation):** **KNN** (trung bình K dòng gần nhất; mặc định cho dữ liệu số, dùng khoảng cách Hamming cho dữ liệu phân loại), **Regression**, **Deep Learning** (xuất sắc trên dữ liệu phân loại, phức tạp), và **MICE (Multiple Imputation by Chained Equations)** (tiên tiến nhất) (PDF1 p.176).
  - **Phương án thay thế tốt nhất:** Thu thập thêm dữ liệu thực tế nếu khả thi (PDF1 p.177).
- **Xử Lý Dữ Liệu Mất Cân Bằng (Handling Unbalanced Data / Class Imbalance):** (Đặc biệt quan trọng với mạng neural; lưu ý "positive" = sự kiện mục tiêu đang cần phát hiện, ví dụ: gian lận) (PDF1 p.179).
  - **Random Oversampling:** Nhân bản các mẫu thuộc lớp thiểu số (minority class) (PDF1 p.180).
  - **Undersampling:** Loại bỏ bớt mẫu của lớp đa số (majority class)—**tránh** vứt bỏ dữ liệu trừ khi cần giải quyết giới hạn mở rộng của big data (PDF1 p.181).
  - **SMOTE (Synthetic Minority Over-sampling Technique):** Chạy KNN trên các mẫu thiểu số để tổng hợp điểm dữ liệu thiểu số mới (trung bình của các láng giềng) đồng thời giảm mẫu lớp đa số; **nhìn chung tốt hơn oversampling thông thường** (PDF1 p.182).
  - **Điều chỉnh ngưỡng phân loại (Adjusting Classification Thresholds):** Tăng ngưỡng xác suất giúp giảm false positives (nhưng làm tăng false negatives) (PDF1 p.183).
- **Xử Lý Giá Trị Ngoại Lai (Handling Outliers):**
  - **Variance ($\sigma^2$) & Standard Deviation ($\sigma$):** $\sigma^2$ = trung bình bình phương độ lệch so với trung bình; $\sigma = \sqrt{\sigma^2}$. Đánh dấu các điểm cách trung bình > $k\sigma$ (PDF1 p.185–186, 188). Loại bỏ một cách có trách nhiệm (ví dụ: loại log web của bot hoặc người chấm điểm cực đoan trong collaborative filtering, nhưng *không* xóa giá trị cực lớn hợp lệ như tỷ phú khi ước tính thu nhập trung bình) (PDF1 p.187).
  - **Random Cut Forest (RCF):** Thuật toán tích hợp sẵn của AWS để **phát hiện ngoại lai/bất thường không giám sát** xuyên suốt QuickSight, Kinesis Analytics/Flink, và SageMaker (PDF1 p.188).
- **Binning, Transforming, Encoding, Scaling, Shuffling:**
  - **Binning:** Nhóm các giá trị liên tục thành các khoảng; **Quantile binning** tạo các giỏ có số lượng phần tử bằng nhau (số → thứ bậc/ordinal), giảm tác động của sai số đo lường (PDF1 p.190).
  - **Biến đổi phi tuyến (Non-Linear Transforms):** **Log transform** cho xu hướng hàm mũ; thêm **$x^2$ và $\sqrt{x}$** giúp mô hình học được các hàm siêu tuyến tính và dưới tuyến tính (PDF1 p.191; PDF2 p.31).
  - **Encoding:** **One-hot encoding** (vector nhị phân cho từng danh mục, phổ biến trong deep learning) vs. Label encoding (PDF1 p.192; PDF2 p.31).
  - **Scaling / Normalization:** Bắt buộc cho mạng neural & các mô hình dựa trên khoảng cách/gradient để các đặc trưng có độ lớn cao (thu nhập) không lấn át đặc trưng nhỏ (tuổi); ví dụ: Scikit-learn `MinMaxScaler`, standardization (trung bình 0). Nhớ **nghịch đảo chuẩn hóa dự đoán (inverse-scale predictions)** khi diễn giải kết quả đầu ra (PDF1 p.193; PDF2 p.31).
  - **Shuffling:** Tránh việc mô hình học nhầm tín hiệu giả từ thứ tự thu thập dữ liệu (PDF1 p.194).

---

### 1.2.3 `[NEW MLA-C02]` GenAI Text Pre-Processing, Masking, & RAG Chunking

- **Tiền Xử Lý Văn Bản Nâng Cao Cho AI `[NEW MLA-C02]`:**
  - **Normalization (Chuẩn hóa):** Chuyển chữ thường, loại bỏ ký tự không mong muốn, lọc văn bản không liên quan *trước khi* tokenization (PDF1 p.195).
  - **Tokenization:** Tách văn bản thành **từ (words), từ con (subwords), hoặc đơn vị riêng của mô hình** (ví dụ: `"AFib"` → `[AFib]` ở mức word-level vs. `[A][Fib]` ở mức subword-level); lựa chọn tokenizer làm thay đổi biểu diễn đầu vào và **số lượng token (token count)** (PDF1 p.195).
  - **Domain-Specific Augmentation (Tăng cường dữ liệu theo miền):** Thêm/chỉnh sửa ví dụ bao quát thuật ngữ chuyên ngành, cách diễn đạt, và các trường hợp biên ít gặp mà không làm thay đổi ý nghĩa gốc (PDF1 p.195).
- **Che Giấu & Ẩn Danh Hóa Dữ Liệu (Data Masking & Anonymization) `[NEW MLA-C02]`:**
  - **Masking:** Che mờ phần nhạy cảm (ví dụ: chỉ giữ lại 4 số cuối của SSN/CC, che mật khẩu); được hỗ trợ trong **AWS Glue DataBrew** và **Amazon Redshift** (`CREATE MASKING POLICY ...`) (PDF1 p.196).
  - **Các Kỹ Thuật Anonymization:** Thay bằng giá trị ngẫu nhiên, tráo thứ tự dòng (shuffle rows), mã hóa tất định hoặc xác suất (deterministic or probabilistic encryption), băm mật mã (cryptographic hashing), hoặc xóa/bỏ cột trước khi nhập dữ liệu (PDF1 p.197, 244).
- **Chiến Lược Pre-Retrieval & Chunking Cho RAG Trong Bedrock `[NEW MLA-C02]`:**
  - Chunking chia nhỏ tài liệu trước khi tạo embedding để các đoạn vừa với giới hạn ngữ cảnh của LLM và tối đa hóa độ chính xác khi truy xuất (PDF1 p.581–583).

| Chiến Lược Chunking | Cơ Chế Hoạt Động & Cấu Hình | Đánh Đổi & Trường Hợp Sử Dụng Tốt Nhất | Slide Ref |
| :--- | :--- | :--- | :--- |
| **Standard: Default** | **300 tokens/chunk** đồng thời **tôn trọng ranh giới câu** (giữ nguyên vẹn câu hoàn chỉnh) | Mức cơ bản cân bằng, dùng ngay không cần cấu hình nhiều | (PDF1 p.584) |
| **Standard: Fixed-Size** | Chỉ định chính xác **số tokens mỗi chunk** và **tỷ lệ trùng lặp (overlap percentage)** (ví dụ: size 5, overlap 20%) | Đơn giản & dễ dự đoán; phần overlap ngăn mất ngữ cảnh tại ranh giới cắt | (PDF1 p.584) |
| **Standard: No Chunking** | Mỗi tài liệu = 1 chunk (hoặc tự mang file đã chia chunk sẵn) | Tài liệu nhỏ độc lập hoặc pipeline tiền xử lý tùy chỉnh | (PDF1 p.584) |
| **Hierarchical Chunking** | Các chunk lồng nhau dạng **cha/con (parent/child)** (chỉ định kích thước parent, child, overlap). Tìm kiếm khớp vào **chunk con nhỏ hơn** để lấy độ chính xác embedding, sau đó trả về **chunk cha lớn hơn** cho LLM | Tốt nhất khi vừa cần **độ chính xác truy xuất cao VÀ ngữ cảnh bao quanh rộng** | (PDF1 p.585) |
| **Semantic Chunking** | Dùng một **FM / embedding model** để cắt theo chủ đề ngữ nghĩa thay vì kích thước cố định. Cấu hình: **Max tokens**, **Buffer size** (số câu lân cận được xét cùng, ví dụ: buffer 1 = 3 câu; lớn hơn = nhiều nhiễu hơn, nhỏ hơn = độ nét chính xác cao hơn), và **Breakpoint percentile threshold** (cao hơn = ít chunk hơn, kích thước lớn hơn, tách biệt rõ hơn) | Mạch lạc ngữ nghĩa cao nhất, **nhưng phát sinh chi phí gọi FM** (lưu ý tách mệnh đề bằng LLM / LLM proposition decomposition cũng có chi phí cao) | (PDF1 p.583, 586) |

- **Post-Retrieval Re-Ranking `[NEW MLA-C02]`:** **Amazon Bedrock Re-ranker Models** (mô hình Amazon hoặc Cohere, tùy thuộc region) chấm điểm và sắp xếp lại các chunk đã truy xuất từ Knowledge Base theo mức độ liên quan với câu truy vấn thông qua API `Rerank` hoặc cấu hình truy vấn KB nhằm tăng độ chính xác (PDF1 p.587).

---

### 1.2.4 Amazon SageMaker AI Data Services

- **Tổng Quan SageMaker AI & Domains:**
  - **Domains** tổ chức người dùng, ứng dụng, và kho lưu trữ **Amazon EFS** dùng chung: **User profiles** có ứng dụng Studio cá nhân và thư mục EFS riêng; **Shared spaces** cung cấp ứng dụng IDE chung và thư mục EFS dùng chung (PDF1 p.205).
  - **Domain VPC Modes:** Mặc định dùng **hai VPC** (một VPC do SageMaker quản lý để ra internet + VPC của bạn cho lưu lượng EFS được mã hóa). Để cô lập nghiêm ngặt, chọn **"VPC Only"** nhằm định tuyến toàn bộ lưu lượng qua VPC/subnets/security groups riêng của bạn (PDF1 p.206).
  - **Data Ingestion:** Chủ yếu từ S3 (thường dùng **RecordIO / Protobuf** cho các built-in algorithms), cùng với tích hợp Athena, EMR, Redshift, Amazon Keyspaces, và Apache Spark (PDF1 p.207).
- **SageMaker Processing:** Khởi chạy các container job được quản lý (tích hợp Scikit-learn/Spark hoặc custom Docker image) sao chép dữ liệu thô từ S3, chạy tiền xử lý/feature engineering/đánh giá, và xuất kết quả ngược lại S3 (PDF1 p.208).
- **Quy Trình Gán Nhãn & Chú Thích Dữ Liệu (Labeling & Annotation Workflows):**
  - **Loại tác vụ (Task Types):** Classification (một nhãn cho toàn ảnh/văn bản), Multi-label classification, Object detection (khung bao bounding boxes + lớp), Semantic segmentation (mức điểm ảnh/pixel-level), Named Entity Recognition (NER), Video/Audio/3D tracking (PDF1 p.212–213; PDF2 p.37).
  - **Nguồn nhãn (Thứ bậc Chi phí & Chiến lược):** (1) **Dữ liệu nghiệp vụ sẵn có (Existing business data)** (lịch sử mua hàng, rời bỏ/churn, lượt click, cờ gian lận—rẻ nhất, kiểm tra đầu tiên); (2) **Model-assisted labeling / Active Learning** (các mô hình huấn luyện sẵn như Rekognition/Comprehend hoặc active learning tự gán nhãn các mẫu dễ, chuyển các mẫu độ tin cậy thấp/mơ hồ cho con người để huấn luyện lại bộ gán nhãn); (3) **Human annotation** (chuyên gia nội bộ, đối tác thuê ngoài, cộng đồng/crowd—tốt nhất cho quyết định cần phán đoán, chậm nhất/đắt nhất) (PDF1 p.214; PDF2 p.38).
  - **Kiểm soát chất lượng (Quality Control):** Hướng dẫn rõ ràng kèm ví dụ minh họa, **nhiều người gán nhãn cho mỗi mẫu** để kiểm tra độ đồng thuận, hợp nhất/phân xử (consolidation/adjudication) khi bất đồng, và kiểm tra ngẫu nhiên (spot-checking) các nhãn có độ tin cậy thấp (PDF1 p.215).
  - **Các Use Case GenAI Human-in-the-Loop:** Đánh giá & **Red Teaming** FMs (phát hiện thiên lệch/độc hại), **So sánh & Xếp hạng (Comparison & Ranking)** các câu trả lời của mô hình cho RLHF/fine-tuning, và dữ liệu hỏi-đáp/tóm tắt/chú thích ảnh do con người tạo (PDF2 p.39–40).
  - **Lưu ý dịch vụ cũ (Legacy Note):** SageMaker Ground Truth và Amazon Mechanical Turk đang ở chế độ bảo trì / deprecated; hãy tập trung vào các mô hình quy trình gán nhãn thay vì tên dịch vụ cũ (PDF1 p.214–215).
- **SageMaker Feature Store:**
  - Kho lưu trữ tập trung tổ chức các đặc trưng theo **Feature Groups** được đánh chỉ mục bằng **Record Identifier** và **Event Time** (hỗ trợ versioning) (PDF1 p.230, 232; PDF2 p.33–34).
  - **Online Store:** Độ trễ thấp, suy luận thời gian thực qua các API streaming `PutRecord` / `GetRecord` (PDF1 p.233; PDF2 p.33).
  - **Offline Store:** Lưu trữ lịch sử cho huấn luyện theo batch/phân tích trong **Amazon S3**; tự động tạo bảng trong **AWS Glue Data Catalog** để truy vấn bằng **Athena** hoặc Spark; hỗ trợ **Point-in-Time Queries / Time Travel (truy vấn dữ liệu tại một mốc thời gian quá khứ)** để lấy chính xác giá trị đặc trưng cũ (ngăn chặn data leakage — rò rỉ dữ liệu trong ML tài chính/y tế) và tích hợp sẵn theo dõi nguồn gốc dữ liệu **SageMaker Lineage** (PDF1 p.233; PDF2 p.33, 35).
  - **Bảo mật:** Mã hóa KMS CMK at rest, mã hóa in transit, kiểm soát truy cập chi tiết qua IAM, và **AWS PrivateLink** (PDF1 p.234).
- **SageMaker Canvas:** Công cụ ML trực quan không cần code (no-code) cho nhà phân tích nghiệp vụ: tải lên CSV, join các dataset, làm sạch tự động (giá trị thiếu, outliers, trùng lặp), xây dựng mô hình classification/regression, chia sẻ mô hình/dataset với SageMaker Studio, và truy cập/fine-tune **GenAI FMs qua Amazon Bedrock hoặc SageMaker JumpStart** (PDF1 p.235). *(Lưu ý: SageMaker Canvas/Studio hiện đại đã tích hợp các phép biến đổi trực quan của Data Wrangler—cân bằng dữ liệu với SMOTE/oversampling/undersampling, PCA, resize ảnh, và trích xuất đặc trưng văn bản—và yêu cầu `AmazonSageMakerFullAccess` + hạn mức EC2 instance của Studio KernelGateway như `ml.m5.4xlarge` khi xử lý sự cố job trên Studio.)* (PDF1 p.195, 217, 225)

---

### 1.2.5 AWS Glue & AWS Glue DataBrew

- **Glue Crawlers & Data Catalog:** Tự động khám phá schema dạng serverless trên S3, RDS, Redshift, DynamoDB, và SQL DBs; chỉ ghi định nghĩa bảng/metadata (*dữ liệu vẫn ở nguyên trong S3*) vào **Glue Data Catalog** cho Athena, Redshift Spectrum, EMR, và QuickSight (PDF1 p.237–238).
  - **Giá Data Catalog:** Miễn phí **1 triệu objects đầu tiên**; \$1.00 cho mỗi 100,000 objects/tháng tiếp theo (PDF2 p.212).
  - **Thiết kế phân vùng S3 (S3 Partitioning Design):** Crawlers trích xuất partitions từ tiền tố S3 key—hãy sắp xếp phân cấp thư mục khớp với bộ lọc truy vấn chủ đạo (ví dụ: `yyyy/mm/dd/device` cho truy vấn theo khoảng thời gian vs. `device/yyyy/mm/dd` cho truy vấn ưu tiên thiết bị; hoặc kiểu Hive `/year=2023/month=01/day=01`) để bỏ qua phân đoạn không cần thiết, giảm I/O & chi phí (PDF1 p.239; PDF2 p.232).
- **Glue ETL Jobs, DPUs & Transformations:**
  - **1 DPU (Data Processing Unit) = 4 vCPU + 16 GB bộ nhớ** (ví dụ đơn giá \$0.44/DPU-Hour). Crawlers/legacy jobs: tính tối thiểu 10 phút; **Glue 2.0+ ETL & Notebooks/Interactive Sessions: tính tối thiểu 1 phút** (Notebooks: tối thiểu 2 DPUs, mặc định 5 DPUs) (PDF2 p.212–215).
  - **Các loại Job:**
    - **Apache Spark ETL:** Batch ETL quy mô lớn; **2–100 DPUs** (tối thiểu 2, mặc định 10) (PDF2 p.213, 229).
    - **Spark Streaming ETL:** Streaming ETL thời gian thực; **tối thiểu 2, mặc định 2 DPUs** (PDF2 p.213, 229).
    - **Ray Jobs (ML/AI):** Workload Python/AI phân tán; **tối thiểu 2 M-DPUs (bộ nhớ cao), mặc định 6 M-DPUs** (mở rộng tối đa 100 DPU) (PDF2 p.213, 229).
    - **Python Shell Jobs:** Tác vụ nhẹ; **0.0625 DPU (mặc định) hoặc 1 DPU** (PDF2 p.213, 229).
  - **Chế độ thực thi (Execution Types):** **Standard Execution** (khởi chạy ngay, SLA ổn định) vs. **Flex Execution** (tiết kiệm chi phí cho các ETL không nhạy cảm về thời gian; có thể bị trễ lúc khởi động) (PDF2 p.230).
  - **Stateful vs. Stateless ETL:** Dùng **Glue Job Bookmarks** để biến ETL job thành **stateful** (theo dõi dữ liệu đã xử lý để các lần chạy tăng dần không xử lý lại các file S3 cũ) (PDF2 p.221).
  - **Các phép biến đổi ML/AI tích hợp sẵn:** Lọc, nối bảng, tổng hợp, chuyển đổi định dạng (`CSV <-> Parquet <-> JSON <-> XML`), **`FindMatches ML`** (đối sánh thực thể/loại bỏ trùng lặp), và **`Detect PII`** (PDF2 p.223–224).
- **Glue Studio & Glue Workflows:**
  - **Glue Studio:** Trình chỉnh sửa DAG trực quan cho job kết nối S3, Kinesis, Kafka, JDBC → transforms/joins → S3 hoặc Glue Data Catalog, kèm bảng điều khiển giám sát job (PDF1 p.240).
  - **Glue Workflows:** Điều phối các crawlers và jobs nhiều bước (thủ công hoặc qua **Glue Blueprints**) được kích hoạt bởi **Schedule**, **On-Demand**, **EventBridge Event**, On-Demand + EventBridge, hoặc **Lambda** (PDF2 p.226).
- **AWS Glue DataBrew:**
  - Công cụ chuẩn bị dữ liệu trực quan không cần code (Projects → Steps → **Recipes** tái sử dụng được → **Jobs** → Schedules + **Data Profiling**) với **250+ phép biến đổi**, đọc từ S3, Redshift, Snowflake, DBs và ghi ra S3 (PDF1 p.243; PDF2 p.234, 236).
  - **Biến đổi cấu trúc (Structural Transforms):** `NEST_TO_MAP`, `NEST_TO_ARRAY`, `NEST_TO_STRUCT` (giữ nguyên chính xác kiểu dữ liệu/thứ tự), `UNNEST_ARRAY`, `PIVOT`, `UNPIVOT`, `TRANSPOSE`, Join, Split, Filter, Sort, Date/Time Conversions, Count Distinct (PDF2 p.237–241).
  - **Phát hiện & Xử lý PII:** Bật thống kê PII trong một DataBrew **profile job**, sau đó biến đổi qua `REPLACE_WITH_RANDOM`, `SHUFFLE_ROWS`, `DETERMINISTIC_ENCRYPT`, `ENCRYPT` (xác suất), `DECRYPT`, `DELETE` (gán null/bỏ), `MASK_CUSTOM` / `_DATE` / `_DELIMITER` / `_RANGE`, và `CRYPTOGRAPHIC_HASH` (PDF1 p.244).
  - **Bảo mật:** KMS (**chỉ hỗ trợ Customer Master Keys**), SSL in transit, IAM, CloudWatch & CloudTrail (PDF1 p.243).

---

### 1.2.6 Amazon Athena

- **SQL Tương Tác Serverless (dùng Presto bên dưới) & Spark:** Truy vấn trực tiếp dữ liệu trên S3 bằng schema trong Glue Data Catalog; hỗ trợ CSV, TSV, JSON, **ORC**, **Parquet**, **Avro** với các chuẩn nén Snappy, Zlib, LZO, Gzip (PDF1 p.246; PDF2 p.199, 204).
- **Mô Hình Chi Phí:** **\$5 cho mỗi TB dữ liệu quét (scanned)** (trả tiền cho truy vấn thành công và truy vấn bị hủy; **truy vấn thất bại và các lệnh DDL như `CREATE`/`ALTER`/`DROP` được miễn phí**); cũng có tùy chọn reserved capacity. Chuyển sang **Parquet/ORC tiết kiệm 30–90%** (PDF1 p.250; PDF2 p.205).
- **CTAS (`CREATE TABLE AS SELECT`):** Mẹo chuyển đổi dataset trên S3 từ CSV/JSON sang **Parquet** nén (`write_compression = 'SNAPPY'`) hoặc **ORC** tại một `external_location` chỉ định (PDF1 p.257).
- **Tối Ưu Hiệu Năng (Performance Optimizations):**
  - Chuyển đổi sang **định dạng hướng cột (Parquet/ORC)** + nén + gộp **nhiều file nhỏ thành ít file lớn hơn** (PDF1 p.253; PDF2 p.209).
  - **Partitioning & Pruning (Phân vùng & Cắt tỉa):** Dùng `MSCK REPAIR TABLE` để đăng ký các partition được thêm vào sau; dùng **Partition Projection** để tự động hóa quản lý trên bảng có số lượng partition khổng lồ; dùng **AWS Glue Partition Indexes** để tăng tốc lập kế hoạch truy vấn (query planning) (PDF1 p.253; PDF2 p.206).
  - **Query Result Reuse:** Lưu cache và tái sử dụng kết quả khớp với truy vấn + thời gian tối đa (max age) cho các truy vấn lặp lại trên dataset lớn ít thay đổi (PDF2 p.207–208).
- **Workgroups:** Tối đa **1,000 workgroups mỗi region** (cộng thêm `primary`); cô lập giữa các team/ứng dụng, chọn loại engine (**Athena SQL vs. Apache Spark**), áp đặt **giới hạn dữ liệu quét theo từng truy vấn/workgroup**, và kiểm soát IAM/mã hóa/lịch sử (PDF1 p.249; PDF2 p.204).
- **Federated Queries:** Truy vấn các nguồn ngoài S3 thông qua data connectors (Amazon RDS, DynamoDB, DocumentDB, CloudWatch Logs, nguồn tùy chỉnh) và join chéo giữa chúng trong cùng một câu SQL (PDF2 p.201–202).
- **ACID Transactions (Apache Iceberg):** Chỉ định `'table_type' = 'ICEBERG'` trong `CREATE TABLE` để hỗ trợ chỉnh sửa đồng thời mức dòng (row-level), **Time Travel `SELECT`** (khôi phục dữ liệu đã xóa), tương thích với EMR/Spark, và nén gọn định kỳ (compaction) qua `OPTIMIZE table REWRITE DATA USING BIN_PACK` (PDF1 p.254).
- **Bảo mật & Phân quyền chi tiết:** Mã hóa kết quả trong thư mục staging trên S3 (SSE-S3, SSE-KMS, CSE-KMS) + TLS in transit; IAM policies kiểm soát quyền trên database/table/partition của Glue Data Catalog (rộng hơn bộ lọc dòng/cột của Lake Formation; không thể giới hạn theo từng phiên bản bảng cụ thể) (PDF1 p.251, 255–256).
- **Các Anti-Patterns Của Athena:** **KHÔNG** dùng Athena cho các BI dashboards/trực quan hóa định dạng phức tạp (**hãy dùng QuickSight**) hoặc các pipeline **ETL** nặng (**hãy dùng AWS Glue**) (PDF1 p.252).

*(Lưu ý thêm: **AWS Lambda** cung cấp khả năng thu thập/biến đổi hướng sự kiện không trạng thái từ S3/Kinesis/DynamoDB với **Lambda Layers** để chia sẻ thư viện phụ thuộc giữa các function, trong khi **AWS Budgets** theo dõi chi phí ML & dữ liệu thực tế/dự báo—miễn phí 2 budgets có gắn hành động, sau đó tính \$0.10/ngày—PDF2 p.217, 244–250.)*

---

## Task Statement 1.3: Validate Data Quality and Manage Bias (Kiểm Định Chất Lượng Dữ Liệu và Quản Lý Thiên Lệch)

### 1.3.1 `[NEW MLA-C02]` AI Training-Data Integrity (Tính Toàn Vẹn Dữ Liệu Huấn Luyện AI)
- Dữ liệu huấn luyện GenAI chất lượng cao phải **vừa hợp lệ về mặt cấu trúc VÀ đáng tin cậy về mặt ngữ nghĩa** (PDF1 p.198):
  1. **Kiểm định định dạng & các trường bắt buộc** (ví dụ: JSONL chứa các khóa `prompt` và `completion`) (PDF1 p.198).
  2. **Xác minh độ khớp giữa prompt–completion:** Loại bỏ các cặp sai định dạng, thiếu trường, trùng lặp, gán nhãn sai, hoặc **mâu thuẫn (contradictory)** (các câu trả lời mâu thuẫn sẽ trực tiếp dạy mô hình hành vi sai) (PDF1 p.198–199).
  3. **Tính đại diện (Representativeness):** Đảm bảo các ví dụ huấn luyện khớp với phân phối của workload thực tế (production) (PDF1 p.198).
  4. **Sàng lọc An toàn & Nội dung nhạy cảm:** Sàng lọc loại bỏ dữ liệu không an toàn, không phù hợp, vi phạm chính sách, hoặc nhạy cảm (**PII**) *trước khi* fine-tuning (PDF1 p.199).
  - **Phân biệt quan trọng khi thi:** Chuẩn bị dataset & sàng lọc tính toàn vẹn là **các bước tiền huấn luyện do khách hàng tự thực hiện**, tách biệt với các lớp bảo vệ thời gian chạy (runtime safeguards) do AWS quản lý như **Amazon Bedrock Guardrails** (PDF1 p.199).

### 1.3.2 AWS Glue Data Quality
- Đánh giá chất lượng dữ liệu bằng các bộ quy tắc **Data Quality Definition Language (DQDL)** (viết thủ công hoặc **được đề xuất tự động** từ hồ sơ dữ liệu / data profiles) (PDF1 p.241).
- Tích hợp trực tiếp vào **AWS Glue ETL jobs** (và Data Catalog) để **làm job thất bại (fail the job)** khi vi phạm quy tắc hoặc **đẩy metrics/kết quả lên Amazon CloudWatch** (PDF1 p.241).

### 1.3.3 Pre-Training Bias Metrics, Mitigation & Explainability (Chỉ Số Thiên Lệch Tiền Huấn Luyện, Giảm Thiểu & Khả Năng Giải Thích)

#### Pre-Training Bias Metrics (Khái Niệm SageMaker Clarify)

| Chỉ Số | Viết Tắt | Đo Lường Cái Gì | Slide Ref |
| :--- | :--- | :--- | :--- |
| **Class Imbalance** | **CI** | Chênh lệch số lượng mẫu giữa các nhóm nhân khẩu học/facets (một facet có ít bản ghi huấn luyện hơn) | (PDF1 p.226) |
| **Difference in Proportions of Labels** | **DPL** | Sự mất cân bằng tỷ lệ kết quả tích cực (positive outcomes) giữa các giá trị của facet | (PDF1 p.226) |
| **Kullback-Leibler Divergence** | **KL** | Mức độ phân kỳ (khác biệt) giữa phân phối kết quả của các facet với nhau | (PDF1 p.226) |
| **Jensen-Shannon Divergence** | **JS** | Thước đo đối xứng về độ phân kỳ giữa phân phối kết quả của các facet | (PDF1 p.226) |
| **Lp-norm** | **LP** | Sai khác chuẩn $L_p$-norm giữa các phân phối kết quả của các facet | (PDF1 p.226) |
| **Total Variation Distance** | **TVD** | Sai khác chuẩn $L_1$-norm giữa các phân phối kết quả của các facet | (PDF1 p.226) |
| **Kolmogorov-Smirnov** | **KS** | Độ phân kỳ cực đại giữa các phân phối kết quả của các facet | (PDF1 p.226) |
| **Conditional Demographic Disparity** | **CDD** | Sự chênh lệch kết quả giữa các facet **trên toàn bộ tập dữ liệu và bên trong từng phân nhóm (subgroups)** | (PDF1 p.226) |

#### Giảm Thiểu Thiên Lệch Trong ML & GenAI `[NEW MLA-C02]`
- **Khắc phục ở mức dữ liệu (Data-Level Fixes):** Phân tích dữ liệu huấn luyện để tìm thiên lệch, **cân bằng lại (rebalance)** hoặc **tổng hợp dữ liệu cân bằng (synthesize balanced data)**, và thực hiện **counterfactual data augmentation (tăng cường dữ liệu phản thực tế)** (Detect → Segment → Augment, ví dụ: thay đổi thuộc tính nhân vật trong ảnh) (PDF1 p.227).
- **Giảm thiểu ở mức Prompt & Inference (LLMs / Text-to-Image):**
  - **Disambiguation (Khử nhập nhằng):** Yêu cầu prompt phải chỉ định tường minh thuộc tính nhân khẩu học (ví dụ: **TIED** — Text-to-Image Disambiguation framework; **TAB** — Text-to-Image Ambiguity Benchmark) (PDF1 p.227).
  - **Few-Shot Learning & System Prompts:** Ép buộc tính đa dạng hoặc đầu ra cân bằng thông qua chỉ dẫn hệ thống (system instructions) và các ví dụ mẫu (few-shot examples) (PDF1 p.227).
  - **Output Auditing (Kiểm toán đầu ra):** Dùng nhận diện ảnh/bộ phân loại để phát hiện mất cân bằng nhân khẩu học trong các kết quả được sinh ra (PDF1 p.227).

#### Explainability: PDPs, Shapley Values & SHAP
- **Partial Dependence Plots (PDPs):** Trực quan hóa cách việc thay đổi một hoặc một nhóm giá trị đặc trưng đầu vào làm biến đổi giá trị mục tiêu dự đoán (kèm phân phối giá trị theo từng nhóm/bucket) (PDF1 p.228).
- **Shapley Values & SHAP:** Phương pháp quy thuộc dựa trên lý thuyết trò chơi đo lường đóng góp biên (marginal contribution) của từng đặc trưng vào một dự đoán (tác động khi bỏ bớt đặc trưng). **SHAP (Shapley Additive exPlanations)** xấp xỉ hiệu quả giá trị Shapley chính xác ở quy mô lớn (được SageMaker Clarify sử dụng) (PDF1 p.229).
- **Asymmetric Shapley Values:** Chuyên biệt cho dự báo **Time Series (chuỗi thời gian)**—quy thuộc mức đóng góp của các đặc trưng đầu vào **tại từng bước thời gian (at each time step)** đối với các dự báo tương lai (PDF1 p.229).

---

## Exam Decision Rules & Common Traps (Quy Tắc Chọn Đáp Án & Bẫy Đề Thi Thường Gặp)

### Quy Tắc Chọn Đáp Án (Exam Decision Rules — Khi Nào Chọn X vs. Y)
1. **Data Lake (S3) vs. Data Warehouse (Redshift) vs. Lakehouse (Lake Formation):** Chọn **S3 Data Lake** cho dữ liệu thô hỗn hợp/phi cấu trúc + ML + schema-on-read; chọn **Redshift** cho BI có cấu trúc & các phép join SQL phức tạp; chọn **Lakehouse** khi cần tính ACID/hiệu năng của warehouse ngay trên lớp lưu trữ data lake mở (PDF1 p.30–32).
2. **Parquet/ORC vs. Avro vs. RecordIO/Protobuf:** Chọn **Parquet/ORC** cho quét cột phân tích trong Athena/Spark (tiết kiệm 30–90% chi phí); chọn **Avro** cho tuần tự hóa streaming & schema evolution; chọn **RecordIO/Protobuf** cho các built-in algorithms huấn luyện của SageMaker (PDF1 p.41–42, 207, 250).
3. **S3 Intelligent-Tiering vs. Glacier vs. One Zone-IA:** Chọn **Intelligent-Tiering** cho mẫu truy cập không rõ/khó đoán (phí truy xuất bằng 0); chọn **Glacier Instant** cho truy cập hàng quý trong mili-giây, **Flexible** khi chấp nhận chờ vài giờ, **Deep Archive** cho lưu trữ tuân thủ 12–48 giờ; chọn **One Zone-IA** *chỉ* cho dữ liệu tái tạo được/bản sao phụ (ví dụ: thumbnails) (PDF1 p.62–65, 69).
4. **S3 SSE-S3 vs. SSE-KMS vs. DSSE-KMS vs. SSE-C:** Chọn **SSE-S3** cho mặc định AES-256 không cần quản trị; **SSE-KMS** khi cần kiểm toán dùng khóa qua CloudTrail hoặc khách hàng tự kiểm soát xoay vòng/quyền truy cập khóa; **DSSE-KMS** cho yêu cầu tuân thủ mã hóa hai lớp; **SSE-C** khi khóa bắt buộc phải giữ bên ngoài AWS (bắt buộc HTTPS) (PDF1 p.78–83).
5. **EFS vs. FSx for Lustre vs. EBS:** Chọn **EBS** cho lưu trữ block gắn vào một EC2, một AZ (hoặc multi-attach `io1`/`io2`); **EFS** cho lưu trữ Linux POSIX dùng chung đa-AZ (ví dụ: SageMaker Domains); **FSx for Lustre** cho **huấn luyện HPC/ML thông lượng cực cao đọc/ghi trực tiếp với S3** ở độ trễ dưới mili-giây (PDF1 p.97, 101, 105, 205).
6. **Kinesis Data Streams vs. Data Firehose vs. MSK:** Chọn **Firehose** cho chuyển phát serverless không cần vận hành + chuyển đổi Parquet/ORC tới S3/Redshift/OpenSearch (không replay); **Kinesis Data Streams** cho các consumer thời gian thực tùy chỉnh, đảm bảo thứ tự nghiêm ngặt theo từng key, và **replay tối đa 365 ngày**; **MSK** cho các workload Apache Kafka sẵn có hoặc cần cấu hình broker tùy chỉnh (PDF1 p.113–114, 129, 136).
7. **Standard Kinesis Consumers vs. Enhanced Fan-Out:** Dùng **Enhanced Fan-Out** khi có **nhiều (>1–2) consumers** đọc đồng thời hoặc yêu cầu **độ trễ ~70 ms** (mỗi consumer nhận riêng 2 MB/s/shard qua HTTP/2) (PDF2 p.270–272).
8. **`[NEW MLA-C02]` OpenSearch Service vs. S3 Vectors vs. Aurora `pgvector`:** Chọn **OpenSearch** cho production RAG độ trễ thấp + **tìm kiếm hybrid (semantic + keyword)**; **S3 Vectors** cho **chi phí thấp hơn 90% / ít truy vấn** chấp nhận độ trễ 100 ms–1 s (hoặc phân tầng với OpenSearch); **Aurora `pgvector`** cho RAG nhỏ/vừa với **dữ liệu phần lớn có cấu trúc và cần lọc SQL phức tạp** (PDF1 p.577–580).
9. **`[NEW MLA-C02]` Standard vs. Hierarchical vs. Semantic Chunking:** Chọn **Hierarchical** khi vừa cần truy xuất chính xác chunk con *vừa* cần ngữ cảnh giàu thông tin của chunk cha; chọn **Semantic** khi ranh giới chủ đề là quan trọng nhất và chấp nhận được chi phí gọi FM để cắt chunk; chọn **Standard (Default 300 tokens / Fixed-Size có overlap)** cho baseline nhanh, chi phí thấp (PDF1 p.584–586).
10. **SageMaker Feature Store Online vs. Offline:** Dùng **Online Store** cho suy luận thời gian thực độ trễ thấp (`GetRecord`); dùng **Offline Store (S3)** cho huấn luyện theo batch, truy vấn SQL bằng Athena, và tra cứu lịch sử **Point-in-Time (Time Travel)** (PDF1 p.233; PDF2 p.33, 35).
11. **Glue ETL vs. Glue DataBrew vs. EMR Serverless vs. Athena:** Dùng **Glue DataBrew** cho làm sạch trực quan không cần code & che giấu PII; **Glue ETL** (kèm Job Bookmarks) cho batch/streaming ETL có trạng thái (stateful) dạng serverless hoặc `FindMatches ML`; **EMR / EMR Serverless** cho các job Hadoop/Spark/MLlib tùy chỉnh hạng nặng; **Athena** cho SQL tức thời (ad-hoc) serverless trên S3 hoặc Iceberg ACID/chuyển đổi định dạng qua CTAS (không bao giờ dùng cho ETL nặng hoặc BI dashboards) (PDF1 p.145, 243, 252, 254, 257; PDF2 p.221, 223).

### Bẫy Đề Thi Thường Gặp (Common Exam Traps)
- **Bucket Policies vs. Default Encryption:** Bucket policies được đánh giá **trước** SSE-S3 Default Encryption—một policy yêu cầu encryption header tường minh sẽ từ chối các lệnh upload không gửi kèm header đó (PDF1 p.87).
- **S3 Replication Chaining & Versioned Deletes:** Replication **không** nối chuỗi (A → B → C không tự sao chép từ A → C), **không** tự sao chép các object đã có sẵn (cần S3 Batch Replication), và **không** sao chép thao tác xóa kèm Version-ID (PDF1 p.58).
- **S3 KMS Throttling:** Đọc/ghi S3 đồng thời cường độ cao sử dụng **SSE-KMS** có thể chạm giới hạn quota API theo region của KMS cho `GenerateDataKey` / `Decrypt` (5,500–30,000 req/s) (PDF1 p.81).
- **Tính Phí Serverless OpenSearch `[NEW MLA-C02]`:** OpenSearch Serverless **KHÔNG tự co về 0 (does NOT scale to zero)**—các instance không dùng vẫn tiếp tục phát sinh phí cho đến khi bị xóa/tắt (PDF1 p.577).
- **Chi Phí Export Phân Tầng S3 Vectors + OpenSearch `[NEW MLA-C02]`:** Kết nối S3 Vectors vào OpenSearch sẽ **sao chép/export** dữ liệu sang OpenSearch, nghĩa là bạn phải trả tiền cho **cả hai** nếu không quản lý cẩn thận (PDF1 p.579).
- **Bedrock Guardrails vs. Tính Toàn Vẹn Dữ Liệu Huấn Luyện `[NEW MLA-C02]`:** **Bedrock Guardrails** ở runtime *không* thay thế bước kiểm định dataset tiền huấn luyện (kiểm tra JSONL schema, cặp prompt–completion mâu thuẫn, dữ liệu trùng lặp, và loại bỏ PII) (PDF1 p.198–199).
- **Vòng Đời EMR Serverless & Memory Overhead:** Phải gọi `StopApplication` và `DeleteApplication` để dừng tính phí, và cấp phát dung lượng ban đầu **cao hơn ≥ 10%** so với mức job yêu cầu để bù cho Spark overhead (PDF1 p.147–148).
- **Cách Tính Tiền Athena:** Bạn trả **\$5/TB** cho các truy vấn **thành công VÀ bị hủy** (không tính tiền truy vấn lỗi hoặc lệnh DDL). Các file CSV/JSON nhỏ không phân vùng làm tăng vọt chi phí và độ trễ của Athena (PDF1 p.250, 253).
- **Thu Hẹp EBS & Multi-AZ:** EBS volumes bị khóa trong **một AZ duy nhất** và chỉ có thể **tăng** kích thước, không bao giờ giảm được (PDF1 p.93, 96).
- **MSK Partitions vs. Kinesis Shards:** Trong Kinesis bạn có thể tách (split) và gộp (merge) shards; trong **Kafka/MSK bạn CHỈ CÓ THỂ thêm (add) partitions** vào một topic (PDF1 p.136).
