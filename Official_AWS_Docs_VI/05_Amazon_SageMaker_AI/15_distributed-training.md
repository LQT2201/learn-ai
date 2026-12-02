# Huấn luyện phân tán trong Amazon SageMaker AI / Distributed training in Amazon SageMaker AI - Amazon SageMaker AI

- **Source URL:** https://docs.aws.amazon.com/sagemaker/latest/dg/distributed-training.html

---

## Tổng quan (Overview)
Amazon SageMaker AI cung cấp các thư viện huấn luyện phân tán (*distributed training libraries*) cho **data parallelism** và **model parallelism** ở quy mô lớn (đặc biệt cho Computer Vision và NLP), đồng thời hỗ trợ các framework phổ biến như **PyTorch DistributedDataParallel (DDP)**, `torchrun`, **MPI (`mpirun`)** và parameter server. Các thư viện của SageMaker AI tối ưu hóa giao tiếp liên node (*inter-instance communication*) để đạt hiệu suất GPU cao hơn và rút ngắn thời gian huấn luyện.

---

## Hai chiến lược huấn luyện phân tán (Distributed Training Solutions)

| Tiêu chí | Data Parallelism (Song song dữ liệu) | Model Parallelism (Song song mô hình) |
| --- | --- | --- |
| **Bài toán giải quyết** | **Tăng tốc xử lý dữ liệu lớn** (mô hình vẫn vừa vặn bộ nhớ của **1 GPU** cùng ít nhất 1 bản ghi). | **Mở rộng kích thước mô hình cực lớn** (ví dụ Large Transformers, ảnh phân giải cao) **không vừa bộ nhớ của 1 GPU/instance**. |
| **Cách chia tải** | Tập dữ liệu được chia nhỏ qua nhiều GPU; **mỗi GPU giữ 1 bản sao (*replica*) đầy đủ của mô hình** và xử lý batch dữ liệu khác nhau. | **Mô hình được phân mảnh (partitioned)** qua nhiều GPU; mỗi GPU giữ một tập hợp các layer/trọng số và truyền dữ liệu trung gian qua nhau. |
| **Cơ chế đồng bộ / tối ưu** | Sau forward/backward pass, đồng bộ và tính trung bình gradient qua tất cả replicas bằng thao tác **`allreduce`** (có thể gây nghẽn mạng nếu cluster lớn hoặc phần cứng không tối ưu). | Sử dụng **Pipeline Execution Schedule (Pipelining)** với các **micro-batches** để các GPU tính toán đồng thời trên các mẫu dữ liệu khác nhau, tránh lãng phí thời gian chờ tuần tự. |

---

## Thuật ngữ & Công thức quan trọng (Key Concepts & Formulas)
- **Cluster size:** `Cluster size = (Số lượng instances) * (Số lượng GPUs trên mỗi instance)`. *(Ví dụ: 2 instances `ml.p3.8xlarge`, mỗi instance 4 GPUs -> Cluster size = 8).*
- **Global batch size (Mini-batch):** Tổng số bản ghi gửi vào cụm trong một iteration để tính gradient. Trong Data Parallelism:
  - `Global batch size = (Số lượng model replicas) * (Per-replica batch size)`.
- **Per-replica batch size:** Số bản ghi gửi tới mỗi bản sao mô hình trong một lần forward/backward pass.
- **Micro-batch:** Tập con của mini-batch (hoặc của per-replica batch trong hybrid parallelism), được nạp tuần tự vào pipeline theo *execution schedule* của thư viện model parallelism.
- **Epoch vs. Iteration:**
  - **Iteration:** 1 lần forward + backward pass trên 1 global batch (mini-batch).
  - **Epoch:** 1 vòng duyệt toàn bộ tập dữ liệu (`Số iterations / epoch = Tổng mẫu dữ liệu / Global batch size`; ví dụ 5,000 mẫu, global batch 500 -> 10 iterations/epoch).
- **Learning rate:** Tham số điều chỉnh mức độ thay đổi trọng số theo sai số, ảnh hưởng trực tiếp tới tốc độ và khả năng hội tụ (*convergence*).
