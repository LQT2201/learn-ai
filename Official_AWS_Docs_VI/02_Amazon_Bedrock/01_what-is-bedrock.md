# Tổng quan về Amazon Bedrock / Overview - Amazon Bedrock

- **Source URL:** https://docs.aws.amazon.com/bedrock/latest/userguide/what-is-bedrock.html

---

## Tổng quan (Overview)

**Amazon Bedrock** là dịch vụ được quản lý hoàn toàn (fully managed service) cung cấp quyền truy cập bảo mật cấp doanh nghiệp tới hơn 100 **foundation models (FMs)** (mô hình nền tảng) hiệu năng cao từ các hãng AI hàng đầu, giúp xây dựng và mở rộng ứng dụng **generative AI** (AI tạo sinh).

- **Các nhà cung cấp mô hình được hỗ trợ (Supported model providers):** Amazon (**Amazon Nova**), Anthropic (**Claude**), **DeepSeek**, Moonshot AI (**Kimi**), **MiniMax**, **OpenAI**, và **xAI**.

---

## Endpoints & APIs được khuyến nghị

Đối với các ứng dụng mới, AWS khuyến nghị sử dụng endpoint `bedrock-runtime`. Các API chính hỗ trợ gọi inference trên endpoint này gồm:

| API | SDK / Giao diện | Mục đích & Tham số đáng chú ý |
| --- | --- | --- |
| **Converse API** | `boto3.client('bedrock-runtime').converse(...)` | Giao diện thống nhất cho hội thoại đa lượt, truyền `modelId` và mảng `messages`. |
| **Invoke API** | `boto3.client('bedrock-runtime').invoke_model(...)` | Gọi trực tiếp model với payload JSON đặc thù của provider (vd: `anthropic_version`, `max_tokens`). |
| **Messages API** | `Anthropic(base_url="https://bedrock-runtime.<region>.amazonaws.com/anthropic", api_key=token)` | Tương thích Anthropic SDK, xác thực bằng `aws_bedrock_token_generator.provide_token()`. |
| **Responses API** | `OpenAI().responses.create(model=..., input=...)` | Tương thích OpenAI Responses API (vd: `global.openai.gpt-5.6-sol`), hỗ trợ server-side tool như Web Search. |
| **Chat Completions API** | `OpenAI().chat.completions.create(model=..., messages=...)` | Tương thích OpenAI Chat Completions API. |

---

## Các cập nhật & tính năng mới đáng chú ý (What's new)

- **OpenAI GPT-6 Astra (GA):** Context window (cửa sổ ngữ cảnh) 1.050.000 tokens dùng chung cho input và output, tối đa 128.000 output tokens; hỗ trợ suy luận phức tạp và thao tác máy tính/trình duyệt.
- **xAI Grok 4.6:** Context window 500K tokens, tối ưu cho agent chạy dài, coding và knowledge work; hỗ trợ cấu hình **reasoning efforts** (`low`, `medium`, `high`, `xhigh`); khả dụng tại mọi Region có Bedrock.
- **OpenAI GPT-5.6 Sol, Terra, Luna:** Hỗ trợ `bedrock-runtime` qua Responses, Converse và Chat Completions APIs; hỗ trợ **Global** và **Geo cross-Region inference (CRIS)** (suy luận liên vùng, bao gồm US Geo CRIS) để tăng throughput (thông lượng) và giảm chi phí trên mỗi token.
- **Daybreak Red & Daybreak Blue (Limited Availability):** Các model chuyên biệt về an ninh mạng của OpenAI:
  - *Daybreak Red (GPT-5.6 Cyber):* Huấn luyện cho nghiên cứu lỗ hổng, tái lập exploit và phát triển biện pháp giảm thiểu.
  - *Daybreak Blue (GPT-5.6 Sol):* Hiệu chỉnh safeguard cho công việc phòng thủ an ninh mạng.
- **Web Search (Built-in server-side tool):** Công cụ tích hợp sẵn ở phía server giúp ground (neo thông tin) các model OpenAI GPT vào dữ liệu web hiện hành qua một tham số tool-use duy nhất trong Responses API (không cần bên thứ ba).
  - *Search* dùng web index do AWS lưu trữ; *Fetch* có thể truy xuất tùy chọn từ web bên ngoài dưới sự kiểm soát IAM tường minh.
  - Khả dụng tại `us-east-1` (N. Virginia), `us-east-2` (Ohio), và `us-west-2` (Oregon).

---

## Điểm cần nhớ cho kỳ thi (Exam Takeaways)

- Dùng `bedrock-runtime` cho inference ở các ứng dụng mới (`converse`, `invoke_model`, hoặc API tương thích OpenAI/Anthropic).
- Phân biệt **Converse API** (chuẩn hóa schema qua nhiều nhà cung cấp) và **InvokeModel API** (payload JSON riêng theo từng model).
- **Cross-Region inference (Global / Geo CRIS)** giúp tăng throughput và tối ưu chi phí/token mà vẫn kiểm soát vùng dữ liệu khi dùng Geo CRIS.
