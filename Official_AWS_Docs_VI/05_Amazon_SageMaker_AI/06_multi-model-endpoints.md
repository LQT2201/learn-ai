# Endpoint đa mô hình - Amazon SageMaker AI / Multi-model endpoints - Amazon SageMaker AI

- **Source URL:** https://docs.aws.amazon.com/sagemaker/latest/dg/multi-model-endpoints.html

---

## Tổng quan (Overview)
**Multi-model endpoints (MME)** là giải pháp tiết kiệm chi phí và dễ mở rộng để triển khai **hàng nghìn mô hình** trên cùng một cụm tài nguyên (*shared fleet*) và một container phục vụ dùng chung (*shared serving container*).

- **Trường hợp lý tưởng:**
  - Số lượng lớn mô hình sử dụng **cùng ML framework** trên một container dùng chung.
  - Kết hợp giữa các mô hình truy cập thường xuyên (*frequently accessed*) và ít truy cập (*infrequently accessed*).
  - Các mô hình có **kích thước và độ trễ gọi tương đối tương đồng** để chia sẻ thời gian bộ nhớ (*time-sharing of memory resources*) hiệu quả.
  - Ứng dụng **chấp nhận được độ trễ *cold start*** khi gọi các mô hình ít dùng.
- **Khi nào KHÔNG nên dùng MME:** Các mô hình có lưu lượng TPS cao vượt trội hoặc yêu cầu độ trễ cực thấp ổn định nên triển khai trên **dedicated endpoints** (single-model endpoints).
- **Hỗ trợ phần cứng:** Hỗ trợ cả **CPU-backed** (có thể dùng custom container tích hợp **Multi Model Server - MMS**) và **GPU-backed** (ví dụ dùng **NVIDIA Triton Inference Server** container).

---

## Cơ chế hoạt động & Quản lý bộ nhớ (How Multi-Model Endpoints Work)
Thay vì tải toàn bộ mô hình từ Amazon S3 khi tạo endpoint, SageMaker AI **tải động (*dynamically loads*) và cache** mô hình khi có request:
1. **Định tuyến (Smart Routing):** SageMaker AI định tuyến request đến instance đã tải sẵn mô hình đó trong bộ nhớ. Khi lượng request tăng và có nhiều instance, lưu lượng sẽ được điều phối sang instance khác (và mô hình sẽ được tải về instance đó).
2. **Tải mô hình (Download & Load):** Nếu mô hình chưa có trong bộ nhớ container, SageMaker AI tải artifact từ S3 về ổ đĩa (*storage volume*) của instance, sau đó nạp vào bộ nhớ container (RAM hoặc GPU memory).
3. **Giải phóng bộ nhớ (Eviction / Unloading):**
   - Khi mức sử dụng bộ nhớ instance cao và cần nạp mô hình mới, SageMaker AI **dỡ bỏ (*unload*) các mô hình không sử dụng** khỏi bộ nhớ container, nhưng **giữ nguyên trên storage volume** để lần sau nạp lại nhanh mà không cần tải lại từ S3.
   - Nếu storage volume đầy, SageMaker AI mới xóa các mô hình không dùng khỏi ổ đĩa của instance.
4. **Thêm / Xóa mô hình không downtime:**
   - **Thêm mô hình:** Chỉ cần upload artifact lên S3 bucket và gọi invoke; **không cần cập nhật endpoint** hay sửa code.
   - **Xóa mô hình:** Ngừng gửi request tới mô hình đó và xóa artifact khỏi S3 bucket.
   - *Lưu ý sau khi update MME:* Các request ban đầu có thể có độ trễ cao hơn trong lúc cơ chế **Smart Routing** học lại mẫu lưu lượng (*traffic pattern*).

---

## Tính năng tương thích (Supported Features)
- **AWS PrivateLink** và **Amazon VPCs**
- **Auto scaling**
- **Serial inference pipelines** (lưu ý: chỉ được phép có **tối đa 1 container bật multi-model** trong một inference pipeline)
- **A/B testing** (nhiều production variants)
