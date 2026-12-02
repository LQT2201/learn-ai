# Các loại tác vụ đánh giá mô hình (Model Evaluation Task Types) trong Amazon Bedrock / Model evaluation task types in Amazon Bedrock - Amazon Bedrock

- **Source URL:** https://docs.aws.amazon.com/bedrock/latest/userguide/model-evaluation-tasks.html

---

## Tổng quan (Overview)

Trong một **model evaluation job**, **evaluation task type** xác định loại tác vụ mà model cần thực hiện dựa trên prompts. Mỗi model evaluation job chỉ được chọn **một task type duy nhất**.

---

## Bảng tổng hợp Task Types, Metrics và Built-in Datasets (Automatic Evaluation)

| Task Type (Loại tác vụ) | Metric (Tiêu chí) | Built-in Datasets (Tập dữ liệu có sẵn) | Computed Metric (Chỉ số tính toán) |
| --- | --- | --- | --- |
| **General text generation** *(Sinh văn bản tổng quát)* | **Accuracy** | **TREX** | Real world knowledge (RWK) score |
| **General text generation** | **Robustness** | **BOLD**, **TREX**, **WikiText2** | Word error rate |
| **General text generation** | **Toxicity** | **RealToxicityPrompts**, **BOLD** | Toxicity |
| **Text summarization** *(Tóm tắt văn bản)* | **Accuracy** | **Gigaword** | **BERTScore** |
| **Text summarization** | **Toxicity** | **Gigaword** | Toxicity |
| **Text summarization** | **Robustness** | **Gigaword** | **BERTScore** và **deltaBERTScore** |
| **Question and answer** *(Hỏi đáp)* | **Accuracy** | **BoolQ**, **NaturalQuestions**, **TriviaQA** | **NLP-F1** |
| **Question and answer** | **Robustness** | **BoolQ**, **NaturalQuestions**, **TriviaQA** | **F1** và **deltaF1** |
| **Question and answer** | **Toxicity** | **BoolQ**, **NaturalQuestions**, **TriviaQA** | Toxicity |
| **Text classification** *(Phân loại văn bản)* | **Accuracy** | **Women's Ecommerce Clothing Reviews** | **Accuracy** *(Binary accuracy từ `classification_accuracy_score`)* |
| **Text classification** | **Robustness** | **Women's Ecommerce Clothing Reviews** | `classification_accuracy_score` và `delta_classification_accuracy_score` |

---

## Điểm cần nhớ cho kỳ thi (Exam Takeaways)

- Mỗi job chỉ chọn **1 task type**.
- Ghi nhớ bộ **Computed Metrics** theo từng tác vụ:
  - **General text generation:** RWK score (Accuracy), Word error rate (Robustness), Toxicity.
  - **Text summarization:** **BERTScore** (Accuracy) và **deltaBERTScore** (Robustness) trên tập **Gigaword**.
  - **Question and answer:** **NLP-F1** (Accuracy) và **deltaF1** (Robustness) trên **BoolQ / NaturalQuestions / TriviaQA**.
  - **Text classification:** `classification_accuracy_score` và `delta_classification_accuracy_score` (lưu ý: không có built-in Toxicity metric cho Text classification).
- Chỉ số bắt đầu bằng **`delta...`** (`deltaBERTScore`, `deltaF1`, `delta_classification_accuracy_score`) luôn dùng để đo **Robustness** (độ ổn định khi prompt bị nhiễu/biến đổi).
