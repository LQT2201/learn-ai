# Đăng ký và Triển khai mô hình với Model Registry - Amazon SageMaker AI / Model Registration Deployment with Model Registry - Amazon SageMaker AI

- **Source URL:** https://docs.aws.amazon.com/sagemaker/latest/dg/model-registry.html

---

## Chức năng cốt lõi (Core Capabilities)
**Amazon SageMaker Model Registry** đóng vai trò kho lưu trữ trung tâm quản lý vòng đời mô hình cho production:
- **Lập danh mục & Quản lý phiên bản:** Lưu trữ tập trung các mô hình sẵn sàng cho production và theo dõi từng phiên bản (*model versions*).
- **Gắn kết siêu dữ liệu & Tài liệu quản trị:** Liên kết *training metrics*, xem thông tin từ **Amazon SageMaker Model Cards**, và theo dõi **model lineage** (truy xuất nguồn gốc và khả năng tái lập *reproducibility*).
- **Quản trị phê duyệt & Triển khai:** Định nghĩa các giai đoạn (*staging construct*), quản lý **trạng thái phê duyệt (*approval status*)** (ví dụ: `Approved`, `Rejected`, `PendingManualApproval`), triển khai lên production và tự động hóa qua **CI/CD** (kết hợp EventBridge/Pipelines).
- **Chia sẻ mô hình:** Hỗ trợ chia sẻ mô hình giữa các người dùng hoặc tài khoản (*cross-account sharing*).

---

## Cấu trúc phân cấp & Quy trình chuẩn (Hierarchy & Typical Workflow)
Cấu trúc phân cấp gồm 3 lớp: **Collections** (tùy chọn, nhóm các Model Groups theo danh mục) -> **Model (Package) Groups** (nhóm theo bài toán cụ thể) -> **Model Versions** (từng phiên bản mô hình được đăng ký).

**Quy trình điển hình:**
1. Tạo một **Model Group** cho bài toán ML mục tiêu.
2. Tạo một ML pipeline (**SageMaker Pipelines**) để huấn luyện và đánh giá mô hình.
3. Sau mỗi lần chạy pipeline, đăng ký một **model version** mới vào **Model Group** đã tạo.
4. (Tùy chọn) Phân loại các Model Groups vào một hoặc nhiều **Model Registry Collections** để dễ quản lý.
