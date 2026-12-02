# Model Card: Cohere Rerank 3.5 trên Amazon Bedrock / Rerank 3.5 - Amazon Bedrock

- **Source URL:** https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-cohere-rerank-3-5.html

---

## Tổng quan (Model Details)

**Cohere Rerank 3.5** là mô hình chấm điểm mức độ liên quan (**relevance scoring model**) dùng để sắp xếp lại (**reorders**) các kết quả tìm kiếm nhằm nâng cao độ chính xác trong **RAG pipelines** và **enterprise search**.

- **Model ID:** `cohere.rerank-v3-5:0`
- **Context window:** **4K tokens**
- **Marketplace product ID:** `prod-2o5bej62oxkbi`
- **Model launch date:** Dec 2, 2024 | **EOL no sooner than:** Dec 2, 2025 | **Legacy period:** tối thiểu 6 tháng | **Trạng thái:** Active

---

## Truy cập lập trình, Endpoints & Service Tiers

- **Endpoint khuyến nghị:** `bedrock-runtime` (`https://bedrock-runtime.{region}.amazonaws.com`).
- **Rerank API (`bedrock-agent-runtime`):** Có thể gọi độc lập qua `boto3.client('bedrock-agent-runtime').rerank(...)` với:
  - `queries`: danh sách truy vấn (`type='TEXT'`, `textQuery={'text': ...}`).
  - `sources`: danh sách tài liệu (`type='INLINE'`, `inlineDocumentSource={'type': 'TEXT', ...}`).
  - `rerankingConfiguration`: `type='BEDROCK_RERANKING_MODEL'`, `modelArn='arn:aws:bedrock:<region>::foundation-model/cohere.rerank-v3-5:0'`, `numberOfResults`.
  - Kết quả trả về `index` và `relevanceScore` để sắp xếp lại thứ tự tài liệu.
- **Cross-Region Inference:**
  - **In-Region:** Hỗ trợ tại `us-east-1` (N. Virginia), `us-west-2` (Oregon), `ca-central-1` (Canada), `eu-central-1` (Frankfurt), `ap-northeast-1` (Tokyo).
  - **Geo & Global Cross-Region Inference:** **Không hỗ trợ** (`Not supported`).
- **Service Tiers:**
  - **Standard:** Pay-per-token, không cam kết (`"service_tier": "default"` hoặc bỏ qua).
  - **Priority:** Phản hồi nhanh nhất với mức giá cao hơn (`"service_tier": "priority"`).
  - **Flex:** Giá rẻ hơn cho tác vụ linh hoạt, không nhạy cảm thời gian (`"service_tier": "flex"`).
  - **Reserved:** Thông lượng chuyên dụng theo kỳ hạn cam kết cho workload ổn định (cấu hình cấp tài khoản thông qua AWS account team).

---

## Thanh toán & Xác thực (Pricing & Auth)

- **Pricing (AWS Marketplace):** Đây là mô hình bên thứ ba được phân phối và tính phí qua **AWS Marketplace**. Chi phí hiển thị trên hóa đơn AWS và **AWS Cost Explorer** dưới tên **nhà cung cấp mô hình (model provider)** chứ không phải dưới mục Amazon Bedrock.
- **Auth bằng API Key:** Hỗ trợ xác thực bằng biến môi trường `AWS_BEARER_TOKEN_BEDROCK` (hoặc AWS IAM credentials thông thường với `boto3`).

---

## Điểm cần nhớ cho kỳ thi (Exam Takeaways)

- Dùng **Cohere Rerank 3.5** (`cohere.rerank-v3-5:0`) trong bước post-retrieval của RAG để tính `relevanceScore` và xếp hạng lại các chunks trước khi đưa vào LLM.
- **Hạn mức & giới hạn:** Context window **4K tokens**; **không hỗ trợ** Geo hoặc Global Cross-Region inference (chỉ hỗ trợ In-Region tại 5 regions liệt kê).
- **Cost Explorer:** Phí model bên thứ ba qua Marketplace nằm dưới mục **provider** (Cohere), không nằm dưới Amazon Bedrock.
