import concurrent.futures
import datetime
import glob
import json
import os
import re
import time
import urllib.error
import urllib.parse
import urllib.request
from html.parser import HTMLParser

OUT_ROOT = r"e:\Learning\AWS_MLA_C002\Official_AWS_Docs"
USER_AGENT = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36"
TIMEOUT_SEC = 15
MAX_WORKERS = 3


def fetch_bytes(url: str, retries: int = 2) -> tuple:
    """Fetch URL bytes politely with retries. Returns (status_code, final_url, bytes_or_None, error_str)."""
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": USER_AGENT,
            "Accept": "text/html,application/json,application/pdf,*/*;q=0.8",
            "Accept-Language": "en-US,en;q=0.9",
        },
    )
    last_err = ""
    for attempt in range(retries + 1):
        try:
            with urllib.request.urlopen(req, timeout=TIMEOUT_SEC) as resp:
                data = resp.read()
                return resp.status, resp.geturl(), data, ""
        except urllib.error.HTTPError as e:
            last_err = f"HTTP {e.code}: {e.reason}"
            if e.code in (403, 404, 410):
                return e.code, url, None, last_err
        except Exception as e:
            last_err = str(e)
        if attempt < retries:
            time.sleep(0.8 * (attempt + 1))
    return 0, url, None, last_err


class AwsDocHtmlToMarkdown(HTMLParser):
    """Pure-stdlib HTML-to-Markdown parser tailored to AWS documentation pages."""

    SKIP_TAGS = {"script", "style", "noscript", "svg", "nav", "footer", "header", "button", "select", "form"}
    SKIP_IDS = {"awsdocs-nav", "awsdocs-header", "awsdocs-footer", "awsdocs-feedback", "page-toc", "right-col"}
    SKIP_CLASSES = {"awsdocs-copyright", "awsdocs-feedback-container", "prev-next-buttons", "breadcrumb"}

    def __init__(self, base_url: str):
        super().__init__(convert_charrefs=True)
        self.base_url = base_url
        self.title = ""
        self.in_title = False
        self.title_done = False

        self.has_main_container = False
        self.capture_depth = 0
        self.skip_depth = 0
        self.tag_stack = []

        self.out = []
        self.in_pre = False
        self.in_code = False
        self.in_heading = 0
        self.list_stack = []
        self.in_table = False
        self.table_rows = []
        self.current_row = []
        self.current_cell = []
        self.in_cell = False
        self.link_href = None
        self.link_buf = []
        self.in_link = False
        self.in_blockquote = False

    def _attr_dict(self, attrs):
        return {k.lower(): (v or "") for k, v in attrs}

    def _should_skip_node(self, tag: str, attr_d: dict) -> bool:
        if tag in self.SKIP_TAGS:
            return True
        if attr_d.get("id", "") in self.SKIP_IDS:
            return True
        classes = set(attr_d.get("class", "").split())
        if classes & self.SKIP_CLASSES:
            return True
        return False

    def _emit(self, text: str):
        if not text:
            return
        if self.in_link:
            self.link_buf.append(text)
        elif self.in_cell:
            self.current_cell.append(text)
        else:
            self.out.append(text)

    def handle_starttag(self, tag, attrs):
        tag = tag.lower()
        attr_d = self._attr_dict(attrs)
        self.tag_stack.append(tag)

        if tag == "title" and not self.title_done:
            self.in_title = True

        if self.skip_depth > 0:
            self.skip_depth += 1
            return

        if not self.has_main_container:
            if attr_d.get("id") == "main-col-body" or tag == "main":
                self.has_main_container = True
                self.capture_depth = 1
                return
            if tag in self.SKIP_TAGS:
                self.skip_depth = 1
            return
        else:
            self.capture_depth += 1

        if self._should_skip_node(tag, attr_d):
            self.skip_depth = 1
            return

        classes = set(attr_d.get("class", "").split())
        if "awsdocs-note" in classes:
            self._emit("\n\n> ")
            self.in_blockquote = True

        if tag in ("h1", "h2", "h3", "h4", "h5", "h6"):
            lvl = min(int(tag[1]), 4)
            self.in_heading = lvl
            self._emit(f"\n\n{'#' * lvl} ")
        elif tag == "p":
            if self.in_cell:
                if self.current_cell:
                    self._emit(" ")
            elif self.list_stack:
                pass
            elif self.in_blockquote:
                self._emit("\n> ")
            else:
                self._emit("\n\n")
        elif tag == "br":
            self._emit("<br>" if self.in_cell else "\n")
        elif tag == "hr":
            self._emit("\n\n---\n\n")
        elif tag == "pre":
            self.in_pre = True
            self._emit("\n\n```\n")
        elif tag == "code":
            if not self.in_pre:
                self.in_code = True
                self._emit("`")
        elif tag in ("strong", "b"):
            if not self.in_pre and not self.in_heading:
                self._emit("**")
        elif tag in ("em", "i"):
            if not self.in_pre and not self.in_heading:
                self._emit("*")
        elif tag == "ul":
            self.list_stack.append(["ul", 0])
            self._emit("\n")
        elif tag == "ol":
            self.list_stack.append(["ol", 0])
            self._emit("\n")
        elif tag == "li":
            indent = "  " * max(0, len(self.list_stack) - 1)
            if self.list_stack and self.list_stack[-1][0] == "ol":
                self.list_stack[-1][1] += 1
                bullet = f"{self.list_stack[-1][1]}. "
            else:
                bullet = "- "
            self._emit(f"\n{indent}{bullet}")
        elif tag == "table":
            self.in_table = True
            self.table_rows = []
        elif tag == "tr" and self.in_table:
            self.current_row = []
        elif tag in ("th", "td") and self.in_table:
            self.in_cell = True
            self.current_cell = []
        elif tag == "a":
            href = attr_d.get("href", "").strip()
            if href and not href.startswith("#") and not href.startswith("javascript:"):
                self.link_href = urllib.parse.urljoin(self.base_url, href)
                self.in_link = True
                self.link_buf = []

    def handle_endtag(self, tag):
        tag = tag.lower()
        if tag == "title" and self.in_title:
            self.in_title = False
            self.title_done = True
        if self.tag_stack:
            self.tag_stack.pop()

        if self.skip_depth > 0:
            self.skip_depth -= 1
            if not self.has_main_container:
                return
            self.capture_depth = max(0, self.capture_depth - 1)
            if self.capture_depth == 0:
                self.has_main_container = False
            return

        if not self.has_main_container:
            return

        if tag in ("h1", "h2", "h3", "h4", "h5", "h6"):
            self.in_heading = 0
            self._emit("\n\n")
        elif tag == "pre":
            self.in_pre = False
            self._emit("\n```\n\n")
        elif tag == "code":
            if not self.in_pre and self.in_code:
                self.in_code = False
                self._emit("`")
        elif tag in ("strong", "b"):
            if not self.in_pre and not self.in_heading:
                self._emit("**")
        elif tag in ("em", "i"):
            if not self.in_pre and not self.in_heading:
                self._emit("*")
        elif tag == "ul":
            if self.list_stack:
                self.list_stack.pop()
            self._emit("\n")
        elif tag == "ol":
            if self.list_stack:
                self.list_stack.pop()
            self._emit("\n")
        elif tag in ("th", "td") and self.in_table:
            cell_txt = "".join(self.current_cell).strip()
            cell_txt = re.sub(r"\s+", " ", cell_txt).replace("|", "\\|")
            self.current_row.append(cell_txt)
            self.in_cell = False
            self.current_cell = []
        elif tag == "tr" and self.in_table:
            if any(self.current_row):
                self.table_rows.append(self.current_row)
            self.current_row = []
        elif tag == "table" and self.in_table:
            self.in_table = False
            if self.table_rows:
                cols = max(len(r) for r in self.table_rows)
                norm = [r + [""] * (cols - len(r)) for r in self.table_rows]
                lines = [
                    "| " + " | ".join(norm[0]) + " |",
                    "| " + " | ".join(["---"] * cols) + " |",
                ]
                for r in norm[1:]:
                    lines.append("| " + " | ".join(r) + " |")
                self._emit("\n\n" + "\n".join(lines) + "\n\n")
            self.table_rows = []
        elif tag == "a" and self.in_link:
            lbl = re.sub(r"\s+", " ", "".join(self.link_buf)).strip()
            href = self.link_href
            self.in_link = False
            self.link_href = None
            self.link_buf = []
            if lbl:
                self._emit(f"[{lbl}]({href})")
        elif tag == "div" and self.in_blockquote:
            self.in_blockquote = False
            self._emit("\n\n")

        self.capture_depth -= 1
        if self.capture_depth <= 0:
            self.has_main_container = False

    def handle_data(self, data):
        if self.in_title and not self.title_done:
            self.title += data
        if self.skip_depth > 0 or not self.has_main_container:
            return
        if self.in_pre:
            self._emit(data)
        else:
            collapsed = re.sub(r"\s+", " ", data)
            self._emit(collapsed)

    def get_markdown(self) -> str:
        raw = "".join(self.out)
        lines = raw.splitlines()
        cleaned = []
        in_fence = False
        blank_run = 0
        for ln in lines:
            if ln.strip().startswith("```"):
                in_fence = not in_fence
                cleaned.append(ln)
                blank_run = 0
                continue
            if in_fence:
                cleaned.append(ln.rstrip())
                continue
            s = ln.strip()
            if not s:
                blank_run += 1
                if blank_run <= 1:
                    cleaned.append("")
            else:
                blank_run = 0
                cleaned.append(ln.rstrip())
        return "\n".join(cleaned).strip() + "\n"


def html_to_markdown(html_bytes: bytes, url: str) -> tuple:
    text = html_bytes.decode("utf-8", errors="replace")
    parser = AwsDocHtmlToMarkdown(url)
    parser.feed(text)
    parser.close()
    md = parser.get_markdown()
    title = re.sub(r"\s+", " ", parser.title).strip()
    title = re.sub(r"\s*-\s*AWS.*$", "", title).strip() or url.rsplit("/", 1)[-1]
    if len(md.strip()) < 80:
        body_m = re.search(r"<body[^>]*>(.*)</body>", text, re.S | re.I)
        if body_m:
            wrapped = f"<main>{body_m.group(1)}</main>"
            p2 = AwsDocHtmlToMarkdown(url)
            p2.feed(wrapped)
            p2.close()
            md2 = p2.get_markdown()
            if len(md2.strip()) > len(md.strip()):
                md = md2
    return title, md


def flatten_toc(node, out_list):
    if isinstance(node, dict):
        href = node.get("href")
        title = node.get("title", "")
        if href:
            out_list.append((title, href))
        for ch in node.get("contents", []):
            flatten_toc(ch, out_list)
    elif isinstance(node, list):
        for item in node:
            flatten_toc(item, out_list)


def get_toc_entries(base_root: str) -> tuple:
    """Fetch toc-contents.json at base_root. Returns (entries_list, status_info)."""
    toc_url = urllib.parse.urljoin(base_root, "toc-contents.json")
    status, final_url, data, err = fetch_bytes(toc_url)
    if status == 200 and data:
        try:
            obj = json.loads(data.decode("utf-8", errors="replace"))
            entries = []
            flatten_toc(obj, entries)
            seen = set()
            dedup = []
            for title, href in entries:
                clean_href = href.split("#")[0]
                if not clean_href:
                    continue
                abs_url = urllib.parse.urljoin(base_root, clean_href)
                if abs_url not in seen:
                    seen.add(abs_url)
                    dedup.append((title, abs_url))
            return dedup, f"toc-contents.json HTTP 200 ({len(dedup)} entries)"
        except Exception as e:
            return [], f"toc-contents.json parse error: {e}"
    return [], f"toc-contents.json failed ({status}: {err})"


def extract_links_from_html(html_bytes: bytes, base_url: str) -> list:
    text = html_bytes.decode("utf-8", errors="replace")
    hrefs = re.findall(r'href=["\']([^"\']+)["\']', text, re.I)
    seen = set()
    res = []
    for h in hrefs:
        if h.startswith("#") or h.startswith("javascript:") or h.startswith("mailto:"):
            continue
        abs_u = urllib.parse.urljoin(base_url, h.split("#")[0])
        if abs_u not in seen:
            seen.add(abs_u)
            res.append(abs_u)
    return res


def safe_filename(name: str) -> str:
    s = re.sub(r"[^a-zA-Z0-9._-]+", "_", name).strip("_")
    return s[:80] or "page"


def crawl_pages(entries: list, out_dir: str, manifest_items: list):
    os.makedirs(out_dir, exist_ok=True)
    for old_md in glob.glob(os.path.join(out_dir, "*.md")):
        os.remove(old_md)

    today = datetime.date.today().isoformat()

    def worker(idx_entry):
        idx, (toc_title, url) = idx_entry
        status, final_url, data, err = fetch_bytes(url)
        if status != 200 or not data:
            return {
                "index": idx,
                "url": url,
                "status": status,
                "error": err,
                "saved_file": None,
            }
        page_title, md = html_to_markdown(data, final_url)
        title = page_title or toc_title or url.rsplit("/", 1)[-1]
        slug = url.rstrip("/").rsplit("/", 1)[-1].replace(".html", "")
        fname = f"{idx:02d}_{safe_filename(slug)}.md"
        fpath = os.path.join(out_dir, fname)
        header = (
            f"# {title}\n\n"
            f"- **Source URL:** {final_url}\n"
            f"- **Crawled Date:** {today}\n\n"
            f"---\n\n"
        )
        full_md = header + md
        with open(fpath, "w", encoding="utf-8") as f:
            f.write(full_md)
        words = len(md.split())
        return {
            "index": idx,
            "title": title,
            "url": final_url,
            "status": status,
            "error": "",
            "saved_file": fpath,
            "filename": fname,
            "bytes": os.path.getsize(fpath),
            "words": words,
            "body_md": md,
        }

    indexed = list(enumerate(entries, start=1))
    results = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=MAX_WORKERS) as ex:
        for res in ex.map(worker, indexed):
            results.append(res)
            manifest_items.append({k: v for k, v in res.items() if k != "body_md"})
    return results


def discover_exam_guide() -> tuple:
    """Discover all pages (and optional PDF) for the official MLA-C02 Exam Guide."""
    c02_root = "https://docs.aws.amazon.com/aws-certification/latest/machine-learning-engineer-associate-02/"
    entries, info = get_toc_entries(c02_root)
    selected = entries[:]
    pdf_urls = []

    landing_url = urllib.parse.urljoin(c02_root, "machine-learning-engineer-associate-02.html")
    st, final_u, data, _ = fetch_bytes(landing_url)
    if st == 200 and data:
        seen_u = {u for _, u in selected}
        if final_u not in seen_u:
            selected.insert(0, ("AWS Certified Machine Learning Engineer - Associate (MLA-C02)", final_u))
            seen_u.add(final_u)
        for l in extract_links_from_html(data, final_u):
            low = l.lower()
            if low.endswith(".pdf"):
                pdf_urls.append(l)
            elif l.startswith(c02_root) and low.endswith(".html") and l not in seen_u:
                selected.append((l.rsplit("/", 1)[-1], l))
                seen_u.add(l)
        info = f"{info} + landing scrape -> {len(selected)} MLA-C02 Exam Guide pages"

    pdf_urls.extend([
        "https://docs.aws.amazon.com/pdfs/aws-certification/latest/machine-learning-engineer-associate-02/machine-learning-engineer-associate-02.pdf",
    ])
    return selected, list(dict.fromkeys(pdf_urls)), info


def select_curated_entries(entries: list, include_specs: list, exclude_patterns: list, limit: int) -> list:
    """Select up to `limit` entries, respecting a per-pattern cap `(regex, max_for_pattern)`."""
    selected = []
    seen_urls = set()
    for pat, pat_cap in include_specs:
        rx = re.compile(pat, re.I)
        pat_count = 0
        for title, url in entries:
            if url in seen_urls:
                continue
            slug = url.rsplit("/", 1)[-1]
            hay = f"{title} {slug}"
            if rx.search(slug) or rx.search(hay):
                if any(re.search(ep, hay, re.I) for ep in exclude_patterns):
                    continue
                seen_urls.add(url)
                selected.append((title, url))
                pat_count += 1
                if len(selected) >= limit or pat_count >= pat_cap:
                    break
        if len(selected) >= limit:
            break
    return selected


def main():
    os.makedirs(OUT_ROOT, exist_ok=True)
    manifest = {
        "crawled_at": datetime.datetime.now().isoformat(),
        "sections": {},
    }

    # 1. Exam Guide (100% of MLA-C02 exam guide pages)
    eg_dir = os.path.join(OUT_ROOT, "01_Exam_Guide_MLA-C02")
    eg_entries, eg_pdfs, eg_info = discover_exam_guide()
    print(f"[01_Exam_Guide_MLA-C02] {eg_info}")
    eg_items = []
    eg_results = crawl_pages(eg_entries, eg_dir, eg_items) if eg_entries else []

    merged_path = ""
    ok_eg = [r for r in eg_results if r.get("saved_file")]
    if ok_eg:
        merged_path = os.path.join(eg_dir, "MLA-C02_Official_Exam_Guide_Full.md")
        with open(merged_path, "w", encoding="utf-8") as mf:
            mf.write("# AWS Certified Machine Learning Engineer - Associate (MLA-C02) — Official Exam Guide (Merged)\n\n")
            for r in ok_eg:
                mf.write(f"\n\n---\n\n<!-- Source: {r['url']} -->\n\n")
                mf.write(r["body_md"])

    downloaded_pdf = ""
    for purl in eg_pdfs:
        st, fu, pdata, _ = fetch_bytes(purl)
        if st == 200 and pdata and pdata[:4] == b"%PDF":
            pdf_out = os.path.join(eg_dir, "MLA-C02_Official_Exam_Guide.pdf")
            with open(pdf_out, "wb") as pf:
                pf.write(pdata)
            downloaded_pdf = pdf_out
            print(f"  Downloaded PDF: {fu} -> {pdf_out} ({len(pdata)} bytes)")
            break

    manifest["sections"]["01_Exam_Guide_MLA-C02"] = {
        "discovery": eg_info,
        "merged_file": merged_path,
        "pdf_file": downloaded_pdf,
        "items": eg_items,
    }

    # 2–5 Single-root Official Service Docs
    service_specs = [
        (
            "02_Amazon_Bedrock",
            "https://docs.aws.amazon.com/bedrock/latest/userguide/",
            [
                (r"^what-is-bedrock\.html$", 1),
                (r"^knowledge-base\.html$|^kb-how-it-works\.html$", 2),
                (r"^kb-chunking\.html$|^kb-data-source-sync-ingest\.html$", 2),
                (r"^guardrails\.html$|^guardrails-contextual-grounding-check\.html$", 2),
                (r"^guardrails-sensitive-filters\.html$", 1),
                (r"^guardrails-content-filters\.html$", 1),
                (r"^prompt-management\.html$", 1),
                (r"evaluation-judge|model-evaluation-type-judge|model-evaluation-llm-as-a-judge|judge", 1),
                (r"evaluation-kb|eval-rag|model-evaluation-rag|kb-evaluation|knowledge-base-evaluation", 1),
                (r"^model-evaluation\.html$|^model-evaluation-tasks\.html$|^model-evaluation-type-automatic\.html$", 2),
                (r"^custom-models\.html$|^model-customization\.html$|^model-distillation\.html$", 2),
                (r"rerank", 1),
                (r"prompt-routing", 1),
                (r"prov-throughput|provisioned-throughput", 1),
                (r"import-model|model-customization-import", 1),
                (r"^api-keys\.html$", 1),
                (r"^model-invocation-logging\.html$", 1),
                (r"^quotas\.html$", 1),
            ],
            [r"api-examples", r"sdk-"],
            23,
        ),
        (
            "03_Bedrock_AgentCore",
            "https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/",
            [
                (r"^what-is-bedrock-agentcore\.html$|^what-is\.html$", 1),
                (r"^agents-tools-runtime\.html$|^runtime-how-it-works\.html$", 2),
                (r"^harness-memory\.html$|^memory\.html$|^memory-ltm-rag\.html$", 3),
                (r"^gateway\.html$|gateway-how-it-works|gateway-overview|^memory-gateway-connector\.html$", 2),
                (r"^runtime-agent-workload-identity\.html$|^gateway-setup-workload-identity\.html$|identity-overview", 2),
                (r"^policy\.html$|policy-overview|policy-enforcement|cedar|^memory-gateway-fgac-policy-examples\.html$", 3),
                (r"^evaluations\.html$|evaluation-", 2),
                (r"browser|code-interpreter", 2),
                (r"^observability\.html$|^harness-operations\.html$|observability-overview", 2),
            ],
            [r"tutorial", r"walkthrough", r"payments-browser"],
            19,
        ),
        (
            "04_Amazon_S3_Vectors",
            "https://docs.aws.amazon.com/AmazonS3/latest/userguide/",
            [
                (r"^s3-vectors\.html$", 1),
                (r"^s3-vectors-buckets\.html$", 1),
                (r"^s3-vectors-indexes\.html$", 1),
                (r"s3-vectors.*(query|search|filter)", 2),
                (r"s3-vectors.*(put|insert|write|ingest)", 1),
                (r"s3-vectors.*(limit|quota|pricing)", 2),
                (r"s3-vectors.*(policy|security|encrypt)", 2),
                (r"s3-vectors.*(bedrock|opensearch|integrate)", 2),
                (r"s3-vectors", 12),
            ],
            [],
            12,
        ),
        (
            "05_Amazon_SageMaker_AI",
            "https://docs.aws.amazon.com/sagemaker/latest/dg/",
            [
                (r"^deploy-model\.html$", 1),
                (r"^realtime-endpoints\.html$", 1),
                (r"^serverless-endpoints\.html$", 1),
                (r"^async-inference\.html$", 1),
                (r"^batch-transform\.html$", 1),
                (r"^multi-model-endpoints\.html$", 1),
                (r"^inference-components\.html$|inference-components-accelerator-partitioning\.html", 1),
                (r"^deployment-guardrails\.html$", 1),
                (r"^shadow-tests\.html$", 1),
                (r"^inference-recommender\.html$", 1),
                (r"^feature-store\.html$", 1),
                (r"^mlflow\.html$", 1),
                (r"^pipelines\.html$", 1),
                (r"^model-registry\.html$", 1),
                (r"^distributed-training\.html$", 1),
                (r"^automatic-model-tuning\.html$", 1),
                (r"^model-managed-spot-training\.html$", 1),
                (r"^model-access-training-data\.html$", 1),
                (r"^model-monitor\.html$", 1),
                (r"^clarify-fairness-and-explainability\.html$|^clarify-online-explainability\.html$", 1),
                (r"^train-vpc\.html$|^host-vpc\.html$|^sms-security-network-isolation\.html$|^security-vpc\.html$", 2),
            ],
            [r"hyperpod", r"kubectl", r"example", r"notebook", r"studio-classic", r"data-wrangler", r"geospatial"],
            21,
        ),
    ]

    for folder_name, root_url, inc_specs, exc_pats, limit in service_specs:
        entries, info = get_toc_entries(root_url)
        curated = select_curated_entries(entries, inc_specs, exc_pats, limit)
        print(f"[{folder_name}] {info} -> selected {len(curated)}/{limit}")
        items = []
        crawl_pages(curated, os.path.join(OUT_ROOT, folder_name), items)
        manifest["sections"][folder_name] = {
            "root_url": root_url,
            "discovery": info,
            "items": items,
        }

    # 6–7 Multi-root Official Service Docs (Data/Vector Analytics & SecOps/Observability/CI-CD)
    multi_root_specs = {
        "06_Data_Vector_Analytics": [
            (
                "https://docs.aws.amazon.com/glue/latest/dg/",
                [
                    (r"^what-is-glue\.html$", 1),
                    (r"^glue-data-quality\.html$", 1),
                    (r"^monitor-continuations\.html$", 1),
                ],
                [r"example", r"tutorial"],
                3,
            ),
            (
                "https://docs.aws.amazon.com/databrew/latest/dg/",
                [
                    (r"^what-is\.html$", 1),
                    (r"pii|sensitive|mask", 1),
                ],
                [r"tutorial"],
                2,
            ),
            (
                "https://docs.aws.amazon.com/opensearch-service/latest/developerguide/",
                [
                    (r"^knn\.html$|vector-search|serverless-overview\.html$", 2),
                ],
                [r"tutorial"],
                2,
            ),
            (
                "https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/",
                [
                    (r"pgvector|VectorDB", 1),
                ],
                [],
                1,
            ),
            (
                "https://docs.aws.amazon.com/lake-formation/latest/dg/",
                [
                    (r"^what-is-lake-formation\.html$|data-filtering\.html$", 2),
                ],
                [r"tutorial"],
                2,
            ),
            (
                "https://docs.aws.amazon.com/streams/latest/dev/",
                [
                    (r"^introduction\.html$|^enhanced-consumers\.html$", 2),
                ],
                [r"tutorial"],
                2,
            ),
        ],
        "07_SecOps_Observability_CICD": [
            (
                "https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/",
                [
                    (r"generative-ai|genai|bedrock|agentcore", 2),
                    (r"^WhatIsCloudWatch\.html$", 1),
                ],
                [r"tutorial"],
                3,
            ),
            (
                "https://docs.aws.amazon.com/codeguru/latest/security-ug/",
                [
                    (r"^what-is-codeguru-security\.html$|ci-cd|codepipeline|github", 2),
                ],
                [],
                2,
            ),
            (
                "https://docs.aws.amazon.com/inspector/latest/user/",
                [
                    (r"^what-is-inspector\.html$|scanning-ecr", 2),
                ],
                [],
                2,
            ),
            (
                "https://docs.aws.amazon.com/step-functions/latest/dg/",
                [
                    (r"^welcome\.html$|connect-sagemaker", 1),
                ],
                [r"tutorial"],
                1,
            ),
            (
                "https://docs.aws.amazon.com/mwaa/latest/userguide/",
                [
                    (r"^what-is-mwaa\.html$", 1),
                ],
                [],
                1,
            ),
            (
                "https://docs.aws.amazon.com/macie/latest/user/",
                [
                    (r"^what-is-macie\.html$", 1),
                ],
                [],
                1,
            ),
            (
                "https://docs.aws.amazon.com/kms/latest/developerguide/",
                [
                    (r"^overview\.html$|^key-policies\.html$", 2),
                ],
                [],
                2,
            ),
        ],
    }

    for folder_name, root_list in multi_root_specs.items():
        combined_entries = []
        infos = []
        for root_url, inc_specs, exc_pats, limit in root_list:
            entries, info = get_toc_entries(root_url)
            curated = select_curated_entries(entries, inc_specs, exc_pats, limit)
            combined_entries.extend(curated)
            infos.append(f"{root_url} ({len(curated)}/{limit})")
        print(f"[{folder_name}] total selected={len(combined_entries)} | " + "; ".join(infos))
        items = []
        crawl_pages(combined_entries, os.path.join(OUT_ROOT, folder_name), items)
        manifest["sections"][folder_name] = {
            "root_url": "multi-root",
            "discovery": "; ".join(infos),
            "items": items,
        }

    manifest_path = os.path.join(OUT_ROOT, "crawl_manifest.json")
    with open(manifest_path, "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2, ensure_ascii=False)

    readme_path = os.path.join(OUT_ROOT, "00_README_Official_Docs_Index.md")
    with open(readme_path, "w", encoding="utf-8") as rf:
        rf.write("# Official AWS Documentation Crawled for `MLA-C02`\n\n")
        rf.write(f"- **Crawled At:** {manifest['crawled_at']}\n")
        rf.write("- **Source Root:** `https://docs.aws.amazon.com/`\n\n")
        for sec_name, sec_data in manifest["sections"].items():
            ok_items = [x for x in sec_data["items"] if x.get("saved_file")]
            err_items = [x for x in sec_data["items"] if not x.get("saved_file")]
            rf.write(f"## {sec_name} ({len(ok_items)} pages saved, {len(err_items)} failed)\n\n")
            if sec_data.get("merged_file"):
                mf_uri = "file:///" + sec_data["merged_file"].replace("\\", "/")
                rf.write(f"- **Merged Full Guide:** [{os.path.basename(sec_data['merged_file'])}]({mf_uri})\n")
            if sec_data.get("pdf_file"):
                pf_uri = "file:///" + sec_data["pdf_file"].replace("\\", "/")
                rf.write(f"- **Official PDF:** [{os.path.basename(sec_data['pdf_file'])}]({pf_uri})\n")
            if ok_items:
                rf.write("\n| # | Title | Words | Source URL | Local File |\n")
                rf.write("| :---: | --- | ---: | --- | --- |\n")
                for it in ok_items:
                    f_uri = "file:///" + it["saved_file"].replace("\\", "/")
                    rf.write(
                        f"| {it['index']} | {it['title']} | {it['words']} | {it['url']} | [{it['filename']}]({f_uri}) |\n"
                    )
                rf.write("\n")
            if err_items:
                rf.write("Failed URLs:\n")
                for it in err_items:
                    rf.write(f"- {it['url']} (`{it['status']}` {it['error']})\n")
                rf.write("\n")

    print(f"Done. Index written to {readme_path}")


if __name__ == "__main__":
    main()
