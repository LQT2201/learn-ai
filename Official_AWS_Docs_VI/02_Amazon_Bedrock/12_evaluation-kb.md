# Đánh giá hiệu năng hệ thống RAG với Amazon Bedrock Evaluations / Evaluate the performance of RAG sources using Amazon Bedrock evaluations - Amazon Bedrock

- **Source URL:** https://docs.aws.amazon.com/bedrock/latest/userguide/evaluation-kb.html

---

## Tổng quan (Overview)

**Amazon Bedrock RAG Evaluations** dùng các chỉ số định lượng (computed metrics) để đo lường mức độ hiệu quả của một hệ thống **Retrieval Augmented Generation (RAG)** trong việc truy xuất đúng tài liệu và sinh câu trả lời chính xác. Kết quả giúp so sánh các **Amazon Bedrock Knowledge Bases** khác nhau hoặc các hệ thống RAG bên ngoài (external RAG sources).

---

## Hai loại RAG Evaluation Jobs

1. **Retrieve only:** Chỉ đánh giá chất lượng dữ liệu được truy xuất từ nguồn RAG. Hỗ trợ đánh giá trực tiếp một **Amazon Bedrock Knowledge Base** hoặc nạp dữ liệu kết quả truy xuất sẵn (**bring your own inference response data**) từ nguồn RAG bên ngoài.
2. **Retrieve and generate:** Đánh giá cả dữ liệu truy xuất lẫn câu trả lời tổng hợp do **response generator model** sinh ra. Có thể dùng Amazon Bedrock Knowledge Base + response generator model trên Bedrock, hoặc mang dữ liệu inference response từ nguồn RAG/model bên ngoài vào chấm.

---

## Yêu cầu về Models (Supported Models)

Để chạy RAG evaluation job, cần có quyền truy cập tối thiểu **1 evaluator model** (và tối thiểu **1 response generator model** nếu chạy *retrieve-and-generate* bằng model trên Bedrock). Tất cả evaluator models dưới đây đều hỗ trợ **Cross-Region inference profiles**.

### Evaluator Models cho Built-in Metrics
- **Amazon Nova:** `amazon.nova-pro-v1:0`, `amazon.nova-2-lite-v1:0`, `amazon.nova-micro-v1:0`, `amazon.nova-premier-v1:0`
- **Anthropic Claude:** `claude-3-5-sonnet` (v1 & v2), `claude-3-7-sonnet`, `claude-3-haiku`, `claude-3-5-haiku`, `claude-haiku-4-5`, `claude-opus-4-5`, `claude-sonnet-4-0`, `claude-sonnet-4-6`, `claude-opus-4-6-v1`, `claude-opus-4-7`, `claude-opus-4-8`
- **OpenAI:** `openai.gpt-5.4`, `openai.gpt-5.5`
- **Meta:** `meta.llama3-1-70b-instruct-v1:0`
- **Mistral:** `mistral.mistral-large-2402-v1:0`

### Evaluator Models cho Custom Metrics
- Gồm các model trên **và bổ sung thêm**: `mistral.mistral-large-2407-v1:0` và `meta.llama3-3-70b-instruct-v1:0`.

### Response Generator Models được hỗ trợ
Có thể chọn một trong các loại model trên Bedrock hoặc mang dữ liệu từ non-Bedrock models:
- **Foundation models**
- **Amazon Bedrock Marketplace models**
- **Customized foundation models** (Fine-tuned / Custom models)
- **Imported foundation models** (Custom Model Import)
- **Prompt routers** (Intelligent prompt routing)
- Models có **Provisioned Throughput**

---

## Điểm cần nhớ cho kỳ thi (Exam Takeaways)

- Phân biệt 2 chế độ đánh giá RAG: **Retrieve only** (chỉ chấm chất lượng retrieval) và **Retrieve and generate** (chấm cả retrieval + generation).
- Cả 2 chế độ đều hỗ trợ **BYOD (Bring Your Own inference response Data)** để đánh giá cả hệ thống RAG hoặc LLM nằm ngoài Amazon Bedrock.
- Evaluator models hỗ trợ **Cross-Region inference profiles**; response generator hỗ trợ đa dạng từ FM gốc, Custom/Imported model, Marketplace, Prompt router đến Provisioned Throughput.
