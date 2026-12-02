# Amazon Inspector là gì? / What is Amazon Inspector?

- **Source URL:** https://docs.aws.amazon.com/inspector/latest/user/what-is-inspector.html

---

## Tổng quan (Overview)

**Amazon Inspector** là dịch vụ quản lý lỗ hổng bảo mật (**vulnerability management**) tự động khám phá (**automatically discovers**) và **quét liên tục (continually scans)** các workload để tìm **lỗ hổng phần mềm (software vulnerabilities)** và **lộ lọt mạng ngoài ý muốn (unintended network exposure)**.

### 3 Loại tài nguyên được quét:
1. **Amazon EC2 instances**
2. **Container images trong Amazon ECR**
3. **AWS Lambda functions**

Khi phát hiện vấn đề, Amazon Inspector tạo ra **finding** (báo cáo chi tiết về lỗ hổng, tài nguyên ảnh hưởng và khuyến nghị khắc phục).

---

## Các tính năng trọng tâm (Key Features — Exam Focus)

1. **Quản lý tập trung đa tài khoản qua AWS Organizations:**
   - Chỉ định một tài khoản làm **delegated administrator account** (tài khoản quản trị được ủy quyền).
   - Bật cho toàn bộ organization chỉ với 1 click và tự động kích hoạt cho các member account mới gia nhập sau này.
   - Delegated administrator xem được aggregated findings, bật/tắt scan và rà soát tài nguyên của tất cả member accounts.
2. **Quét liên tục theo sự kiện vòng đời (Continuous & Event-driven Scanning):**
   - Không cần lập lịch thủ công. Tự động quét lại ngay khi có thay đổi có thể phát sinh lỗ hổng: cài package mới trên EC2, cài bản vá (patch), hoặc khi có **CVE (Common Vulnerabilities and Exposures)** mới được công bố ảnh hưởng đến tài nguyên.
   - Khi bạn khắc phục xong lỗ hổng, Inspector **tự động phát hiện và đóng finding (auto-close)**.
3. **Đánh giá chính xác với Amazon Inspector Risk Score:**
   - Điều chỉnh điểm **NVD CVSS base score** theo ngữ cảnh môi trường thực tế của bạn.
   - *Ví dụ kinh điển:* Nếu một lỗ hổng trên EC2 chỉ khai thác được qua mạng, nhưng EC2 instance đó **không có đường mạng mở ra internet**, Inspector sẽ **hạ thấp Risk score** của finding đó.
4. **Dashboard & Risk-based Remediation:**
   - Bảng điều khiển hiển thị tỷ lệ phủ sóng quét (scan coverage), findings nghiêm trọng nhất và **Risk-based remediation panel** (liệt kê những lỗ hổng ảnh hưởng nhiều instance/image nhất để ưu tiên vá trước).
5. **Lọc, Suppression Rules & Xuất báo cáo:**
   - Dùng **suppression rules** để ẩn các findings không mong muốn; xuất báo cáo findings dưới định dạng **CSV** hoặc **JSON**.
6. **Tích hợp EventBridge & Security Hub CSPM:**
   - Gửi findings dưới dạng sự kiện tới **Amazon EventBridge** (để định tuyến tới AWS Lambda, Amazon SNS tự động xử lý gần thời gian thực).
   - Tự động đẩy findings sang **AWS Security Hub CSPM** để tổng hợp đánh giá trạng thái bảo mật toàn diện.

---

## Cách truy cập (Accessing Amazon Inspector)
- Hỗ trợ qua AWS Management Console, **AWS CLI**, AWS Tools for PowerShell, AWS SDKs, và Amazon Inspector REST API.
- Lưu ý khu vực: Khi gửi support request, Inspector có thể truy cập và xử lý findings liên quan trong cùng **geography** (vùng địa lý) của Region lưu trữ.
