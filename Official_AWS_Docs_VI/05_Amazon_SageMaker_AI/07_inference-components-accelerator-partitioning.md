# Sử dụng phân vùng GPU trên SageMaker AI Real-time Endpoints / Using GPU partitions on SageMaker AI real-time endpoints - Amazon SageMaker AI

- **Source URL:** https://docs.aws.amazon.com/sagemaker/latest/dg/inference-components-accelerator-partitioning.html

---

## Tổng quan (Overview)
**SageMaker AI GPU partitioning** sử dụng công nghệ **NVIDIA Multi-Instance GPU (MIG)** để chia một GPU vật lý thành nhiều phân vùng độc lập. Mỗi phân vùng có phần lát cắt tính toán (*compute slices*) cố định và một khối bộ nhớ GPU (*GPU memory*) riêng biệt.

- **Mục đích:** Chạy nhiều mô hình (dưới dạng các **Inference Components**) trên cùng một GPU khi từng mô hình không sử dụng hết công suất một GPU, giúp tăng hiệu suất sử dụng GPU (*GPU utilization*).
- **Lợi ích:**
  - **Cô lập ở mức phần cứng (*Hardware-enforced isolation*):** Mô hình trên phân vùng này không thể đọc bộ nhớ GPU hay chiếm dụng throughput của phân vùng khác. *(Lưu ý: Các mô hình trên cùng instance vẫn chia sẻ host CPU, host RAM, storage và networking).*
  - **Không thay đổi cách gọi API:** Client vẫn gọi theo `InferenceComponentName` như bình thường, không cần truyền thông tin phân vùng trong request.

---

## Cơ chế cấu hình & Vận hành (How GPU Partitioning Works)
Không thêm API operation, resource type hay IAM action mới; chỉ cấu hình thông qua **2 trường tùy chọn**:
1. **`AcceleratorPartitionLayouts`** (trên Production Variant của endpoint): Khai báo cách SageMaker AI phân chia mọi GPU trên mỗi instance thuộc variant đó.
2. **`AcceleratorPartitionType`** (trên Inference Component): Gán inference component vào một loại phân vùng cụ thể (ví dụ `mig-4g.20gb` = 4 compute slices + 20 GB GPU memory).

**Quy tắc & Giới hạn quan trọng (Exam Traps):**
- SageMaker AI thực hiện phân vùng GPU trong quá trình khởi tạo instance. Khi endpoint đạt trạng thái `InService`, tất cả phân vùng đã sẵn sàng và rỗng để bạn triển khai inference components vào.
- **Không thể thay đổi partition layout của endpoint đang chạy:** Gửi `UpdateEndpoint` tới cấu hình có layout khác sẽ bị từ chối với lỗi **400 error**. Muốn đổi layout phải **tạo endpoint mới**.
- Chỉ định `AcceleratorPartitionType` không hợp lệ cho GPU của instance sẽ bị từ chối với **400 error**.
- **Giới hạn CloudWatch Metrics:** Các endpoint có phân vùng GPU và inference components của chúng **không xuất bản các metric về mức sử dụng GPU, CPU, hay memory** (*GPU/CPU/memory utilization metrics*). Chỉ theo dõi được qua **invocation và latency metrics** của endpoint.

---

## Instance hỗ trợ, Regions & Bảng phân vùng (Supported Instances, Regions & Partition Types)

**AWS Regions hỗ trợ (7 Regions):** `us-east-1`, `us-east-2`, `us-west-2`, `ap-southeast-1`, `ap-northeast-1`, `eu-central-1`, `eu-west-1`.

**Các dòng Instance & Partition types hợp lệ:**

1. **P4d — NVIDIA A100 (40 GB):**
   - `mig-1g.5gb` (5 GB, tối đa 7 phân vùng/GPU)
   - `mig-1g.10gb` (10 GB, tối đa 4 phân vùng/GPU) — ***Lưu ý quan trọng:* Yêu cầu driver NVIDIA mới hơn image mặc định; phải đặt `InferenceAmiVersion` = `al2023-ami-sagemaker-inference-gpu-4-1` trên production variant, nếu không request vẫn được chấp nhận nhưng host sẽ lỗi khi phân vùng.**
   - `mig-2g.10gb` (10 GB, 3/GPU), `mig-3g.20gb` (20 GB, 2/GPU), `mig-4g.20gb` (20 GB, 1/GPU), `mig-7g.40gb` (40 GB, 1/GPU).
2. **P5 — NVIDIA H100 (80 GB):**
   - `mig-1g.10gb` (10 GB, 7/GPU), `mig-1g.20gb` (20 GB, 4/GPU), `mig-2g.20gb` (20 GB, 3/GPU), `mig-3g.40gb` (40 GB, 2/GPU), `mig-4g.40gb` (40 GB, 1/GPU), `mig-7g.80gb` (80 GB, 1/GPU).
3. **G7 — NVIDIA RTX PRO 4500 (32 GB):**
   - `mig-1g.16gb` (16 GB, 2/GPU), `mig-2g.32gb` (32 GB, 1/GPU).
4. **G7e — NVIDIA RTX PRO 6000 (96 GB):**
   - `mig-1g.24gb` (24 GB, 4/GPU), `mig-2g.48gb` (48 GB, 2/GPU), `mig-4g.96gb` (96 GB, 1/GPU).

*Ví dụ tính số phân vùng:* Một instance `ml.p4d.24xlarge` có 8 GPU; cấu hình layout gồm 3 phân vùng `mig-1g.5gb` mỗi GPU sẽ tạo ra tổng cộng `8 * 3 = 24` phân vùng trên instance đó.
