# Thực thi mã và phân tích dữ liệu với AgentCore Code Interpreter / Execute code and analyze data using Amazon Bedrock AgentCore Code Interpreter

- **Source URL:** https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/code-interpreter-tool.html

---

## 1. Tổng quan AgentCore Code Interpreter
**Amazon Bedrock AgentCore Code Interpreter** là công cụ cung cấp **isolated sandbox environment** (môi trường hộp cát dạng container cô lập) cho phép AI agent viết, thực thi và gỡ lỗi code một cách an toàn nhằm thực hiện tính toán chính xác và phân tích dữ liệu phức tạp (giải quyết điểm yếu tính toán thuần lý thuyết của LLM).

## 2. Thông số kỹ thuật & Giới hạn quan trọng (Technical Specs & Limits)

| Thông số | Giá trị / Hỗ trợ |
| --- | --- |
| **Ngôn ngữ hỗ trợ** | **Python**, **JavaScript**, và **TypeScript** (kèm các runtime dựng sẵn và thư viện phổ biến cài sẵn). |
| **Giới hạn kích thước file — Inline upload** | Tối đa **100 MB**. |
| **Giới hạn kích thước file — qua Amazon S3 (terminal commands)** | Lên tới **5 GB** (xử lý tập dữ liệu cỡ gigabyte bằng execution role mà không vướng giới hạn API). |
| **Thời gian thực thi (Execution duration)** | Mặc định **15 phút**, có thể gia hạn tối đa lên tới **8 giờ (8 hours)**. |
| **Tùy chỉnh môi trường & Bảo mật** | Hỗ trợ cấu hình **session properties**, **network modes** (chế độ mạng / truy cập internet), **file system configurations**, **Root CA certificates**, và ghi log kiểm toán qua **AWS CloudTrail** + **Observability**. |

## 3. Lợi ích & Trường hợp sử dụng
- **Thực thi an toàn (Secure Code Execution):** Chạy code bất kỳ (arbitrary code) do LLM sinh ra trong container cô lập mà không làm lộ dữ liệu nhạy cảm hay ảnh hưởng hệ thống chủ.
- **Xử lý dữ liệu có cấu trúc:** Làm sạch, biến đổi và phân tích dữ liệu định dạng CSV, Excel, JSON...
- **Quy trình đa bước (Complex Workflows):** Kết hợp suy luận (reasoning) với tính toán thực tế, sửa lỗi lặp lại (iterative debugging), trả kết quả dạng **streams**.

## 4. Thực hành tốt (Best Practices)
- Giữ code snippet ngắn gọn, tập trung vào từng tác vụ cụ thể và dùng `try/except` để xử lý lỗi mượt mà.
- Lưu kết quả trung gian khi chạy quy trình phức tạp và dọn dẹp file tạm khi không dùng nữa.
- Dùng context manager **`code_session`** và đóng session ngay khi hoàn tất để giải phóng tài nguyên và tối ưu chi phí.

> **Exam Tip (MLA-C02):** Ghi nhớ 3 con số của **Code Interpreter**:
> - Inline file upload tối đa: **100 MB**
> - Upload/xử lý qua S3 bằng terminal commands: tối đa **5 GB**
> - Thời gian chạy: mặc định **15 phút**, tối đa **8 giờ**
> - Ngôn ngữ: **Python, JavaScript, TypeScript**.
