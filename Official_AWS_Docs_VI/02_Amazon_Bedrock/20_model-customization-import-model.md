# Nhập mô hình mã nguồn mở tùy chỉnh bằng Custom Model Import / Use Custom model import to import a customized open-source model into Amazon Bedrock - Amazon Bedrock

- **Source URL:** https://docs.aws.amazon.com/bedrock/latest/userguide/model-customization-import-model.html

---

## Tổng quan (Overview)

**Amazon Bedrock Custom Model Import** cho phép nhập các **Foundation Models (FMs)** đã được huấn luyện/tùy chỉnh ở môi trường khác (như **Amazon SageMaker AI** hoặc on-premises) với trọng số độc quyền vào Amazon Bedrock để gọi suy luận serverless bằng các tính năng của Bedrock.

- **Chế độ suy luận:** Mô hình sau khi import chạy với **on-demand throughput** thông qua **`InvokeModel`** hoặc **`InvokeModelWithResponseStream`**.
- **Regions hỗ trợ:** `eu-central-1`, `us-east-1`, `us-east-2`, `us-west-2` *(riêng kiến trúc `GPT-OSS` chỉ hỗ trợ ở `us-east-1`)*.

---

## Ba mẫu hình tùy chỉnh được hỗ trợ (Supported Patterns)

1. **Fine-tuned model:** Tùy chỉnh trọng số bằng dữ liệu riêng nhưng giữ nguyên cấu hình của base model.
2. **Adaptation (Domain / Language adaptation):** Điều chỉnh model theo lĩnh vực chuyên ngành (vd: định giá tài chính) hoặc ngôn ngữ mới (vd: tiếng Bồ Đào Nha, Tamil), thường đi kèm thay đổi **vocabulary** (bộ từ vựng).
3. **Pretrained from scratch:** Thay đổi cả trọng số, bộ từ vựng lẫn kiến trúc/tham số cấu hình model (số attention heads, hidden layers, context length).

---

## Tính năng KHÔNG hỗ trợ & Giới hạn kỹ thuật (Unsupported Features & Limits)

### Các tính năng Bedrock KHÔNG dùng được với Custom Model Import
- **Batch inference**
- **AWS CloudFormation**
- **Embedding models** (Custom Model Import không hỗ trợ nhập mô hình embedding).
- **Converse API không hỗ trợ cho mô hình `Qwen3`**.

### Giới hạn dung lượng, Context & Phiên bản
- **Kích thước trọng số (Weights size):** Tối đa **< 100 GB** cho multimodal models và **< 200 GB** cho text models.
- **Context length / Positional embeddings tối đa:** **< 128K** tokens.
- **Transformers version:** Bedrock hỗ trợ **`transformers` phiên bản `4.51.3`** (cần dùng đúng phiên bản này khi fine-tune).
- **Llama 3 `rope_scaling` override:** Amazon Bedrock tự động ghi đè `rope_scaling` của Llama 3 thành: `original_max_position_embeddings=8192`, `high_freq_factor=4`, `low_freq_factor=1`, `factor=8`.

---

## Kiến trúc, Định dạng File từ S3 & Tokenizers được hỗ trợ

### Các kiến trúc (Supported Architectures)
- **Mistral** (decoder-only, SWA, GQA) & **Mixtral** (sparse MoE)
- **Flan** (cải tiến của T5, encoder-decoder)
- **Llama 2, Llama 3, Llama 3.1, Llama 3.2, Llama 3.3, Mllama**
- **GPTBigCode** (tối ưu GPT-2 với Multi-Query attention)
- **Qwen2, Qwen2.5, Qwen2-VL, Qwen2.5-VL, Qwen3** *(với Qwen3 chỉ hỗ trợ `Qwen3ForCausalLM` và `Qwen3MoeForCausalLM`; không hỗ trợ Converse API)*
- **GPT-OSS** (20B và 120B; chỉ tại `us-east-1`)

### Yêu cầu tệp nguồn trên Amazon S3 (Hugging Face format)
Cung cấp S3 URI chứa tối thiểu các tệp tạo bởi Hugging Face Transformers:
- **`.safetensors`** (bắt buộc lưu weights ở định dạng Safetensors)
- **`config.json`**
- **`tokenizer_config.json`**
- **`tokenizer.json`**
- **`tokenizer.model`**

### Supported Tokenizers
`T5Tokenizer`, `T5TokenizerFast`, `LlamaTokenizer`, `LlamaTokenizerFast`, `CodeLlamaTokenizer`, `CodeLlamaTokenizerFast`, `GPT2Tokenizer`, `GPT2TokenizerFast`, `GPTNeoXTokenizer`, `GPTNeoXTokenizerFast`, `PreTrainedTokenizer`, `PreTrainedTokenizerFast`, `Qwen2Tokenizer`, `Qwen2TokenizerFast`.

---

## Điểm cần nhớ cho kỳ thi (Exam Takeaways)

- Dùng **Custom Model Import** khi đã train/fine-tune open-weight model (Llama, Mistral, Qwen, Flan...) trên **SageMaker AI** và muốn chạy **on-demand serverless inference** trên Bedrock (không cần quản lý endpoint và không cần mua Provisioned Throughput như custom model train trực tiếp trên Bedrock).
- **Định dạng bắt buộc:** Hugging Face weights dạng **`.safetensors`** + `config.json` + các file tokenizer trên S3.
- **Giới hạn nhớ nhanh:** Weights `< 100GB` (multimodal) / `< 200GB` (text), context `< 128K`, không hỗ trợ **Batch inference**, **CloudFormation**, và **Embedding models**.
