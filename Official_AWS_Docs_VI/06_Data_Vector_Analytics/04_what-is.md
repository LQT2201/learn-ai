# AWS Glue DataBrew là gì? / What is AWS Glue DataBrew?

- **Source URL:** https://docs.aws.amazon.com/databrew/latest/dg/what-is.html

---

## Tổng quan (Overview)

**AWS Glue DataBrew** là công cụ **visual data preparation** (chuẩn bị dữ liệu trực quan) cho phép người dùng làm sạch (**clean**) và chuẩn hóa (**normalize**) dữ liệu mà **không cần viết code (no-code)**.
- Giúp giảm tới **80% thời gian** chuẩn bị dữ liệu cho **analytics** và **machine learning (ML)** so với cách tự viết code tùy chỉnh.
- Hoạt động hoàn toàn **serverless**: Khám phá và chuyển đổi hàng terabyte dữ liệu thô mà không cần tạo cluster hay quản lý hạ tầng.
- Đối tượng sử dụng: **Business analysts**, **data scientists**, và **data engineers** dễ dàng cộng tác trên cùng giao diện dạng bảng (grid-like visual interface).

---

## Tính năng cốt lõi & Quy trình hoạt động (Key Features & Workflow)

1. **Tạo Project & Kết nối dữ liệu:** Mở dữ liệu trên giao diện bảng trực quan để xem phân phối giá trị (**value distributions**) và biểu đồ hồ sơ dữ liệu (**data profile**).
2. **Hơn 250 phép biến đổi dựng sẵn (250+ ready-made point-and-click transformations):**
   - Lọc bất thường (filtering anomalies), sửa giá trị không hợp lệ.
   - Xử lý giá trị thiếu: **removing nulls**, **replacing missing values**.
   - Chuẩn hóa định dạng (converting to standard formats), sửa lỗi không nhất quán của schema (**schema inconsistencies**).
   - Tạo cột mới bằng hàm tính toán.
   - Áp dụng kỹ thuật **Natural Language Processing (NLP)** như tách câu thành cụm từ (**split sentences into phrases**).
   - DataBrew đưa ra gợi ý thông minh (**smart suggestions**) để phát hiện vấn đề chất lượng dữ liệu khó tìm.
   - Xem trước ngay (**immediate previews**) dữ liệu trước và sau biến đổi trên một phần dữ liệu.
3. **Lưu thành Recipe (Công thức biến đổi):**
   - Các bước biến đổi được lưu thành **recipe**, có thể cập nhật, tái sử dụng cho các tập dữ liệu khác và triển khai chạy định kỳ (**deploy on a continuing basis**).
4. **Xuất kết quả (Output):**
   - Sau khi chạy recipe trên toàn bộ dataset, kết quả sạch sẽ được lưu vào **Amazon S3** để các hệ thống lưu trữ/phân tích/ML khác nạp vào sử dụng.
