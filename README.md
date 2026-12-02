# learn-ai — AWS Certified Machine Learning Engineer - Associate (`MLA-C02`)

Tài liệu ôn thi, tóm tắt song ngữ Việt–Anh và bộ trang web học tập offline (HTML) cho chứng chỉ **AWS Certified Machine Learning Engineer - Associate (`MLA-C02`)**.

---

## 1. Các Trang Web Học Tập Offline (Bilingual VI–EN HTML Hubs)

Mở trực tiếp các file `.html` bằng trình duyệt bất kỳ (hoạt động 100% offline, có nút chuyển **VI Song ngữ / EN gốc**, tìm kiếm tức thì `/`, mục lục tự động, checklist tiến độ `localStorage` và Dark/Light mode):

| File HTML | Nội dung |
| --- | --- |
| [`MLA-C02_Study_Hub.html`](MLA-C02_Study_Hub.html) | Tổng hợp kiến thức từ 2 khóa Udemy (`MLA-C02`) theo 4 Domains (`28% / 24% / 24% / 24%`), bảng quyết định nhanh, bẫy đề thi và khung roadmap tính năng Trắc nghiệm |
| [`Official_Docs_Part1_ExamGuide_GenAI.html`](Official_Docs_Part1_ExamGuide_GenAI.html) | **63 trang tài liệu chính thức AWS:** Official `MLA-C02` Exam Guide (9 trang) + Amazon Bedrock (23) + Amazon Bedrock AgentCore (19) + Amazon S3 Vectors (12) |
| [`Official_Docs_Part2_SageMaker_Data_SecOps.html`](Official_Docs_Part2_SageMaker_Data_SecOps.html) | **43 trang tài liệu chính thức AWS:** Amazon SageMaker AI (21) + Data/Vector & Analytics (12) + SecOps, Observability & Orchestration (10) |

---

## 2. Cấu Trúc Thư Mục Tài Liệu (Markdown)

- [`MLA-C02_Master_Syllabus.md`](MLA-C02_Master_Syllabus.md) — Đề cương tổng hợp `MLA-C02` & bộ lọc các phần outdated/out-of-scope từ `MLA-C01`.
- [`Study_Notes/`](Study_Notes/00_MLA-C02_Exam_Summary_Index.md) — Bản ghi chú tiếng Anh theo 4 Content Domains (`12` Task Statements).
- [`Study_Notes_VI/`](Study_Notes_VI/00_MLA-C02_Exam_Summary_Index.md) — Bản song ngữ Việt–Anh theo 4 Content Domains + từ điển thuật ngữ khó dịch.
- [`Official_AWS_Docs/`](Official_AWS_Docs/00_README_Official_Docs_Index.md) — **106 trang** nguyên văn crawl từ `https://docs.aws.amazon.com/` (+ `MLA-C02_Official_Exam_Guide.pdf`).
- [`Official_AWS_Docs_VI/`](Official_AWS_Docs_VI/) — **106 trang** bản chắt lọc/dịch song ngữ Việt–Anh tương ứng 1-to-1.
- [`Data_source/`](Data_source/) — Outline 2 khóa Udemy đã trích xuất *(các file `.pdf` và `.zip` bản quyền được loại trừ qua `.gitignore`)*.

---

## 3. Scripts Tự Động Hóa (Pure Python Stdlib)

```bash
# 1. Crawl lại tài liệu chính thức mới nhất từ docs.aws.amazon.com
python crawl_aws_docs.py

# 2. Build lại trang Study Hub từ Study_Notes/ và Study_Notes_VI/
python build_study_hub.py

# 3. Build lại 2 trang HTML tài liệu chính thức AWS (Part 1 & Part 2)
python build_official_docs_html.py
```
