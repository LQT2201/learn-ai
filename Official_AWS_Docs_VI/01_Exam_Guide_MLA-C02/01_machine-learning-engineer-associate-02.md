# Hướng dẫn kỳ thi AWS Certified Machine Learning Engineer - Associate (MLA-C02) / AWS Certified Machine Learning Engineer - Associate (MLA-C02)

- **Source URL:** https://docs.aws.amazon.com/aws-certification/latest/machine-learning-engineer-associate-02/machine-learning-engineer-associate-02.html

---

Kỳ thi **AWS Certified Machine Learning Engineer - Associate (MLA-C02)** xác nhận năng lực của thí sinh trong việc xây dựng, vận hành hóa (operationalize), triển khai và duy trì các giải pháp cùng pipeline AI và ML bằng AWS Cloud. Kỳ thi đánh giá kỹ năng ML engineering (kỹ thuật học máy) và khả năng làm việc với cả các mô hình ML truyền thống lẫn foundation models (FMs - mô hình nền tảng).

## Chủ đề (Topics)

- Giới thiệu (Introduction)
- Mô tả ứng viên mục tiêu (Target candidate description)
- Nội dung kỳ thi (Exam content)
- Đề cương nội dung (Content outline)
- [Content Domain 1: Data Preparation for ML and AI (Chuẩn bị dữ liệu cho ML và AI)](https://docs.aws.amazon.com/aws-certification/latest/machine-learning-engineer-associate-02/machine-learning-engineer-associate-02-domain1.html)
- [Content Domain 2: ML Model and Foundation Model (FM) Development (Phát triển mô hình ML và Foundation Model)](https://docs.aws.amazon.com/aws-certification/latest/machine-learning-engineer-associate-02/machine-learning-engineer-associate-02-domain2.html)
- [Content Domain 3: Deployment and Orchestration of ML and AI Workflows (Triển khai và điều phối các quy trình ML và AI)](https://docs.aws.amazon.com/aws-certification/latest/machine-learning-engineer-associate-02/machine-learning-engineer-associate-02-domain3.html)
- [Content Domain 4: Operating, Monitoring, and Securing ML and AI Solutions (Vận hành, giám sát và bảo mật các giải pháp ML và AI)](https://docs.aws.amazon.com/aws-certification/latest/machine-learning-engineer-associate-02/machine-learning-engineer-associate-02-domain4.html)
- [Các dịch vụ AWS được đề cập trong kỳ thi (Mentions of AWS services on the exam)](https://docs.aws.amazon.com/aws-certification/latest/machine-learning-engineer-associate-02/mla-02-service-mentions.html)
- [Các dịch vụ và tính năng AWS nằm trong phạm vi thi (In-scope AWS services and features)](https://docs.aws.amazon.com/aws-certification/latest/machine-learning-engineer-associate-02/mla-02-in-scope-services.html)
- [Các dịch vụ và tính năng AWS nằm ngoài phạm vi thi (Out-of-scope AWS services and features)](https://docs.aws.amazon.com/aws-certification/latest/machine-learning-engineer-associate-02/mla-02-out-of-scope-services.html)
- [So sánh giữa MLA-C01 và MLA-C02 (Comparison of MLA-C01 and MLA-C02)](https://docs.aws.amazon.com/aws-certification/latest/machine-learning-engineer-associate-02/mla-02-comparison.html)
- Khảo sát (Survey)

## Giới thiệu (Introduction)

Kỳ thi **AWS Certified Machine Learning Engineer - Associate (MLA-C02)** xác nhận năng lực của thí sinh trong việc xây dựng, vận hành hóa (operationalize), triển khai và duy trì các giải pháp cũng như pipeline AI và ML trên AWS Cloud.

Kỳ thi kiểm tra kỹ năng ML engineering và khả năng làm việc với cả các mô hình ML truyền thống (traditional ML models) và foundation models (FMs).

Kỳ thi cũng xác nhận khả năng của thí sinh trong việc thực hiện các tác vụ sau:

- Thu nạp (ingest), chuyển đổi (transform), kiểm định tính hợp lệ (validate) và chuẩn bị dữ liệu cho việc mô hình hóa AI và ML.
- Lựa chọn phương pháp mô hình hóa tổng quát (general modeling approaches), huấn luyện mô hình (train models), tinh chỉnh hyperparameter (tune hyperparameters), phân tích hiệu năng mô hình và quản lý phiên bản mô hình (manage model versions).
- Lựa chọn hạ tầng triển khai (deployment infrastructure) và endpoints, cấp phát tài nguyên tính toán (provision compute resources) và cấu hình auto scaling (tự động mở rộng) dựa trên yêu cầu.
- Thiết lập các pipeline continuous integration and continuous delivery (CI/CD - tích hợp liên tục và phân phối liên tục) để tự động hóa việc điều phối (orchestration) các quy trình AI và ML.
- Xây dựng các agentic workflows (quy trình tác tử AI tự chủ) và duy trì khả năng quan sát hệ thống (observability) nhằm tối ưu hiệu suất và chi phí.
- Giám sát mô hình, agentic workflows, dữ liệu và hạ tầng để phát hiện sự cố.
- Bảo mật các hệ thống và tài nguyên AI và ML thông qua kiểm soát truy cập (access controls), các tính năng tuân thủ (compliance features) và các thực hành tốt nhất (best practices).

## Mô tả ứng viên mục tiêu (Target candidate description)

Ứng viên mục tiêu nên có ít nhất 1 năm kinh nghiệm sử dụng Amazon SageMaker AI, Amazon Bedrock và các dịch vụ AWS khác cho ML engineering. Ứng viên mục tiêu cũng nên có ít nhất 1 năm kinh nghiệm ở một vai trò liên quan như backend software developer (lập trình viên phần mềm backend), DevOps developer, data engineer (kỹ sư dữ liệu) hoặc data scientist (nhà khoa học dữ liệu). Ứng viên cần có kinh nghiệm với cả ML truyền thống và generative AI (GenAI - AI tạo sinh).

### Kiến thức CNTT tổng quát được khuyến nghị (Recommended general IT knowledge)

Ứng viên mục tiêu nên có các kiến thức CNTT tổng quát sau:

- Hiểu biết về các thuật toán ML phổ biến và các trường hợp sử dụng (use cases) của chúng
- Hiểu biết về năng lực, giới hạn và các use cases phổ biến của FM
- Kiến thức nền tảng về data engineering, bao gồm kiến thức về các định dạng dữ liệu phổ biến, quy trình ingestion (thu nạp) và transformation (chuyển đổi) để làm việc với các ML data pipelines
- Kiến thức về truy vấn (querying) và chuyển đổi dữ liệu
- Kiến thức về các thực hành tốt nhất trong kỹ thuật phần mềm (software engineering best practices) để phát triển mã nguồn dạng mô-đun, có thể tái sử dụng, triển khai và gỡ lỗi (debugging)
- Quen thuộc với việc cấp phát và giám sát tài nguyên ML trên cloud và tại chỗ (on-premises)
- Kinh nghiệm với CI/CD pipelines và infrastructure as code (IaC - hạ tầng dưới dạng mã)

### Kiến thức AWS được khuyến nghị (Recommended AWS knowledge)

Ứng viên mục tiêu nên có các kiến thức AWS sau:

- Kiến thức về các tính năng và thuật toán của SageMaker AI cho cả mô hình ML truyền thống và mô hình GenAI
- Kiến thức về các tính năng và năng lực của Amazon Bedrock
- Kiến thức về các dịch vụ lưu trữ dữ liệu và xử lý dữ liệu của AWS để chuẩn bị dữ liệu cho việc mô hình hóa
- Quen thuộc với việc triển khai ứng dụng và hạ tầng trên AWS
- Kiến thức về các công cụ giám sát để ghi nhật ký (logging) và khắc phục sự cố (troubleshooting) hệ thống ML
- Kiến thức về các dịch vụ AWS phục vụ tự động hóa và điều phối CI/CD pipelines
- Hiểu biết về các thực hành tốt nhất về bảo mật trên AWS đối với quản lý danh tính và truy cập (identity and access management), mã hóa (encryption) và bảo vệ dữ liệu (data protection)

### Các tác vụ công việc nằm ngoài phạm vi đối với ứng viên mục tiêu (Job tasks that are out of scope for the target candidate)

Danh sách dưới đây bao gồm các tác vụ công việc mà ứng viên mục tiêu không được kỳ vọng phải thực hiện được. Danh sách này không mang tính liệt kê đầy đủ (non-exhaustive). Các tác vụ sau nằm ngoài phạm vi kỳ thi:

- Thiết kế và kiến trúc toàn bộ giải pháp AI và ML đầu-cuối (end-to-end)
- Thiết lập các best practices và định hướng chiến lược ML
- Xử lý tích hợp với một loạt đa dạng các dịch vụ hoặc công cụ và công nghệ mới
- Làm việc chuyên sâu trong hai hoặc nhiều lĩnh vực (domains) ML

## Nội dung kỳ thi (Exam content)

### Các dạng câu hỏi (Question types)

Kỳ thi bao gồm một hoặc nhiều dạng câu hỏi sau:

- **Multiple choice (Trắc nghiệm một đáp án):** Có một đáp án đúng và ba đáp án sai (distractors - đáp án nhiễu).
- **Multiple response (Trắc nghiệm nhiều đáp án):** Có hai hoặc nhiều đáp án đúng trong tổng số năm hoặc nhiều lựa chọn trở lên. Bạn phải chọn tất cả các đáp án đúng mới được tính điểm cho câu hỏi đó.

Câu hỏi không trả lời được tính là sai. Không bị trừ điểm khi đoán (no penalty for guessing). Kỳ thi bao gồm **50 câu hỏi** được tính vào điểm số của bạn.

### Nội dung không tính điểm (Unscored content)

Kỳ thi bao gồm **15 câu hỏi không tính điểm (unscored questions)** không ảnh hưởng đến điểm số của bạn. AWS thu thập thông tin về kết quả làm bài ở các câu hỏi này để đánh giá đưa vào sử dụng làm câu hỏi tính điểm trong tương lai. Các câu hỏi không tính điểm không được đánh dấu nhận biết trong bài thi.

### Kết quả kỳ thi (Exam results)

Kỳ thi AWS Certified Machine Learning Engineer - Associate (MLA-C02) có kết quả dạng đạt hoặc không đạt (pass or fail).¹ Kỳ thi được chấm theo tiêu chuẩn tối thiểu do các chuyên gia AWS thiết lập tuân theo các thực hành tốt nhất và hướng dẫn của ngành chứng chỉ.

> **Lưu ý (Note)**
>
> ¹ Không áp dụng cho phiên bản beta của kỳ thi. Bạn có thể tìm thêm thông tin chung về các kỳ thi beta trên [AWS Certification website](https://aws.amazon.com/certification/policies/before-testing/).

Kết quả kỳ thi của bạn được báo cáo dưới dạng scaled score (điểm quy đổi theo thang) từ **100–1,000**. Điểm đạt tối thiểu (minimum passing score) là **720**. Điểm số cho thấy mức độ thể hiện của bạn trên toàn bộ bài thi và liệu bạn có đạt hay không. Các mô hình chấm điểm quy đổi (scaled scoring models) giúp cân bằng điểm số giữa nhiều đề thi khác nhau có thể có độ khó chênh lệch nhẹ.

Báo cáo điểm số (score report) của bạn có thể chứa một bảng phân loại kết quả theo từng phần (section level). Kỳ thi sử dụng **compensatory scoring model** (mô hình chấm điểm bù trừ theo tổng bài, không cần đậu từng domain riêng lẻ), nghĩa là bạn không cần phải đạt điểm đỗ ở từng phần riêng biệt mà chỉ cần đỗ tổng thể toàn bộ bài thi.

Mỗi phần của kỳ thi có một tỷ trọng cụ thể, nên một số phần có nhiều câu hỏi hơn các phần khác. Bảng phân loại chỉ cung cấp thông tin chung làm nổi bật điểm mạnh và điểm yếu của bạn. Hãy thận trọng khi diễn giải các nhận xét ở cấp độ từng phần.

## Đề cương nội dung (Content outline)

Hướng dẫn kỳ thi này bao gồm tỷ trọng (weightings), các lĩnh vực nội dung (content domains), các tác vụ (tasks) và các kỹ năng (skills) cho kỳ thi. Hướng dẫn này không cung cấp danh sách toàn diện mọi nội dung xuất hiện trong kỳ thi.

Kỳ thi có các lĩnh vực nội dung và tỷ trọng sau:

- [Content Domain 1: Data Preparation for ML and AI (28% nội dung tính điểm / 28% of scored content)](https://docs.aws.amazon.com/aws-certification/latest/machine-learning-engineer-associate-02/machine-learning-engineer-associate-02-domain1.html)
- [Content Domain 2: ML Model and Foundation Model (FM) Development (24% nội dung tính điểm / 24% of scored content)](https://docs.aws.amazon.com/aws-certification/latest/machine-learning-engineer-associate-02/machine-learning-engineer-associate-02-domain2.html)
- [Content Domain 3: Deployment and Orchestration of ML and AI Workflows (24% nội dung tính điểm / 24% of scored content)](https://docs.aws.amazon.com/aws-certification/latest/machine-learning-engineer-associate-02/machine-learning-engineer-associate-02-domain3.html)
- [Content Domain 4: Operating, Monitoring, and Securing ML and AI Solutions (24% nội dung tính điểm / 24% of scored content)](https://docs.aws.amazon.com/aws-certification/latest/machine-learning-engineer-associate-02/machine-learning-engineer-associate-02-domain4.html)

## Khảo sát (Survey)

Hướng dẫn kỳ thi này hữu ích như thế nào? Hãy cho chúng tôi biết bằng cách [tham gia khảo sát / taking our survey](https://amazonmr.au1.qualtrics.com/jfe/form/SV_8vLR1a9uG9zu9Po?course_title=MLE-Associate&course_id=MLA-C02&Q_Language=EN).
