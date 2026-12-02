# Content Domain 4: Vận hành, giám sát và bảo mật các giải pháp ML và AI / Content Domain 4: Operating, Monitoring, and Securing ML and AI Solutions

- **Source URL:** https://docs.aws.amazon.com/aws-certification/latest/machine-learning-engineer-associate-02/machine-learning-engineer-associate-02-domain4.html

---

## Các tác vụ (Tasks)

- **Task 4.1:** Giám sát quá trình suy luận và hiệu năng của mô hình ML và AI (Monitor ML and AI model inference and performance).
- **Task 4.2:** Tối ưu hóa và quản lý chi phí cũng như hiệu năng hạ tầng ML và AI (Optimize and manage ML and AI infrastructure costs and performance).
- **Task 4.3:** Bảo mật các khối lượng công việc và model endpoints của ML và AI (Secure ML and AI workloads and model endpoints).

## Task 4.1: Giám sát quá trình suy luận và hiệu năng của mô hình ML và AI (Monitor ML and AI model inference and performance)

- **Skill 4.1.1:** Giám sát hiệu năng mô hình trên môi trường production bằng Amazon CloudWatch generative AI observability (khả năng quan sát AI tạo sinh), Amazon Bedrock Model Evaluation và các pipeline phát hiện trôi (drift detection pipelines).
- **Skill 4.1.2:** Giám sát các quy trình (workflows) để phát hiện bất thường (anomalies) hoặc lỗi trong quá trình xử lý dữ liệu hoặc suy luận mô hình.
- **Skill 4.1.3:** Phát hiện các thay đổi trong phân phối dữ liệu (data distribution) có thể ảnh hưởng đến hiệu năng mô hình.
- **Skill 4.1.4:** Giám sát hiệu năng mô hình trên production bằng kiểm thử A/B (A/B testing).
- **Skill 4.1.5:** Giám sát và tự động hóa việc quản lý hiệu năng và điều phối của agent (ví dụ: phát hiện lỗi điều phối [coordination failure detection], luồng phản hồi bị cắt cụt [truncated streaming], lỗi công cụ [tool failures]).
- **Skill 4.1.6:** Cấu hình giám sát hiệu năng chuyên biệt cho AI đối với các foundation models (FMs), chẳng hạn như Amazon Bedrock evaluations.

## Task 4.2: Tối ưu hóa và quản lý chi phí cũng như hiệu năng hạ tầng ML và AI (Optimize and manage ML and AI infrastructure costs and performance)

- **Skill 4.2.1:** Lựa chọn các dòng máy ảo suy luận (inference instance families) để tối ưu hóa hiệu năng và chi phí.
- **Skill 4.2.2:** Cấu hình và sử dụng các công cụ để khắc phục sự cố (troubleshoot) và phân tích tài nguyên (ví dụ: Amazon CloudWatch, Amazon Bedrock AgentCore Observability, AWS X-Ray).
- **Skill 4.2.3:** Thiết lập bảng điều khiển (dashboards) để theo dõi các chỉ số hiệu năng (performance metrics).
- **Skill 4.2.4:** Tối ưu hóa công suất/dung lượng (capacity) cho chi phí, hiệu năng và độ tin cậy (reliability).
- **Skill 4.2.5:** Tối ưu hóa chi phí và thiết lập hạn mức chi phí (cost quotas) bằng các công cụ quản lý chi phí phù hợp.
- **Skill 4.2.6:** Tối ưu hóa chi phí hạ tầng bằng cách lựa chọn các tùy chọn mua sắm/thanh toán (purchasing options).
- **Skill 4.2.7:** Đánh giá tác động chi phí (cost implications) của việc sử dụng FMs cho suy luận (inference) trên production.
- **Skill 4.2.8:** Giám sát các mẫu tiêu thụ tài nguyên của agent (agent resource consumption patterns).
- **Skill 4.2.9:** Quản lý chi phí suy luận FM thông qua tối ưu hóa mức sử dụng (usage optimization).
- **Skill 4.2.10:** Giám sát các mẫu chi phí chuyên biệt cho AI (ví dụ: tối ưu hóa sử dụng token [token usage optimization], chi phí tính toán embedding [embedding computation costs], tối ưu hóa lưu trữ vector database [vector database storage optimization]).

## Task 4.3: Bảo mật các khối lượng công việc và model endpoints của ML và AI (Secure ML and AI workloads and model endpoints)

- **Skill 4.3.1:** Bảo mật các CI/CD pipelines bằng cách kiểm tra lỗ hổng mã nguồn và image (code and image vulnerabilities) (ví dụ: sử dụng Amazon CodeGuru, Amazon Inspector).
- **Skill 4.3.2:** Cấu hình quyền truy cập đặc quyền tối thiểu (least privilege access) tới các tạo phẩm (artifacts) ML và AI.
- **Skill 4.3.3:** Cấu hình các IAM policies và roles cho người dùng và ứng dụng trong các hệ thống ML và AI.
- **Skill 4.3.4:** Cấu hình giám sát, kiểm toán (auditing), tuân thủ (compliance) và ghi nhật ký (logging) toàn diện cho các hệ thống ML và AI (ví dụ: AWS CloudTrail, AWS Config).
- **Skill 4.3.5:** Khắc phục sự cố và gỡ lỗi các vấn đề bảo mật trong các hệ thống ML và AI.
- **Skill 4.3.6:** Tạo VPCs, subnets và security groups để cô lập (isolate) an toàn các hệ thống ML và AI.
- **Skill 4.3.7:** Xác định và giảm thiểu các rủi ro và lỗ hổng bảo mật trong các hệ thống ML và AI.
- **Skill 4.3.8:** Lựa chọn loại thông tin xác thực (credential type) phù hợp để truy cập FMs (ví dụ: Amazon Bedrock API keys, IAM credentials).
- **Skill 4.3.9:** Triển khai các biện pháp bảo vệ (safeguards) và bảo vệ dữ liệu nhạy cảm (sensitive data protection) để đáp ứng yêu cầu ứng dụng và các chính sách AI có trách nhiệm (responsible AI policies) (ví dụ: sử dụng Amazon Bedrock Guardrails).
