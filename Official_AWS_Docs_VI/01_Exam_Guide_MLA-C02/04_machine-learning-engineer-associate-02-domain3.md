# Content Domain 3: Triển khai và điều phối các quy trình ML và AI / Content Domain 3: Deployment and Orchestration of ML and AI Workflows

- **Source URL:** https://docs.aws.amazon.com/aws-certification/latest/machine-learning-engineer-associate-02/machine-learning-engineer-associate-02-domain3.html

---

## Các tác vụ (Tasks)

- **Task 3.1:** Quản lý hạ tầng triển khai cho các loại mô hình ML và AI (Manage deployment infrastructure for ML and AI model types).
- **Task 3.2:** Cấp phát và cấu hình tài nguyên cho khối lượng công việc ML và AI dựa trên kiến trúc và yêu cầu hiện có (Provision and configure resources for ML and AI workloads based on existing architecture and requirements).
- **Task 3.3:** Triển khai điều phối tự động và các pipeline continuous integration and continuous delivery (CI/CD) cho khối lượng công việc MLOps và AI (Implement automated orchestration and continuous integration and continuous delivery (CI/CD) pipelines for MLOps and AI workloads).

## Task 3.1: Quản lý hạ tầng triển khai cho các loại mô hình ML và AI (Manage deployment infrastructure for ML and AI model types)

- **Skill 3.1.1:** Lựa chọn môi trường tính toán (compute environments) và đích triển khai (deployment targets) phù hợp.
- **Skill 3.1.2:** Lựa chọn trình điều phối triển khai (deployment orchestrators) và các chiến lược triển khai đa mô hình (multi-model) hoặc đa container (multi-container).
- **Skill 3.1.3:** Lựa chọn các chiến lược suy luận mô hình (model inference strategies) (ví dụ: xử lý thời gian thực [real-time] và xử lý theo lô [batch processing]).
- **Skill 3.1.4:** Đánh giá và lựa chọn các tùy chọn triển khai foundation model (FM) phù hợp.
- **Skill 3.1.5:** Triển khai các mô hình được xây dựng bên ngoài AWS vào môi trường AWS (ví dụ: Amazon SageMaker AI, Amazon Bedrock Custom Model Import).
- **Skill 3.1.6:** Triển khai và cấu hình các agents cho các tác vụ cụ thể, tích hợp với các dịch vụ và công cụ khác, cùng các giao thức giao tiếp tác tử (agent communication protocols).
- **Skill 3.1.7:** Cấu hình triển khai FM, lưu trữ/phục vụ mô hình (model hosting) và phân bổ tài nguyên (resource allocation).
- **Skill 3.1.8:** Áp dụng các cấu hình hệ thống Retrieval Augmented Generation (RAG) (ví dụ: chiến lược truy xuất [retrieval strategies], xếp hạng lại [reranking]).

## Task 3.2: Cấp phát và cấu hình tài nguyên cho khối lượng công việc ML và AI dựa trên kiến trúc và yêu cầu hiện có (Provision and configure resources for ML and AI workloads based on existing architecture and requirements)

- **Skill 3.2.1:** Tối ưu hóa việc cấp phát tài nguyên giữa tài nguyên theo nhu cầu (on-demand) và tài nguyên cấp phát trước (provisioned resources) để đạt hiệu năng và hiệu quả chi phí.
- **Skill 3.2.2:** Tự động hóa việc cấp phát tài nguyên tính toán với khả năng giao tiếp tích hợp giữa các stack và các dịch vụ điều phối (orchestration services).
- **Skill 3.2.3:** Xây dựng và duy trì các container cho khối lượng công việc (workloads) ML và AI.
- **Skill 3.2.4:** Cấu hình các endpoint của SageMaker AI bên trong môi trường mạng VPC.
- **Skill 3.2.5:** Triển khai và vận hành mô hình theo chương trình (programmatically) (ví dụ: sử dụng SageMaker AI SDK for Python, AWS CLI, Boto3).
- **Skill 3.2.6:** Lựa chọn các chỉ số (metrics) cụ thể cho việc triển khai auto scaling (tự động co giãn quy mô).
- **Skill 3.2.7:** Tạo và quản lý các cơ sở tri thức Amazon Bedrock (Amazon Bedrock knowledge bases) với cấu hình vector database, lập chỉ mục tài liệu (document indexing) và tối ưu hóa truy xuất (retrieval optimization).
- **Skill 3.2.8:** Triển khai các pipeline truy xuất (retrieval pipelines) để đáp ứng nhu cầu nghiệp vụ.
- **Skill 3.2.9:** Triển khai các hệ thống quản lý trạng thái tác tử (agent state management systems).
- **Skill 3.2.10:** Triển khai mở rộng tài nguyên chuyên biệt cho AI (AI-specific resource scaling) đối với các workload sử dụng GPU.
- **Skill 3.2.11:** Triển khai hạ tầng cho quy trình tác tử tự chủ (agentic workflow infrastructure).

## Task 3.3: Triển khai điều phối tự động và các pipeline continuous integration and continuous delivery (CI/CD) cho khối lượng công việc MLOps và AI (Implement automated orchestration and continuous integration and continuous delivery (CI/CD) pipelines for MLOps and AI workloads)

- **Skill 3.3.1:** Triển khai các chiến lược triển khai tự động (automated deployment strategies) và các hành động hoàn tác (rollback actions).
- **Skill 3.3.2:** Cấu hình và khắc phục sự cố (troubleshoot) cho AWS CodeBuild, AWS CodeCommit, AWS CodeDeploy, AWS CodePipeline và AWS CodeConnections.
- **Skill 3.3.3:** Cấu hình các tác vụ huấn luyện (training jobs) và suy luận (inference jobs).
- **Skill 3.3.4:** Cấu hình các chiến lược kiểm thử tự động (automated testing strategies) trong các CI/CD pipelines cho workload ML truyền thống và AI.
- **Skill 3.3.5:** Xây dựng và tích hợp các cơ chế để huấn luyện lại mô hình (re-train models).
- **Skill 3.3.6:** Quản lý phiên bản mô hình (model versions) nhằm đảm bảo khả năng lặp lại (repeatability) và kiểm toán (audits) (ví dụ: SageMaker Model Registry, MLflow trên SageMaker AI).
- **Skill 3.3.7:** Quản lý prompts (ví dụ: Amazon Bedrock Prompt Management).
- **Skill 3.3.8:** Triển khai các pipeline triển khai agent tự động (automated agent deployment pipelines) và quản lý phiên bản agent (agent version management).
- **Skill 3.3.9:** Triển khai các khung kiểm thử mô hình AI (AI model testing frameworks), bao gồm kiểm thử prompt (prompt testing).
- **Skill 3.3.10:** Cấu hình tự động hóa triển khai FM với việc quản lý phiên bản mô hình đã tinh chỉnh (fine-tuned model versioning).
- **Skill 3.3.11:** Cấu hình điều phối pipeline chuyên biệt cho AI phục vụ cập nhật hệ thống RAG và các chu kỳ làm mới knowledge base (knowledge base refresh cycles).
