# Domain 2: Phát triển Mô hình ML và Foundation Model (FM) (24%)

**Kỳ thi:** AWS Certified Machine Learning Engineer – Associate (`MLA-C02`)  
**Trọng số Domain:** 24% nội dung tính điểm  
**Nguồn tham chiếu:** Toàn bộ thông số, tham số (parameters), kiến trúc, giới hạn và bảng so sánh dưới đây được đối chiếu trực tiếp từ hai bộ slide khóa học (`PDF1` và `PDF2`).

---

## Tổng quan Domain & Các thay đổi trọng tâm trong `MLA-C02`

Domain 2 bao quát việc lựa chọn phương pháp mô hình hóa phù hợp (Managed AI Services, thuật toán built-in/custom trên SageMaker, hoặc Foundation Models), huấn luyện/fine-tuning/tùy chỉnh mô hình ở quy mô lớn, và đánh giá cả hệ thống ML truyền thống lẫn Generative AI (PDF1 p.258–640; PDF2 p.41–87).

### Các điểm mới trọng tâm của `MLA-C02` được nhấn mạnh trong Slide
- **`[NEW MLA-C02]` Generative AI & Foundation Models (FMs):** Tập trung mạnh vào cơ chế Transformer Self-Attention (tự chú ý), các tham số kiểm soát giải mã LLM (`temperature`, `top_p`, `top_k`), các Amazon Bedrock API (`bedrock`, `bedrock-runtime`, `bedrock-agent`, `bedrock-agent-runtime`), Prompt Engineering & Bedrock Prompt Management, Fine-Tuning vs. Continued Pre-Training vs. LoRA vs. Model Distillation, và hiện tượng Catastrophic Forgetting (quên kiến thức nền) (PDF1 p.522–559, p.590–595).
- **`[NEW MLA-C02]` Định tuyến FM tối ưu chi phí & Đánh giá (Evaluation):** Intelligent Prompt Routing / định tuyến động theo độ phức tạp truy vấn, đo lường tỷ lệ price:performance (hiệu năng trên chi phí), các chỉ số ROUGE/BLEU/BERTScore, LLM-as-a-Judge, các job đánh giá RAG, và Bedrock Model Evaluations (PDF1 p.626–640).
- **Cập nhật vòng đời công cụ (Tooling Lifecycle):**
  - **SageMaker Debugger** đang ở trạng thái **maintenance mode (chế độ bảo trì)**; việc gỡ lỗi hội tụ (convergence troubleshooting) và observability (khả năng quan sát hệ thống) hiện tập trung vào **SageMaker AI with MLflow** (theo dõi thí nghiệm/nguồn gốc mô hình — experiment tracking/lineage), **TensorBoard on SageMaker AI** (đồ thị loss, gradient, weights), và **Amazon CloudWatch** (chỉ số CPU/GPU/memory/disk) (PDF1 p.502–503, p.506–507).
  - **SageMaker Training Compiler** **không còn được bảo trì** (no longer maintained) (PDF1 p.509).
  - **Amazon Quick** (bao gồm **Quick Sight**, **Quick Index**, **Quick Flows**, **Quick Automate**, **Quick Research**) là thế hệ kế nhiệm của Amazon Q Business và QuickSight (PDF1 p.279–284).
  - **S3 Fast File Mode** về cơ bản đã thay thế **Pipe Mode** cũ (PDF1 p.297).

---

## Task Statement 2.1: Choose Appropriate Modeling Approaches (Lựa chọn phương pháp mô hình hóa phù hợp)

### 1. AWS Managed AI Services (Managed AI vs. Custom ML)

Sử dụng **AWS Managed AI Services** khi một serverless API đã được huấn luyện sẵn (pre-trained) đáp ứng tốt bài toán mà không cần tự thiết kế kiến trúc mô hình hay xây dựng training pipeline từ đầu (PDF1 p.259):
- **Lợi ích chính:** Dịch vụ ML huấn luyện sẵn; tích hợp sẵn khả năng phản hồi nhanh, tính sẵn sàng cao (availability), dự phòng (redundancy) trên nhiều AZ và Region; phần cứng CPU/GPU chuyên dụng bên dưới giúp tối ưu chi phí; **token-based pricing** (trả phí theo mức sử dụng) hoặc **provisioned throughput** (băng thông cấp sẵn cho tải ổn định, tiết kiệm chi phí, hiệu năng dự đoán được) (PDF1 p.259).
- Chọn **Custom ML (SageMaker AI)** hoặc **Bedrock Custom Models** khi cần thuật toán tùy biến, mô hình hóa dữ liệu bảng chuyên sâu, bài toán Computer Vision (thị giác máy tính) mức pixel hoặc đặc thù miền vượt ngoài khả năng của managed API, hoặc cần kiểm soát hoàn toàn quá trình training/hyperparameters/data pipelines (PDF1 p.289, p.295; PDF2 p.58, p.64).

| Managed AI Service | Mục đích & Tính năng cốt lõi | Tùy chọn tùy chỉnh (Customization) | Chi tiết trọng tâm cho bài thi |
| :--- | :--- | :--- | :--- |
| **Amazon Comprehend** | Serverless NLP: phát hiện ngôn ngữ, key phrases, NER (người, địa điểm, tổ chức, ngày tháng), sentiment (cảm xúc), tokenization/POS, gom nhóm chủ đề (topic grouping) (PDF1 p.260, p.262). | **Custom Classification** (sync real-time hoặc async batch; hỗ trợ text, PDF, Word, hình ảnh) & **Custom Entity Recognition** (nhận diện thuật ngữ doanh nghiệp như số hợp đồng bảo hiểm) (PDF1 p.261, p.263). | Tích hợp sẵn model versioning; hỗ trợ sao chép custom model xuyên tài khoản (cross-account) trong **cùng Region** thông qua IAM policy + ARN, Region, và tùy chọn KMS key (PDF1 p.264). |
| **Amazon Translate** | Dịch ngôn ngữ tự nhiên, chính xác; bản địa hóa website/ứng dụng và dịch khối lượng văn bản lớn (PDF1 p.265). | — | Chọn khi cần dịch văn bản dạng managed thay vì tự huấn luyện Seq2Seq (PDF1 p.265). |
| **Amazon Transcribe** | Automatic Speech Recognition (ASR) chuyển giọng nói thành văn bản; **PII Redaction** (ẩn thông tin nhạy cảm cá nhân); Automatic Language Identification; **Toxicity Detection** (phát hiện nội dung độc hại qua âm sắc/cao độ giọng nói + ngữ cảnh văn bản: harassment, hate speech, threat, abuse, profanity, insult, graphic) (PDF1 p.266–267). | **Custom Vocabularies** (từ vựng, tên thương hiệu, từ viết tắt, gợi ý phát âm) + **Custom Language Models** (kho văn bản chuyên ngành để hiểu ngữ cảnh) (PDF1 p.268). | Sử dụng **cả hai** Custom Vocabularies và Custom Language Models để đạt độ chính xác nhận dạng giọng nói chuyên ngành cao nhất (PDF1 p.268). |
| **Amazon Polly** | Deep-learning text-to-speech (TTS) tạo giọng đọc tự nhiên cho ứng dụng giao tiếp (PDF1 p.269). | **Lexicons** (vd: đọc `AWS` thành "Amazon Web Services"), **SSML** (`<break>`, điều chỉnh phát âm), **Speech marks** (mốc bắt đầu/kết thúc từ/câu để đồng bộ khẩu hình lip-sync hoặc tô sáng chữ) (PDF1 p.270). | Các voice engine: generative, long-form, neural, standard (PDF1 p.270). |
| **Amazon Rekognition** | Phân tích ảnh & video bằng ML: gắn nhãn (labeling), kiểm duyệt nội dung (content moderation), phát hiện văn bản, phát hiện/phân tích khuôn mặt (giới tính, độ tuổi, cảm xúc), tìm kiếm/xác minh khuôn mặt, nhận diện người nổi tiếng, theo dõi quỹ đạo (pathing) (PDF1 p.271). | **Custom Labels** (nhận diện logo/sản phẩm trên kệ hàng; chỉ cần **vài trăm ảnh hoặc ít hơn** lưu trên S3) & **Custom Moderation Adaptors** (PDF1 p.272–273). | Content Moderation (`DetectModerationLabels` API) giúp giảm khối lượng kiểm duyệt thủ công xuống còn **1–5%** tổng nội dung (PDF1 p.273–274). |
| **Amazon Lex** | Chatbot giọng nói và văn bản đa ngôn ngữ (PDF1 p.275). | Tích hợp với AWS Lambda, Connect, Comprehend (PDF1 p.275). | Hiểu **intent** (ý định) của người dùng để gọi Lambda xử lý (fulfillment) và tự động hỏi lại nếu thiếu **slots** (tham số đầu vào) (PDF1 p.275). |
| **Amazon Textract** | Trích xuất văn bản, chữ viết tay, **biểu mẫu (forms) và bảng (tables)** từ tài liệu scan (PDF, ảnh) (PDF1 p.278). | — | Use case điển hình: hóa đơn, báo cáo tài chính, hồ sơ y tế, yêu cầu bồi thường bảo hiểm, tờ khai thuế, giấy tờ tùy thân/hộ chiếu (PDF1 p.278). |
| **Amazon Quick** *(Kế nhiệm của Q Business)* | Trợ lý AI tác tử (agentic AI assistant) cấp doanh nghiệp xây dựng trên Bedrock (dữ liệu của bạn **không bao giờ được dùng để train model**) (PDF1 p.279). | **Quick Index** (managed RAG từ S3, SharePoint, OneDrive, Google Drive, Confluence, Web Crawler), **Quick Research**, **Quick Flows**, **Quick Automate** (phê duyệt bởi con người — human approvals), **Quick Sight** (hơn 30 nguồn dữ liệu có cấu trúc: Redshift, Athena, RDS, Snowflake), **Spaces**, **Apps** (web app ngôn ngữ tự nhiên không cần code) (PDF1 p.280, p.282–283). | **IAM Identity Center** thực thi quyền truy cập ở mức tài liệu (document-level permissions); **Actions** cung cấp 100+ connector (Jira, ServiceNow, Salesforce, Slack, Outlook) cùng các custom connector qua **MCP & OpenAPI** (PDF1 p.281–282). |
| **Amazon Personalize** *(ít ưu tiên / ngoài trọng tâm MLA-C02)* | Hệ thống gợi ý cá nhân hóa và xếp hạng lại thời gian thực (real-time) quản lý hoàn toàn bằng các recipe dựng sẵn (`USER_PERSONALIZATION`, `PERSONALIZED_RANKING`, `POPULAR_ITEMS`, `RELATED_ITEMS`, `PERSONALIZED_ACTIONS`, `USER_SEGMENTATION`) (PDF1 p.276–277). | — | Ít ưu tiên / ngoài phạm vi trọng tâm của `MLA-C02`; chỉ xuất hiện trong slide như phần tổng quan dịch vụ managed cũ (PDF1 p.276–277). |

---

### 2. Lựa chọn phần cứng AI trên AWS (EC2 Instances)

Chọn phần cứng tính toán dựa trên giai đoạn workload (training vs. inference), quy mô mô hình và tỷ lệ chi phí–hiệu năng (cost-performance) (PDF1 p.285–287, p.444–445, p.521):

| Dòng phần cứng / Instance | Mục đích & Thông số từ Slide | Đặc điểm Chi phí / Hiệu năng chính |
| :--- | :--- | :--- |
| **GPU Instances (`P` series)** | Deep learning training & HPC: `P2` (tối đa 16 K80 GPUs), `P3` (tối đa 8 Tesla V100 GPUs), `P4d` (A100 "UltraClusters", 8 GPUs trên `ml.p4d.24xlarge`), `P4de` (mạng 400 Gbps, 80GB bộ nhớ GPU), `P5` (PDF1 p.287, p.444, p.515, p.521). | Hạ tầng NVIDIA GPU tiêu chuẩn cho huấn luyện DL quy mô lớn và cụm multi-GPU/multi-node (PDF1 p.287, p.444, p.521). |
| **GPU Instances (`G` series)** | Graphics/ML training & inference: `G3` (4 M60 GPUs), `G4dn`, `G5`, `G5g` (AWS Graviton2 + NVIDIA T4G Tensor Core GPUs; không dùng trong EMR), `G6` (PDF1 p.287, p.313, p.444). | Dòng GPU đa dụng cho training đơn/đa GPU và inference bằng GPU tối ưu chi phí (PDF1 p.287, p.348, p.353). |
| **AWS Trainium (`Trn1`, `Trn1n`)** | Chip huấn luyện ML tùy biến của AWS cho deep learning trên các mô hình **100B+ tham số**; `Trn1` có 16 bộ tăng tốc Trainium + **800 Gbps EFA**; `Trn1n` có băng thông **1600 Gbps** (PDF1 p.287, p.445). | **Giảm 50% chi phí** khi huấn luyện mô hình; mức tiêu thụ năng lượng / dấu chân môi trường thấp nhất cùng với Inferentia (PDF1 p.287, p.445). |
| **AWS Inferentia (`Inf1`, `Inf2`)** | Chip ML tùy biến của AWS thiết kế chuyên biệt cho inference hiệu năng cao, chi phí thấp (PDF1 p.287, p.445). | **Thông lượng (throughput) tăng tới 4x** và **giảm 70% chi phí**; mức tác động môi trường thấp nhất cùng với Trainium (PDF1 p.287, p.445). |

---

### 3. Quy trình SageMaker AI, Chế độ đọc dữ liệu (Input Modes) & Tùy chọn lưu trữ (Storage Options)

Trong SageMaker AI, training job lấy dữ liệu từ S3 (hoặc tích hợp Athena, EMR, Redshift, Amazon Keyspaces, hoặc Apache Spark), chạy bên trong ECR training container trên ML compute, và ghi model artifacts ra S3 để triển khai thông qua **persistent real-time endpoints**, **SageMaker Batch Transform**, **Inference Pipelines**, **SageMaker Neo** (biên dịch cho edge/cloud tăng tốc tới 25x mà không giảm độ chính xác), **Elastic Inference**, **Auto Scaling**, hoặc **Shadow Testing** (PDF1 p.290, p.293–296; PDF2 p.78–80).

#### Các Input Mode & Tùy chọn lưu trữ trên SageMaker AI (PDF1 p.297)

| Chế độ / Lưu trữ | Cơ chế hoạt động | Phù hợp nhất cho / Ràng buộc |
| :--- | :--- | :--- |
| **S3 File Mode** *(Mặc định)* | Sao chép toàn bộ dataset huấn luyện từ S3 vào ổ đĩa cục bộ của container trước khi training bắt đầu. | Dataset nhỏ đến trung bình; yêu cầu đủ dung lượng EBS/đĩa cục bộ; khởi động chậm với dataset khổng lồ. |
| **S3 Fast File Mode** | Stream dữ liệu trực tiếp từ S3 giống Pipe mode giúp training bắt đầu ngay lập tức không cần chờ tải về. | **Chế độ streaming được ưu tiên**; hỗ trợ truy cập ngẫu nhiên (random access), **hoạt động tốt nhất với truy cập tuần tự (sequential access)**; hỗ trợ File/Fast File/Pipe với S3 Express One Zone. |
| **Pipe Mode** | Stream dữ liệu trực tiếp từ S3 vào container thuật toán. | Phần lớn **đã bị thay thế bởi Fast File Mode** (một số thuật toán built-in cũ như LDA yêu cầu RecordIO khi dùng Pipe mode) (PDF1 p.297, p.374). |
| **Amazon S3 Express One Zone** | Lớp lưu trữ S3 hiệu năng cực cao đặt trong một AZ duy nhất. | Hoạt động với File, Fast File và Pipe mode cho nhu cầu thông lượng cao trong một AZ. |
| **Amazon FSx for Lustre** | Hệ thống tệp POSIX hiệu năng cao mở rộng tới **hàng trăm GB/s thông lượng** và **hàng triệu IOPS** với độ trễ thấp. | Dataset khổng lồ / distributed DL cần lưu trữ dùng chung tốc độ cao; **chỉ một AZ (single AZ), yêu cầu VPC**. |
| **Amazon EFS** | Hệ thống tệp NFS đàn hồi được quản lý (managed elastic NFS). | **Yêu cầu dữ liệu đã nằm sẵn trong EFS** và **yêu cầu VPC**. |

---

### 4. Bảng tra cứu nhanh Thuật toán Built-In trên SageMaker AI

> [!NOTE]
> `RecordIO-protobuf` (thường là `Float32`) là định dạng ưu tiên/tối ưu của SageMaker cho nhiều thuật toán built-in, tuy nhiên CSV, JSON Lines, Parquet, libsvm và các định dạng ảnh cũng được dùng tùy theo thuật toán (PDF1 p.293, p.301–404).

| Thuật toán | Loại bài toán & Cơ chế cốt lõi | Định dạng đầu vào & Input Modes | Hyperparameters trọng tâm | Khuyến nghị Instance |
| :--- | :--- | :--- | :--- | :--- |
| **Linear Learner** *(PDF1 p.299–304)* | Học có giám sát (supervised) **regression** & **classification** (nhị phân hoặc đa lớp qua ngưỡng tuyến tính); dùng SGD/Adam/AdaGrad, tối ưu nhiều mô hình song song, tự động chuẩn hóa (auto-normalizes), yêu cầu dữ liệu đã xáo trộn (shuffled). | **RecordIO-wrapped protobuf (chỉ `Float32`!)** hoặc **CSV** (cột đầu tiên = label); File hoặc Pipe mode. | `balance_multiclass_weights`, `learning_rate`, `mini_batch_size`, `L1`, `wd` (L2 weight decay), `target_precision` / `target_recall` với `binary_classifier_model_selection_criteria`. | Single hoặc multi-machine CPU hay GPU (**multi-GPU không giúp tăng tốc**). |
| **XGBoost** *(PDF1 p.306–313)* | Supervised **classification & regression** dùng cây quyết định tăng cường độ dốc (gradient-boosted decision trees — sửa lỗi tuần tự). Mô hình được serialize bằng Pickle. | **CSV**, **libsvm**, **RecordIO-protobuf**, **Parquet** (distributed GPU từ bản 1.5+ **chỉ hoạt động với CSV hoặc Parquet**). | `subsample`, `eta` (shrinkage — tỷ lệ thu hẹp bước học), `gamma` (mức giảm loss tối thiểu để tách nhánh), `alpha` (L1), `lambda` (L2), `eval_metric` (AUC, error, rmse), `scale_pos_weight` (`sum(neg)/sum(pos)` xử lý mất cân bằng lớp), `max_depth`, `tree_method=gpu_hist`, `use_dask_gpu_training`. | **Memory-bound (nghẽn bộ nhớ RAM)** $\rightarrow$ CPU **`M5`**; GPU 1.2+: `P2`/`P3`/`G4dn`/`G5` (`gpu_hist`); 1.5+: distributed GPU (`fully_replicated`). |
| **LightGBM** *(PDF1 p.314–318)* | Supervised **classification, regression, ranking**; Gradient Boosting Decision Tree dùng kỹ thuật GOSS & Exclusive Feature Bundling. | Bắt buộc **txt / CSV** cho cả training và inference (kênh train + tùy chọn validation). | `learning_rate`, `num_leaves`, `feature_fraction`, `bagging_fraction`, `bagging_freq`, `max_depth`, `min_data_in_leaf` (chống overfitting). | Single hoặc multi-instance CPU (`instance_count`). **Memory-bound (nghẽn RAM)** $\rightarrow$ **`M5`, không chọn `C5`**. |
| **Seq2Seq** *(PDF1 p.319–324)* | Sequence-to-sequence **dịch máy, tóm tắt văn bản, chuyển giọng nói thành văn bản** dùng RNNs/CNNs kết hợp attention. | **RecordIO-Protobuf chứa integer tokens (số nguyên)** (đặc biệt—dùng integer, không phải float) + tệp từ điển (vocabulary files); kênh train + validation. | `batch_size`, `optimizer_type` (`adam`, `sgd`, `rmsprop`), `learning_rate`, `num_layers_encoder`, `num_layers_decoder`; tối ưu theo accuracy, **BLEU score**, hoặc perplexity. | **Chỉ hỗ trợ GPU** (`P3`), **chỉ chạy trên single machine (một máy)** (dùng multi-GPU trên cùng một máy OK). |
| **DeepAR** *(PDF1 p.325–330)* | **Dự báo chuỗi thời gian 1D (1D time-series forecasting)** bằng RNN trên nhiều chuỗi liên quan; nắm bắt tần suất & tính mùa vụ (seasonality). | **JSON Lines** (Gzip hoặc Parquet) với `start`, `target`, tùy chọn `dynamic_feat`, `cat`. Đưa toàn bộ chuỗi vào; tách phần đuôi để đánh giá; giữ độ dài dự báo $\le 400$. | `context_length` (lùi tối đa 1 năm dù chu kỳ mùa vụ ngắn hơn), `epochs`, `mini_batch_size`, `learning_rate`, `num_cells`. | CPU (`ml.c4.2xlarge`/`4xlarge`) hoặc GPU (single/multi-machine; GPU chỉ có ích cho mô hình lớn hoặc `mini_batch_size > 512`). **Chỉ dùng CPU cho inference**. |
| **BlazingText** *(PDF1 p.331–336)* | 1) Supervised **text classification** (gán nhãn câu); 2) Unsupervised **Word2vec** vector từ (**chỉ cho từ đơn**, không dùng cho câu/tài liệu). | Supervised: 1 câu/dòng bắt đầu bằng `__label__<label>` hoặc **augmented manifest text format**. Word2vec: 1 câu/dòng văn bản thuần. | Word2vec: `mode` (`cbow`, `skipgram`, `batch_skipgram`), `learning_rate`, `window_size`, `vector_dim`, `negative_samples`. Text clf: `epochs`, `learning_rate`, `word_ngrams`, `vector_dim`. | `cbow`/`skipgram`: single CPU/GPU (`ml.p3.2xlarge`); `batch_skipgram`: single/multi CPU; Text clf: `C5` nếu `< 2GB`, single GPU (`ml.p2.xlarge`/`ml.p3.2xlarge`) nếu lớn hơn. |
| **Object2Vec** *(PDF1 p.337–342)* | Mở rộng của Word2vec: học **dense embeddings ít chiều** cho các cặp đối tượng bất kỳ (tìm láng giềng gần nhất, phân cụm, gợi ý, dự đoán thể loại). | **JSON Lines** (đã xáo trộn) chứa **cặp token số nguyên** (`label`, `in0`, `in1`). Gồm hai bộ mã hóa (`hcnn`, `bilstm`, `pooled_embedding`) + comparator + FFNN. | `enc1_network`, `enc2_network`, dropout, early stopping, epochs, learning rate, batch size, optimizer, weight decay. | **Chỉ single machine** (CPU `ml.m5.*` hoặc GPU `P2`/`P3`/`G4dn`/`G5`, hỗ trợ multi-GPU). Inference: `ml.p3.2xlarge`; đặt biến môi trường `INFERENCE_PREFERRED_MODE` để xuất embeddings. |
| **Object Detection** *(PDF1 p.343–348)* | Phát hiện & phân loại mọi đối tượng trong ảnh kèm **bounding boxes** + điểm tin cậy (MXNet SSD với VGG-16/ResNet-50, hoặc TF ResNet/EfficientNet/MobileNet). | MXNet: **RecordIO** hoặc **JPG/PNG** + tệp JSON chú thích (width/height/depth, bounding boxes, categories). Hỗ trợ Transfer Learning. | `mini_batch_size`, `learning_rate`, `optimizer` (`sgd`, `adam`, `rmsprop`, `adadelta`). | **GPU để training** (`ml.p2`/`p3`/`G4dn`/`G5`, hỗ trợ multi-GPU & multi-machine); **CPU hoặc GPU cho inference** (`M5`, `P2`, `P3`, `G4dn`). |
| **Image Classification** *(PDF1 p.349–353)* | Gán **một hoặc nhiều nhãn cho toàn bộ bức ảnh** (không có bounding box). MXNet (mặc định 3 kênh `224x224` ImageNet) hoặc TF Hub (MobileNet, Inception, ResNet, EfficientNet); học từ đầu hoặc transfer learning. | Các định dạng ảnh / RecordIO (full training hoặc transfer learning khởi tạo ngẫu nhiên lớp FC trên cùng). | Batch size, learning rate, optimizer, weight decay, `beta1`, `beta2`, `eps`, `gamma`. | **GPU để training** (`ml.p2`, `p3`, `g4dn`, `g5`, hỗ trợ multi-GPU & multi-machine); **CPU hoặc GPU cho inference** (`m5`, `p2`, `p3`, `g4dn`, `g5`). |
| **Semantic Segmentation** *(PDF1 p.354–359)* | **Phân loại đối tượng mức pixel** tạo ra mặt nạ phân đoạn (segmentation mask — xe tự lái, ảnh y tế, robotics). Xây dựng trên MXNet Gluon CV: **FCN, PSP, DeepLabV3** với xương sống **ResNet50/ResNet101**. | **Ảnh JPG + ảnh chú thích PNG** + label maps; hỗ trợ **augmented manifest image format** cho Pipe mode; **JPG** khi inference. | `epochs`, `learning_rate`, `batch_size`, `optimizer`, `algorithm`, `backbone`. | GPU để training (`ml.p2`, `p3`, `g4dn`, `g5`, hỗ trợ multi-GPU & multi-machine); CPU hoặc GPU cho inference (`m5`, `p2`, `p3`, `g4dn`, `g5`) *(lưu ý: tiêu đề PDF1 p.359 ghi nhầm slide này là "Image Classification: Instance Types")*. |
| **Random Cut Forest (RCF)** *(PDF1 p.360–365)* | **Phát hiện bất thường không giám sát (unsupervised anomaly detection)** (điểm tăng đột biến chuỗi thời gian, gãy chu kỳ); gán điểm bất thường; cũng có trong Kinesis Analytics cho streaming. | **RecordIO-protobuf** hoặc **CSV** (File hoặc Pipe mode); tùy chọn kênh test để tính precision/recall/F1 có nhãn. | `num_trees` (tăng số cây giúp giảm nhiễu), `num_samples_per_tree` (chọn sao cho $1/\text{num\_samples\_per\_tree} \approx$ tỷ lệ điểm bất thường). | **Không sử dụng GPU** $\rightarrow$ CPU (`M4`, `C4`, `C5`); inference `ml.c5.xl`. |
| **Neural Topic Model (NTM)** *(PDF1 p.366–371)* | **Mô hình hóa chủ đề không giám sát (unsupervised topic modeling)** qua Neural Variational Inference (tìm chủ đề ẩn từ các từ đồng xuất hiện). | 4 kênh (`train` bắt buộc; `validation`, `test`, `auxiliary` chứa từ điển là tùy chọn); **RecordIO-protobuf** hoặc **CSV** (số đếm từ dạng số nguyên); File hoặc Pipe mode. | `num_topics`, `mini_batch_size`, `learning_rate` (giảm LR giúp hạ validation loss nhưng tốn thời gian hơn). | CPU hoặc GPU (**khuyến nghị GPU để training**; **CPU phù hợp/rẻ hơn cho inference**). |
| **LDA** *(PDF1 p.372–377)* | **Unsupervised topic modeling** (Latent Dirichlet Allocation — không phải deep learning; cũng dùng để phân cụm hành vi mua hàng, phân tích hòa âm nhạc). Chấm điểm qua per-word log likelihood. | `train` + tùy chọn kênh `test`; **RecordIO-protobuf** hoặc **CSV** (số đếm từ); **Pipe mode chỉ chạy với RecordIO**. | `num_topics`, `alpha0` (nhỏ = phân bổ chủ đề thưa; $> 1.0$ = phân bổ đều). | **Training trên CPU single-instance** (rẻ/hiệu quả hơn NTM). |
| **KNN** *(PDF1 p.378–383)* | Supervised **classification** đơn giản (lấy mode của K láng giềng) hoặc **regression** (lấy trung bình của K láng giềng); tích hợp giảm chiều dữ liệu (`sign` hoặc `fjlt`) để tránh lời nguyền số chiều (curse of dimensionality). | **RecordIO-protobuf** hoặc **CSV** (cột đầu tiên = label); File hoặc Pipe mode; kênh test trả về accuracy hoặc MSE. | `k`, `sample_size`. | CPU (`ml.m5.2xlarge`) hoặc GPU (`ml.p2.xlarge`). Inference: **CPU cho độ trễ thấp hơn**, **GPU cho thông lượng cao hơn với batch lớn**. |
| **K-Means** *(PDF1 p.384–389)* | **Phân cụm không giám sát (unsupervised clustering)** thành $k$ nhóm theo khoảng cách Euclidean; khởi tạo ngẫu nhiên hoặc `k-means++`, tạo thêm tâm cụm $K = k \cdot x$, rồi rút gọn bằng phương pháp Lloyd. | `train` (`ShardedByS3Key`) + tùy chọn `test` (`FullyReplicated`); **RecordIO-protobuf** hoặc **CSV**; File hoặc Pipe. | `k` (dùng **elbow method** trên tổng bình phương trong cụm), `mini_batch_size`, `extra_center_factor`, `init_method`. | **Khuyến nghị CPU**; GPU chỉ dùng **1 GPU mỗi instance** (`ml.g4dn.xlarge`, `p2`, `p3`, `g4dn`, `g4`). |
| **PCA** *(PDF1 p.390–395)* | **Giảm chiều dữ liệu không giám sát (unsupervised dimensionality reduction)** qua ma trận hiệp phương sai + SVD; thành phần chính đầu tiên nắm giữ phương sai lớn nhất. | **RecordIO-protobuf** hoặc **CSV**; File hoặc Pipe mode. | `algorithm_mode` (`regular` cho dữ liệu thưa/vừa phải; `randomized` xấp xỉ cho dataset cực lớn), `subtract_mean` (khử thiên lệch dữ liệu). | CPU hoặc GPU (tùy thuộc đặc thù dữ liệu đầu vào). |
| **Factorization Machines** *(PDF1 p.396–401)* | Supervised **classification hoặc regression trên dữ liệu thưa (Sparsity / Sparse Matrix — ma trận thưa)** (dự đoán click chuột, hệ thống gợi ý); nắm bắt **tương tác cặp đôi (pair-wise interactions)** (vd: user $\leftrightarrow$ item). | **Chỉ RecordIO-protobuf với `Float32`** (CSV không khả thi cho ma trận thưa). | Các phương thức khởi tạo (`uniform`, `normal`, `constant`) cho bias, factors, và linear terms. | **Khuyến nghị CPU** (**GPU chỉ hoạt động với dữ liệu dày — dense data**). |
| **IP Insights** *(PDF1 p.402–407)* | **Phát hiện bất thường không giám sát** cho hành vi sử dụng địa chỉ IP (đăng nhập hoặc tạo tài nguyên bất thường); băm (hash) & nhúng thực thể/IP, tự sinh các cặp phủ định (negative pairs). | **Chỉ CSV** (`Entity, IP`) — tên người dùng/ID tài khoản không cần tiền xử lý; tùy chọn kênh validation (xuất AUC). | `num_entity_vectors` (kích thước bảng băm: đặt bằng **2x số lượng thực thể duy nhất**), `vector_dim` (quá lớn = overfitting), epochs, learning rate, batch size. | **Khuyến nghị GPU** (`ml.p3.2xlarge`+, hỗ trợ multi-GPU); kích thước CPU phụ thuộc `vector_dim` và `num_entity_vectors`. |

---

### 5. `[NEW MLA-C02]` Foundation Models vs. Traditional ML, SageMaker JumpStart & Lựa chọn mô hình tối ưu chi phí

- **Foundation Models (FMs) & Transfer Learning (học chuyển giao) (PDF1 p.440–443, p.543–545):**
  - FMs là các mô hình Transformer khổng lồ đã huấn luyện trước (hàng trăm tỷ tham số) có thể dùng trực tiếp, viết prompt hoặc fine-tune thay vì huấn luyện từ đầu (PDF1 p.441, p.443, p.543).
  - **Traditional ML vs. FMs:** Dùng các thuật toán SageMaker truyền thống (XGBoost, LightGBM, Linear Learner, DeepAR, RCF) cho dự đoán dữ liệu có cấu trúc/dạng bảng, dự báo chuỗi thời gian, và phát hiện bất thường chi phí thấp; dùng FMs cho suy luận ngôn ngữ/đa phương thức phi cấu trúc, tóm tắt, hỏi đáp (Q&A), hội thoại, sinh mã nguồn, và sinh ảnh (PDF1 p.298–407, p.535, p.543–544).
  - **Các AWS Base Foundation Models trong Amazon Bedrock (PDF1 p.544):**
    - **AI21 Labs Jurassic-2:** Các LLM đa ngôn ngữ (Tây Ban Nha, Pháp, Đức, Bồ Đào Nha, Ý, Hà Lan).
    - **Anthropic Claude:** Hội thoại, Q&A, tự động hóa quy trình (workflow automation).
    - **Stability AI Stable Diffusion:** Sinh ảnh, nghệ thuật, logo và thiết kế.
    - **Meta Llama:** Họ LLM mã nguồn mở trọng số (open-weight).
    - **Amazon Titan:** Tóm tắt văn bản, sinh văn bản, Q&A, embeddings, cá nhân hóa, tìm kiếm.
- **Amazon SageMaker JumpStart & Hugging Face (PDF1 p.441–442, p.545; PDF2 p.42–48):**
  - Cung cấp **pre-trained FMs** (các mô hình sinh văn bản Hugging Face như Falcon, Flan, BloomZ, GPT-J; Stable Diffusion; Amazon Alexa multilingual encoder/decoder LLM), **built-in algorithms**, và **end-to-end pre-built solutions** (pipeline xử lý dữ liệu + mô hình dựng sẵn + cấu hình triển khai cho phát hiện gian lận, dự báo nhu cầu, v.v.) (PDF1 p.545; PDF2 p.43–44, p.48).
  - Hỗ trợ **Hugging Face Deep Learning Containers (DLCs)** (vd: fine-tuning BERT/DistilBERT) (PDF1 p.441–442).
  - Triển khai qua **SageMaker Studio UI** hoặc **SageMaker Python SDK**; tùy chỉnh qua **Prompt Engineering**, **Fine-Tuning**, hoặc **Hyperparameter Tuning** (PDF2 p.45–47).
- **Lựa chọn mô hình tối ưu chi phí & Tỷ lệ Price:Performance (PDF1 p.627–628):**
  - **Đánh đổi Chi phí / Năng lực (Cost / Capability Tradeoff):** Tránh mặc định chọn FM lớn nhất, đắt nhất. Nếu trí thông minh đến từ **RAG và việc sử dụng công cụ (tool usage)**, một mô hình nhỏ hơn thường là đủ; dùng mô hình nhỏ hơn cho các tác vụ tiền xử lý (tóm tắt, nén ngữ cảnh, phân loại, chia đoạn chunking) (PDF1 p.627).
  - **Sử dụng phân tầng / Định tuyến động (Tiered Usage / Dynamic Routing — Intelligent Prompt Routing):** Định tuyến các truy vấn đến mô hình nhỏ, vừa hoặc lớn dựa trên độ phức tạp của câu hỏi. Có sẵn dưới dạng **Intelligent Prompt Routing trong Amazon Bedrock**, hoặc tự triển khai qua nhánh điều kiện **Bedrock Flows**, **AWS Lambda**, **Agent Squad**, **Strands**, hoặc một router agent chấm điểm độ phức tạp (PDF1 p.627).
  - **Đo lường tỷ lệ Price:Performance:** Sử dụng **Amazon Bedrock Evaluations** (người chấm, LLM chấm, hoặc chỉ số định sẵn) với tính năng **compare** để trực quan hóa chất lượng mô hình trên bộ prompt của bạn, kết hợp với **token counting** (đếm token) để ước lượng hoặc theo dõi chi phí thực tế (PDF1 p.628).

---

## Task Statement 2.2: Train, Fine-tune, and Customize Models (Huấn luyện, tinh chỉnh và tùy biến mô hình)

### 1. Kiến thức nền tảng Deep Learning

#### Hàm kích hoạt — Activation Functions (PDF1 p.414–424)
Các hàm kích hoạt phi tuyến cho phép thực hiện lan truyền ngược (backpropagation — có đạo hàm hữu ích) và biểu diễn đa tầng (các hàm kích hoạt tuyến tính sẽ suy biến thành một lớp duy nhất) (PDF1 p.415–417):
- **Linear / Binary Step:** Linear không thể chạy backprop; Binary step có độ dốc thẳng đứng (không có đạo hàm/backprop) và chỉ xuất ra giá trị nhị phân (PDF1 p.415–416).
- **Sigmoid (Logistic):** Ánh xạ về $[0, 1]$; trơn mượt; cho phép đầu ra đa nhãn (multi-label); mắc phải lỗi **Vanishing Gradient (triệt tiêu đạo hàm)** và chi phí tính toán cao (PDF1 p.418, p.423).
- **Tanh (Hyperbolic Tangent):** Ánh xạ về $[-1, 1]$; nhìn chung được ưu tiên hơn sigmoid; **RNNs hoạt động tốt với Tanh**; vẫn bị lỗi vanishing gradient (PDF1 p.418, p.424).
- **ReLU (Rectified Linear Unit):** Tính toán nhanh và dễ; điểm khởi đầu mặc định; khắc phục vanishing gradient ở đầu vào dương, nhưng đầu vào $\le 0$ gây ra vấn đề **"Dying ReLU" (nơ-ron chết)** (PDF1 p.419, p.424).
- **Leaky ReLU / PReLU / ELU:** **Leaky ReLU** thêm một độ dốc âm nhỏ để giải quyết dying ReLU; **PReLU** tự học độ dốc âm đó qua backprop (PDF1 p.420–422).
- **Swish / Maxout:** **Swish** (Google) có lợi cho mạng rất sâu (**40+ lớp**); **Maxout** tổng quát hóa ReLU nhưng làm tăng gấp đôi số tham số cần huấn luyện (PDF1 p.422, p.424).
- **Softmax:** Lớp đầu ra cuối cùng cho bài toán **phân loại đa lớp loại trừ lẫn nhau (mutually exclusive multi-class classification)** — chuyển đổi logits thành xác suất các lớp có tổng bằng 1 (PDF1 p.423–424).

#### Kiến trúc Mạng Nơ-ron & Ensembles (PDF1 p.413, p.425–439, p.482–486)
- **CNNs (Convolutional Neural Networks):** **Bất biến theo vị trí đặc trưng (feature-location invariant)**; dùng các trường tiếp nhận cục bộ chồng lấn (bộ lọc — filters) cho ảnh, phân loại câu, cảm xúc, dịch thuật. Mẫu Keras điển hình: `Conv2D -> MaxPooling2D -> Dropout -> Flatten -> Dense -> Dropout -> Softmax` (`Conv1D`/`Conv3D` cũng khả dụng) (PDF1 p.425–428). Các kiến trúc chuyên biệt: **LeNet-5** (chữ viết tay), **AlexNet** (phân loại ảnh sâu hơn), **GoogLeNet** (các khối inception), **ResNet** (skip connections — kết nối tắt cho mạng rất sâu) (PDF1 p.430).
- **RNNs / LSTMs / GRUs:** Mô hình hóa chuỗi độ dài bất kỳ & chuỗi thời gian (seq2seq, seq2vec, vec2seq, encoder-decoder); huấn luyện bằng **Backpropagation Through Time (BPTT)** hoặc **truncated BPTT** (PDF1 p.432–437). RNN thuần làm loãng trạng thái ban đầu; tế bào **LSTM** duy trì riêng trạng thái ngắn hạn và dài hạn; tế bào **GRU** đơn giản hóa LSTM với hiệu năng tương đương. Rất nhạy cảm với cấu trúc mạng/hyperparameters và khó hội tụ (PDF1 p.438–439).
- **Vanishing & Exploding Gradients (triệt tiêu & bùng nổ đạo hàm) (PDF1 p.456–459):** Độ dốc tiến gần về 0 làm đóng băng việc học trong mạng sâu/RNN; ngược lại là **Exploding Gradient (bùng nổ đạo hàm)** gây ra loss `NaN`/Inf. Cách khắc phục: **LSTM**, **ResNet skip connections**, **ReLU**, **multi-level hierarchy**, **ensemble gồm các mạng ngắn hơn**; **Gradient Checking** kiểm chứng đạo hàm bằng phương pháp số khi gỡ lỗi (PDF1 p.457–459).
- **Cơ chế Learning Rate & Batch Size (PDF1 p.447–450):**
  - Learning rate quá cao $\rightarrow$ nhảy vượt quá nghiệm tối ưu (overshoots); LR quá thấp $\rightarrow$ hội tụ chậm.
  - **Batch size nhỏ** $\rightarrow$ thoát khỏi cực tiểu cục bộ (local minima) dễ dàng hơn; **batch size quá lớn** $\rightarrow$ dễ bị kẹt ngẫu nhiên tại nghiệm sai.
- **Regularization (Điều chuẩn chống Overfitting) (PDF1 p.451–455, p.460–463):**
  - **Overfitting (quá khớp — học vẹt tập train)** = độ chính xác tập train cao, độ chính xác tập validation/test thấp. (**Underfitting (chưa khớp — học chưa tới)** = mô hình chưa học được quy luật ngay cả trên tập train).
  - **Dropout:** Vô hiệu hóa ngẫu nhiên một số nơ-ron trong lúc huấn luyện (PDF1 p.454).
  - **Early Stopping:** Dừng huấn luyện sớm khi hiệu năng trên tập validation ngừng cải thiện (PDF1 p.455).
  - **L1 vs. L2 Regularization:**
    - **L1** ($\lambda \sum |w_i|$): Đẩy các trọng số về 0 $\rightarrow$ **chọn lọc đặc trưng (feature selection) & đầu ra thưa (sparse output)**, giảm số chiều, nhưng tính toán kém hiệu quả (PDF1 p.461–463).
    - **L2** ($\lambda \sum w_i^2$, weight decay): Giữ mọi đặc trưng đều có trọng số $\rightarrow$ **đầu ra dày (dense output)**, tính toán hiệu quả; tốt hơn khi mọi đặc trưng đều quan trọng (PDF1 p.461–463).
- **Bagging vs. Boosting (huấn luyện song song giảm phương sai vs. tuần tự sửa lỗi) (PDF1 p.482–486):**
  - **Bagging (vd: Random Forest):** Lấy mẫu ngẫu nhiên có hoàn lại thành $N$ tập dữ liệu; các mô hình huấn luyện **song song**; **tránh overfitting** (PDF1 p.483–484, p.486).
  - **Boosting (vd: XGBoost):** Các quan sát được đánh trọng số và huấn luyện **tuần tự** (mỗi cây sau sửa lỗi của cây trước); **thường cho độ chính xác cao hơn** (PDF1 p.485–486).

---

### 2. Cơ chế huấn luyện SageMaker & Huấn luyện phân tán quy mô lớn (Large-Scale Distributed Training)

#### Training Jobs: Built-in vs. Script Mode vs. Custom Docker Containers
- **Script Mode (PDF2 p.57–62):** Viết mã Python huấn luyện/suy luận tùy chỉnh (`entry_point='train.py'`, `source_dir='code'`) chạy trên các framework container dựng sẵn của SageMaker (TensorFlow, PyTorch, Scikit-Learn, XGBoost, Hugging Face). Tránh phải viết Dockerfile mà vẫn cho phép dùng thuật toán và thư viện tùy chỉnh (`estimator.fit()`, `estimator.deploy()`).
- **Custom Docker Containers (BYOC — Bring Your Own Container) (PDF2 p.63–64):** Đóng gói OS, thư viện và mã nguồn tùy chỉnh vào `Dockerfile` đáp ứng chuẩn container của SageMaker rồi đẩy lên **Amazon ECR**. Trao toàn quyền kiểm soát khi SageMaker không hỗ trợ sẵn framework đó, đổi lại phải tự gánh độ phức tạp quản lý container.

#### Automatic Model Tuning (AMT / HPO) & Autopilot (AutoML)
- **Automatic Model Tuning (AMT) (PDF1 p.487–492; PDF2 p.49–56):**
  - Chạy nhiều training job trên các dải hyperparameter được chỉ định để tối ưu hóa một objective metric (chỉ số mục tiêu) đã chọn; hỗ trợ **Managed Spot Training** (**EC2 Spot instances**) để giảm chi phí (PDF2 p.51).
  - **Các chiến lược Tuning:**

| Chiến lược | Cơ chế hoạt động | Độ song song & Trường hợp dùng tốt nhất |
| :--- | :--- | :--- |
| **Grid Search** | Thử vét cạn (brute-force) mọi tổ hợp tham số. | **Chỉ dùng cho tham số phân loại (categorical parameters)**; tốn rất nhiều tài nguyên tính toán (PDF1 p.492; PDF2 p.53). |
| **Random Search** | Lấy mẫu ngẫu nhiên các tổ hợp một cách độc lập. | **Song song hoàn toàn** (không phụ thuộc lần chạy trước); nhanh hơn grid search (PDF1 p.492; PDF2 p.54). |
| **Bayesian Optimization** | Coi việc tuning như bài toán hồi quy; học từ các lần chạy trước để chọn giá trị tiếp theo. | Hội tụ hiệu quả, nhưng **phải giới hạn số job chạy đồng thời (concurrent jobs)** để thuật toán kịp học tuần tự (PDF1 p.490, p.492; PDF2 p.55). |
| **Hyperband** | Phân bổ động một lượng tài nguyên cố định, chấm dứt sớm các job hoạt động kém. | Các job lặp theo epoch (vd: mạng nơ-ron); **nhanh hơn nhiều so với Random hoặc Bayesian** (PDF1 p.492; PDF2 p.56). |

  - **Tính năng & Best Practices của AMT (PDF1 p.490–491):**
    - **Early Stopping (`Auto`):** Tự động dừng sớm các job không cải thiện (yêu cầu thuật toán xuất ra objective metric sau mỗi epoch).
    - **Warm Start:** Tiếp tục/tận dụng kinh nghiệm tuning từ các job trước (`IDENTICAL_DATA_AND_ALGORITHM` hoặc `TRANSFER_LEARNING`).
    - Giới hạn số hyperparameter tune cùng lúc, thu hẹp dải giá trị, dùng **thang logarit (logarithmic scales)** khi phù hợp, giữ mức độ song song vừa phải cho Bayesian learning, đảm bảo các job multi-instance báo cáo đúng một objective metric chính xác, và gửi yêu cầu tăng hạn mức (quota increase) cho giới hạn tài nguyên.
- **SageMaker Autopilot (AutoML) (PDF1 p.493–497):**
  - Tự động hóa tiền xử lý, chọn thuật toán, tuning và hạ tầng cho dữ liệu bảng **CSV hoặc Parquet** (**binary classification, multiclass classification, regression**).
  - Sinh ra **model leaderboard** (bảng xếp hạng mô hình) + **candidate notebooks** có thể kiểm tra mã nguồn; cung cấp giải thích mô hình qua **SHAP Baselines / Shapley Values**.
  - **Các chế độ (Modes):**
    - **HPO mode:** Chọn trong **Linear Learner, XGBoost, Deep Learning (MLPs)**; chạy tối đa **100 trials** (Bayesian nếu `< 100MB`, Multi-fidelity nếu `> 100MB`) có early stopping.
    - **Ensembling mode:** Dùng **AutoGluon** trên nhiều thuật toán cây/NN rộng hơn; chạy **10 trials** rồi kết hợp bằng stacking ensemble.
    - **Auto mode:** Tự chọn **Ensembling nếu `< 100MB`**, **HPO nếu `> 100MB`**. Mặc định chuyển sang **HPO** nếu không đọc được kích thước dataset (S3 nằm trong VPC, `S3DataType=ManifestFile`, hoặc `S3Uri` chứa `> 1000` items) (PDF1 p.496).

#### Tối ưu huấn luyện quy mô lớn & Huấn luyện phân tán (Distributed Training) (PDF1 p.509–521; PDF2 p.65–71)
- **Scale Up trước khi Scale Out:** Khai thác tối đa một máy multi-GPU (vd: `ml.p4d.24xlarge` với 8 GPU) trước khi mở rộng ra nhiều node (PDF1 p.515).
- **Warm Pools (Managed Warm Pools):** Đặt `KeepAlivePeriodInSeconds` trong resource config để giữ lại các instance đã cấp phát cùng bộ nhớ đệm (persistent cache) qua nhiều lần training lặp lại (yêu cầu tăng service limit) (PDF1 p.510).
- **Checkpointing:** Lưu ảnh chụp trạng thái training định kỳ vào `/opt/ml/checkpoint` đồng bộ lên S3 (`checkpoint_s3_uri`, `checkpoint_local_path`) để khôi phục khi gặp lỗi (thiết yếu khi dùng Spot) và phục vụ gỡ lỗi (PDF1 p.512).
- **Cluster Health Checks & Automatic Restarts:** Tự động chạy trên các instance `ml.g` và `ml.p` (kiểm tra sức khỏe GPU + xác minh NCCL); tự thay thế instance lỗi và khởi động lại job khi gặp lỗi nội bộ của dịch vụ SageMaker (PDF1 p.514).
- **SageMaker Training Compiler:** Từng giúp tăng tốc GPU training lên tới 50% trong DLCs (`TrainingCompilerConfig()`) — **không tương thích với các thư viện SageMaker distributed training** và **không còn được bảo trì** (PDF1 p.509).
- **Distributed Data Parallelism (`SMDDP`) (PDF1 p.516–517; PDF2 p.67, p.69):**
  - Chia nhỏ dataset qua các worker; mỗi worker giữ toàn bộ mô hình và đồng bộ gradient qua **AllReduce** và **AllGather** (chuyển giao tiếp liên node sang CPU để giải phóng GPU).
  - Cấu hình backend `smdpp` trong `torch.distributed.init_process_group` và `distribution={"smdistributed": {"dataparallel": {"enabled": True}}}`.
  - Các lựa chọn thay thế: PyTorch DDP (`pytorchddp`), `torchrun` (`torch_distributed`, yêu cầu `p3`, `p4`, hoặc `trn1`), `mpirun`, DeepSpeed, Horovod.
- **SageMaker Model Parallelism (`SMP` / MPP) & Sharded Data Parallelism (PDF1 p.518–519; PDF2 p.68, p.70–71):**
  - Chia nhỏ chính bản thân mô hình ra nhiều GPU/node khi mô hình vượt quá bộ nhớ của một GPU đơn lẻ (vd: LLMs). Interleaved pipelines hoạt động cho TF/PyTorch; **`SMP` (`import torch.sagemaker as tsm; tsm.init()`) chỉ hỗ trợ PyTorch** và có các tính năng:
    - **Optimizer State Sharding** (phân mảnh trạng thái trình tối ưu — hữu ích cho mô hình **> 1B tham số** dùng stateful optimizers như Adam/fp16).
    - **Activation Checkpointing** (xóa và tính toán lại activation ở lượt backward pass — tiết kiệm bộ nhớ đánh đổi bằng chi phí tính toán).
    - **Activation Offloading** (`sm_activation_offloading` đẩy tạm các activation sang CPU).
    - **Tensor / Expert / Hybrid Parallelism** (`tensor_parallel_degree`, `expert_parallel_degree`, `hybrid_shard_degree`) và **Hybrid Parallelism** (`model_parallel` + `mpi` / `torch_distributed`).
- **`EFA` & `MiCS` (PDF1 p.520–521):**
  - **Elastic Fabric Adapter (`EFA`):** Mạng HPC độ trễ cực thấp cho NVIDIA GPUs sử dụng **NCCL + AWS OFI NCCL plugin** và biến môi trường `FI_PROVIDER="efa"`.
  - **`MiCS` (Minimize the Communication Scale):** Kỹ thuật sharded data parallelism của SageMaker cho phép huấn luyện mô hình **> 1T tham số** với chi phí giao tiếp mạng tối thiểu (vd: trên `P4de` với mạng 400 Gbps và 80GB bộ nhớ GPU).

---

### 3. `[NEW MLA-C02]` Kiến thức nền tảng Transformer & Generative AI

- **Vì sao Transformer thay thế RNN (PDF1 p.524–527):** Mô hình RNN encoder-decoder nén toàn bộ chuỗi qua một vector nút thắt cổ chai duy nhất và buộc phải chạy tuần tự. Transformer thay RNN bằng **Feed-Forward Neural Networks (FFNNs) + Self-Attention**, cho phép **xử lý song song** toàn bộ chuỗi đầu vào trên các tập dữ liệu khổng lồ.
- **Self-Attention & Multi-Headed Masked Attention (PDF1 p.528–534):**
  1. Các ma trận trọng số học được $W_q, W_k, W_v$ chiếu mỗi token embedding thành các vector **Query ($q$), Key ($k$), và Value ($v$)**.
  2. **Scaled dot-product attention** nhân $q \cdot k$ để chấm điểm mức độ liên quan giữa các token, sau đó áp dụng **Softmax** để chuẩn hóa trọng số.
  3. **Masked Self-Attention** che (mask) các token tương lai để bộ giải mã (decoder, vd: **GPT**) không thể nhìn trước khi dự đoán token tiếp theo (trong khi **BERT** dùng bộ mã hóa hai chiều — bidirectional encoders với masked language modeling).
  4. Điểm attention nhân trọng số và cộng gộp các vector $v$ thành các embedding giàu ngữ cảnh truyền vào FFNNs.
  5. **Multi-Headed Self-Attention** tái định dạng $q, k, v$ thành các ma trận để nhiều đầu chú ý (attention heads) chạy song song.
- **Các họ mô hình (Model Families) (PDF1 p.537):**
  - **Decoder-only (GPT):** Dự đoán token tiếp theo tự hồi quy (autoregressive); huấn luyện trên văn bản không nhãn.
  - **Encoder-only (BERT):** Biểu diễn ngữ cảnh hai chiều (phân loại, NER).
  - **Encoder-Decoder (T5, Alexa LLM):** Các tác vụ sequence-to-sequence (dịch thuật, tóm tắt).
- **Xử lý đầu vào/ra LLM & Kiểm soát Inference (PDF1 p.538–540):**
  - **Tokenization & Embeddings:** Văn bản tách thành các token số nguyên; embeddings ánh xạ token thành vector ngữ nghĩa.
  - **Positional Encoding:** Dùng **hàm sin/cos xen kẽ (interleaved sinusoidal function)** để mã hóa thứ tự token cho chuỗi độ dài bất kỳ.
  - **Output Logits:** Vector cuối cùng của decoder nhân với token embeddings để tạo ra xác suất cho token tiếp theo.

| Tham số / Thuật ngữ LLM | Ý nghĩa & Hành vi tinh chỉnh cho bài thi (PDF1 p.540) |
| :--- | :--- |
| **`temperature`** | Kiểm soát độ ngẫu nhiên khi chọn token tiếp theo. **`temperature` thấp** = nhất quán/xác định (sự thật/code/trích xuất); **`temperature` cao** = ngẫu nhiên/sáng tạo hơn. |
| **`top_p`** | Ngưỡng xác suất tích lũy (nucleus sampling) để chọn tập token ứng viên; **càng cao = càng ngẫu nhiên**. |
| **`top_k`** | Số lượng cố định ($K$) các token ứng viên đứng đầu được xem xét; **càng cao = càng ngẫu nhiên**. |
| **Context Window** | Số lượng token tối đa mà LLM có thể xử lý cùng lúc (đầu vào + ngữ cảnh). |
| **Max Tokens** | Giới hạn trần trên tổng số token (đầu vào hoặc đầu ra được sinh). |

---

### 4. `[NEW MLA-C02]` Tùy biến Foundation Models trong Amazon Bedrock

#### Bedrock APIs, IAM & Credentials (PDF1 p.547–551)
- **Bốn nhóm API (Four API Surfaces) (PDF1 p.548):**
  - `bedrock`: Control plane (quản lý, triển khai, huấn luyện/fine-tune mô hình).
  - `bedrock-runtime`: Inference (`Converse`, `ConverseStream`, `InvokeModel`, `InvokeModelWithResponseStream`).
  - `bedrock-agent`: Quản lý/triển khai/huấn luyện agents và knowledge bases.
  - `bedrock-agent-runtime`: Inference trên agents/KBs (`InvokeAgent`, `Retrieve`, `RetrieveAndGenerate`).
- **Model Access & Xác thực (PDF1 p.549–551):** Phải yêu cầu quyền truy cập mô hình (request model access) trước (Amazon Titan tự động duyệt; mô hình bên thứ ba yêu cầu đăng ký và tính phí theo giá bên thứ ba qua AWS). Tuyệt đối không dùng root; ưu tiên **IAM roles / temporary credentials** (nguyên tắc đặc quyền tối thiểu — least privilege) cho **production AWS workloads**, còn **Bedrock API Keys** (bearer tokens: ngắn hạn tối đa **12 giờ**, dài hạn chỉ dùng cho dev) chỉ dành cho thử nghiệm nhanh của lập trình viên.

#### Prompt Engineering & Bedrock Prompt Management (PDF1 p.590–595)
- **Lợi ích:** Cải thiện chất lượng và độ an toàn, bổ sung ngữ cảnh miền/công cụ **mà không làm thay đổi trọng số mô hình** (PDF1 p.590).
- **Cấu trúc một Prompt (Anatomy of a Prompt):** **Instructions** (chỉ dẫn) + **Context** (ngữ cảnh) + **Input data** (dữ liệu đầu vào) + **Output indicator** (chỉ báo định dạng đầu ra) (PDF1 p.591).
- **Best Practices:** Rõ ràng và súc tích; cung cấp ngữ cảnh; chỉ rõ kiểu phản hồi mong muốn và đặt định dạng đầu ra mong muốn ở cuối prompt; diễn đạt đầu vào dưới dạng câu hỏi; cung cấp ví dụ mẫu; chia nhỏ tác vụ phức tạp thành các tác vụ con; lặp lại và thử nghiệm (PDF1 p.592–593).
- **Kỹ thuật Prompting (PDF1 p.594):**
  - **Zero-shot:** Không có ví dụ mẫu; dựa hoàn toàn vào kiến thức pre-trained.
  - **Few-shot:** Cung cấp các cặp ví dụ đầu vào $\rightarrow$ đầu ra mong muốn ngay trong prompt.
  - **Chain of Thought (CoT):** Hướng dẫn mô hình **"think step by step"** (suy nghĩ từng bước) cho các bài toán suy luận nhiều bước.
- **Bedrock Prompt Management (PDF1 p.595):** Lưu trữ, chia sẻ và **quản lý phiên bản (version)** các prompt tái sử dụng; tham số hóa đầu vào bằng ngoặc nhọn kép (`{{genre}}`, `{{number}}`); định nghĩa các **Prompt Variants** trên nhiều mô hình/cấu hình; kiểm thử trong **Prompt Builder**; đính kèm **Tools và Caching**; gọi thực thi bên trong **Bedrock Flows**.

#### Fine-Tuning, `LoRA`, Continued Pre-Training, Catastrophic Forgetting & Model Distillation

| Phương pháp tùy biến | Định dạng dữ liệu huấn luyện | Cách trọng số thay đổi | Trường hợp dùng tốt nhất & Lưu ý cho bài thi |
| :--- | :--- | :--- | :--- |
| **Prompt Engineering** *(PDF1 p.590–595)* | Chỉ dẫn ngôn ngữ tự nhiên + tùy chọn ví dụ few-shot. | **Không cập nhật trọng số** (stateless). | Lựa chọn đầu tiên! Thử nghiệm nhanh, định dạng, văn phong, tác vụ đơn giản không tốn chi phí training. |
| **Fine-Tuning (Custom Models)** *(PDF1 p.553–554)* | **Cặp có nhãn (labeled pairs)** trên S3: JSONL `{"prompt": "...", "completion": "..."}` (văn bản) hoặc đường dẫn ảnh S3 + mô tả (hình ảnh). Hỗ trợ trên **Titan, Cohere, Meta**. | Cập nhật trọng số mô hình (hoặc trọng số adapter/LoRA) cho hành vi tác vụ cụ thể. | Văn phong/tính cách riêng, phân loại, đánh giá tính đúng sai, tiết kiệm prompt token dài hạn. Dùng **VPC + PrivateLink** cho dữ liệu nhạy cảm. |
| **Low-Rank Adaptation (`LoRA` — thuộc nhóm `PEFT`)** *(PDF1 p.555)* | Các cặp dữ liệu fine-tuning có nhãn. | **Mô hình gốc giữ nguyên đóng băng (frozen)**; chỉ huấn luyện các **ma trận hạng thấp (low-rank matrices)** gọn nhẹ thường gắn vào **trọng số attention**, gộp/cộng vào lúc inference. | Cực kỳ hiệu quả về **lưu trữ, huấn luyện và inference**; **không** giống việc gắn thêm một adapter layer ở đỉnh mô hình. |
| **Continued Pre-Training** *(PDF1 p.556)* | **Văn bản chuyên ngành không nhãn** (`{"input": "..."}`). | Tiếp tục mục tiêu pre-training trên tài liệu thô của miền dữ liệu. | Giúp FM làm quen với tài liệu/thuật ngữ nội bộ công ty để không phải nhồi nhét chúng vào prompt. |
| **Model Distillation** *(PDF1 p.558–559)* | **Các prompt thực tế đại diện (JSONL)** $\rightarrow$ FM **teacher** lớn sinh câu trả lời tổng hợp $\rightarrow$ tập dữ liệu đã xác thực/làm sạch dùng để huấn luyện FM **student** nhỏ hơn. | Huấn luyện một **mô hình student mới nhỏ hơn** (khác với quantization/pruning chỉ nén mô hình gốc). | Giảm **chi phí và độ trễ** inference trong khi vẫn giữ chất lượng theo tác vụ (Amazon Bedrock Model Distillation; Nova qua SageMaker AI). |

- **Catastrophic Forgetting (quên kiến thức nền) (PDF1 p.557):** Fine-tuning quá mức trên dữ liệu hẹp hoặc khác biệt phân phối (out-of-distribution, vd: tài liệu pháp lý) làm suy giảm các năng lực tổng quát (suy luận, viết code, làm theo chỉ dẫn).
  - **Cách giảm thiểu:** Trộn thêm dữ liệu tổng quát (vd: kỹ thuật **"data mixing" của Nova**), dùng **learning rate vừa phải và ít epoch hơn**, và đánh giá **cả hai** tác vụ mục tiêu lẫn năng lực tổng quát được giữ lại.
- **Chuẩn bị dữ liệu cho Model Distillation (PDF1 p.559):**
  1. Bắt đầu với các **prompt sản xuất đại diện (representative production prompts)** (bao phủ tác vụ điển hình, trường hợp biên, kịch bản chuyên ngành, định dạng cho RAG/agents/classification/summarization dưới dạng JSONL).
  2. Cho **teacher FM** sinh ra các phản hồi tổng hợp (synthetic responses).
  3. **Xác thực và làm sạch** mẫu (tính liên quan, chính xác, mạch lạc; loại bỏ mẫu lỗi; giữ riêng một **tập đánh giá độc lập**).
  4. Fine-tune **student FM**.

---

## Task Statement 2.3: Analyze and Evaluate Performance of ML and AI Systems (Phân tích và đánh giá hiệu năng hệ thống ML và AI)

### 1. Các chỉ số đánh giá ML truyền thống (PDF1 p.464–481)

| Chỉ số (Metric) | Công thức / Định nghĩa | Khi nào chọn trong bài thi |
| :--- | :--- | :--- |
| **Accuracy** | $\frac{TP + TN}{TP + TN + FP + FN}$ | Chỉ dùng khi các lớp cân bằng. **Gây hiểu nhầm nghiêm trọng trên dữ liệu lệch lớp — Accuracy Paradox (nghịch lý độ chính xác trên dữ liệu lệch lớp)** (vd: đạt 99.9% accuracy chỉ bằng cách luôn đoán "không" cho một bệnh hiếm gặp) (PDF1 p.465). |
| **Recall** *(Sensitivity / TPR / Completeness)* | $\frac{TP}{TP + FN}$ | Khi **False Negatives (FN — bỏ sót dương tính) gây thiệt hại lớn** (vd: **phát hiện gian lận — fraud detection**, bỏ lỡ ca dương tính thật) (PDF1 p.473–474). |
| **Precision** *(Correct Positives)* | $\frac{TP}{TP + FP}$ | Khi **False Positives (FP — báo động giả) gây thiệt hại lớn** (vd: **sàng lọc y tế, xét nghiệm ma túy**) (PDF1 p.475–476). |
| **Specificity** *(TNR)* | $\frac{TN}{TN + FP}$ | Đo lường tỷ lệ âm tính thật (true negative rate) (PDF1 p.477). |
| **`F1` Score** | $\frac{2TP}{2TP + FP + FN} = 2 \cdot \frac{\text{Precision} \cdot \text{Recall}}{\text{Precision} + \text{Recall}}$ | Trung bình điều hòa của Precision & Recall; dùng khi **cả FP và FN đều quan trọng** (PDF1 p.477). |
| **ROC Curve & `ROC-AUC`** | Vẽ TPR (Recall) theo FPR qua các ngưỡng. AUC $\in [0.5, 1.0]$ ($0.5$ = đoán ngẫu nhiên, $1.0$ = hoàn hảo). | So sánh tổng thể các bộ phân loại; xác suất một mẫu dương ngẫu nhiên được xếp hạng cao hơn một mẫu âm ngẫu nhiên (PDF1 p.478–479). |
| **PR Curve & `PR-AUC` (Precision-Recall)** | Vẽ Precision theo Recall; AUC càng cao càng tốt. | **Truy xuất thông tin (information retrieval) & mất cân bằng lớp nghiêm trọng** (tìm kiếm vài tài liệu liên quan trong kho khổng lồ khiến đường cong ROC trông nhỏ/méo mó đánh lừa thị giác) (PDF1 p.480). |
| **Regression (`R^2`, `RMSE`, `MAE`)** | **$R^2$:** bình phương hệ số tương quan; **`RMSE`:** Root Mean-Squared Error; **`MAE`:** Mean Absolute Error. | Dự đoán giá trị số liên tục (continuous numerical predictions) (PDF1 p.481). |

---

### 2. Giám sát huấn luyện (Training Observability), Gỡ lỗi & Quản trị mô hình (Model Governance)

#### Bộ công cụ Experiment Tracking & Observability (PDF1 p.498–507; PDF2 p.73–76)
- **SageMaker Studio & SageMaker Experiments:** Giao diện IDE trực quan cho ML + phân cấp thí nghiệm (**Experiment** $\rightarrow$ **Trials** [từng lần chạy] $\rightarrow$ **Trial Components** [tiền xử lý, huấn luyện, đánh giá] $\rightarrow$ **Trackers** ghi lại đầu vào, đầu ra, tham số, chỉ số, artifacts) (PDF1 p.498–500; PDF2 p.74–76).
- **MLflow on Amazon SageMaker AI (Managed Service) (PDF1 p.502, p.506):**
  - Nền tảng ML/GenAI mã nguồn mở được quản lý trong SageMaker AI cho **observability, evaluations, experiment tracking, tracing, AI gateway, model management, và deployment**.
  - Ghi lại các chỉ số vô hướng (scalar metrics) theo từng bước, hyperparameters, artifacts, và **model lineage (nguồn gốc mô hình)**; so sánh song song các lần chạy.
  - Tích hợp với **SageMaker Studio**, **SageMaker Model Registry**, **SageMaker AI Inference**, **IAM**, **CloudTrail**, và **EventBridge**.
- **TensorBoard on SageMaker AI (PDF1 p.502–503, p.507):** Kiểm tra **nội tại mô hình (model internals)** (đường cong training/validation, phân phối gradient, biểu đồ tần suất weight/bias, đồ thị mô hình, phép chiếu embedding đa chiều xuống chiều thấp, profiling); yêu cầu chỉnh sửa code trong training script.
- **Amazon CloudWatch (PDF1 p.502–503):** Theo dõi **chỉ số hạ tầng & hệ thống** (mức sử dụng CPU, GPU, bộ nhớ RAM, ổ đĩa, bảng điều khiển dashboards, cảnh báo alarms).
- **Trạng thái SageMaker Debugger (PDF1 p.502):** Hiện ở **maintenance mode (chế độ bảo trì)**; thay thế bằng **MLflow + TensorBoard + CloudWatch**.

#### Cẩm nang Gỡ lỗi Hội tụ Mô hình (Model Convergence Troubleshooting) (PDF1 p.501, p.503)

| Triệu chứng quan sát khi Training | Nguyên nhân gốc rễ khả dĩ | Hướng xử lý thực tế |
| :--- | :--- | :--- |
| **Loss không giảm / đi ngang (plateaus) sớm** | Learning rate quá thấp, vanishing gradients, underfitting, dữ liệu train kém chất lượng. | Tăng LR, chuyển sang ReLU/LSTM/ResNet, kiểm tra lại chất lượng dữ liệu. |
| **Loss dao động dữ dội hoặc phân kỳ (diverges)** | Learning rate quá cao, batch size quá nhỏ, quá trình tối ưu hóa mất ổn định. | Hạ LR, tăng batch size, làm ổn định optimizer. |
| **Loss biến thành `NaN` hoặc vô cực** | Exploding gradients (bùng nổ đạo hàm), chuẩn hóa hoặc tiền xử lý kém. | Chuẩn hóa/làm sạch đặc trưng, kiểm tra gradient trong TensorBoard. |
| **Validation chững lại/tệ đi trong khi training vẫn tốt lên** | **Overfitting** (học vẹt tập train). | Thêm regularization (Dropout, L1/L2), Early Stopping, đơn giản hóa mô hình, bổ sung dữ liệu. |
| **Các lần chạy "giống hệt nhau" cho kết quả rất khác** | Tối ưu hóa không ổn định, sai khác hyperparameter hoặc dữ liệu (vd: xáo trộn dữ liệu với batch lớn). | So sánh các lần chạy/tham số trong **MLflow**; cố định random seeds/configs. |
| **Mức dùng CPU / GPU thấp hoặc thất thường** | Nghẽn cổ chai đọc dữ liệu (data loading bottlenecks); thiếu hụt CPU/GPU/memory/disk; sai batch size. | Kiểm tra **CloudWatch**, chuyển sang **Fast File Mode** / FSx for Lustre, tinh chỉnh batch size. |

#### SageMaker Model Registry & SageMaker Clarify
- **SageMaker Model Registry (PDF1 p.504–505):** Phân loại mô hình vào **Model Groups** (và **Collections**), theo dõi phiên bản và metadata, quản lý **trạng thái phê duyệt (approval status)** (hỗ trợ quy trình có con người phê duyệt), tích hợp với **SageMaker Pipelines**, **MLflow**, và tự động hóa triển khai **CI/CD**.
- **SageMaker Clarify & Responsible AI (PDF2 p.82–87):**
  - **Phát hiện thiên lệch (Bias Detection):** Phân tích bias trước và sau huấn luyện không cần viết script; báo cáo trực quan; tích hợp cân bằng dữ liệu trong Data Wrangler (**Random Undersampling**, **Random Oversampling**, **SMOTE**).
  - **Khả năng giải thích (Explainability):** **SHAP (SHapley Additive exPlanations)** cho phân bổ đóng góp đặc trưng **toàn cục và cục bộ (global and local)**, biểu đồ tầm quan trọng đặc trưng tổng hợp, và tích hợp SageMaker Experiments.
  - **Tuân thủ & Đánh giá FM (Compliance & FM Evaluation):** Báo cáo kiểm toán/minh bạch cho các ngành bị quản lý chặt (y tế, tài chính, bảo hiểm) tuân theo chuẩn **ISO 42001**; đánh giá FM về **độ chính xác (accuracy), độ bền vững (robustness), và độ độc hại (toxicity)** (bao gồm đánh giá dựa trên con người); tích hợp với **SageMaker Model Monitor** để cảnh báo trôi dạt (drift)/hành vi bất thường liên tục.

---

### 3. `[NEW MLA-C02]` Đánh giá Foundation Model & GenAI

Vì đầu ra của Generative AI rất phức tạp và **phi tất định (non-deterministic)**, chỉ dùng unit test truyền thống là không đủ (PDF1 p.630, p.640).

#### Các phương pháp đánh giá (Evaluation Approaches) (PDF1 p.626, p.630–633)
- **Human Evaluation & Humans-in-the-Loop (HITL):** Tốt nhất để đánh giá UX, mức độ phù hợp/nhạy cảm theo ngữ cảnh, tính sáng tạo, và các tình huống phức tạp bất ngờ (PDF1 p.630). Các mô hình triển khai: **Human augmentation** (AI nháp, người tinh chỉnh), **escalation criteria** (chuyển các đầu ra độ tin cậy thấp/rủi ro cao cho chuyên gia), và hệ thống **thu thập phản hồi nhẹ (lightweight feedback collection)** (API Gateway + Lambda + DynamoDB lưu đánh giá để phân tích các biến thể) (PDF1 p.626).
- **Benchmark Dataset Evaluation:** Bộ prompt/câu trả lời do chuyên gia nghiệp vụ (SME) biên soạn để đo **độ chính xác**, **tốc độ/hiệu quả**, **khả năng mở rộng** (người dùng, dữ liệu, độ dài prompt/ngữ cảnh), và **truy xuất ngữ cảnh (context retrieval)**; hữu ích trước khi đánh giá bằng người thật và cho bảng xếp hạng, nhưng chất lượng bị giới hạn bởi chính bộ dữ liệu đó (PDF1 p.631).
- **`LLM-as-a-Judge`:** Dùng một mô hình đánh giá "đáng tin cậy" chấm điểm câu trả lời (tính liên quan, độ toàn diện, độ chính xác) dựa trên prompt kiểm thử/ngữ cảnh tham chiếu; cần cảnh giác điểm mù/thiên lệch chung (shared blind spots/biases) giữa mô hình chấm và mô hình sinh; đặc biệt hiệu quả khi kiểm thử các mô hình nhỏ tối ưu hiệu suất (PDF1 p.632).
- **Hybrid Approaches:** Kết hợp đánh giá của con người và benchmark/tự động để bù trừ hạn chế của từng phương pháp (PDF1 p.633).

#### Các chỉ số GenAI tự động: `ROUGE` vs. `BLEU` vs. `BERTScore` (PDF1 p.634–636)

| Chỉ số | Use Case chính | Cách đo độ trùng khớp / tương đồng | Điểm phân biệt trọng tâm cho bài thi |
| :--- | :--- | :--- | :--- |
| **`ROUGE`** | **Tóm tắt văn bản (text summarization)**, dịch máy | Đếm các đơn vị trùng khớp so với văn bản chuẩn: **ROUGE-1** (unigrams), **ROUGE-2** (bigrams), **ROUGE-L** (chuỗi con chung dài nhất đánh giá trật tự/mạch lạc). | **Recall-oriented (ưu tiên độ phủ)** — tỷ lệ các đơn vị trong văn bản chuẩn xuất hiện được trong đầu ra sinh ra (PDF1 p.634–635). |
| **`BLEU`** | **Dịch máy (machine translation)** | Kiểm tra độ chính xác n-gram ở cấp câu so với bản dịch chuẩn của người; có kèm **Brevity Penalty (phạt câu trả lời quá ngắn)**. | **Precision-oriented (ưu tiên độ chính xác)**; hạn chế trong việc đánh giá độ trôi chảy và ngữ pháp (PDF1 p.635). |
| **`BERTScore`** | So sánh ngữ nghĩa văn bản | Dùng **BERT embedding vectors** để đo **độ tương đồng ngữ nghĩa (semantic similarity)** giữa văn bản sinh ra và văn bản lý tưởng. | **Chấp nhận từ đồng nghĩa và cách diễn đạt lại (paraphrasing)** giữ nguyên ý nghĩa (khác với khớp chính xác từng n-gram của ROUGE/BLEU) (PDF1 p.636). |

#### Amazon Bedrock Model Evaluations (PDF1 p.638–639)
- **Automatic Evaluations:** Có sẵn các loại tác vụ (text generation, summarization, Q&A, classification), bộ dữ liệu và chỉ số dựng sẵn.
- **Human-Based Evaluations:** Con người so sánh đầu ra của **hai mô hình** trên bộ prompt của bạn thông qua một **Cognito work team**.
- **`LLM-as-a-Judge`:** Mô hình chấm điểm đánh giá mô hình sinh trên tập prompt JSONL lưu ở S3; hỗ trợ **custom metrics** (chỉ số tùy chỉnh) định nghĩa bằng judge prompts.
- **RAG Evaluation Jobs:**
  - **Retrieve-only:** Đo chất lượng truy xuất (**relevance** — độ liên quan và **coverage** — độ bao phủ) từ nguồn dữ liệu RAG.
  - **Retrieve-and-generate:** Đo chất lượng phản hồi RAG đầu-cuối (**correctness, completeness, helpfulness, logical coherence**, v.v.).

#### Lưu ý kiểm chứng triển khai (Deployment Validation Considerations) (PDF1 p.640)
- **Synthetic User Workflows:** Mô phỏng hành vi người dùng đầu-cuối trước và sau triển khai bằng **CloudWatch Synthetics (canaries)**, **Step Functions**, **EventBridge**, và **Lambda** (lưu kết quả ở **S3 / Athena**, phân tích trong **QuickSight**).
- **AI-Specific Output Validation:** Theo dõi **tỷ lệ ảo giác (hallucination rate), trôi dạt ngữ nghĩa (semantic drift), tính trung thực (faithfulness), và tuân thủ (compliance)** qua **Bedrock Model Evaluations** hoặc **Lambda + Step Functions** tùy chỉnh.
- **Response Consistency:** Xác minh tính nhất quán về văn phong và đảm bảo độ biến thiên đầu ra trên một bộ prompt kiểm thử cố định nằm trong ngưỡng chấp nhận được.

---

## Quy tắc chọn đáp án (Exam Decision Rules) & Bẫy đề thi thường gặp (Common Exam Traps)

### Quy tắc chọn đáp án (Khi nào chọn X thay vì Y)

| Kịch bản / Yêu cầu đề bài | Chọn đáp án này | Lý do / Thay thế cho cái gì |
| :--- | :--- | :--- |
| NLP chuẩn, OCR/biểu mẫu, speech-to-text, TTS, kiểm duyệt ảnh, hoặc Hỏi-Đáp doanh nghiệp không cần train ML | **Managed AI Services** (Comprehend, Textract, Transcribe, Polly, Rekognition, Quick) | Nhanh hơn, serverless, dự phòng đa AZ/Region thay vì tự xây mô hình SageMaker (PDF1 p.259–283). |
| Classification/regression dữ liệu bảng trên CSV/Parquet có cấu trúc (độ chính xác cao nhất vs. đơn giản) | **XGBoost / LightGBM** (hoặc **Autopilot** cho AutoML) | Vượt trội Linear Learner trên dữ liệu bảng phi tuyến; dùng `M5` (**Memory-bound**), không dùng `C5` (**Compute-bound**) (PDF1 p.307–318, p.495). |
| Ma trận thưa nhiều chiều (dự đoán click, cặp user-item) | **Factorization Machines** (`RecordIO-protobuf Float32`, CPU) | Thiết kế cho tương tác cặp đôi trên **Sparse Matrix (ma trận thưa)**; CSV không khả thi và GPU chỉ chạy trên dữ liệu dày (PDF1 p.397–401). |
| Phát hiện bất thường trên chuỗi thời gian vs. đăng nhập IP tài khoản/người dùng bất thường | **Random Cut Forest** (chỉ CPU) vs. **IP Insights** (CSV `Entity, IP`, GPU) | RCF chấm điểm đỉnh bất thường chuỗi thời gian trên CPU; IP Insights học embedding entity-IP không cần tiền xử lý (PDF1 p.361–365, p.403–407). |
| Dự báo nhiều chuỗi thời gian 1D có liên quan | **DeepAR** (JSON Lines, train CPU hoặc GPU, inference CPU) | Huấn luyện một mạng RNN toàn cục trên các chuỗi liên quan; giữ độ dài dự báo $\le 400$ (PDF1 p.326–330). |
| Dataset S3 lớn làm training khởi động chậm do chờ tải xuống | **S3 `FastFile` Mode** (hoặc **FSx for Lustre** cho HPC hàng trăm GB/s trong VPC single-AZ) | `FastFile` stream trực tiếp từ S3 và thay thế Pipe mode cũ (PDF1 p.297). |
| Tinh chỉnh hyperparameter nhanh cho deep learning lặp theo epoch | **Hyperband** (ưu tiên hơn Bayesian / Random / Grid) | Phân bổ tài nguyên động và dừng sớm các lần chạy kém; nhanh hơn nhiều so với Random/Bayesian (PDF1 p.492). |
| Mô hình vừa 1 GPU nhưng dataset khổng lồ vs. Mô hình > bộ nhớ 1 GPU (>1B tham số) | **`SMDDP` (`AllReduce`)** vs. **`SMP` / MPP** (+ `EFA` / `MiCS` cho >1T tham số) | Data parallelism chia dữ liệu; Model parallelism phân mảnh mô hình/trạng thái optimizer/activations (PDF1 p.516–521; PDF2 p.67–68). |
| Phần cứng training & inference GenAI tối ưu chi phí trên EC2 | **`Inf1`/`Inf2`** (inference: tiết kiệm 70%, thông lượng 4x) & **`Trn1`/`Trn1n`** (training: tiết kiệm 50%) | Chip AWS chuyên dụng đánh bại GPU phổ thông về tỷ lệ price:performance và dấu chân môi trường (PDF1 p.287, p.445). |
| Thích nghi FM vào miền dữ liệu mà không sửa trọng số vs. chuyên biệt hóa vĩnh viễn | **Prompt Engineering / Bedrock `Prompt Management`** (hoặc RAG) trước $\rightarrow$ **`LoRA` / Fine-Tuning / `Continued Pre-Training`** | Prompting/RAG tránh chi phí training và `Catastrophic Forgetting`; dùng **`Continued Pre-Training`** cho văn bản không nhãn, **Fine-Tuning/`LoRA`** cho cặp prompt-completion có nhãn (PDF1 p.553–557, p.590–595). |
| Giảm độ trễ & chi phí inference của FM lớn cho một workload cụ thể | **`Model Distillation`** (Teacher $\rightarrow$ dữ liệu tổng hợp $\rightarrow$ Student) + **Intelligent Prompt Routing** | Huấn luyện FM student nhỏ hơn theo tác vụ; định tuyến câu hỏi đơn giản sang mô hình nhỏ và câu phức tạp sang mô hình lớn (PDF1 p.558–559, p.627). |
| Đánh giá tóm tắt/dịch thuật có dùng từ đồng nghĩa vs. khớp chính xác n-gram | **`BERTScore`** (ngữ nghĩa) vs. **`ROUGE`** (recall) / **`BLEU`** (precision) | `BERTScore` dùng embeddings nên không phạt cách diễn đạt lại (paraphrasing) như khớp n-gram chính xác (PDF1 p.634–636). |
| False Negatives đắt giá (gian lận) vs. False Positives đắt giá (xét nghiệm ma túy) vs. truy xuất lệch lớp nặng | **Recall** vs. **Precision** vs. **`PR-AUC`** | Recall bắt tối đa ca dương; Precision tránh báo động giả; `PR-AUC` vượt trội `ROC-AUC` trên truy xuất lệch lớp (PDF1 p.473–480). |

### Bẫy đề thi thường gặp (Common Exam Traps)
1. **Bẫy công cụ cũ SageMaker Debugger & Training Compiler:** Đừng chọn SageMaker Debugger cho kiến trúc observability mới — nó đang ở **maintenance mode** (hãy dùng **MLflow** để theo dõi thí nghiệm/chỉ số, **TensorBoard** xem gradient/weight/đồ thị, và **CloudWatch** xem CPU/GPU/disk). Tương tự, **SageMaker Training Compiler** không còn được bảo trì và không tương thích với thư viện SageMaker distributed training (PDF1 p.502, p.509).
2. **Bẫy Memory-bound vs. Compute-bound (nghẽn bộ nhớ RAM vs. nghẽn CPU/tính toán):** **XGBoost** và **LightGBM** là thuật toán **memory-bound** (`M5`, *không phải* `C5`). **Random Cut Forest** và **LDA** hoàn toàn không dùng được GPU (chỉ chạy CPU). **K-Means** chỉ dùng **1 GPU mỗi instance** (`ml.g4dn.xlarge`), nên thường khuyến nghị CPU. **DeepAR** **chỉ dùng CPU khi inference** (PDF1 p.313, p.318, p.330, p.365, p.377, p.389).
3. **Bẫy định dạng đầu vào (Input Format Traps):** **Seq2Seq** yêu cầu **integer tokens** trong RecordIO-Protobuf (không phải float); **Linear Learner** yêu cầu **`Float32`** trong RecordIO-Protobuf (hoặc CSV với nhãn ở cột 1); **Factorization Machines** yêu cầu **`Float32` RecordIO-Protobuf** (GPU lỗi trên dữ liệu thưa); **LightGBM** bắt buộc **txt/CSV** cho cả training và inference; **IP Insights** chỉ nhận **CSV** (`Entity, IP`) (PDF1 p.301, p.316, p.321, p.398, p.404).
4. **Bẫy độ song song Bayesian trong AMT:** Chạy quá nhiều job song song trong `Bayesian Optimization` sẽ làm hỏng khả năng học tuần tự từ các lần thử nghiệm trước đó (PDF1 p.490).
5. **Bẫy tự động lùi về HPO của Autopilot Auto-Mode:** Nếu Autopilot không thể đọc được kích thước dataset trên S3 (bucket nằm trong VPC hạn chế, `ManifestFile`, hoặc `S3Uri` chứa `> 1000` items), nó sẽ âm thầm mặc định chọn **HPO mode** thay vì Ensembling ngay cả khi dataset `< 100MB` (PDF1 p.496).
6. **Bẫy `LoRA` vs. Adapter Layers & Distillation vs. Quantization:** **`LoRA`** chèn các ma trận hạng thấp khả huấn (thường vào trọng số attention) trong khi giữ nguyên mô hình gốc đóng băng — nó *không* phải là một lớp adapter gắn thêm lên đỉnh mô hình. **`Model Distillation`** huấn luyện một *mô hình student mới nhỏ hơn* trên dữ liệu tổng hợp từ teacher — nó *không* phải là quantization (lượng tử hóa) hay pruning (cắt tỉa) (PDF1 p.555, p.558).
7. **Bẫy `Catastrophic Forgetting`:** Fine-tuning quá đà trên dữ liệu miền hẹp giúp cải thiện tác vụ đích nhưng âm thầm phá hỏng khả năng suy luận chung, viết code và làm theo chỉ dẫn — luôn trộn thêm dữ liệu tổng quát (vd: Nova data mixing), giữ LR/epochs vừa phải, và đánh giá cả hai bộ benchmark mục tiêu lẫn tổng quát (PDF1 p.557).
8. **Bẫy chiều đo của `ROUGE` vs. `BLEU`:** **`ROUGE`** đo **Recall** (độ phủ) của n-gram (tóm tắt/dịch thuật); **`BLEU`** đo **Precision** (độ chính xác) của n-gram kèm **Brevity Penalty (phạt câu trả lời quá ngắn)** (dịch thuật) (PDF1 p.634–635).
9. **Bẫy thông tin xác thực Bedrock (Bedrock Credentials Trap):** Dùng **IAM roles / temporary credentials** cho môi trường production; **Bedrock API Keys** (ngắn hạn tối đa 12h, dài hạn chỉ dùng cho dev) chỉ phục vụ thử nghiệm nhanh cho lập trình viên (PDF1 p.551).
10. **Bẫy `Accuracy Paradox` (nghịch lý độ chính xác trên dữ liệu lệch lớp):** Accuracy rất cao (vd: 99.9%) trên dữ liệu mất cân bằng là vô nghĩa; hãy chuyển sang Precision, Recall, `F1`, hoặc `PR-AUC` (PDF1 p.465, p.480).
