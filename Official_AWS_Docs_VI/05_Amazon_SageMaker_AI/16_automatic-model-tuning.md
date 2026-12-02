# Tinh chỉnh mô hình tự động với SageMaker AI / Automatic model tuning with SageMaker AI - Amazon SageMaker AI

- **Source URL:** https://docs.aws.amazon.com/sagemaker/latest/dg/automatic-model-tuning.html

---

## Tổng quan (Overview)
**Amazon SageMaker AI Automatic Model Tuning (AMT)** — còn gọi là **Hyperparameter Tuning (HPO)** — tự động tìm ra phiên bản mô hình tốt nhất bằng cách chạy nhiều training jobs trên tập dữ liệu của bạn với các tổ hợp giá trị siêu tham số (*hyperparameters*) khác nhau trong phạm vi (*ranges*) bạn chỉ định, nhằm tối ưu hóa một **objective metric** (ví dụ: tối đa hóa **AUC** cho bài toán phân loại nhị phân với XGBoost trên các tham số như `eta`, `alpha`, `min_child_weight`, `max_depth`).

---

## Đặc điểm & Tích hợp chính (Key Capabilities & Best Practices)
- **Phạm vi hỗ trợ:** Hoạt động với:
  - **Built-in algorithms** (thuật toán có sẵn của SageMaker)
  - **Custom algorithms** (thuật toán tự xây dựng / BYOC)
  - **Pre-built containers** cho các ML frameworks phổ biến.
- **Tiết kiệm chi phí với Managed Spot Training:** AMT hỗ trợ chạy các training jobs trên **Amazon EC2 Spot instances** để giảm chi phí huấn luyện.
- **Tiêu chí dừng & Kiểm soát tài nguyên:**
  - Thiết lập **completion criteria** để dừng tuning job khi đạt ngưỡng chất lượng mô hình kỳ vọng hoặc giới hạn tài nguyên.
  - Hỗ trợ **Early Stopping** (dừng sớm các training job kém hiệu quả), **Warm Start** (tận dụng kết quả từ tuning job trước) và **Multiple-algorithm HPO** (tinh chỉnh nhiều thuật toán cùng lúc).
- **Điều kiện tiên quyết trước khi chạy AMT:**
  1. Có bài toán ML rõ ràng, tập dữ liệu chuẩn hóa và metric đánh giá thành công cụ thể.
  2. **Đã chạy thành công ít nhất 1 training job đơn lẻ** với thuật toán và tập dữ liệu đó trước khi kích hoạt AMT.
