# Giám sát lời gọi mô hình với Model Invocation Logging (CloudWatch Logs & Amazon S3) / Monitor model invocation using CloudWatch Logs and Amazon S3 - Amazon Bedrock

- **Source URL:** https://docs.aws.amazon.com/bedrock/latest/userguide/model-invocation-logging.html

---

## Tổng quan (Overview)

**Model invocation logging** cho phép thu thập toàn bộ dữ liệu request, response và metadata cho các lần gọi model trong tài khoản AWS tại một Region. Tính năng này **tắt theo mặc định (disabled by default)**; sau khi bật, logs được thu thập liên tục cho tới khi cấu hình logging bị xóa.

- **Các thao tác được ghi log:** `Converse`, `ConverseStream`, `InvokeModel`, `InvokeModelWithResponseStream`.
- **Phạm vi Endpoint:** **Chỉ hỗ trợ các lời gọi qua endpoint `bedrock-runtime`** (bao gồm cả Responses và Chat Completions APIs tương thích OpenAI trên endpoint này). Các lệnh gọi qua endpoint khác như **`bedrock-mantle` hiện KHÔNG được ghi vào invocation logging**.
- **Ràng buộc tài khoản & Region:** Đích lưu log (**Amazon S3** hoặc **CloudWatch Logs**) bắt buộc phải nằm trong **cùng AWS account và cùng AWS Region** với nơi bật cấu hình logging.
- **Modalities hỗ trợ cấu hình:** Có thể chọn bất kỳ tổ hợp nào trong **Text**, **Image**, **Embedding**, **Video** (khi chọn một modality, mọi model có hỗ trợ modality đó ở đầu vào hoặc đầu ra đều được ghi log).

---

## Cấu hình Đích lưu trữ & Bảo mật (Destinations & Security)

| Đích lưu trữ | Cách lưu dữ liệu & Giới hạn 100 KB | Quyền & Yêu cầu bảo mật | Khả năng phân tích |
| --- | --- | --- | --- |
| **Amazon S3** | Lưu file **Gzipped JSON** chứa batch các log records. Input/output JSON body $\le \mathbf{100\text{ KB}}$ nằm inline trong record; **dữ liệu nhị phân (ảnh) hoặc JSON body $> \mathbf{100\text{ KB}}$** được tách lưu thành object riêng dưới `data` prefix. | Bucket policy cấp quyền `s3:PutObject` cho service principal `bedrock.amazonaws.com` kèm điều kiện `aws:SourceAccount` và `aws:SourceArn`. **Bucket ACL phải được tắt (disabled)** để bucket policy có hiệu lực. Nếu dùng **SSE-KMS**, phải cấp `kms:GenerateDataKey` cho `bedrock.amazonaws.com` trên KMS key policy. | Truy vấn bằng **S3 Select**, **Amazon Athena**, catalog với **AWS Glue**, nạp vào **OpenSearch**, hoặc trigger **EventBridge**. |
| **CloudWatch Logs** | Gửi JSON log events tới log group chỉ định. Hỗ trợ input/output JSON body tối đa **100 KB** inline; **dữ liệu lớn hơn 100 KB hoặc binary image outputs bắt buộc cần S3 location đi kèm** (lưu dưới data prefix trên S3 và gắn tham chiếu trong log). | Cần tạo IAM role với Trust policy cho `bedrock.amazonaws.com` (`sts:AssumeRole` + condition `aws:SourceAccount`, `aws:SourceArn`) và Role policy cấp `logs:CreateLogStream`, `logs:PutLogEvents` vào log stream `.../log-stream:aws/bedrock/modelinvocations`. | Truy vấn thời gian thực bằng **CloudWatch Logs Insights** hoặc stream qua subscription filters. |

---

## Định dạng Log Entry & Truy vết Chi phí/Người gọi (Log Schema)

Mỗi log record (`schemaType: "ModelInvocationLog"`, `schemaVersion: "1.0"`) có cấu trúc thống nhất giữa S3 và CloudWatch Logs:

- **Các trường tự động ghi nhận:** `timestamp` (ISO 8601), `accountId`, `region`, `requestId`, `operation`, `modelId`, **`identity.arn`** (ARN của IAM/STS principal thực hiện request), `input` (`inputContentType`, `inputBodyJson`, `inputTokenCount`), `output` (`outputContentType`, `outputBodyJson`, `outputTokenCount`).
- **Trường do người gọi tự truyền:** **`requestMetadata`** — đối tượng JSON chứa các cặp key-value tag gắn kèm từng request (là **trường duy nhất** không do Bedrock tự sinh).
- **Phân bổ chi phí/token theo người dùng:** Có thể nhóm theo `identity.arn` bằng **CloudWatch Logs Insights** (`stats sum(input.inputTokenCount), sum(output.outputTokenCount) by identity.arn`) mà không cần thêm `requestMetadata`.

### API quản lý
- `PutModelInvocationLoggingConfiguration`
- `GetModelInvocationLoggingConfiguration`
- `DeleteModelInvocationLoggingConfiguration`

---

## Điểm cần nhớ cho kỳ thi (Exam Takeaways)

- **Ngưỡng 100 KB & Dữ liệu nhị phân (Image/Video):** CloudWatch Logs chỉ nhận text/JSON body $\le 100\text{ KB}$; dữ liệu **lớn hơn 100 KB hoặc binary images** **chỉ được lưu trên Amazon S3** (cần chỉ định S3 large-data delivery location khi dùng CloudWatch Logs).
- **S3 Bucket ACL phải bị tắt** để bucket policy cho `bedrock.amazonaws.com` hoạt động; nhớ `kms:GenerateDataKey` nếu bật SSE-KMS.
- **Endpoint gap:** Chỉ log traffic qua **`bedrock-runtime`**; traffic qua **`bedrock-mantle`** không được ghi.
- **Ràng buộc Region/Account:** S3 bucket và CloudWatch Log group phải **cùng account và cùng Region**.
- Phân tích token usage theo IAM role/user dựa vào trường **`identity.arn`**, hoặc phân nhóm theo ứng dụng/tenant bằng **`requestMetadata`**.
