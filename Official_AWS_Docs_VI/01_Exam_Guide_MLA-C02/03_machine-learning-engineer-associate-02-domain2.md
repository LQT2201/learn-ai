# Content Domain 2: Phát triển mô hình ML và Foundation Model (FM) / Content Domain 2: ML Model and Foundation Model (FM) Development

- **Source URL:** https://docs.aws.amazon.com/aws-certification/latest/machine-learning-engineer-associate-02/machine-learning-engineer-associate-02-domain2.html

---

## Các tác vụ (Tasks)

- **Task 2.1:** Lựa chọn phương pháp mô hình hóa phù hợp cho các giải pháp ML và AI (Choose appropriate modeling approaches for ML and AI solutions).
- **Task 2.2:** Huấn luyện, tinh chỉnh và tùy biến mô hình cho các giải pháp ML và AI (Train, fine-tune, and customize models for ML and AI solutions).
- **Task 2.3:** Phân tích và đánh giá hiệu năng của các hệ thống ML và AI (Analyze and evaluate the performance of ML and AI systems).

## Task 2.1: Lựa chọn phương pháp mô hình hóa phù hợp cho các giải pháp ML và AI (Choose appropriate modeling approaches for ML and AI solutions)

- **Skill 2.1.1:** Đánh giá và lựa chọn các FMs phù hợp từ Amazon Bedrock dựa trên yêu cầu tác vụ và tiêu chí hiệu năng (performance criteria).
- **Skill 2.1.2:** Xác định các chiến lược fine-tuning cho các FMs đã được tiền huấn luyện (pre-trained FMs) để đáp ứng nhu cầu nghiệp vụ.
- **Skill 2.1.3:** So sánh và lựa chọn các mô hình ML, mô hình generative AI (GenAI), thuật toán và mẫu giải pháp (solution templates) phù hợp để đáp ứng nhu cầu nghiệp vụ (ví dụ: interpretability [khả năng diễn giải], domain-specific performance [hiệu năng theo miền], latency [độ trễ]).
- **Skill 2.1.4:** Đánh giá sự đánh đổi (tradeoffs) giữa giải pháp tự xây dựng (custom solutions), dịch vụ được quản lý (managed services), pre-trained models và FMs để đáp ứng nhu cầu nghiệp vụ.
- **Skill 2.1.5:** Lựa chọn các mẫu kiến trúc Retrieval Augmented Generation (RAG) dựa trên yêu cầu của use case.
- **Skill 2.1.6:** Đánh giá sự đánh đổi giữa hiệu năng mô hình ML, thời gian huấn luyện (training time) và chi phí.
- **Skill 2.1.7:** Đánh giá sự đánh đổi giữa hiệu năng mô hình AI, độ trễ (latency) và chi phí.
- **Skill 2.1.8:** Áp dụng các dịch vụ AWS AI để giải quyết các bài toán nghiệp vụ cụ thể (ví dụ: Amazon Textract, Amazon Rekognition, Amazon Comprehend, Amazon Transcribe).

## Task 2.2: Huấn luyện, tinh chỉnh và tùy biến mô hình cho các giải pháp ML và AI (Train, fine-tune, and customize models for ML and AI solutions)

- **Skill 2.2.1:** Áp dụng các thuật toán tích hợp sẵn của Amazon SageMaker AI (built-in algorithms) và các thư viện ML phổ biến.
- **Skill 2.2.2:** Cấu hình SageMaker AI script mode với các framework được hỗ trợ để đạt sự đơn giản và hiệu năng.
- **Skill 2.2.3:** Triển khai tối ưu hóa siêu tham số (hyperparameter optimization) (ví dụ: SageMaker AI automatic model tuning [AMT]).
- **Skill 2.2.4:** Áp dụng các kỹ thuật giảm thời gian huấn luyện (ví dụ: early stopping [dừng sớm], distributed training [huấn luyện phân tán]).
- **Skill 2.2.5:** Phòng tránh hiện tượng overfitting (quá khớp), underfitting (dưới khớp) và catastrophic forgetting (quên thảm khốc khi học thêm tri thức mới) ở mô hình.
- **Skill 2.2.6:** Kết hợp nhiều mô hình ML (ensemble / combining multiple ML models) để cải thiện hiệu năng hoặc giảm chi phí.
- **Skill 2.2.7:** Điều chỉnh các siêu tham số cơ bản (fundamental hyperparameters) (ví dụ: epoch, steps, batch size).
- **Skill 2.2.8:** Áp dụng các kỹ thuật tùy biến (customization techniques) cho giải pháp AI (ví dụ: task-specific prompt engineering [kỹ thuật thiết kế prompt theo tác vụ cụ thể], fine-tuning [tinh chỉnh]).
- **Skill 2.2.9:** Tối ưu hóa các thành phần truy xuất (retrieval components) và embedding models.

## Task 2.3: Phân tích và đánh giá hiệu năng của các hệ thống ML và AI (Analyze and evaluate the performance of ML and AI systems)

- **Skill 2.3.1:** Thực hiện các thử nghiệm có khả năng tái lập (reproducible experiments) (ví dụ: sử dụng MLflow trên SageMaker AI, Amazon Bedrock evaluations, Amazon Bedrock Prompt Management).
- **Skill 2.3.2:** Tạo đường cơ sở hiệu năng mô hình (model performance baselines) và triển khai phát hiện trôi dữ liệu/mô hình (drift detection).
- **Skill 2.3.3:** So sánh hiệu năng của các biến thể thử nghiệm ngầm (shadow variants) so với các biến thể chính thức trên production (production variants).
- **Skill 2.3.4:** Giải thích đầu ra của mô hình (explain model outputs).
- **Skill 2.3.5:** Gỡ lỗi các vấn đề về hội tụ của mô hình (model convergence issues).
- **Skill 2.3.6:** Áp dụng các kỹ thuật đánh giá mô hình toàn diện cho cả mô hình ML truyền thống và mô hình GenAI.
- **Skill 2.3.7:** Triển khai các khung đánh giá có con người tham gia (integrated human evaluation frameworks) (ví dụ: quy trình human-in-the-loop, đánh giá chất lượng sinh văn bản [text generation quality assessment]).
- **Skill 2.3.8:** Áp dụng các thước đo đánh giá xử lý ngôn ngữ tự nhiên (NLP evaluation metrics) (ví dụ: bilingual evaluation understudy [BLEU], Recall-Oriented Understudy for Gisting Evaluation [ROUGE], BERTScore, semantic similarity [độ tương đồng ngữ nghĩa]).
- **Skill 2.3.9:** Thực hiện đánh giá AI (AI evaluation) (ví dụ: đánh giá đầu ra mô hình, kiểm định chất lượng nội dung, phát hiện thiên lệch [bias detection], các khung đánh giá LLM-as-a-judge [dùng LLM làm giám khảo chấm điểm]).
- **Skill 2.3.10:** Cấu hình giám sát hệ thống RAG, bao gồm đánh giá độ chính xác truy xuất (retrieval accuracy assessment).
