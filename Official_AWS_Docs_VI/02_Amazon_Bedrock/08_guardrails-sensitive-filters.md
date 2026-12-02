# Lọc và ẩn danh PII với bộ lọc thông tin nhạy cảm / Remove PII from conversations by using sensitive information filters - Amazon Bedrock

- **Source URL:** https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails-sensitive-filters.html

---

## Tổng quan (Overview)

**Sensitive information filters** trong Amazon Bedrock Guardrails giúp phát hiện **personally identifiable information (PII)** và thông tin nhạy cảm trong input prompts hoặc model responses bằng sự kết hợp giữa **mô hình ML xác suất phụ thuộc ngữ cảnh** (cho PII tích hợp sẵn) và **custom regex** (biểu thức chính quy so khớp mẫu cố định như mã đơn hàng, số seri).

- **Phạm vi đánh giá:** Hoạt động trên cả ngôn ngữ tự nhiên và **mã nguồn (code)** (cú pháp, comments, string literals, biến, hardcoded credentials).
- **Giới hạn với Tool Use (Function Calling):** Bộ lọc chỉ đánh giá text và **không** đánh giá PII nằm trong:
  1. Tham số lời gọi tool do model sinh ra (`toolUse.input` ở Converse, `tool_use` ở InvokeModel).
  2. Kết quả tool ứng dụng trả về cho model (`toolResult`).
  3. Định nghĩa tool (`toolSpec.description`, `toolSpec.inputSchema`).
- **Giới hạn Regex:** Custom regex **không hỗ trợ regex lookaround** (lookahead / lookbehind).

---

## Hành động xử lý (Actions) & Phạm vi áp dụng của Masking

Có thể cấu hình hành động riêng cho input (`inputAction`, `inputEnabled`) và output (`outputAction`, `outputEnabled`):

- **`BLOCK`:** Chặn toàn bộ nội dung chứa thông tin nhạy cảm và trả về `blockedInputMessaging` / `blockedOutputsMessaging`.
- **`ANONYMIZE` (Mask trên Console):** Thay thế PII phát hiện được bằng nhãn loại PII tương ứng (vd: `{NAME}`, `{EMAIL}`).
- **`NONE` (Detect mode):** Không chặn hay che, chỉ trả về thông tin phát hiện trong trace.

### Lưu ý bảo mật quan trọng khi Masking (Nơi Masking KHÔNG áp dụng)
PII masking chỉ áp dụng cho dữ liệu gửi tới inference model (input prompt) và trả về từ model (response). **Không** áp dụng cho:
1. **Model invocation logs:** Trường `input` trong CloudWatch Logs luôn lưu **request gốc chưa chỉnh sửa** bất kể guardrail có can thiệp hay không. Để bảo vệ log, phải dùng **Amazon CloudWatch log data protection**.
2. **Guardrails trace output:** Trường `match` trong `GuardrailPiiEntityFilter` của response `trace` (vd: Converse API) chứa **giá trị PII gốc** chưa mask để ứng dụng xử lý logic nội bộ.

---

## Các nhóm PII được hỗ trợ sẵn (Built-in PII Entities)

- **General:** `ADDRESS` (địa chỉ đầy đủ; tên thành phố/bang/quốc gia đứng riêng lẻ không tính), `AGE`, `NAME` (không tính chức danh Dr./Mr. và không tính tên thuộc tên tổ chức/địa chỉ), `EMAIL`, `PHONE` (gồm cả fax/pager), `USERNAME`, `PASSWORD`, `DRIVER_ID`, `LICENSE_PLATE`, `VEHICLE_IDENTIFICATION_NUMBER` (VIN chuẩn ISO 3779).
- **Finance:** `CREDIT_DEBIT_CARD_CVV` (3 số hoặc 4 số với Amex), `CREDIT_DEBIT_CARD_EXPIRY`, `CREDIT_DEBIT_CARD_NUMBER` (13–16 số, nhận diện cả khi chỉ có 4 số cuối), `PIN` (4–5 số), `INTERNATIONAL_BANK_ACCOUNT_NUMBER` (IBAN), `SWIFT_CODE` (8 hoặc 11 ký tự).
- **IT:** `IP_ADDRESS` (IPv4), `MAC_ADDRESS`, `URL`, `AWS_ACCESS_KEY`, `AWS_SECRET_KEY`.
- **USA specific:** `US_BANK_ACCOUNT_NUMBER`, `US_BANK_ROUTING_NUMBER`, `US_INDIVIDUAL_TAX_IDENTIFICATION_NUMBER` (ITIN), `US_PASSPORT_NUMBER`, `US_SOCIAL_SECURITY_NUMBER` (SSN).
- **Canada specific:** `CA_HEALTH_NUMBER`, `CA_SOCIAL_INSURANCE_NUMBER` (SIN, kiểm tra bằng thuật toán Luhn).
- **UK specific:** `UK_NATIONAL_HEALTH_SERVICE_NUMBER`, `UK_NATIONAL_INSURANCE_NUMBER` (NINO), `UK_UNIQUE_TAXPAYER_REFERENCE_NUMBER` (UTR).

---

## Cấu hình API (`CreateGuardrail`)

- `sensitiveInformationPolicyConfig`:
  - `piiEntitiesConfig`: `type`, `action` (`BLOCK | ANONYMIZE | NONE`), `inputAction`, `inputEnabled`, `outputAction`, `outputEnabled`.
  - `regexesConfig`: `name` (1–100 ký tự), `pattern` (1–500 ký tự), `description` (1–1000 ký tự), `action`, và các trường input/output tương tự.
- Tùy chọn bảo mật: `kmsKeyId` (dùng customer-managed KMS key thay cho AWS managed key mặc định) và `crossRegionConfig`.
- **Mẹo tăng độ chính xác:** Cung cấp đầy đủ ngữ cảnh xung quanh cho ML PII model, tránh truyền từ đơn lẻ hoặc cụm quá ngắn.

---

## Điểm cần nhớ cho kỳ thi (Exam Takeaways)

- **Invocation Logs** vẫn ghi lại PII gốc chưa mask $\rightarrow$ cần **CloudWatch Logs data protection** để che PII trong log.
- Dùng **`ANONYMIZE`** (API) / **Mask** (Console) khi muốn thay PII bằng placeholder `{NAME}`, `{EMAIL}` thay vì chặn hoàn toàn (`BLOCK`).
- **Tool Use** (`toolUse.input`, `toolResult`, `toolSpec`) không được lọc bởi PII filter; **custom regex không hỗ trợ lookaround**.
