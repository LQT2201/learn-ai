# Thư viện cài sẵn trong AgentCore Code Interpreter / Pre-installed libraries - Amazon Bedrock AgentCore

- **Source URL:** https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/code-interpreter-preinstalled-libraries.html

---

## 1. Tổng quan
**AgentCore Code Interpreter** tích hợp sẵn bộ thư viện phong phú cho cả **Python** và **Node.js**, cho phép agent sử dụng ngay trong sandbox mà không tốn thời gian hay cần quyền mạng để cài đặt thêm (trừ các binary hệ thống đặc thù như `wkhtmltopdf` nếu dùng `pdfkit`).

Để kiểm tra chính xác danh sách và phiên bản đang cài trong phiên Python, có thể chạy `pkg_resources.working_set`.

## 2. Tóm tắt các nhóm thư viện Python cài sẵn (Pre-installed Python Libraries)

| Nhóm năng lực (Category) | Thư viện tiêu biểu & Chức năng |
| --- | --- |
| **Data Analysis & Visualization** (Phân tích & Trực quan hóa) | `pandas`, `polars`, `numpy`, `scipy`, `statsmodels`, `sympy`, `numba`, `pyarrow`, `numexpr`, `joblib`; trực quan hóa với `matplotlib`, `seaborn`, `plotly`, `bokeh`, `matplotlib-venn`, `mizani`. |
| **Machine Learning & AI** | Học máy & học sâu: `scikit-learn`, `xgboost`, `torch`, `torchvision`, `torchaudio`, `scikit-image`; NLP & Agent: `spacy`, `nltk`, `textblob`, `openai`, `mcp` (Model Context Protocol). |
| **Mathematical & Optimization** (Toán học & Tối ưu hóa) | Tối ưu lồi & quy hoạch tuyến tính: `cvxpy`, `ortools`, `pulp`, `z3-solver`, `python_constraint2`, `galois`; phân tích đồ thị: `networkx`, `igraph`. |
| **Web & API Development** | HTTP clients & scraping: `requests`, `httpx`, `urllib3`, `beautifulsoup4`; Frameworks & Servers: `fastapi`, `Flask`, `Django`, `starlette`, `tornado`, `uvicorn`, `gunicorn`, `Hypercorn`, `Jinja2`, `wsproto`, `sse-starlette`. |
| **Cloud & Database** | `boto3` (AWS SDK for Python), `duckdb` (in-process SQL), `SQLAlchemy`, `psycopg2-binary` (PostgreSQL), `pymongo` (MongoDB), `redis`. |
| **File, Document & Markup Processing** | Excel: `openpyxl`, `xlrd`, `XlsxWriter`, `pyxlsb`, `xlwt`; PDF: `PyPDF2`, `pdfplumber`, `pdf2image`, `pypdfium2`, `pdfminer.six`, `pdfrw`, `reportlab`, `fpdf`, `tabula-py`, `pypdf` (*lưu ý:* `pdfkit` cần tự cài `wkhtmltopdf` trong session); Word/PPT/Markdown/XML: `python-docx`, `docx2txt`, `docxcompose`, `python-pptx`, `odfpy`, `markitdown`, `pypandoc`, `markdown-it-py`, `lxml`, `defusedxml`, `xmltodict`. |
| **Image & Media Processing** | Ảnh & Thị giác: `pillow`, `opencv-python`, `imageio`, `Wand`, `pypng`, `PyWavelets`, `tifffile`; Âm thanh & Video: `moviepy`, `ffmpeg-python`, `ffmpy`, `pydub`, `gtts`, `mutagen`. |
| **Geospatial & Mapping** | `shapely` (hình học không gian), `pyshp` (Shapefile), `branca` (bản đồ HTML/JS). |
| **Dev Tools, Validation & Security** | Validation & Serialization: `pydantic`, `jsonschema`, `PyYAML`, `orjson`, `ujson`; Bảo mật/Mã hóa: `cryptography`, `bcrypt`, `PyNaCl`, `pyOpenSSL`; CLI & Độ tin cậy: `click`, `typer`, `rich`, `tqdm`, `loguru`, `tenacity`, `retrying`, `backoff`, `Faker`, `qrcode`, `smart-open`. |

## 3. Các gói Node.js cài sẵn (Node.js Packages)

| Package | Chức năng |
| --- | --- |
| `axios` | Promise-based HTTP client |
| `lodash` | Thư viện tiện ích xử lý dữ liệu/mảng/đối tượng |
| `uuid` | Sinh mã định danh UUID |
| `zod` | Kiểm tra hợp lệ schema ưu tiên TypeScript (TypeScript-first) |
| `cheerio` | Phân tích cú pháp và thao tác HTML |

> **Exam Tip (MLA-C02):** Code Interpreter đã có sẵn `boto3`, `pandas`, `polars`, `duckdb`, `scikit-learn`, `torch`, `ortools`, `cvxpy`, và bộ xử lý tài liệu (`openpyxl`, `python-docx`, `python-pptx`, `pdfplumber`, `tabula-py`, `markitdown`), giúp agent phân tích dữ liệu, tối ưu hóa và tạo báo cáo mà **không cần internet access** để `pip install` trong sandbox (trừ phụ thuộc hệ thống đặc biệt như `wkhtmltopdf`).
