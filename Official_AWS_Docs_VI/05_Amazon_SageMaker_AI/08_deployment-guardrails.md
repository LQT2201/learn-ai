# Rào chắn bảo vệ triển khai khi cập nhật mô hình trên Production / Deployment guardrails for updating models in production - Amazon SageMaker AI

- **Source URL:** https://docs.aws.amazon.com/sagemaker/latest/dg/deployment-guardrails.html

---

## Tổng quan (Overview)
**Deployment guardrails** là tập hợp các tùy chọn triển khai được quản lý hoàn toàn (*fully managed*) trong SageMaker AI Inference giúp cập nhật mô hình ML trên production an toàn, kiểm soát quá trình chuyển lưu lượng và tự động hoàn tác (**auto-rollbacks**) khi có sự cố (độ trễ tăng, tỷ lệ lỗi cao).

- **Phạm vi áp dụng:** **Chỉ áp dụng cho Asynchronous inference và Real-time inference** endpoints (không áp dụng cho Serverless hoặc các endpoint thuộc danh sách *Exclusions*).
- **Giám sát tiến trình (Visibility):** Theo dõi qua API **`DescribeEndpoint`** hoặc **Amazon CloudWatch Events / Amazon EventBridge** (sự kiện Endpoint deployment state change).

---

## Hai chiến lược triển khai (Deployment Types)

### 1. Blue/Green Deployments (Triển khai Xanh dương / Xanh lá)
Chuyển lưu lượng từ cụm cũ (**blue fleet**) sang cụm mới (**green fleet**) chứa bản cập nhật, giám sát bằng **Amazon CloudWatch alarms** trong khoảng thời gian theo dõi (**baking period**). Nếu không có alarm nào kích hoạt (*trip*), SageMaker AI sẽ chấm dứt blue fleet; nếu có alarm kích hoạt, tự động rollback về blue fleet.

Có **3 chế độ chuyển lưu lượng (*traffic shifting modes*)**:
1. **All at once (Chuyển toàn bộ cùng lúc):** Chuyển 100% traffic từ blue sang green ngay lập tức -> CloudWatch alarms giám sát green fleet trong *baking period* -> An toàn thì xóa blue fleet.
2. **Canary (Chim hoàng yến):** Chuyển một phần nhỏ traffic (**canary**) sang green fleet và giám sát trong *baking period* -> Nếu thành công, chuyển toàn bộ phần traffic còn lại sang green fleet rồi mới xóa blue fleet.
3. **Linear (Tuyến tính):** Chia nhỏ quá trình chuyển traffic thành **`n` bước cách đều nhau theo tuyến tính** (tùy biến số bước và tỷ lệ phần trăm traffic chuyển ở mỗi bước), kiểm tra alarms qua từng bước.

### 2. Rolling Deployments (Triển khai cuốn chiếu)
Cập nhật endpoint từng bước: SageMaker AI cấp phát dần dung lượng mới và chuyển traffic sang cụm mới theo kích thước lô (**batch size** — theo số lượng instance hoặc phần trăm capacity) do bạn chỉ định. Nếu không có CloudWatch alarm kích hoạt trong *baking period*, các instance tương ứng ở cụm cũ sẽ được dọn dẹp trước khi sang batch tiếp theo.

---

## API & Quản lý (APIs)
- Tạo và quản lý qua API **`CreateEndpoint`** và **`UpdateEndpoint`** (hoặc AWS CLI).
- Nếu endpoint sử dụng tính năng nằm trong danh sách *Exclusions*, không thể dùng deployment guardrails hoặc CloudWatch Events tương ứng.
