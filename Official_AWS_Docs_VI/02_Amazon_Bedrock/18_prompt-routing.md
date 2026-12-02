# Định tuyến Prompt thông minh (Intelligent Prompt Routing) trong Amazon Bedrock / Understanding intelligent prompt routing in Amazon Bedrock - Amazon Bedrock

- **Source URL:** https://docs.aws.amazon.com/bedrock/latest/userguide/prompt-routing.html

---

## Tổng quan (Overview)

**Amazon Bedrock Intelligent Prompt Routing** cung cấp một **serverless endpoint duy nhất** để tự động điều hướng các yêu cầu giữa những **foundation models khác nhau trong cùng một họ mô hình (model family)**. Hệ thống dự đoán chất lượng phản hồi của từng model cho mỗi prompt cụ thể và định tuyến tới model đạt cân bằng tối ưu giữa **response quality** (chất lượng) và **cost** (chi phí), giúp loại bỏ logic điều phối (orchestration) phức tạp.

---

## Hai loại Prompt Routers

1. **Default prompt routers:** Các router cấu hình sẵn do Amazon Bedrock cung cấp cho các cặp model chọn lọc thuộc họ **Amazon Nova** hoặc **Meta Llama** (tùy Region). Dễ dùng ngay (out-of-the-box) mà không cần tinh chỉnh tham số.
2. **Configured prompt routers:** Do bạn tự định nghĩa theo nhu cầu riêng — chọn **chính xác 2 models trong cùng một họ** (cùng family), chỉ định **fallback model** và **routing criteria** (`responseQualityDifference`).

---

## Models được hỗ trợ (Supported Models)

| Provider | Model | Model ID | Single-region support | Cross-region inference profile support |
| --- | --- | --- | --- | --- |
| **Amazon** | Nova Lite | `amazon.nova-lite-v1:0` | `us-east-1`, `us-gov-west-1` | `ap-northeast-1`, `ap-northeast-2`, `ap-south-1`, `ap-southeast-2`, `eu-central-1`, `eu-west-1`, `eu-west-3`, `us-east-1`, `us-east-2`, `us-west-2` |
| **Amazon** | Nova Pro | `amazon.nova-pro-v1:0` | `us-east-1`, `us-gov-west-1` | *(cùng 10 regions trên)* |
| **Meta** | Llama 3.1 70B Instruct | `meta.llama3-1-70b-instruct-v1:0` | `us-west-2` | `us-east-1`, `us-east-2`, `us-west-2` |
| **Meta** | Llama 3.1 8B Instruct | `meta.llama3-1-8b-instruct-v1:0` | `us-west-2` | `us-east-1`, `us-east-2`, `us-west-2` |
| **Meta** | Llama 3.3 70B Instruct | `meta.llama3-3-70b-instruct-v1:0` | `us-east-2` | `us-east-1`, `us-east-2`, `us-west-2` |

*(Ghi chú: Inference profile có tiền tố vùng địa lý như `us.`, `apac.` trước model ID).*

---

## Tiêu chí định tuyến & Cơ chế hoạt động (Routing Criteria & Workflow)

### Thành phần cốt lõi của Configured Prompt Router
- **Fallback model:** Model đóng vai trò điểm neo (baseline đáng tin cậy). Router định tuyến về fallback model nếu tiêu chí chênh lệch chất lượng không đạt.
- **Response quality difference (`responseQualityDifference`):** Đo mức chênh lệch chất lượng dự đoán giữa model còn lại và fallback model.
  - *Ví dụ:* Nếu đặt `responseQualityDifference` là **10%** và chọn **Amazon Nova Lite** làm fallback model, router chỉ chuyển sang **Amazon Nova Pro** khi chất lượng dự đoán của Nova Pro **cao hơn 10%** so với Nova Lite. Giá trị càng lớn thì router càng ít chuyển sang model đắt hơn (ưu tiên tiết kiệm chi phí/giữ nguyên fallback).

### Luồng xử lý 5 bước
1. **Model selection & configuration:** Chọn 2 models trong cùng một family (hoặc dùng default router).
2. **Incoming request analysis:** Phân tích nội dung và ngữ cảnh của prompt đến.
3. **Response quality prediction:** Dự đoán chất lượng phản hồi của từng model trong router và đối chiếu với `responseQualityDifference`.
4. **Model selection & forwarding:** Chuyển request tới model tối ưu nhất giữa chất lượng và chi phí (hoặc fallback model nếu chưa vượt ngưỡng chênh lệch).
5. **Response handling:** Trả về phản hồi kèm thông tin cho biết **model nào đã được dùng** để xử lý request.

### APIs quản lý
- `CreatePromptRouter` (`aws bedrock create-prompt-router --prompt-router-name ... --models ... --fallback-model ... --routing-criteria '{"responseQualityDifference": 0.5}'`)
- `GetPromptRouter`, `ListPromptRouters`, `DeletePromptRouter`.

---

## Hạn chế cần lưu ý (Considerations & Limitations)

- Chỉ được tối ưu hóa cho **prompts tiếng Anh (English prompts)**.
- **Không** thể tự điều chỉnh quyết định định tuyến hay phản hồi dựa trên dữ liệu hiệu năng riêng của ứng dụng (application-specific performance data).
- Có thể không tối ưu cho các trường hợp quá đặc thù/chuyên biệt vì chất lượng định tuyến phụ thuộc vào dữ liệu huấn luyện ban đầu của router.
- Configured router bắt buộc chọn **đúng 2 models trong cùng một họ (same family)**.

---

## Điểm cần nhớ cho kỳ thi (Exam Takeaways)

- Dùng **Intelligent Prompt Routing** khi muốn tự động tối ưu **chi phí + chất lượng** qua **một endpoint duy nhất** cho hỗn hợp câu hỏi đơn giản và phức tạp (chỉ tiếng Anh, 2 models cùng family).
- Hiểu rõ **`responseQualityDifference`**: model mạnh hơn chỉ được gọi khi chất lượng dự đoán của nó vượt **fallback model** lớn hơn ngưỡng này; ngược lại yêu cầu đi vào fallback model.
- API trả về kèm metadata cho biết model thực tế đã phục vụ request.
