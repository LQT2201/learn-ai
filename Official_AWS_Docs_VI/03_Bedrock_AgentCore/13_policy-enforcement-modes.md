# Chế độ thực thi chính sách trong AgentCore Policy / Policy enforcement modes

- **Source URL:** https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/policy-enforcement-modes.html

---

## 1. Hai chế độ thực thi (Enforcement Modes)
Chế độ thực thi quy định cách **AgentCore Gateway** áp dụng quyết định từ Policy Engine (`policyEngineConfiguration.mode`):

| Chế độ | Hành vi của Gateway | Mục đích sử dụng |
| --- | --- | --- |
| **`LOG_ONLY`** | Đánh giá policy và **ghi log** kết quả (sẽ cho phép hay từ chối), nhưng **KHÔNG chặn** — mọi lời gọi tool đều được thực thi bất kể có lệnh `forbid`. | Kiểm thử an toàn trước khi bật chặn thật trên production; đánh giá tác động (dry-run / audit). |
| **`ENFORCE`** | Đánh giá và **thực thi bắt buộc** quyết định — cho phép hoặc từ chối (chặn) thao tác của agent. | Vận hành bảo mật thực tế trên production. |

## 2. Rủi ro bảo mật & Kiểm soát quyền thay đổi Enforcement Mode
- Bất kỳ principal nào có quyền **`bedrock-agentcore:UpdateGateway`** đều có thể:
  1. Đổi `policyEngineConfiguration.mode` từ `ENFORCE` sang `LOG_ONLY` (làm vô hiệu hóa việc chặn mọi `forbid` policy).
  2. Đặt `policyEngineConfiguration` về `null` (gỡ bỏ hoàn toàn Policy Engine khỏi Gateway).
- **Lưu ý bảo mật quan trọng:** Hiện **không có action riêng biệt hay condition key riêng** bảo vệ trường `mode` ngoài quyền `bedrock-agentcore:UpdateGateway`. Do đó, **chỉ cấp quyền `bedrock-agentcore:UpdateGateway` cho các principals đáng tin cậy (trusted principals)**.

> **Exam Tip (MLA-C02):**
> - Muốn kiểm tra thử các Cedar/Dogwood policies mới mà không làm gián đoạn luồng tool đang chạy: đặt mode **`LOG_ONLY`**.
> - Câu hỏi bảo mật IAM / Least Privilege: Ai có quyền **`bedrock-agentcore:UpdateGateway`** có thể chuyển `ENFORCE` $\rightarrow$ `LOG_ONLY` hoặc đặt `policyEngineConfiguration = null` (vì không có condition key riêng cho `mode`), nên phải siết chặt quyền này.
