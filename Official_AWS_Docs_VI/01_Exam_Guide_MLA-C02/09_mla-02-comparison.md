# So sánh giữa MLA-C01 và MLA-C02 / Comparison of MLA-C01 and MLA-C02

- **Source URL:** https://docs.aws.amazon.com/aws-certification/latest/machine-learning-engineer-associate-02/mla-02-comparison.html

---

## So sánh song song (Side-by-side comparison)

Bảng sau đây cho thấy các lĩnh vực (domains) và tỷ lệ phần trăm số câu hỏi tính điểm trong mỗi lĩnh vực của kỳ thi **MLA-C01** (áp dụng đến hết ngày 28/09/2026) và kỳ thi **MLA-C02** (bắt đầu áp dụng từ ngày 29/09/2026).

| MLA-C01 Domain | MLA-C02 Content Domain |
| --- | --- |
| Domain 1: Data Preparation for Machine Learning (ML) (28%) — *Chuẩn bị dữ liệu cho Học máy (ML)* | Content Domain 1: Data Preparation for ML and AI (28% of scored content) — *Chuẩn bị dữ liệu cho ML và AI (28% nội dung tính điểm)* |
| Domain 2: ML Model Development (26%) — *Phát triển mô hình ML* | Content Domain 2: ML Model and Foundation Model (FM) Development (24% of scored content) — *Phát triển mô hình ML và Foundation Model (FM) (24% nội dung tính điểm)* |
| Domain 3: Deployment and Orchestration of ML Workflows (22%) — *Triển khai và điều phối các quy trình ML* | Content Domain 3: Deployment and Orchestration of ML and AI Workflows (24% of scored content) — *Triển khai và điều phối các quy trình ML và AI (24% nội dung tính điểm)* |
| Domain 4: ML Solution Monitoring, Maintenance, and Security (24%) — *Giám sát, bảo trì và bảo mật giải pháp ML* | Content Domain 4: Operating, Monitoring, and Securing ML and AI Solutions (24% of scored content) — *Vận hành, giám sát và bảo mật các giải pháp ML và AI (24% nội dung tính điểm)* |

## Các nội dung được bổ sung cho MLA-C02 (Additions of content for MLA-C02)

Trong **Task 1.1**, các nội dung sau đã được bổ sung:

- **1.1.7** Cấu hình cơ sở dữ liệu vector có khả năng mở rộng (scalable vector databases) cho các ứng dụng AI (ví dụ: OpenSearch Service, Amazon RDS with pgvector, Amazon S3) dựa trên các thông số kỹ thuật (specifications).
- **1.1.8** Thu nạp và lưu trữ các loại dữ liệu đa dạng (ví dụ: văn bản, hình ảnh, âm thanh) cho các ứng dụng AI và ML.

Trong **Task 1.2**, các nội dung sau đã được bổ sung:

- **1.2.5** Cấu hình và sử dụng các embedding models (mô hình nhúng) để chuyển đổi dữ liệu văn bản và hình ảnh thành biểu diễn số học (numerical representations).
- **1.2.6** Áp dụng các kỹ thuật tiền xử lý văn bản nâng cao (ví dụ: tokenization [tách token], domain-specific augmentation [tăng cường dữ liệu theo miền chuyên biệt]).
- **1.2.7** Chuẩn bị tài liệu cho các ứng dụng Retrieval Augmented Generation (RAG) (ví dụ: chunking strategies [chiến lược chia đoạn], metadata extraction [trích xuất siêu dữ liệu]).
- **1.2.8** Che dấu (mask), biên tập ẩn (redact) và ẩn danh hóa (anonymize) dữ liệu.
- **1.2.9** Chuẩn bị dữ liệu cho FM fine-tuning (tinh chỉnh mô hình nền tảng), continuous pre-training (huấn luyện tiền kỳ liên tục) và model distillation (chưng cất mô hình).

Trong **Task 1.3**, các nội dung sau đã được bổ sung:

- **1.3.4** Tối ưu hóa phân phối dữ liệu đa phương thức (multimodal data distributions) bằng cách áp dụng các thước đo thiên lệch (bias metrics) trên tài nguyên số, văn bản và hình ảnh.
- **1.3.6** Kiểm định tính toàn vẹn của dữ liệu huấn luyện AI (ví dụ: prompt-response pair validation [kiểm tra tính hợp lệ cặp prompt-câu trả lời], content safety screening [sàng lọc an toàn nội dung]).
- **1.3.7** Làm sạch dữ liệu (ví dụ: phát hiện giá trị ngoại lai [detecting outliers], điền khuyết dữ liệu thiếu [imputing missing data], khử trùng lặp [deduplication]).

Trong **Task 2.1**, các nội dung sau đã được bổ sung:

- **2.1.1** Đánh giá và lựa chọn các FMs phù hợp từ Amazon Bedrock dựa trên yêu cầu tác vụ và tiêu chí hiệu năng.
- **2.1.2** Xác định các chiến lược fine-tuning cho các FMs đã được tiền huấn luyện (pre-trained FMs) để đáp ứng nhu cầu nghiệp vụ.
- **2.1.4** Đánh giá sự đánh đổi (tradeoffs) giữa giải pháp tự xây dựng (custom solutions), dịch vụ được quản lý (managed services), pre-trained models và FMs để đáp ứng nhu cầu nghiệp vụ.
- **2.1.5** Lựa chọn các mẫu kiến trúc Retrieval Augmented Generation (RAG) dựa trên yêu cầu của use case.
- **2.1.7** Đánh giá sự đánh đổi giữa hiệu năng mô hình AI, độ trễ (latency) và chi phí.

Trong **Task 2.2**, các nội dung sau đã được bổ sung:

- **2.2.8** Áp dụng các kỹ thuật tùy biến (customization techniques) cho giải pháp AI (ví dụ: task-specific prompt engineering, fine-tuning).
- **2.2.9** Tối ưu hóa các thành phần truy xuất (retrieval components) và embedding models.

Trong **Task 2.3**, các nội dung sau đã được bổ sung:

- **2.3.7** Triển khai các khung đánh giá có con người tham gia (integrated human evaluation frameworks) (ví dụ: quy trình human-in-the-loop, đánh giá chất lượng sinh văn bản).
- **2.3.8** Áp dụng các thước đo đánh giá xử lý ngôn ngữ tự nhiên (NLP evaluation metrics) (ví dụ: bilingual evaluation understudy [BLEU], Recall-Oriented Understudy for Gisting Evaluation [ROUGE], BERTScore, semantic similarity [độ tương đồng ngữ nghĩa]).
- **2.3.9** Thực hiện đánh giá AI (ví dụ: đánh giá đầu ra mô hình, kiểm định chất lượng nội dung, phát hiện thiên lệch [bias detection], các khung đánh giá LLM-as-a-judge).
- **2.3.10** Cấu hình giám sát hệ thống RAG, bao gồm đánh giá độ chính xác truy xuất (retrieval accuracy assessment).

Trong **Task 3.1**, các nội dung sau đã được bổ sung:

- **3.1.4** Đánh giá và lựa chọn các tùy chọn triển khai foundation model (FM) phù hợp.
- **3.1.5** Triển khai các mô hình được xây dựng bên ngoài AWS vào môi trường AWS (ví dụ: Amazon SageMaker AI, Amazon Bedrock Custom Model Import).
- **3.1.6** Triển khai và cấu hình các agents cho các tác vụ cụ thể, tích hợp với các dịch vụ và công cụ khác, cùng các giao thức giao tiếp tác tử (agent communication protocols).
- **3.1.7** Cấu hình triển khai FM, lưu trữ/phục vụ mô hình (model hosting) và phân bổ tài nguyên (resource allocation).
- **3.1.8** Áp dụng các cấu hình hệ thống Retrieval Augmented Generation (RAG) (ví dụ: chiến lược truy xuất [retrieval strategies], xếp hạng lại [reranking]).

Trong **Task 3.2**, các nội dung sau đã được bổ sung:

- **3.2.7** Tạo và quản lý các cơ sở tri thức Amazon Bedrock (Amazon Bedrock knowledge bases) với cấu hình vector database, lập chỉ mục tài liệu (document indexing) và tối ưu hóa truy xuất (retrieval optimization).
- **3.2.8** Triển khai các pipeline truy xuất (retrieval pipelines) để đáp ứng nhu cầu nghiệp vụ.
- **3.2.9** Triển khai các hệ thống quản lý trạng thái tác tử (agent state management systems).
- **3.2.10** Triển khai mở rộng tài nguyên chuyên biệt cho AI (AI-specific resource scaling) đối với các workload sử dụng GPU.
- **3.2.11** Triển khai hạ tầng cho quy trình tác tử tự chủ (agentic workflow infrastructure).

Trong **Task 3.3**, các nội dung sau đã được bổ sung:

- **3.3.7** Quản lý prompts (ví dụ: Amazon Bedrock Prompt Management).
- **3.3.8** Triển khai các pipeline triển khai agent tự động (automated agent deployment pipelines) và quản lý phiên bản agent (agent version management).
- **3.3.9** Triển khai các khung kiểm thử mô hình AI (AI model testing frameworks), bao gồm kiểm thử prompt (prompt testing).
- **3.3.10** Cấu hình tự động hóa triển khai FM với việc quản lý phiên bản mô hình đã tinh chỉnh (fine-tuned model versioning).
- **3.3.11** Cấu hình điều phối pipeline chuyên biệt cho AI phục vụ cập nhật hệ thống RAG và các chu kỳ làm mới knowledge base (knowledge base refresh cycles).

Trong **Task 4.1**, các nội dung sau đã được bổ sung:

- **4.1.5** Giám sát và tự động hóa việc quản lý hiệu năng và điều phối của agent (ví dụ: phát hiện lỗi điều phối [coordination failure detection], luồng phản hồi bị cắt cụt [truncated streaming], lỗi công cụ [tool failures]).
- **4.1.6** Cấu hình giám sát hiệu năng chuyên biệt cho AI đối với các foundation models (FMs), chẳng hạn như Amazon Bedrock evaluations.

Trong **Task 4.2**, các nội dung sau đã được bổ sung:

- **4.2.7** Đánh giá tác động chi phí (cost implications) của việc sử dụng FMs cho suy luận (inference) trên production.
- **4.2.8** Giám sát các mẫu tiêu thụ tài nguyên của agent (agent resource consumption patterns).
- **4.2.9** Quản lý chi phí suy luận FM thông qua tối ưu hóa mức sử dụng (usage optimization).
- **4.2.10** Giám sát các mẫu chi phí chuyên biệt cho AI (ví dụ: tối ưu hóa sử dụng token [token usage optimization], chi phí tính toán embedding [embedding computation costs], tối ưu hóa lưu trữ vector database [vector database storage optimization]).

Trong **Task 4.3**, các nội dung sau đã được bổ sung:

- **4.3.1** Bảo mật các CI/CD pipelines bằng cách kiểm tra lỗ hổng mã nguồn và image (code and image vulnerabilities) (ví dụ: sử dụng Amazon CodeGuru, Amazon Inspector).
- **4.3.8** Lựa chọn loại thông tin xác thực (credential type) phù hợp để truy cập FMs (ví dụ: Amazon Bedrock API keys, IAM credentials).
- **4.3.9** Triển khai các biện pháp bảo vệ (safeguards) và bảo vệ dữ liệu nhạy cảm (sensitive data protection) để đáp ứng yêu cầu ứng dụng và các chính sách AI có trách nhiệm (responsible AI policies) (ví dụ: sử dụng Amazon Bedrock Guardrails).

## Các nội dung bị lược bỏ trong MLA-C02 (Deletions of content for MLA-C02)

Trong **Task 1.3**, nội dung sau đã bị lược bỏ:

- Cấu hình dữ liệu để nạp vào tài nguyên huấn luyện mô hình (ví dụ: Amazon EFS, Amazon FSx) — *(Configuring data to load into the model training resource (for example, Amazon EFS, Amazon FSx))*

Trong **Task 2.2**, các nội dung sau đã bị lược bỏ:

- Sử dụng các tập dữ liệu tùy chỉnh để tinh chỉnh mô hình tiền huấn luyện (ví dụ: Amazon Bedrock, SageMaker JumpStart) — *(Using custom datasets to fine-tune pre-trained models (for example, Amazon Bedrock, SageMaker JumpStart))*
- Giảm kích thước mô hình (ví dụ: bằng cách thay đổi kiểu dữ liệu, cắt tỉa [pruning], cập nhật chọn lọc đặc trưng [updating feature selection], nén [compression]) — *(Reducing model size (for example, by altering data types, pruning, updating feature selection, compression))*

Trong **Task 3.1**, nội dung sau đã bị lược bỏ:

- Các phương pháp tối ưu hóa mô hình trên thiết bị biên (edge devices) (ví dụ: SageMaker Neo) — *(Methods to optimize models on edge devices (for example, SageMaker Neo))*

Trong **Task 3.2**, nội dung sau đã bị lược bỏ:

- Mang container của riêng bạn (Bring your own container [BYOC]) với SageMaker — *(Bring your own container (BYOC) with SageMaker)*

Trong **Task 4.2**, các nội dung sau đã bị lược bỏ:

- Giám sát hạ tầng (ví dụ: bằng cách sử dụng Amazon EventBridge events) — *(Monitoring infrastructure (for example, by using Amazon EventBridge events))*
- Khắc phục sự cố về dung lượng/công suất liên quan đến chi phí và hiệu năng (ví dụ: provisioned concurrency, service quotas, auto scaling) — *(Troubleshooting capacity concerns that involve cost and performance (for example, provisioned concurrency, service quotas, auto scaling))*

## Các nội dung được phân loại lại cho MLA-C02 (Recategorizations of content for MLA-C02)

Các đợt tái tổ chức nội dung sau đây đã diễn ra trong quá trình chuyển đổi từ **MLA-C01** sang **MLA-C02**:

Các phát biểu tác vụ (task statements) sau đã được phân loại lại:

- **MLA-C01 Task Statement 1.1** được ánh xạ sang tác vụ sau trong MLA-C02:
  - **1.1** Thu thập và lưu trữ dữ liệu *(Collect and store data)*.
- **MLA-C01 Task Statement 1.2** được ánh xạ sang tác vụ sau trong MLA-C02:
  - **1.2** Thực hiện chuyển đổi dữ liệu, kỹ thuật đặc trưng và tiền xử lý *(Perform data transformation, feature engineering, and pre-processing)*.
- **MLA-C01 Task Statement 1.3** được ánh xạ sang tác vụ sau trong MLA-C02:
  - **1.3** Kiểm định chất lượng dữ liệu và quản lý thiên lệch *(Validate data quality and manage bias)*.
- **MLA-C01 Task Statement 2.1** được ánh xạ sang tác vụ sau trong MLA-C02:
  - **2.1** Lựa chọn phương pháp mô hình hóa phù hợp cho các giải pháp ML và AI *(Choose appropriate modeling approaches for ML and AI solutions)*.
- **MLA-C01 Task Statement 2.2** được ánh xạ sang tác vụ sau trong MLA-C02:
  - **2.2** Huấn luyện, tinh chỉnh và tùy biến mô hình cho các giải pháp ML và AI *(Train, fine-tune, and customize models for ML and AI solutions)*.
- **MLA-C01 Task Statement 2.3** được ánh xạ sang tác vụ sau trong MLA-C02:
  - **2.3** Phân tích và đánh giá hiệu năng của các hệ thống ML và AI *(Analyze and evaluate the performance of ML and AI systems)*.
- **MLA-C01 Task Statement 3.1** được ánh xạ sang tác vụ sau trong MLA-C02:
  - **3.1** Quản lý hạ tầng triển khai cho các loại mô hình ML và AI *(Manage deployment infrastructure for ML and AI model types)*.
- **MLA-C01 Task Statement 3.2** được ánh xạ sang tác vụ sau trong MLA-C02:
  - **3.2** Cấp phát và cấu hình tài nguyên cho khối lượng công việc ML và AI dựa trên kiến trúc và yêu cầu hiện có *(Provision and configure resources for ML and AI workloads based on existing architecture and requirements)*.
- **MLA-C01 Task Statement 3.3** được ánh xạ sang tác vụ sau trong MLA-C02:
  - **3.3** Triển khai điều phối tự động và các pipeline continuous integration and continuous delivery (CI/CD) cho khối lượng công việc MLOps và AI *(Implement automated orchestration and continuous integration and continuous delivery (CI/CD) pipelines for MLOps and AI workloads)*.
- **MLA-C01 Task Statement 4.1** được ánh xạ sang tác vụ sau trong MLA-C02:
  - **4.1** Giám sát quá trình suy luận và hiệu năng của mô hình ML và AI *(Monitor ML and AI model inference and performance)*.
- **MLA-C01 Task Statement 4.2** được ánh xạ sang tác vụ sau trong MLA-C02:
  - **4.2** Tối ưu hóa và quản lý chi phí cũng như hiệu năng hạ tầng ML và AI *(Optimize and manage ML and AI infrastructure costs and performance)*.
- **MLA-C01 Task Statement 4.3** được ánh xạ sang tác vụ sau trong MLA-C02:
  - **4.3** Bảo mật các khối lượng công việc và model endpoints của ML và AI *(Secure ML and AI workloads and model endpoints)*.
