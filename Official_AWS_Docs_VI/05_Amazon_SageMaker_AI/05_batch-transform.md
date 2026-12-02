# Chuyển đổi hàng loạt để suy luận với Amazon SageMaker AI / Batch transform for inference with Amazon SageMaker AI - Amazon SageMaker AI

- **Source URL:** https://docs.aws.amazon.com/sagemaker/latest/dg/batch-transform.html

---

## Khi nào sử dụng Batch Transform (Use Cases)
Sử dụng **Batch Transform** khi cần:
- Tiền xử lý tập dữ liệu (*preprocess datasets*) để loại bỏ nhiễu hoặc thiên lệch (*noise/bias*) trước khi huấn luyện hoặc suy luận.
- Lấy dự đoán (*inferences*) trên các **tập dữ liệu lớn (large datasets)**.
- Chạy suy luận khi **không cần duy trì một persistent endpoint** (endpoint chạy liên tục).
- Liên kết bản ghi đầu vào với kết quả dự đoán (*associate input records with inferences*) để dễ diễn giải báo cáo (lọc/nối dữ liệu đầu vào với đầu ra).

---

## Cơ chế phân phối & Xử lý Mini-batch (Distribution & Mini-batch Mechanics)
Khi khởi tạo job qua API **`CreateTransformJob`**:
- **Phân bổ dữ liệu theo S3 Object Key:** SageMaker AI phân chia các object trong Amazon S3 theo key và ánh xạ từng file tới các compute instances.
  - *Bẫy thi quan trọng:* Nếu chỉ có **1 file input duy nhất** nhưng khởi chạy nhiều compute instances, chỉ có **1 instance xử lý file đó**, các instance còn lại sẽ bị **nhàn rỗi (idle)**.
  - Mỗi file đầu vào được xử lý riêng biệt; SageMaker AI **không gộp mini-batch từ các file khác nhau**.
- **Định dạng đầu ra:** Với mỗi file input (ví dụ `input1.csv`), job tạo ra 1 file output tương ứng giữ nguyên thứ tự bản ghi với đuôi **`.out`** (ví dụ `input1.csv.out`). Số lượng file output luôn bằng số lượng file input.

### Các tham số cấu hình quan trọng (`CreateTransformJob`)

| Tham số | Giá trị & Quy tắc quan trọng |
| --- | --- |
| **`SplitType`** | Đặt thành **`Line`** để tách file input thành các mini-batch theo dòng. Đặt **`None`** (hoặc file không thể tách) để gửi toàn bộ file trong 1 request duy nhất. *(Lưu ý: Batch Transform không hỗ trợ CSV chứa ký tự xuống dòng nhúng bên trong trường dữ liệu / embedded newline).* |
| **`AssembleWith`** | Khi `SplitType` là `Line`, đặt `AssembleWith` = **`Line`** để nối các kết quả đầu ra bằng dấu xuống dòng (không gộp nhiều file lại với nhau). Nếu không chỉ định, mặc định nối theo định dạng nhị phân (*binary*). |
| **`MaxPayloadInMB`** | Giới hạn kích thước mỗi mini-batch gửi tới container; **tối đa 100 MB**. Đặt **`0`** để stream dữ liệu cực lớn bằng HTTP chunked encoding (lưu ý: *built-in algorithms không hỗ trợ giá trị `0`*). |
| **`MaxConcurrentTransforms`** | Số lượng request đồng thời gửi tới mỗi instance. Giá trị lý tưởng là **bằng số compute workers** trong batch transform job. |
| **Ràng buộc tích số** | Tổng dung lượng đồng thời **`MaxConcurrentTransforms * MaxPayloadInMB` không được vượt quá 100 MB**. |
| **`BatchStrategy`** | Chiến lược gom bản ghi (`MultiRecord` hoặc `SingleRecord`). |

---

## Tối ưu tốc độ & Kiểm thử (Speed Optimization & Testing)
- **Tối ưu tốc độ:** Tinh chỉnh `MaxPayloadInMB`, `MaxConcurrentTransforms`, và `BatchStrategy`. Với built-in algorithms, SageMaker AI tự động tìm giá trị tối ưu; với custom algorithms, cung cấp cấu hình qua endpoint `/execution-parameters`.
- **Kiểm thử các biến thể sản xuất (*Test production variants*):** Tạo các transform job riêng biệt cho từng biến thể mô hình/hyperparameter trên cùng validation dataset, chỉ định model name và S3 output riêng, sau đó phân tích bằng Inference Pipeline Logs & Metrics.
