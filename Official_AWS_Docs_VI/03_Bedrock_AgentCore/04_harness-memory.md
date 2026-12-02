# Bộ nhớ trong AgentCore Harness / Memory - Amazon Bedrock AgentCore (Harness)

- **Source URL:** https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/harness-memory.html

---

## 1. Cơ chế hoạt động của Memory trong Harness
Khi bật Memory, AgentCore Harness tự động lưu trữ trạng thái hội thoại vào **AgentCore Memory** và tải lại lịch sử trước khi suy luận ở các lần gọi tiếp theo có cùng `sessionId`.
- **Short-term memory (STM):** Lưu các sự kiện thô (tin nhắn, tool calls) trong một session để duy trì mạch hội thoại nhiều lượt.
- **Long-term memory (LTM):** Trích xuất tri thức bền vững qua các chiến lược cấu hình sẵn (`SEMANTIC`, `SUMMARIZATION`, `USER_PREFERENCE`, `EPISODIC`, hoặc `custom`), cho phép truy xuất qua semantic search ở các session sau.
- **Actor ID (`actorId`):** Định danh thực thể tương tác (user, agent khác hoặc hệ thống). Mọi event được phân vùng cô lập theo cặp `actorId` + `sessionId`. LTM sử dụng `{actorId}` làm biến template trong namespace (ví dụ `/summary/{actorId}/{sessionId}/`).

## 2. Các chế độ Memory của Harness

| Chế độ | Mô tả & Hành vi | Lưu ý chi phí & Quản lý |
| --- | --- | --- |
| **Managed Memory (Mặc định)** | Tự động khởi tạo nếu bỏ qua cấu hình memory khi gọi `CreateHarness` hoặc `agentcore add harness`. Dùng các built-in strategies (`SEMANTIC`, `SUMMARIZATION`, `USER_PREFERENCE`, `EPISODIC`). | Harness không thu thêm phí phụ trội, nhưng Managed Memory tính phí chuẩn của AgentCore Memory (STM events, LTM records, retrieval requests). Không thể chọn model trích xuất riêng (phải dùng BYO Memory). |
| **Existing / BYO Memory** | Gắn một AgentCore Memory instance đã tạo sẵn (`agentCoreMemoryConfiguration`). Dùng khi cần custom namespace template, chia sẻ chung memory giữa nhiều harness, hoặc **chỉ định `modelId` riêng** cho LTM extraction/consolidation. | Tham chiếu qua `arn` hoặc theo `name` (trong cùng dự án AgentCore CLI; tham chiếu theo `name` hỗ trợ thêm `retrievalConfig` và `agentcore export harness`). |
| **Disabled Memory** | Tắt hoàn toàn memory (`--memory '{"mode":"disabled"}'`). | Tránh phát sinh chi phí lưu trữ/truy xuất AgentCore Memory. |

> **Lưu ý quan trọng về Managed Memory:**
> - Không thể xóa Managed Memory trực tiếp qua Memory APIs. Mặc định `DeleteHarness` sẽ **cascade-delete** Managed Memory. Để giữ lại và tách thành AgentCore Memory độc lập, dùng `UpdateHarness` chuyển sang BYO/disabled hoặc truyền `deleteManagedMemory=false` khi xóa Harness.
> - Hỗ trợ `encryptionKeyArn` (AWS KMS CMK) lúc tạo, nhưng **không thể đổi KMS key sau khi tạo**.

## 3. Truy xuất Long-Term Memory (LTM Retrieval)
- **Mặc định (Automatic derivation):** Harness tự suy ra cấu hình truy xuất từ các strategy đang bật với `topK=10` và `relevanceScore=0.2` cho từng namespace.
- **Ghi đè (Override với `retrievalConfig`):** Trên BYO Memory, nếu cung cấp `retrievalConfig`, cấu hình tự động bị tắt và dùng thông số tùy chỉnh (ví dụ `topK`, `relevanceScore`, `strategyId`, lọc namespace).
- **Cảnh báo đồng bộ:** Nếu thêm/bớt strategy trên BYO Memory sau khi đã gắn vào Harness, phải gọi lại `UpdateHarness` để làm mới `retrievalConfig`.

## 4. Cắt ngắn ngữ cảnh (Context Truncation)
Khi lịch sử hội thoại vượt quá context window của model, Harness áp dụng một trong 3 chiến lược:
1. **`summarization` (Mặc định hiện tại):** Nén các tin nhắn cũ thành bản tóm tắt (ví dụ `summaryRatio: 0.3`, `preserveRecentMessages: 10`), giữ nhiều ngữ cảnh với ít token hơn. Lưu ý: chiến lược truncation này dùng **model của Harness** (hoặc per-invocation override) và **độc lập** với chiến lược LTM `SUMMARIZATION`.
2. **`sliding_window`:** Chỉ giữ lại `N` tin nhắn gần nhất (`messagesCount`, ví dụ 30) — đơn giản và dễ dự đoán.
3. **`none`:** Không cắt ngắn; chỉ dùng nếu ứng dụng tự quản lý kích thước context.

## 5. Kiểm soát hoàn toàn các Model mà Harness sử dụng
Để kiểm soát chặt chẽ mọi model (bao gồm model chạy nền của LTM):
1. Gắn **BYO Memory** với chiến lược **built-in with overrides** chỉ định `modelId` ở mọi bước (khi đó Memory dùng execution role để gọi Amazon Bedrock trong account của bạn, tính vào Bedrock quota và bill của bạn).
2. Thiết lập `model` cố định trên Harness (`bedrockModelConfig.modelId`) và không truyền model override theo từng lần gọi.
3. Cấu hình rõ ràng `truncation` (cả `strategy` và `config`) vì `summarization` truncation hiện sử dụng model của Harness.

> **Exam Tip (MLA-C02):** Nhớ phân biệt **Truncation `summarization`** (nén context window ngay trong phiên bằng model của Harness) với **LTM Strategy `SUMMARIZATION`** (trích xuất tri thức dài hạn xuyên phiên). Nếu đề hỏi cách ép LTM extraction dùng một Bedrock model cụ thể và tính vào quota của account, đáp án là dùng **BYO Memory** với **built-in with overrides strategy** thay vì Managed Memory.
