# So sánh Long-Term Memory và Retrieval-Augmented Generation (RAG) / Compare long-term memory with Retrieval-Augmented Generation

- **Source URL:** https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/memory-ltm-rag.html

---

## 1. So sánh vai trò bổ trợ giữa LTM và RAG
Long-term memory (LTM) trong AgentCore Memory và Retrieval-Augmented Generation (RAG - chẳng hạn Amazon Bedrock Knowledge Bases) giải quyết hai bài toán khác nhau và **bổ trợ lẫn nhau (complementary roles)**:

| Tiêu chí | Long-Term Memory (AgentCore Memory) | Retrieval-Augmented Generation (RAG / Knowledge Bases) |
| --- | --- | --- |
| **Câu hỏi cốt lõi trả lời** | **"Người dùng là ai và điều gì đã xảy ra trước đây?"** | **"Các nguồn tin cậy hiện tại nói gì?"** |
| **Bản chất dữ liệu** | Ngữ cảnh mang tính cá nhân & lịch sử phiên (user preferences, quyết định quá khứ, lịch sử hội thoại, mẫu hành vi, trạng thái workflow nhiều bước). | Tri thức thực tế chuẩn xác, tài liệu quy mô lớn hoặc dễ thay đổi (tài liệu kỹ thuật, chính sách công ty, thông số sản phẩm, chuyên môn miền). |
| **Mục tiêu chính** | Duy trì **tính liên tục (continuity)** và **cá nhân hóa (personalization)** xuyên suốt các phiên tương tác. | Đảm bảo **độ chính xác thực tế (factual accuracy)** bằng cách truy xuất trực tiếp từ kho dữ liệu chuẩn tại thời điểm truy vấn (query time). |
| **Tình huống không phù hợp** | Không dùng để lưu kho tài liệu doanh nghiệp đồ sộ hoặc tài liệu chính sách cập nhật liên tục. | Không tự động lưu vết hành vi cá nhân, sở thích người dùng hay tiến trình hội thoại liên phiên. |

## 2. Kết hợp LTM và RAG trong thực tế
Khi sử dụng đồng thời cả LTM và RAG, agent vừa **thân quen (familiar)** với từng khách hàng nhờ ngữ cảnh ghi nhớ từ LTM, vừa **chuẩn xác về mặt dữ kiện (factually grounded)** nhờ tri thức cập nhật theo thời gian thực từ RAG.

> **Exam Tip (MLA-C02):** Đây là câu hỏi phân biệt kiến trúc kinh điển:
> - Cần ghi nhớ **sở thích cá nhân, quyết định cũ, lịch sử người dùng** xuyên phiên $\rightarrow$ **AgentCore Long-Term Memory**.
> - Cần tra cứu **chính sách, tài liệu kỹ thuật mới nhất, kho tri thức quy mô lớn** $\rightarrow$ **RAG (Amazon Bedrock Knowledge Bases)**.
> - Cần cả hai $\rightarrow$ Kết hợp **LTM + RAG**.
