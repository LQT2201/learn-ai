# Thêm bộ nhớ cho Agent với Amazon Bedrock AgentCore Memory / Add memory to your Amazon Bedrock AgentCore agent

- **Source URL:** https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/memory.html

---

## 1. Tổng quan AgentCore Memory
**Amazon Bedrock AgentCore Memory** là dịch vụ được quản lý toàn phần (fully managed) giúp giải quyết bài toán cốt lõi của Agentic AI là **statelessness (phi trạng thái)**. Dịch vụ giúp agent ghi nhớ các tương tác trong quá khứ để phản hồi thông minh, có ngữ cảnh và cá nhân hóa mà không cần tự xây dựng hay vận hành hạ tầng lưu trữ trạng thái.

## 2. Hai loại bộ nhớ (Memory Types)

| Loại bộ nhớ | Phạm vi (Scope) | Cơ chế & Ví dụ điển hình |
| --- | --- | --- |
| **Short-term memory (STM)** | Trong **một phiên (single session)** | Lưu tương tác từng lượt (turn-by-turn) để duy trì ngữ cảnh tức thời mà user không cần lặp lại thông tin. *Ví dụ:* Hỏi "Thời tiết Seattle thế nào?" rồi hỏi tiếp "Thế ngày mai?", agent hiểu "ngày mai" là ở Seattle. |
| **Long-term memory (LTM)** | Xuyên suốt **nhiều phiên (across multiple sessions)** | Tự động trích xuất và lưu giữ thông tin chuyên sâu (user preferences, facts quan trọng, session summaries) thành tri thức bền vững. *Ví dụ:* Ghi nhớ khách hàng thích ghế gần cửa sổ khi đặt vé máy bay để chủ động đề xuất ở lần đặt sau. |

## 3. Lợi ích chính (Key Benefits)
- **Tạo hội thoại tự nhiên hơn:** Hiểu ngữ cảnh lượt trước, xử lý các câu hỏi mơ hồ/tham chiếu đại từ.
- **Cá nhân hóa trải nghiệm:** Lưu giữ sở thích, dữ liệu lịch sử và sự kiện quan trọng của từng người dùng theo thời gian.
- **Giảm độ phức tạp phát triển:** Loại bỏ "undifferentiated heavy lifting" trong việc tự quản lý conversational state, lịch sử hội thoại và trích xuất tri thức.

## 4. Các trường hợp sử dụng phổ biến (Common Use Cases)
- **Conversational agents:** Chatbot CSKH ghi nhớ vấn đề và sở thích trước đó của khách hàng.
- **Task-oriented / workflow agents:** Agent điều phối quy trình nhiều bước (như phê duyệt hóa đơn) dùng memory để theo dõi trạng thái từng bước.
- **Multi-agent systems:** Nhóm nhiều agent (ví dụ chuỗi cung ứng) dùng chung một memory store để đồng bộ tồn kho, dự báo nhu cầu và tối ưu logistics.
- **Autonomous or planning agents:** Agent tự hành lập kế hoạch, thích nghi với điều kiện môi trường và học hỏi từ kinh nghiệm quá khứ để cải thiện quyết định tương lai.

> **Exam Tip (MLA-C02):** **Short-term memory** phục vụ mạch hội thoại trong cùng session; **Long-term memory** tự động trích xuất insights (preferences, facts, summaries) để cá nhân hóa xuyên nhiều sessions và có thể dùng chung (share) giữa nhiều agent trong kiến trúc multi-agent.
