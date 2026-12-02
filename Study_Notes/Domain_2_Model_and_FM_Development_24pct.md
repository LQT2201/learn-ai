# Domain 2: ML Model and Foundation Model (FM) Development (24%)

**Exam:** AWS Certified Machine Learning Engineer – Associate (`MLA-C02`)  
**Domain Weighting:** 24% of scored content  
**Source Grounding:** All facts, parameters, architectures, limits, and comparisons below are grounded in the course slide decks (`PDF1` and `PDF2`).

---

## Domain Overview & Key `MLA-C02` Shifts

Domain 2 covers selecting the right modeling approach (Managed AI Services, SageMaker built-in/custom algorithms, or Foundation Models), training/fine-tuning/customizing models at scale, and evaluating both traditional ML and Generative AI systems (PDF1 p.258–640; PDF2 p.41–87).

### Key `MLA-C02` Shifts Highlighted in Slides
- **`[NEW MLA-C02]` Generative AI & Foundation Models (FMs):** Heavy emphasis on Transformer self-attention mechanics, LLM decoding controls (`temperature`, `top_p`, `top_k`), Amazon Bedrock APIs (`bedrock`, `bedrock-runtime`, `bedrock-agent`, `bedrock-agent-runtime`), Prompt Engineering & Bedrock Prompt Management, Fine-Tuning vs. Continued Pre-Training vs. LoRA vs. Model Distillation, and Catastrophic Forgetting (PDF1 p.522–559, p.590–595).
- **`[NEW MLA-C02]` Cost-Effective FM Routing & Evaluation:** Intelligent Prompt Routing / dynamic routing by query complexity, measuring price:performance ratio, ROUGE/BLEU/BERTScore, LLM-as-a-Judge, RAG evaluation jobs, and Bedrock Model Evaluations (PDF1 p.626–640).
- **Updated Tooling Lifecycle:**
  - **SageMaker Debugger** is in **maintenance mode**; convergence troubleshooting and observability now center on **SageMaker AI with MLflow** (experiment tracking/lineage), **TensorBoard on SageMaker AI** (curves, gradients, weights), and **Amazon CloudWatch** (CPU/GPU/memory/disk metrics) (PDF1 p.502–503, p.506–507).
  - **SageMaker Training Compiler** is **no longer maintained** (PDF1 p.509).
  - **Amazon Quick** (including **Quick Sight**, **Quick Index**, **Quick Flows**, **Quick Automate**, **Quick Research**) is the successor to Amazon Q Business and QuickSight (PDF1 p.279–284).
  - **S3 Fast File Mode** has mainly replaced legacy **Pipe Mode** (PDF1 p.297).

---

## Task Statement 2.1: Choose Appropriate Modeling Approaches

### 1. AWS Managed AI Services (Managed AI vs. Custom ML)

Use **AWS Managed AI Services** when a pre-trained, serverless API fits your task without needing custom model architectures or training pipelines from scratch (PDF1 p.259):
- **Key Benefits:** Pre-trained ML services; built-in responsiveness, availability, redundancy across multiple AZs and Regions; specialized CPU/GPU hardware under the hood for cost savings; **token-based pricing** (pay for what you use) or **provisioned throughput** (predictable workloads, cost savings, predictable performance) (PDF1 p.259).
- Choose **Custom ML (SageMaker AI)** or **Bedrock Custom Models** when you need custom algorithms, specialized tabular modeling, pixel-level/domain-specific computer vision beyond managed APIs, or full control over training/hyperparameters/data pipelines (PDF1 p.289, p.295; PDF2 p.58, p.64).

| Managed AI Service | Core Purpose & Features | Customization Options | Key Exam Details |
| :--- | :--- | :--- | :--- |
| **Amazon Comprehend** | Serverless NLP: language detection, key phrases, NER (people, places, orgs, dates), sentiment, tokenization/POS, topic grouping (PDF1 p.260, p.262). | **Custom Classification** (sync real-time or async batch; text, PDF, Word, images) & **Custom Entity Recognition** (business terms like policy numbers) (PDF1 p.261, p.263). | Built-in model versioning; cross-account custom model copy in **same Region** via IAM policy + ARN, Region, optional KMS key (PDF1 p.264). |
| **Amazon Translate** | Natural, accurate language translation; localize websites/apps and translate large text volumes (PDF1 p.265). | — | Use when you need managed text translation rather than training Seq2Seq (PDF1 p.265). |
| **Amazon Transcribe** | Automatic Speech Recognition (ASR) speech-to-text; **PII Redaction**; Automatic Language Identification; **Toxicity Detection** (speech tone/pitch + text cues for harassment, hate speech, threat, abuse, profanity, insult, graphic) (PDF1 p.266–267). | **Custom Vocabularies** (words, brand names, acronyms, pronunciation hints) + **Custom Language Models** (domain-specific text corpus for context) (PDF1 p.268). | Use **both** Custom Vocabularies and Custom Language Models for highest transcription accuracy on domain speech (PDF1 p.268). |
| **Amazon Polly** | Deep-learning text-to-speech (TTS) for lifelike talking apps (PDF1 p.269). | **Lexicons** (e.g., `AWS` -> "Amazon Web Services"), **SSML** (`<break>`, pronunciation), **Speech marks** (word/sentence start/end for lip-syncing/highlighting) (PDF1 p.270). | Voice engines: generative, long-form, neural, standard (PDF1 p.270). |
| **Amazon Rekognition** | Image & video ML: labeling, content moderation, text detection, face detection/analysis (gender, age range, emotions), face search/verification, celebrity recognition, pathing (PDF1 p.271). | **Custom Labels** (logos/products on shelves; needs only a **few hundred images or less** in S3) & **Custom Moderation Adaptors** (PDF1 p.272–273). | Content Moderation (`DetectModerationLabels` API) reduces human review to **1–5%** of total content volume (PDF1 p.273–274). |
| **Amazon Lex** | Multi-language voice and text chatbots (PDF1 p.275). | Integrates with AWS Lambda, Connect, Comprehend (PDF1 p.275). | Understands user **intent** to invoke Lambda fulfillment and prompts for missing **slots** (input parameters) (PDF1 p.275). |
| **Amazon Textract** | Extracts text, handwriting, **forms, and tables** from scanned documents (PDFs, images) (PDF1 p.278). | — | Key use cases: invoices, financial reports, medical records, insurance claims, tax forms, IDs/passports (PDF1 p.278). |
| **Amazon Quick** *(Successor to Q Business)* | Enterprise agentic AI assistant built on Bedrock (your data is **never used to train models**) (PDF1 p.279). | **Quick Index** (managed RAG from S3, SharePoint, OneDrive, Google Drive, Confluence, Web Crawler), **Quick Research**, **Quick Flows**, **Quick Automate** (human approvals), **Quick Sight** (30+ structured sources: Redshift, Athena, RDS, Snowflake), **Spaces**, **Apps** (no-code natural language web apps) (PDF1 p.280, p.282–283). | **IAM Identity Center** enforces document-level access permissions; **Actions** provide 100+ connectors (Jira, ServiceNow, Salesforce, Slack, Outlook) plus **MCP & OpenAPI** custom connectors (PDF1 p.281–282). |
| **Amazon Personalize** *(low-priority/out-of-scope in MLA-C02)* | Fully managed real-time personalized recommendations and re-ranking using pre-built recipes (`USER_PERSONALIZATION`, `PERSONALIZED_RANKING`, `POPULAR_ITEMS`, `RELATED_ITEMS`, `PERSONALIZED_ACTIONS`, `USER_SEGMENTATION`) (PDF1 p.276–277). | — | Low-priority / out-of-scope for `MLA-C02` focus; covered in slides only as a legacy managed service overview (PDF1 p.276–277). |

---

### 2. AWS AI Hardware Selection (EC2 Instances)

Choose compute hardware based on workload phase (training vs. inference), model scale, and cost-performance (PDF1 p.285–287, p.444–445, p.521):

| Hardware / Instance Family | Purpose & Specs from Slides | Key Cost / Performance Characteristics |
| :--- | :--- | :--- |
| **GPU Instances (`P` series)** | Deep learning training & HPC: `P2` (up to 16 K80 GPUs), `P3` (up to 8 Tesla V100 GPUs), `P4d` (A100 "UltraClusters", 8 GPUs on `ml.p4d.24xlarge`), `P4de` (400 Gbps networking, 80GB GPU memory), `P5` (PDF1 p.287, p.444, p.515, p.521). | Standard NVIDIA GPU compute for large-scale DL training and multi-GPU/multi-node clusters (PDF1 p.287, p.444, p.521). |
| **GPU Instances (`G` series)** | Graphics/ML training & inference: `G3` (4 M60 GPUs), `G4dn`, `G5`, `G5g` (AWS Graviton2 + NVIDIA T4G Tensor Core GPUs; not in EMR), `G6` (PDF1 p.287, p.313, p.444). | Versatile GPU instances for single/multi-GPU training and cost-effective GPU inference (PDF1 p.287, p.348, p.353). |
| **AWS Trainium (`Trn1`, `Trn1n`)** | Custom AWS ML training chip for deep learning on **100B+ parameter** models; `Trn1` has 16 Trainium accelerators + **800 Gbps EFA**; `Trn1n` has **1600 Gbps** bandwidth (PDF1 p.287, p.445). | **50% cost reduction** when training models; lowest environmental footprint alongside Inferentia (PDF1 p.287, p.445). |
| **AWS Inferentia (`Inf1`, `Inf2`)** | Custom AWS ML chip purpose-built for high-performance, low-cost inference (PDF1 p.287, p.445). | Up to **4x throughput** and **70% cost reduction**; lowest environmental footprint alongside Trainium (PDF1 p.287, p.445). |

---

### 3. SageMaker AI Workflow, Input Modes & Storage Options

In SageMaker AI, training jobs pull data from S3 (or Athena, EMR, Redshift, Amazon Keyspaces, or Apache Spark integration), run in an ECR training container on ML compute, and write model artifacts to S3 for deployment via **persistent real-time endpoints**, **SageMaker Batch Transform**, **Inference Pipelines**, **SageMaker Neo** (edge/cloud compilation up to 25x speedup without accuracy loss), **Elastic Inference**, **Auto Scaling**, or **Shadow Testing** (PDF1 p.290, p.293–296; PDF2 p.78–80).

#### SageMaker AI Input Modes & Storage Options (PDF1 p.297)

| Mode / Storage | How It Works | Best For / Constraints |
| :--- | :--- | :--- |
| **S3 File Mode** *(Default)* | Copies full training dataset from S3 into the container's local disk before training starts. | Small-to-medium datasets; needs enough local EBS/disk space; slower startup on huge datasets. |
| **S3 Fast File Mode** | Streams data directly from S3 like Pipe mode so training starts immediately without waiting to download. | **Preferred streaming mode**; supports random access, **works best with sequential access**; supports File/Fast File/Pipe with S3 Express One Zone. |
| **Pipe Mode** | Streams data directly from S3 to the algorithm container. | Mainly **replaced by Fast File Mode** (some legacy built-in algorithms like LDA require RecordIO for Pipe mode) (PDF1 p.297, p.374). |
| **Amazon S3 Express One Zone** | High-performance S3 storage class in a single AZ. | Works with File, Fast File, and Pipe modes for high-throughput single-AZ access. |
| **Amazon FSx for Lustre** | High-performance POSIX file system scaling to **100s of GB/s throughput** and **millions of IOPS** with low latency. | Huge datasets/distributed DL needing shared high-speed storage; **single AZ, requires VPC**. |
| **Amazon EFS** | Managed elastic NFS file system. | **Requires data already in EFS** and **requires VPC**. |

---

### 4. SageMaker AI Built-In Algorithms Cheat Sheet

> [!NOTE]
> `RecordIO-protobuf` (often `Float32`) is SageMaker's preferred/optimized format for many built-in algorithms, though CSV, JSON Lines, Parquet, libsvm, and image formats are used depending on the algorithm (PDF1 p.293, p.301–404).

| Algorithm | Problem Type & Core Mechanism | Expected Input Format & Modes | Key Hyperparameters | Instance Recommendations |
| :--- | :--- | :--- | :--- | :--- |
| **Linear Learner** *(PDF1 p.299–304)* | Supervised **regression** & **classification** (binary or multi-class via linear threshold); uses SGD/Adam/AdaGrad, optimizes multiple models in parallel, auto-normalizes, needs shuffled data. | **RecordIO-wrapped protobuf (`Float32` only!)** or **CSV** (first column = label); File or Pipe mode. | `balance_multiclass_weights`, `learning_rate`, `mini_batch_size`, `L1`, `wd` (L2 weight decay), `target_precision` / `target_recall` with `binary_classifier_model_selection_criteria`. | Single or multi-machine CPU or GPU (**multi-GPU does not help**). |
| **XGBoost** *(PDF1 p.306–313)* | Supervised **classification & regression** using gradient-boosted decision trees (sequential error correction). Models serialized with Pickle. | **CSV**, **libsvm**, **RecordIO-protobuf**, **Parquet** (distributed GPU in 1.5+ works **only with CSV or Parquet**). | `subsample`, `eta` (shrinkage), `gamma` (min loss reduction), `alpha` (L1), `lambda` (L2), `eval_metric` (AUC, error, rmse), `scale_pos_weight` (`sum(neg)/sum(pos)` for class imbalance), `max_depth`, `tree_method=gpu_hist`, `use_dask_gpu_training`. | **Memory-bound** -> **`M5`** CPU; GPU 1.2+: `P2`/`P3`/`G4dn`/`G5` (`gpu_hist`); 1.5+: distributed GPU (`fully_replicated`). |
| **LightGBM** *(PDF1 p.314–318)* | Supervised **classification, regression, ranking**; Gradient Boosting Decision Tree with GOSS & Exclusive Feature Bundling. | **txt / CSV** required for both training and inference (train + optional validation channel). | `learning_rate`, `num_leaves`, `feature_fraction`, `bagging_fraction`, `bagging_freq`, `max_depth`, `min_data_in_leaf` (prevents overfitting). | Single or multi-instance CPU (`instance_count`). **Memory-bound** -> **`M5`, not `C5`**. |
| **Seq2Seq** *(PDF1 p.319–324)* | Sequence-to-sequence **machine translation, text summarization, speech-to-text** using RNNs/CNNs with attention. | **RecordIO-Protobuf with integer tokens** (unusual—integers, not floats) + vocabulary files; train + validation channels. | `batch_size`, `optimizer_type` (`adam`, `sgd`, `rmsprop`), `learning_rate`, `num_layers_encoder`, `num_layers_decoder`; optimize on accuracy, **BLEU score**, or perplexity. | **GPU only** (`P3`), **single machine only** (multi-GPU on one machine OK). |
| **DeepAR** *(PDF1 p.325–330)* | **1D time-series forecasting** using RNNs across many related series; captures frequencies & seasonality. | **JSON Lines** (Gzip or Parquet) with `start`, `target`, optional `dynamic_feat`, `cat`. Include entire series; hold out tail for eval; keep prediction length $\le 400$. | `context_length` (lags 1 year even if shorter than seasonality), `epochs`, `mini_batch_size`, `learning_rate`, `num_cells`. | CPU (`ml.c4.2xlarge`/`4xlarge`) or GPU (single/multi-machine; GPU helps only for large models or `mini_batch_size > 512`). **CPU-only for inference**. |
| **BlazingText** *(PDF1 p.331–336)* | 1) Supervised **text classification** (sentence labels); 2) Unsupervised **Word2vec** word embeddings (**words only**, not sentences/docs). | Supervised: 1 sentence/line starting with `__label__<label>` or **augmented manifest text format**. Word2vec: 1 sentence/line plain text. | Word2vec: `mode` (`cbow`, `skipgram`, `batch_skipgram`), `learning_rate`, `window_size`, `vector_dim`, `negative_samples`. Text clf: `epochs`, `learning_rate`, `word_ngrams`, `vector_dim`. | `cbow`/`skipgram`: single CPU/GPU (`ml.p3.2xlarge`); `batch_skipgram`: single/multi CPU; Text clf: `C5` if `< 2GB`, single GPU (`ml.p2.xlarge`/`ml.p3.2xlarge`) if larger. |
| **Object2Vec** *(PDF1 p.337–342)* | Generalization of Word2vec: learns **low-dimensional dense embeddings** for arbitrary object pairs (nearest neighbors, clustering, recommendations, genre prediction). | **JSON Lines** (shuffled) with **integer-tokenized pairs** (`label`, `in0`, `in1`). Dual encoders (`hcnn`, `bilstm`, `pooled_embedding`) + comparator + FFNN. | `enc1_network`, `enc2_network`, dropout, early stopping, epochs, learning rate, batch size, optimizer, weight decay. | **Single machine only** (CPU `ml.m5.*` or GPU `P2`/`P3`/`G4dn`/`G5`, multi-GPU OK). Inference: `ml.p3.2xlarge`; set `INFERENCE_PREFERRED_MODE` env var for embeddings. |
| **Object Detection** *(PDF1 p.343–348)* | Detects & classifies all objects in an image with **bounding boxes** + confidence scores (MXNet SSD with VGG-16/ResNet-50, or TF ResNet/EfficientNet/MobileNet). | MXNet: **RecordIO** or **JPG/PNG** + JSON annotation file (width/height/depth, bounding boxes, categories). Transfer learning supported. | `mini_batch_size`, `learning_rate`, `optimizer` (`sgd`, `adam`, `rmsprop`, `adadelta`). | **GPU for training** (`ml.p2`/`p3`/`G4dn`/`G5`, multi-GPU & multi-machine OK); **CPU or GPU for inference** (`M5`, `P2`, `P3`, `G4dn`). |
| **Image Classification** *(PDF1 p.349–353)* | Assigns **one or more labels to a whole image** (no bounding boxes). MXNet (default 3-channel `224x224` ImageNet) or TF Hub (MobileNet, Inception, ResNet, EfficientNet); full or transfer learning. | Image formats / RecordIO (full training or transfer learning initializing top FC layer randomly). | Batch size, learning rate, optimizer, weight decay, `beta1`, `beta2`, `eps`, `gamma`. | **GPU for training** (`ml.p2`, `p3`, `g4dn`, `g5`, multi-GPU & multi-machine OK); **CPU or GPU for inference** (`m5`, `p2`, `p3`, `g4dn`, `g5`). |
| **Semantic Segmentation** *(PDF1 p.354–359)* | **Pixel-level object classification** producing a segmentation mask (autonomous driving, medical imaging, robotics). Built on MXNet Gluon CV: **FCN, PSP, DeepLabV3** with **ResNet50/ResNet101** backbones. | **JPG images + PNG annotations** + label maps; **augmented manifest image format** supported for Pipe mode; **JPG** for inference. | `epochs`, `learning_rate`, `batch_size`, `optimizer`, `algorithm`, `backbone`. | GPU for training (`ml.p2`, `p3`, `g4dn`, `g5`, multi-GPU & multi-machine OK); CPU or GPU for inference (`m5`, `p2`, `p3`, `g4dn`, `g5`) *(note: PDF1 p.359 header mislabels this slide as "Image Classification: Instance Types")*. |
| **Random Cut Forest (RCF)** *(PDF1 p.360–365)* | **Unsupervised anomaly detection** (time-series spikes, periodicity breaks); assigns anomaly scores; also in Kinesis Analytics for streaming. | **RecordIO-protobuf** or **CSV** (File or Pipe mode); optional test channel for labeled precision/recall/F1. | `num_trees` (more reduces noise), `num_samples_per_tree` (choose so $1/\text{num\_samples\_per\_tree} \approx$ anomaly ratio). | **Does not use GPUs** -> CPU (`M4`, `C4`, `C5`); inference `ml.c5.xl`. |
| **Neural Topic Model (NTM)** *(PDF1 p.366–371)* | **Unsupervised topic modeling** via Neural Variational Inference (latent topics from co-occurring words). | 4 channels (`train` required; `validation`, `test`, `auxiliary` for vocab optional); **RecordIO-protobuf** or **CSV** (integer word counts); File or Pipe mode. | `num_topics`, `mini_batch_size`, `learning_rate` (lowering reduces validation loss at cost of time). | CPU or GPU (**GPU recommended for training**; **CPU OK/cheaper for inference**). |
| **LDA** *(PDF1 p.372–377)* | **Unsupervised topic modeling** (Latent Dirichlet Allocation—not deep learning; also customer purchase clustering, music harmonic analysis). Scored via per-word log likelihood. | `train` + optional `test` channel; **RecordIO-protobuf** or **CSV** (word counts); **Pipe mode only with RecordIO**. | `num_topics`, `alpha0` (smaller = sparse topic mixtures; $> 1.0$ = uniform mixtures). | **Single-instance CPU training** (cheaper/more efficient than NTM). |
| **KNN** *(PDF1 p.378–383)* | Simple supervised **classification** (mode of K neighbors) or **regression** (mean of K neighbors); includes dimensionality reduction (`sign` or `fjlt`) to avoid curse of dimensionality. | **RecordIO-protobuf** or **CSV** (first column = label); File or Pipe mode; test channel emits accuracy or MSE. | `k`, `sample_size`. | CPU (`ml.m5.2xlarge`) or GPU (`ml.p2.xlarge`). Inference: **CPU for lower latency**, **GPU for higher throughput on large batches**. |
| **K-Means** *(PDF1 p.384–389)* | **Unsupervised clustering** into $k$ groups via Euclidean distance; initializes via random or `k-means++`, creates extra centers $K = k \cdot x$, reduces via Lloyd's method. | `train` (`ShardedByS3Key`) + optional `test` (`FullyReplicated`); **RecordIO-protobuf** or **CSV**; File or Pipe. | `k` (use **elbow method** on within-cluster sum of squares), `mini_batch_size`, `extra_center_factor`, `init_method`. | **CPU recommended**; GPU uses **only 1 GPU per instance** (`ml.g4dn.xlarge`, `p2`, `p3`, `g4dn`, `g4`). |
| **PCA** *(PDF1 p.390–395)* | **Unsupervised dimensionality reduction** via covariance matrix + SVD; first component captures largest variance. | **RecordIO-protobuf** or **CSV**; File or Pipe mode. | `algorithm_mode` (`regular` for sparse/moderate data; `randomized` approximation for huge datasets), `subtract_mean` (unbias data). | CPU or GPU (depends on input data specifics). |
| **Factorization Machines** *(PDF1 p.396–401)* | Supervised **classification or regression on sparse data** (click prediction, recommendations); captures **pair-wise interactions** (e.g., user $\leftrightarrow$ item). | **RecordIO-protobuf with `Float32` only** (CSV impractical for sparse matrices). | Init methods (`uniform`, `normal`, `constant`) for bias, factors, and linear terms. | **CPU recommended** (**GPU works only with dense data**). |
| **IP Insights** *(PDF1 p.402–407)* | **Unsupervised anomaly detection** for IP address usage (anomalous logins/resource creation); hashes & embeds entities/IPs, auto-generates negative pairs. | **CSV only** (`Entity, IP`)—user names/account IDs need no preprocessing; optional validation channel (emits AUC). | `num_entity_vectors` (hash size: set to **2x unique entity count**), `vector_dim` (too large = overfitting), epochs, learning rate, batch size. | **GPU recommended** (`ml.p3.2xlarge`+, multi-GPU OK); CPU size depends on `vector_dim` and `num_entity_vectors`. |

---

### 5. `[NEW MLA-C02]` Foundation Models vs. Traditional ML, SageMaker JumpStart & Cost-Effective Model Selection

- **Foundation Models (FMs) & Transfer Learning (PDF1 p.440–443, p.543–545):**
  - FMs are massive pre-trained Transformer models (hundreds of billions of parameters) that can be used as-is, prompted, or fine-tuned rather than trained from scratch (PDF1 p.441, p.443, p.543).
  - **Traditional ML vs. FMs:** Use traditional SageMaker algorithms (XGBoost, LightGBM, Linear Learner, DeepAR, RCF) for structured/tabular prediction, time-series forecasting, and low-cost anomaly detection; use FMs for unstructured language/multimodal reasoning, summarization, Q&A, chat, code generation, and image generation (PDF1 p.298–407, p.535, p.543–544).
  - **AWS Base Foundation Models in Amazon Bedrock (PDF1 p.544):**
    - **AI21 Labs Jurassic-2:** Multilingual LLMs (Spanish, French, German, Portuguese, Italian, Dutch).
    - **Anthropic Claude:** Conversations, Q&A, workflow automation.
    - **Stability AI Stable Diffusion:** Image, art, logo, and design generation.
    - **Meta Llama:** Open-weight LLM family.
    - **Amazon Titan:** Text summarization, text generation, Q&A, embeddings, personalization, search.
- **Amazon SageMaker JumpStart & Hugging Face (PDF1 p.441–442, p.545; PDF2 p.42–48):**
  - Provides **pre-trained FMs** (Hugging Face text generation models such as Falcon, Flan, BloomZ, GPT-J; Stable Diffusion; Amazon Alexa multilingual encoder/decoder LLM), **built-in algorithms**, and **end-to-end pre-built solutions** (data processing pipelines + pre-built models + deployment configs for fraud detection, demand forecasting, etc.) (PDF1 p.545; PDF2 p.43–44, p.48).
  - Supports **Hugging Face Deep Learning Containers (DLCs)** (e.g., fine-tuning BERT/DistilBERT) (PDF1 p.441–442).
  - Deploy via **SageMaker Studio UI** or **SageMaker Python SDK**; customize via **Prompt Engineering**, **Fine-Tuning**, or **Hyperparameter Tuning** (PDF2 p.45–47).
- **Cost-Effective Model Selection & Price:Performance Ratio (PDF1 p.627–628):**
  - **Cost / Capability Tradeoff:** Avoid defaulting to the largest, most expensive FM. If intelligence comes from **RAG and tool usage**, a smaller model often suffices; use smaller models for pre-processing tasks (summarization, compression, classification, chunking) (PDF1 p.627).
  - **Tiered Usage / Dynamic Routing (Intelligent Prompt Routing):** Route incoming queries to small, medium, or large models based on query complexity. Available as **Intelligent Prompt Routing in Amazon Bedrock**, or implemented via conditional **Bedrock Flows**, **AWS Lambda**, **Agent Squad**, **Strands**, or a complexity-scoring router agent (PDF1 p.627).
  - **Measuring Price:Performance Ratio:** Use **Amazon Bedrock Evaluations** (human judges, LLM judges, or predefined metrics) with its **compare** feature to visualize model quality across your prompt dataset, paired with **token counting** to estimate or track actual cost (PDF1 p.628).

---

## Task Statement 2.2: Train, Fine-tune, and Customize Models

### 1. Deep Learning Fundamentals

#### Activation Functions (PDF1 p.414–424)
Non-linear activation functions enable backpropagation (useful derivatives) and multi-layer representations (linear activations collapse to a single layer) (PDF1 p.415–417):
- **Linear / Binary Step:** Linear cannot do backprop; Binary step has vertical slopes (no calculus/backprop) and is binary only (PDF1 p.415–416).
- **Sigmoid (Logistic):** Maps to $[0, 1]$; smooth; allows multi-label outputs; suffers from **vanishing gradient** and high compute cost (PDF1 p.418, p.423).
- **Tanh (Hyperbolic Tangent):** Maps to $[-1, 1]$; generally preferred over sigmoid; **RNNs do well with Tanh**; still suffers from vanishing gradient (PDF1 p.418, p.424).
- **ReLU (Rectified Linear Unit):** Fast and easy to compute; default starting point; fixes vanishing gradient for positive inputs, but zero/negative inputs cause the **"Dying ReLU" problem** (PDF1 p.419, p.424).
- **Leaky ReLU / PReLU / ELU:** **Leaky ReLU** adds a small negative slope to solve dying ReLU; **PReLU** learns the negative slope via backprop (PDF1 p.420–422).
- **Swish / Maxout:** **Swish** (Google) benefits very deep networks (**40+ layers**); **Maxout** generalizes ReLU but doubles trainable parameters (PDF1 p.422, p.424).
- **Softmax:** Final output layer for **mutually exclusive multi-class classification**—converts logits into class probabilities summing to 1 (PDF1 p.423–424).

#### Neural Network Architectures & Ensembles (PDF1 p.413, p.425–439, p.482–486)
- **CNNs (Convolutional Neural Networks):** **Feature-location invariant**; use overlapping local receptive fields (filters) for images, sentence classification, sentiment, translation. Typical Keras pattern: `Conv2D -> MaxPooling2D -> Dropout -> Flatten -> Dense -> Dropout -> Softmax` (`Conv1D`/`Conv3D` also available) (PDF1 p.425–428). Specialized architectures: **LeNet-5** (handwriting), **AlexNet** (deeper image classification), **GoogLeNet** (inception modules), **ResNet** (skip connections for very deep networks) (PDF1 p.430).
- **RNNs / LSTMs / GRUs:** Model arbitrary-length sequences & time series (seq2seq, seq2vec, vec2seq, encoder-decoder); trained via **Backpropagation Through Time (BPTT)** or **truncated BPTT** (PDF1 p.432–437). Vanilla RNNs dilute early state; **LSTM** cells maintain separate short-term and long-term states; **GRU** cells simplify LSTMs with comparable performance. Very sensitive to topologies/hyperparameters and hard to converge (PDF1 p.438–439).
- **Vanishing & Exploding Gradients (PDF1 p.456–459):** Slopes approaching zero stall learning in deep nets/RNNs; opposite is exploding gradients (`NaN`/Inf loss). Fixes: **LSTM**, **ResNet skip connections**, **ReLU**, **multi-level hierarchy**, **ensemble of shorter networks**; **Gradient Checking** numerically verifies derivatives during debugging (PDF1 p.457–459).
- **Learning Rate & Batch Size Mechanics (PDF1 p.447–450):**
  - Too high LR $\rightarrow$ overshoots optimal solution; too low LR $\rightarrow$ slow convergence.
  - **Small batch size** $\rightarrow$ escapes local minima more easily; **too-large batch size** $\rightarrow$ can get stuck in wrong solution at random.
- **Regularization (Preventing Overfitting) (PDF1 p.451–455, p.460–463):**
  - Overfitting = high training accuracy, low validation/test accuracy.
  - **Dropout:** Randomly disables neurons during training (PDF1 p.454).
  - **Early Stopping:** Halts training when validation performance stops improving (PDF1 p.455).
  - **L1 vs. L2 Regularization:**
    - **L1** ($\lambda \sum |w_i|$): Drives weights to 0 $\rightarrow$ **feature selection & sparse output**, reduces dimensionality, computationally inefficient (PDF1 p.461–463).
    - **L2** ($\lambda \sum w_i^2$, weight decay): Keeps all features weighted $\rightarrow$ **dense output**, computationally efficient; better when all features matter (PDF1 p.461–463).
- **Bagging vs. Boosting (PDF1 p.482–486):**
  - **Bagging (e.g., Random Forest):** Random sampling with replacement into $N$ datasets; models train **in parallel**; **avoids overfitting** (PDF1 p.483–484, p.486).
  - **Boosting (e.g., XGBoost):** Weighted observations trained **sequentially** (each tree corrects previous errors); **generally yields higher accuracy** (PDF1 p.485–486).

---

### 2. SageMaker Training Mechanics & Large-Scale Distributed Training

#### Training Jobs: Built-in vs. Script Mode vs. Custom Docker Containers
- **Script Mode (PDF2 p.57–62):** Write custom Python training/inference code (`entry_point='train.py'`, `source_dir='code'`) on top of SageMaker's pre-built framework containers (TensorFlow, PyTorch, Scikit-Learn, XGBoost, Hugging Face). Avoids building Dockerfiles while allowing custom algorithms and dependencies (`estimator.fit()`, `estimator.deploy()`).
- **Custom Docker Containers (BYOC) (PDF2 p.63–64):** Package custom OS, libraries, and code in a `Dockerfile` meeting SageMaker container requirements and push to **Amazon ECR**. Gives full control when SageMaker doesn't natively support a framework, at the cost of managing container complexity.

#### Automatic Model Tuning (AMT / HPO) & Autopilot (AutoML)
- **Automatic Model Tuning (AMT) (PDF1 p.487–492; PDF2 p.49–56):**
  - Runs multiple training jobs over specified hyperparameter ranges to optimize a chosen objective metric; supports **EC2 Spot instances** for cost reduction (PDF2 p.51).
  - **Tuning Strategies:**

| Strategy | How It Works | Parallelism & Best Use Case |
| :--- | :--- | :--- |
| **Grid Search** | Brute-force tests every combination. | **Categorical parameters only**; computationally intensive (PDF1 p.492; PDF2 p.53). |
| **Random Search** | Randomly samples combinations independently. | **Full parallelism** (no dependence on prior runs); faster than grid search (PDF1 p.492; PDF2 p.54). |
| **Bayesian Optimization** | Treats tuning as a regression problem; learns from prior runs to pick next values. | Converges efficiently, but **limit concurrent jobs** so it can learn sequentially (PDF1 p.490, p.492; PDF2 p.55). |
| **Hyperband** | Allocates fixed resources dynamically, terminates underperforming runs early. | Iterative/epoch-based jobs (e.g., neural networks); **much faster than Random or Bayesian** (PDF1 p.492; PDF2 p.56). |

  - **AMT Features & Best Practices (PDF1 p.490–491):**
    - **Early Stopping (`Auto`):** Stops non-improving jobs early (requires algorithms emitting objective metric per epoch).
    - **Warm Start:** Resumes/informs tuning from prior jobs (`IDENTICAL_DATA_AND_ALGORITHM` or `TRANSFER_LEARNING`).
    - Limit number of hyperparameters tuned at once, narrow ranges, use **logarithmic scales** where appropriate, keep concurrency modest for Bayesian learning, ensure multi-instance jobs report a single accurate objective metric, and request quota increases for resource limits.
- **SageMaker Autopilot (AutoML) (PDF1 p.493–497):**
  - Automates preprocessing, algorithm selection, tuning, and infrastructure for **tabular CSV or Parquet** datasets (**binary classification, multiclass classification, regression**).
  - Generates a **model leaderboard** + inspectable **candidate notebooks**; provides **SHAP Baselines / Shapley Values** explainability.
  - **Modes:**
    - **HPO mode:** Picks from **Linear Learner, XGBoost, Deep Learning (MLPs)**; runs up to **100 trials** (Bayesian if `< 100MB`, Multi-fidelity if `> 100MB`) with early stopping.
    - **Ensembling mode:** Uses **AutoGluon** across wider tree/NN algorithms; runs **10 trials** combined via stacking ensemble.
    - **Auto mode:** Selects **Ensembling if `< 100MB`**, **HPO if `> 100MB`**. Defaults to **HPO** if dataset size cannot be read (S3 in VPC, `S3DataType=ManifestFile`, or `S3Uri` has `> 1000` items) (PDF1 p.496).

#### Large-Scale Training Optimization & Distributed Training (PDF1 p.509–521; PDF2 p.65–71)
- **Scale Up Before Scaling Out:** Max out a single multi-GPU instance (e.g., `ml.p4d.24xlarge` with 8 GPUs) before spanning multiple nodes (PDF1 p.515).
- **Managed Warm Pools:** Set `KeepAlivePeriodInSeconds` in resource config to retain provisioned instances and persistent cache across repeated training runs (requires service limit increase) (PDF1 p.510).
- **Checkpointing:** Periodically snapshots training state in `/opt/ml/checkpoint` synced to S3 (`checkpoint_s3_uri`, `checkpoint_local_path`) for fault recovery (essential with Spot) and troubleshooting (PDF1 p.512).
- **Cluster Health Checks & Automatic Restarts:** Automatically run on `ml.g` and `ml.p` instances (GPU health + NCCL verification); replaces faulty instances and restarts jobs upon SageMaker internal service errors (PDF1 p.514).
- **SageMaker Training Compiler:** Accelerated GPU training up to 50% in DLCs (`TrainingCompilerConfig()`)—**incompatible with SageMaker distributed training libraries** and **no longer maintained** (PDF1 p.509).
- **Distributed Data Parallelism (SMDDP) (PDF1 p.516–517; PDF2 p.67, p.69):**
  - Splits dataset across workers; each holds the full model and syncs gradients via **AllReduce** and **AllGather** (offloading inter-node comms to CPU to free GPUs).
  - Configure `smdpp` backend in `torch.distributed.init_process_group` and `distribution={"smdistributed": {"dataparallel": {"enabled": True}}}`.
  - Alternatives: PyTorch DDP (`pytorchddp`), `torchrun` (`torch_distributed`, requires `p3`, `p4`, or `trn1`), `mpirun`, DeepSpeed, Horovod.
- **SageMaker Model Parallelism (SMP / MPP) & Sharded Data Parallelism (PDF1 p.518–519; PDF2 p.68, p.70–71):**
  - Splits the model itself across GPUs/nodes when it exceeds single-GPU memory (e.g., LLMs). Interleaved pipelines work for TF/PyTorch; **SMP (`import torch.sagemaker as tsm; tsm.init()`) is PyTorch-only** and supports:
    - **Optimizer State Sharding** (useful for **> 1B parameters** with stateful optimizers like Adam/fp16).
    - **Activation Checkpointing** (clears and recomputes activations on backward pass—saves memory at compute cost).
    - **Activation Offloading** (`sm_activation_offloading` swaps activations to CPU).
    - **Tensor / Expert / Hybrid Parallelism** (`tensor_parallel_degree`, `expert_parallel_degree`, `hybrid_shard_degree`) and **Hybrid Parallelism** (`model_parallel` + `mpi` / `torch_distributed`).
- **EFA & MiCS (PDF1 p.520–521):**
  - **Elastic Fabric Adapter (EFA):** Low-latency HPC networking for NVIDIA GPUs using **NCCL + AWS OFI NCCL plugin** and `FI_PROVIDER="efa"`.
  - **MiCS (Minimize the Communication Scale):** SageMaker sharded data parallelism technique enabling **> 1T parameter** training with minimized communication overhead (e.g., on `P4de` with 400 Gbps networking and 80GB GPU memory).

---

### 3. `[NEW MLA-C02]` Transformer & Generative AI Fundamentals

- **Why Transformers Replaced RNNs (PDF1 p.524–527):** RNN encoder-decoder models compressed sequences through a single bottleneck vector and had to execute sequentially. Transformers replace RNNs with **Feed-Forward Neural Networks (FFNNs) + Self-Attention**, enabling **parallel processing** of entire input sequences on massive datasets.
- **Self-Attention & Multi-Headed Masked Attention (PDF1 p.528–534):**
  1. Learned weight matrices $W_q, W_k, W_v$ project each token embedding into **Query ($q$), Key ($k$), and Value ($v$)** vectors.
  2. **Scaled dot-product attention** multiplies $q \cdot k$ to score token relevance, then applies **Softmax** to normalize weights.
  3. **Masked Self-Attention** masks future tokens so decoders (e.g., **GPT**) cannot peek ahead when predicting the next token (whereas **BERT** uses bidirectional encoders with masked language modeling).
  4. Attention scores weight and sum the $v$ vectors into context-aware embeddings passed to FFNNs.
  5. **Multi-Headed Self-Attention** reshapes $q, k, v$ into matrices so multiple attention heads run in parallel.
- **Model Families (PDF1 p.537):**
  - **Decoder-only (GPT):** Autoregressive next-token prediction; trained on unlabeled text.
  - **Encoder-only (BERT):** Bidirectional representations (classification, NER).
  - **Encoder-Decoder (T5, Alexa LLM):** Sequence-to-sequence tasks (translation, summarization).
- **LLM Input/Output Processing & Inference Controls (PDF1 p.538–540):**
  - **Tokenization & Embeddings:** Text splits into integer tokens; embeddings map tokens into semantic vectors.
  - **Positional Encoding:** Uses an **interleaved sinusoidal function** to encode token order for arbitrary sequence lengths.
  - **Output Logits:** Final decoder vector multiplies token embeddings to produce next-token probabilities.

| LLM Parameter / Term | Meaning & Exam Tuning Behavior (PDF1 p.540) |
| :--- | :--- |
| **Temperature** | Controls randomness in selecting the next token. **Low temperature** = deterministic/consistent (factual/code/extraction); **High temperature** = more random/creative. |
| **Top P** | Probability threshold (nucleus sampling) for candidate token inclusion; **higher = more random**. |
| **Top K** | Fixed number ($K$) of top candidate tokens considered; **higher = more random**. |
| **Context Window** | Maximum number of tokens an LLM can process at once (input + context). |
| **Max Tokens** | Upper limit on total tokens (input or generated output). |

---

### 4. `[NEW MLA-C02]` Customizing Foundation Models in Amazon Bedrock

#### Bedrock APIs, IAM & Credentials (PDF1 p.547–551)
- **Four API Surfaces (PDF1 p.548):**
  - `bedrock`: Control plane (manage, deploy, train/fine-tune models).
  - `bedrock-runtime`: Inference (`Converse`, `ConverseStream`, `InvokeModel`, `InvokeModelWithResponseStream`).
  - `bedrock-agent`: Manage/deploy/train agents and knowledge bases.
  - `bedrock-agent-runtime`: Inference against agents/KBs (`InvokeAgent`, `Retrieve`, `RetrieveAndGenerate`).
- **Model Access & Auth (PDF1 p.549–551):** Request model access first (Amazon Titan auto-approves; third-party models require submission and bill third-party rates via AWS). Never use root; prefer **IAM roles / temporary credentials** (least privilege) for **production AWS workloads**, whereas **Bedrock API Keys** (bearer tokens: short-term max **12 hours**, long-term dev only) are for quick developer experimentation.

#### Prompt Engineering & Bedrock Prompt Management (PDF1 p.590–595)
- **Benefits:** Improves quality and safety, adds domain context/tools **without changing model weights** (PDF1 p.590).
- **Anatomy of a Prompt:** **Instructions** + **Context** + **Input data** + **Output indicator** (PDF1 p.591).
- **Best Practices:** Be clear and concise; include context; specify desired response type and put desired output format at the end; phrase input as a question; provide example responses; break complex tasks into sub-tasks; iterate/experiment (PDF1 p.592–593).
- **Prompting Techniques (PDF1 p.594):**
  - **Zero-shot:** No examples; relies on pre-trained knowledge.
  - **Few-shot:** Supplies input $\rightarrow$ desired output examples in the prompt.
  - **Chain of Thought (CoT):** Instructs the model to **"think step by step"** for multi-step reasoning.
- **Bedrock Prompt Management (PDF1 p.595):** Store, share, and **version** reusable prompts; parameterize inputs using double curly braces (`{{genre}}`, `{{number}}`); define **Prompt Variants** across models/configs; test in **Prompt Builder**; attach **Tools and Caching**; invoke inside **Bedrock Flows**.

#### Fine-Tuning, LoRA, Continued Pre-Training, Catastrophic Forgetting & Distillation

| Customization Method | Training Data Format | How Weights Change | Best Use Case & Key Exam Nuances |
| :--- | :--- | :--- | :--- |
| **Prompt Engineering** *(PDF1 p.590–595)* | Natural language instructions + optional few-shot examples. | **No weight updates** (stateless). | First choice! Fast iteration, formatting, tone, simple tasks without training cost. |
| **Fine-Tuning (Custom Models)** *(PDF1 p.553–554)* | **Labeled pairs** in S3: JSONL `{"prompt": "...", "completion": "..."}` (text) or S3 image paths + descriptions (image). Supported on **Titan, Cohere, Meta**. | Updates model weights (or adapter/LoRA weights) for task behavior. | Specific style/personality, classification, truth evaluation, saving prompt tokens long-term. Use **VPC + PrivateLink** for sensitive data. |
| **Low-Rank Adaptation (`LoRA`)** *(PDF1 p.555)* | Labeled fine-tuning pairs. | **Base model remains frozen**; trains lightweight **low-rank matrices** attached usually to **attention weights**, merged/added at inference. | Highly efficient for **storage, training, and inference**; **not** the same as adding a top adapter layer. |
| **Continued Pre-Training** *(PDF1 p.556)* | **Unlabeled domain text** (`{"input": "..."}`). | Continues pre-training objective on raw domain documents. | Familiarizing the FM with proprietary company docs/jargon so you don't need to stuff them into prompts. |
| **Model Distillation** *(PDF1 p.558–559)* | **Representative production prompts (JSONL)** $\rightarrow$ large **teacher** FM generates synthetic responses $\rightarrow$ validated/cleaned dataset trains smaller **student** FM. | Trains a **new, smaller student model** (unlike quantization/pruning which compress the original). | Lower inference **cost and latency** while retaining task-specific quality (Amazon Bedrock Model Distillation; Nova via SageMaker AI). |

- **Catastrophic Forgetting (PDF1 p.557):** Heavy fine-tuning on narrow or out-of-distribution data (e.g., legal docs) degrades general abilities (reasoning, coding, instruction following).
  - **Mitigation:** Mix in general data (e.g., **Nova "data mixing"**), use a **modest learning rate and fewer epochs**, and evaluate **both** the target task and retained general capabilities.
- **Preparing Data for Model Distillation (PDF1 p.559):**
  1. Start with **representative production prompts** (covering typical tasks, edge cases, domain scenarios, formatted for RAG/agents/classification/summarization as JSONL).
  2. Have the **teacher FM** generate synthetic responses.
  3. **Validate and clean** samples (relevance, correctness, coherence; remove bad examples; keep a **separate evaluation set**).
  4. Fine-tune the **student FM**.

---

## Task Statement 2.3: Analyze and Evaluate Performance of ML and AI Systems

### 1. Traditional ML Evaluation Metrics (PDF1 p.464–481)

| Metric | Formula / Definition | When to Choose on the Exam |
| :--- | :--- | :--- |
| **Accuracy** | $\frac{TP + TN}{TP + TN + FP + FN}$ | Balanced classes only. **Misleading on imbalanced data** (e.g., 99.9% accuracy by always predicting "no" for a rare disease) (PDF1 p.465). |
| **Recall** *(Sensitivity / TPR / Completeness)* | $\frac{TP}{TP + FN}$ | When **False Negatives (FN) are costly** (e.g., **fraud detection**, missing a true positive) (PDF1 p.473–474). |
| **Precision** *(Correct Positives)* | $\frac{TP}{TP + FP}$ | When **False Positives (FP) are costly** (e.g., **medical screening, drug testing**) (PDF1 p.475–476). |
| **Specificity** *(TNR)* | $\frac{TN}{TN + FP}$ | Measuring true negative rate (PDF1 p.477). |
| **F1 Score** | $\frac{2TP}{2TP + FP + FN} = 2 \cdot \frac{\text{Precision} \cdot \text{Recall}}{\text{Precision} + \text{Recall}}$ | Harmonic mean of Precision & Recall; when **both FP and FN matter** (PDF1 p.477). |
| **ROC Curve & ROC-AUC** | Plots TPR (Recall) vs. FPR across thresholds. AUC $\in [0.5, 1.0]$ ($0.5$ = random, $1.0$ = perfect). | Comparing classifiers overall; probability a random positive ranks above a random negative (PDF1 p.478–479). |
| **PR Curve (Precision-Recall)** | Plots Precision vs. Recall; higher AUC = better. | **Information retrieval & severe class imbalance** (searching huge doc collections for few relevant items where ROC looks deceptively small/skewed) (PDF1 p.480). |
| **Regression ($R^2$, RMSE, MAE)** | **$R^2$:** square of correlation coefficient; **RMSE:** Root Mean-Squared Error; **MAE:** Mean Absolute Error. | Continuous numerical predictions (PDF1 p.481). |

---

### 2. Training Observability, Debugging & Model Governance

#### Experiment Tracking & Observability Stack (PDF1 p.498–507; PDF2 p.73–76)
- **SageMaker Studio & SageMaker Experiments:** Visual ML IDE + Experiment hierarchy (**Experiment** $\rightarrow$ **Trials** [individual runs] $\rightarrow$ **Trial Components** [preprocessing, training, eval] $\rightarrow$ **Trackers** logging inputs, outputs, parameters, metrics, artifacts) (PDF1 p.498–500; PDF2 p.74–76).
- **MLflow on Amazon SageMaker AI (Managed Service) (PDF1 p.502, p.506):**
  - Open-source ML/GenAI platform managed inside SageMaker AI for **observability, evaluations, experiment tracking, tracing, AI gateway, model management, and deployment**.
  - Logs scalar metrics per step, hyperparameters, artifacts, and **model lineage**; compares runs side-by-side.
  - Integrates with **SageMaker Studio**, **SageMaker Model Registry**, **SageMaker AI Inference**, **IAM**, **CloudTrail**, and **EventBridge**.
- **TensorBoard on SageMaker AI (PDF1 p.502–503, p.507):** Inspects **model internals** (training/validation curves, gradient distributions, weight/bias histograms, model graph, lower-dimensional embedding projections, profiling); requires modifying the training script.
- **Amazon CloudWatch (PDF1 p.502–503):** Tracks **infrastructure & system metrics** (CPU, GPU, memory, disk utilization, dashboards, alarms).
- **SageMaker Debugger Status (PDF1 p.502):** Now in **maintenance mode**; use **MLflow + TensorBoard + CloudWatch** instead.

#### Model Convergence Troubleshooting Guide (PDF1 p.501, p.503)

| Observed Training Symptom | Likely Root Causes | Actionable Fix |
| :--- | :--- | :--- |
| **Loss doesn't decrease / plateaus early** | Learning rate too low, vanishing gradients, underfitting, bad training data. | Increase LR, switch to ReLU/LSTM/ResNet, inspect data quality. |
| **Loss oscillates wildly or diverges** | Learning rate too high, batch size too small, unstable optimization. | Lower LR, increase batch size, stabilize optimizer. |
| **Loss becomes `NaN` or infinite** | Exploding gradients, poor normalization or preprocessing. | Normalize/clean features, check gradients in TensorBoard. |
| **Validation stalls/worsens while training improves** | **Overfitting** (memorizing training set). | Add regularization (Dropout, L1/L2), Early Stopping, simplify model, add data. |
| **"Identical" runs behave very differently** | Unstable optimization, hyperparameter or data differences (e.g., shuffling with large batch). | Compare runs/params in **MLflow**; fix seeds/configs. |
| **Low or erratic CPU / GPU utilization** | Data loading bottlenecks; CPU/GPU/memory/disk starvation; wrong batch size. | Check **CloudWatch**, switch to **Fast File Mode** / FSx for Lustre, tune batch size. |

#### SageMaker Model Registry & SageMaker Clarify
- **SageMaker Model Registry (PDF1 p.504–505):** Catalogs models into **Model Groups** (and **Collections**), tracks versions and metadata, manages **approval status** (supporting human-intervention approval workflows), integrates with **SageMaker Pipelines**, **MLflow**, and **CI/CD** deployment automation.
- **SageMaker Clarify & Responsible AI (PDF2 p.82–87):**
  - **Bias Detection:** Pre-training and post-training bias analysis without scripts; visual reports; integrates with Data Wrangler balancing (**Random Undersampling**, **Random Oversampling**, **SMOTE**).
  - **Explainability:** **SHAP (SHapley Additive exPlanations)** for **global and local** feature attribution, aggregated feature importance charts, and SageMaker Experiments integration.
  - **Compliance & FM Evaluation:** Audit/transparency reports for regulated industries (healthcare, finance, insurance) aligned with **ISO 42001**; evaluates FMs on **accuracy, robustness, and toxicity** (including human-based evaluations); integrates with **SageMaker Model Monitor** for ongoing drift/behavior alerts.

---

### 3. `[NEW MLA-C02]` Foundation Model & GenAI Evaluation

Because Generative AI outputs are complex and **non-deterministic**, unit tests alone are insufficient (PDF1 p.630, p.640).

#### Evaluation Approaches (PDF1 p.626, p.630–633)
- **Human Evaluation & Humans-in-the-Loop (HITL):** Best for UX, contextual relevancy/sensitivity, creativity, and unexpected/complex cases (PDF1 p.630). Patterns: **Human augmentation** (AI drafts, human refines), **escalation criteria** (route low-confidence/high-risk outputs to experts), and lightweight **feedback collection** (API Gateway + Lambda + DynamoDB storing ratings for variant analysis) (PDF1 p.626).
- **Benchmark Dataset Evaluation:** SME-curated prompt/answer sets measuring **accuracy**, **speed/efficiency**, **scalability** (users, data, prompt/context length), and **context retrieval**; useful before human evals and for leaderboards, but only as good as the dataset (PDF1 p.631).
- **LLM-as-a-Judge:** A "trusted" evaluator model scores responses (relevancy, comprehensiveness, accuracy) against test prompts/reference context; beware shared blind spots/biases between judge and generator; especially effective for testing smaller efficiency-focused models (PDF1 p.632).
- **Hybrid Approaches:** Combining human and benchmark/automated evaluations exposes limitations of each (PDF1 p.633).

#### Automated GenAI Metrics: ROUGE vs. BLEU vs. BERTScore (PDF1 p.634–636)

| Metric | Primary Use Case | How It Measures Overlap / Similarity | Key Exam Distinction |
| :--- | :--- | :--- | :--- |
| **ROUGE** | **Text summarization**, machine translation | Counts overlapping units against reference text: **ROUGE-1** (unigrams), **ROUGE-2** (bigrams), **ROUGE-L** (longest common subsequence for narrative order/coherence). | **Recall-oriented** (fraction of reference units captured in generated output) (PDF1 p.634–635). |
| **BLEU** | **Machine translation** | Checks sentence-level n-gram precision against human reference translations; includes a **brevity penalty** against overly short outputs. | **Precision-oriented**; limited ability to assess fluency and grammar (PDF1 p.635). |
| **BERTScore** | Semantic text comparison | Uses **BERT embedding vectors** to measure **semantic similarity** between generated and ideal text. | **Tolerant of synonyms and paraphrasing** that preserve meaning (unlike exact n-gram matching in ROUGE/BLEU) (PDF1 p.636). |

#### Amazon Bedrock Model Evaluations (PDF1 p.638–639)
- **Automatic Evaluations:** Built-in task types (text generation, summarization, Q&A, classification), datasets, and metrics.
- **Human-Based Evaluations:** Humans compare outputs of **two models** on your prompt dataset using a **Cognito work team**.
- **LLM-as-a-Judge:** Evaluator model scores generator model on a JSONL prompt dataset in S3; supports **custom metrics** defined via judge prompts.
- **RAG Evaluation Jobs:**
  - **Retrieve-only:** Measures retrieval quality (**relevance** and **coverage**) from your RAG source.
  - **Retrieve-and-generate:** Measures end-to-end RAG response quality (**correctness, completeness, helpfulness, logical coherence**, etc.).

#### Deployment Validation Considerations (PDF1 p.640)
- **Synthetic User Workflows:** Simulate end-to-end app behavior pre- and post-deployment using **CloudWatch Synthetics (canaries)**, **Step Functions**, **EventBridge**, and **Lambda** (storing results in **S3 / Athena**, analyzed in **QuickSight**).
- **AI-Specific Output Validation:** Track **hallucination rate, semantic drift, faithfulness, and compliance** via **Bedrock Model Evaluations** or custom **Lambda + Step Functions**.
- **Response Consistency:** Verify style consistency and ensure output variability across a fixed test prompt dataset stays within an acceptable range.

---

## Exam Decision Rules (When to Choose X vs. Y) & Common Exam Traps

### Exam Decision Rules

| Scenario / Requirement | Choose This | Why / Instead Of |
| :--- | :--- | :--- |
| Standard NLP, OCR/forms, speech-to-text, TTS, image moderation, or enterprise Q&A with zero ML training | **Managed AI Services** (Comprehend, Textract, Transcribe, Polly, Rekognition, Quick) | Faster, serverless, AZ/Region redundant vs. building custom SageMaker models (PDF1 p.259–283). |
| Tabular classification/regression on structured CSV/Parquet (highest accuracy vs. simplicity) | **XGBoost / LightGBM** (or **Autopilot** for AutoML) | Outperform Linear Learner on non-linear tabular data; use `M5` (memory-bound), not `C5` (PDF1 p.307–318, p.495). |
| High-dimensional sparse matrix (click prediction, user-item pairs) | **Factorization Machines** (`RecordIO-protobuf Float32`, CPU) | Designed for sparse pairwise interactions; CSV is impractical and GPU only works on dense data (PDF1 p.397–401). |
| Anomaly detection on time-series metrics vs. anomalous user/account IP logins | **Random Cut Forest** (CPU only) vs. **IP Insights** (CSV `Entity, IP`, GPU) | RCF scores time-series spikes on CPU; IP Insights learns entity-IP embeddings without preprocessing (PDF1 p.361–365, p.403–407). |
| Multiple related 1D time-series forecasts | **DeepAR** (JSON Lines, CPU or GPU training, CPU inference) | Trains one global RNN across related series; keep prediction length $\le 400$ (PDF1 p.326–330). |
| Large S3 dataset where training startup is slow waiting for download | **S3 Fast File Mode** (or **FSx for Lustre** for 100s GB/s HPC in single-AZ VPC) | Fast File streams immediately from S3 and replaces legacy Pipe mode (PDF1 p.297). |
| Fast hyperparameter tuning for iterative deep learning (epoch-based) | **Hyperband** (over Bayesian / Random / Grid) | Dynamically allocates resources and stops poor runs early; much faster than Random/Bayesian (PDF1 p.492). |
| Model fits on 1 GPU, huge dataset vs. Model > single GPU memory (>1B params) | **SMDDP (`AllReduce`)** vs. **SMP / MPP** (+ EFA / MiCS for >1T params) | Data parallelism splits data; Model parallelism shards model/optimizer states/activations (PDF1 p.516–521; PDF2 p.67–68). |
| Cost-effective GenAI inference & training hardware on EC2 | **`Inf1`/`Inf2`** (inference: 70% savings, 4x throughput) & **`Trn1`/`Trn1n`** (training: 50% savings) | Purpose-built AWS chips beat general GPUs on price:performance and environmental footprint (PDF1 p.287, p.445). |
| Adapting an FM to your domain without modifying weights vs. permanent specialization | **Prompt Engineering / Bedrock Prompt Management** (or RAG) first $\rightarrow$ **LoRA / Fine-Tuning / Continued Pre-Training** | Prompting/RAG avoids training cost and catastrophic forgetting; use **Continued Pre-Training** for unlabeled text, **Fine-Tuning/LoRA** for labeled prompt-completion pairs (PDF1 p.553–557, p.590–595). |
| Reducing latency & inference cost of a large FM for a specific workload | **Model Distillation** (Teacher $\rightarrow$ synthetic data $\rightarrow$ Student) + **Intelligent Prompt Routing** | Trains a smaller task-specific student FM; route simple queries to small models and complex ones to large models (PDF1 p.558–559, p.627). |
| Evaluating summarization/translation with synonyms vs. exact n-grams | **BERTScore** (semantic) vs. **ROUGE** (recall) / **BLEU** (precision) | BERTScore uses embeddings so paraphrasing isn't penalized like exact n-gram overlap (PDF1 p.634–636). |
| False Negatives costly (fraud) vs. False Positives costly (drug test) vs. severe imbalance retrieval | **Recall** vs. **Precision** vs. **PR-AUC** | Recall catches positives; Precision avoids false alarms; PR-AUC outperforms ROC on skewed retrieval (PDF1 p.473–480). |

### Common Exam Traps
1. **SageMaker Debugger & Training Compiler Are Legacy/Deprecated:** Do not pick SageMaker Debugger for new observability architectures—it is in **maintenance mode** (use **MLflow** for experiment/metric tracking, **TensorBoard** for gradients/weights/curves, and **CloudWatch** for CPU/GPU/disk). Likewise, **SageMaker Training Compiler** is no longer maintained and is incompatible with SageMaker distributed training libraries (PDF1 p.502, p.509).
2. **Memory-Bound vs. Compute-Bound Instance Traps:** **XGBoost** and **LightGBM** are **memory-bound** (`M5`, *not* `C5`). **Random Cut Forest** and **LDA** cannot use GPUs at all (CPU only). **K-Means** only uses **1 GPU per instance** (`ml.g4dn.xlarge`), so CPU is usually recommended. **DeepAR** uses **CPU-only for inference** (PDF1 p.313, p.318, p.330, p.365, p.377, p.389).
3. **Input Format Traps:** **Seq2Seq** requires **integer tokens** in RecordIO-Protobuf (not floats); **Linear Learner** requires **`Float32`** in RecordIO-Protobuf (or CSV with label in column 1); **Factorization Machines** requires **`Float32` RecordIO-Protobuf** (GPU fails on sparse data); **LightGBM** requires **txt/CSV** for both training and inference; **IP Insights** takes **CSV only** (`Entity, IP`) (PDF1 p.301, p.316, p.321, p.398, p.404).
4. **AMT Bayesian Concurrency Trap:** Running too many parallel jobs in Bayesian optimization hurts its ability to learn sequentially from prior trials (PDF1 p.490).
5. **Autopilot Auto-Mode Fallback Trap:** If Autopilot cannot read the S3 dataset size (VPC-restricted S3 bucket, `ManifestFile`, or `> 1000` items in `S3Uri`), it silently defaults to **HPO mode** instead of Ensembling even for `< 100MB` datasets (PDF1 p.496).
6. **LoRA vs. Adapter Layers & Distillation vs. Quantization:** **LoRA** injects trainable low-rank matrices (usually into attention weights) while keeping the base model frozen—it is *not* an adapter layer tacked onto the top of a model. **Model Distillation** trains a *new smaller student model* on teacher-generated synthetic data—it is *not* quantization or pruning (PDF1 p.555, p.558).
7. **Catastrophic Forgetting Trap:** Over-fine-tuning an FM on narrow domain data improves the target task while silently breaking general reasoning, coding, and instruction following—always mix general data (e.g., Nova data mixing), keep LR/epochs modest, and evaluate both target and general benchmarks (PDF1 p.557).
8. **ROUGE vs. BLEU Direction Trap:** **ROUGE** measures **recall** of n-grams (summarization/translation); **BLEU** measures **precision** of n-grams with a brevity penalty (translation) (PDF1 p.634–635).
9. **Bedrock Credentials Trap:** Use **IAM roles / temporary credentials** for production workloads; **Bedrock API Keys** (short-term max 12h, long-term dev only) are for quick developer experimentation (PDF1 p.551).
10. **Accuracy Paradox Trap:** High accuracy (e.g., 99.9%) on imbalanced datasets is meaningless; switch to Precision, Recall, F1, or PR-AUC (PDF1 p.465, p.480).
