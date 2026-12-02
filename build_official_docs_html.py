import html
import json
import os
import re
import unicodedata

ROOT_DIR = r"e:\Learning\AWS_MLA_C002"
DIR_EN = os.path.join(ROOT_DIR, "Official_AWS_Docs")
DIR_VI = os.path.join(ROOT_DIR, "Official_AWS_Docs_VI")

PARTS = [
    {
        "filename": "Official_Docs_Part1_ExamGuide_GenAI.html",
        "badge": "PART 1 · EXAM GUIDE & GENAI",
        "title": "AWS Official Docs Part 1 — MLA-C02 Exam Guide, Bedrock, AgentCore & S3 Vectors",
        "other_part_href": "Official_Docs_Part2_SageMaker_Data_SecOps.html",
        "other_part_label": "Mở Part 2 (SageMaker, Data, SecOps) →",
        "storage_prefix": "mla_off_p1_",
        "folders": [
            ("01_Exam_Guide_MLA-C02", "01 · Official Exam Guide (MLA-C02)"),
            ("02_Amazon_Bedrock", "02 · Amazon Bedrock"),
            ("03_Bedrock_AgentCore", "03 · Amazon Bedrock AgentCore"),
            ("04_Amazon_S3_Vectors", "04 · Amazon S3 Vectors"),
        ],
    },
    {
        "filename": "Official_Docs_Part2_SageMaker_Data_SecOps.html",
        "badge": "PART 2 · SAGEMAKER, DATA & SECOPS",
        "title": "AWS Official Docs Part 2 — SageMaker AI, Data/Vector & SecOps/Observability",
        "other_part_href": "Official_Docs_Part1_ExamGuide_GenAI.html",
        "other_part_label": "← Mở Part 1 (Exam Guide, Bedrock, AgentCore)",
        "storage_prefix": "mla_off_p2_",
        "folders": [
            ("05_Amazon_SageMaker_AI", "05 · Amazon SageMaker AI"),
            ("06_Data_Vector_Analytics", "06 · Data, Vector & Analytics"),
            ("07_SecOps_Observability_CICD", "07 · SecOps, Observability & Orchestration"),
        ],
    },
]

LATEX_SYMBOLS = {
    r"\leftrightarrow": "↔",
    r"\rightarrow": "→",
    r"\leftarrow": "←",
    r"\approx": "≈",
    r"\le": "≤",
    r"\leq": "≤",
    r"\ge": "≥",
    r"\geq": "≥",
    r"\neq": "≠",
    r"\times": "×",
    r"\cdot": "·",
    r"\sum": "∑",
    r"\prod": "∏",
    r"\lambda": "λ",
    r"\alpha": "α",
    r"\beta": "β",
    r"\sigma": "σ",
    r"\mu": "μ",
    r"\theta": "θ",
    r"\infty": "∞",
    r"\in": "∈",
    r"\pm": "±",
}


def slugify(text: str, used: set) -> str:
    plain = re.sub(r"<[^>]+>", "", text)
    plain = re.sub(r"`([^`]+)`", r"\1", plain)
    plain = unicodedata.normalize("NFKD", plain).encode("ascii", "ignore").decode("ascii")
    slug = re.sub(r"[^a-zA-Z0-9]+", "-", plain.lower()).strip("-") or "section"
    base = slug
    idx = 2
    while slug in used:
        slug = f"{base}-{idx}"
        idx += 1
    used.add(slug)
    return slug


def convert_latex_expr(expr: str) -> str:
    s = expr.strip()
    s = re.sub(r"\\text\{([^}]*)\}", r"\1", s)
    s = re.sub(r"\\mathrm\{([^}]*)\}", r"\1", s)
    s = re.sub(r"\\frac\{([^}]*)\}\{([^}]*)\}", r"(\1)/(\2)", s)
    for k in sorted(LATEX_SYMBOLS.keys(), key=len, reverse=True):
        s = s.replace(k, LATEX_SYMBOLS[k])
    s = html.escape(s, quote=False)
    s = re.sub(r"_\{([^}]+)\}", r"<sub>\1</sub>", s)
    s = re.sub(r"\^\{([^}]+)\}", r"<sup>\1</sup>", s)
    s = re.sub(r"_([a-zA-Z0-9])", r"<sub>\1</sub>", s)
    s = re.sub(r"\^([a-zA-Z0-9])", r"<sup>\1</sup>", s)
    return f'<span class="math">{s}</span>'


def render_inline_basic(s: str) -> str:
    s = html.escape(s, quote=False)
    s = s.replace("[NEW MLA-C02]", '<span class="badge-new">NEW MLA-C02</span>')
    s = re.sub(r"\*\*([^\n*]+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<!\*)\*([^\n*]+?)\*(?!\*)", r"<em>\1</em>", s)
    return s


def render_inline(text: str, url_to_page_id: dict) -> str:
    placeholders = []

    def put_placeholder(rendered: str) -> str:
        token = f"\x00PH{len(placeholders)}\x00"
        placeholders.append(rendered)
        return token

    def repl_code(m):
        code_inner = re.sub(r"\\\$(\d)", r"$\1", m.group(1))
        return put_placeholder(f"<code>{html.escape(code_inner, quote=False)}</code>")

    s = re.sub(r"`([^`\n]+)`", repl_code, text)
    s = s.replace(r"\$", "\x00DOLLAR\x00")
    s = re.sub(r"<br\s*/?>", lambda _: put_placeholder("<br>"), s, flags=re.IGNORECASE)
    s = re.sub(r"\$([^$\n]+?)\$", lambda m: put_placeholder(convert_latex_expr(m.group(1))), s)

    def repl_link(m):
        label = m.group(1)
        url = m.group(2).strip()
        clean_u = url.split("#")[0]
        inner_html = render_inline_basic(label)
        if clean_u in url_to_page_id:
            pid = url_to_page_id[clean_u]
            return put_placeholder(
                f'<a href="#page-{pid}" class="page-jump" data-page="{pid}">{inner_html}</a>'
            )
        safe_url = html.escape(url, quote=True)
        return put_placeholder(
            f'<a href="{safe_url}" target="_blank" rel="noopener noreferrer">{inner_html}</a>'
        )

    s = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", repl_link, s)
    s = render_inline_basic(s)

    for i, val in enumerate(placeholders):
        s = s.replace(f"\x00PH{i}\x00", val)
    s = s.replace("\x00DOLLAR\x00", "$")
    return s


def split_table_row(line: str) -> list:
    stripped = line.strip()
    if stripped.startswith("|"):
        stripped = stripped[1:]
    if stripped.endswith("|"):
        stripped = stripped[:-1]
    parts = re.split(r"(?<!\\)\|", stripped)
    return [p.replace(r"\|", "|").strip() for p in parts]


def is_table_sep(line: str) -> bool:
    stripped = line.strip()
    if "|" not in stripped:
        return False
    cells = split_table_row(stripped)
    return bool(cells) and all(bool(re.match(r"^:?-{2,}:?$", c)) for c in cells)


def parse_alignments(line: str) -> list:
    aligns = []
    for c in split_table_row(line):
        if c.startswith(":") and c.endswith(":"):
            aligns.append("center")
        elif c.endswith(":"):
            aligns.append("right")
        else:
            aligns.append("left")
    return aligns


def parse_doc_metadata_and_body(md_text: str) -> tuple:
    """Extract top title, Source URL, and strip the header block up to the first ---."""
    lines = md_text.splitlines()
    title = ""
    source_url = ""
    body_start = 0

    for idx, ln in enumerate(lines[:12]):
        s = ln.strip()
        if not title and s.startswith("# "):
            title = s[2:].strip()
        m_url = re.match(r"^-\s*\*\*Source URL:\*\*\s*(.+)$", s)
        if m_url:
            source_url = m_url.group(1).strip()
        if s == "---" and idx > 0:
            body_start = idx + 1
            break

    body = "\n".join(lines[body_start:]).strip()
    return title, source_url, body


def markdown_to_html(md_text: str, prefix_id: str, url_to_page_id: dict) -> tuple:
    lines = md_text.splitlines()
    n = len(lines)
    i = 0
    out = []
    toc = []
    used_slugs = set()

    def is_block_start(idx: int) -> bool:
        if idx >= n:
            return True
        ln = lines[idx]
        s = ln.strip()
        if not s:
            return True
        if s.startswith("```") or s.startswith(">") or re.match(r"^#{1,4}\s+", s):
            return True
        if re.match(r"^([-*_])\1{2,}$", s):
            return True
        if re.match(r"^\s*([-*+]|\d+\.)\s+", ln):
            return True
        if "|" in ln and idx + 1 < n and is_table_sep(lines[idx + 1]):
            return True
        return False

    while i < n:
        line = lines[i]
        stripped = line.strip()

        if not stripped:
            i += 1
            continue

        if stripped.startswith("```"):
            lang = stripped[3:].strip()
            code_lines = []
            i += 1
            while i < n and not lines[i].strip().startswith("```"):
                code_lines.append(lines[i])
                i += 1
            if i < n:
                i += 1
            cls = f' class="language-{html.escape(lang, quote=True)}"' if lang else ""
            out.append(f"<pre><code{cls}>{html.escape(chr(10).join(code_lines), quote=False)}</code></pre>")
            continue

        if re.match(r"^([-*_])\1{2,}$", stripped):
            out.append("<hr>")
            i += 1
            continue

        hm = re.match(r"^(#{1,4})\s+(.+)$", stripped)
        if hm:
            level = len(hm.group(1))
            raw_title = hm.group(2).strip()
            slug = f"{prefix_id}-{slugify(raw_title, used_slugs)}"
            rendered = render_inline(raw_title, url_to_page_id)
            out.append(f'<h{level} id="{slug}">{rendered}</h{level}>')
            if level in (2, 3):
                toc_text = re.sub(r"<[^>]+>", "", rendered)
                toc.append({"level": level, "id": slug, "text": toc_text})
            i += 1
            continue

        if stripped.startswith(">"):
            bq_lines = []
            while i < n and lines[i].strip().startswith(">"):
                bq_lines.append(re.sub(r"^>\s?", "", lines[i].strip()))
                i += 1
            inner = "<br>".join(render_inline(x, url_to_page_id) for x in bq_lines if x)
            out.append(f'<blockquote class="callout">{inner}</blockquote>')
            continue

        if "|" in line and i + 1 < n and is_table_sep(lines[i + 1]):
            headers = split_table_row(line)
            aligns = parse_alignments(lines[i + 1])
            i += 2
            rows = []
            while i < n and lines[i].strip() and "|" in lines[i]:
                rows.append(split_table_row(lines[i]))
                i += 1
            tbl = ['<div class="table-wrap"><table><thead><tr>']
            for idx_c, hcell in enumerate(headers):
                al = aligns[idx_c] if idx_c < len(aligns) else "left"
                tbl.append(f'<th style="text-align:{al}">{render_inline(hcell, url_to_page_id)}</th>')
            tbl.append("</tr></thead><tbody>")
            for row in rows:
                tbl.append("<tr>")
                for idx_c in range(len(headers)):
                    cell = row[idx_c] if idx_c < len(row) else ""
                    al = aligns[idx_c] if idx_c < len(aligns) else "left"
                    tbl.append(f'<td style="text-align:{al}">{render_inline(cell, url_to_page_id)}</td>')
                tbl.append("</tr>")
            tbl.append("</tbody></table></div>")
            out.append("".join(tbl))
            continue

        lm = re.match(r"^(\s*)([-*+]|\d+\.)\s+(.*)$", line)
        if lm:
            list_items = []
            while i < n:
                cur = lines[i]
                cur_m = re.match(r"^(\s*)([-*+]|\d+\.)\s+(.*)$", cur)
                if cur_m:
                    indent = len(cur_m.group(1).replace("\t", "    "))
                    ltype = "ol" if cur_m.group(2).endswith(".") else "ul"
                    text = cur_m.group(3)
                    list_items.append((indent, ltype, text))
                    i += 1
                elif cur.strip() and not is_block_start(i) and list_items:
                    ind, lt, prev = list_items[-1]
                    list_items[-1] = (ind, lt, prev + " " + cur.strip())
                    i += 1
                else:
                    break

            def build_nested_list(items):
                html_parts = []
                stack = []
                for indent, ltype, text in items:
                    if not stack:
                        html_parts.append(f"<{ltype}>")
                        stack.append([indent, ltype, False])
                    elif indent > stack[-1][0]:
                        html_parts.append(f"<{ltype}>")
                        stack.append([indent, ltype, False])
                    else:
                        while stack and indent < stack[-1][0]:
                            if stack[-1][2]:
                                html_parts.append("</li>")
                            html_parts.append(f"</{stack[-1][1]}>")
                            stack.pop()
                        if not stack or stack[-1][1] != ltype:
                            if stack and stack[-1][2]:
                                html_parts.append("</li>")
                                stack[-1][2] = False
                            if stack:
                                html_parts.append(f"</{stack[-1][1]}>")
                                stack.pop()
                            html_parts.append(f"<{ltype}>")
                            stack.append([indent, ltype, False])
                        elif stack[-1][2]:
                            html_parts.append("</li>")
                            stack[-1][2] = False

                    html_parts.append(f"<li>{render_inline(text, url_to_page_id)}")
                    stack[-1][2] = True

                while stack:
                    if stack[-1][2]:
                        html_parts.append("</li>")
                    html_parts.append(f"</{stack[-1][1]}>")
                    stack.pop()
                return "".join(html_parts)

            out.append(build_nested_list(list_items))
            continue

        p_lines = [stripped]
        i += 1
        while i < n and not is_block_start(i):
            p_lines.append(lines[i].strip())
            i += 1
        out.append(f'<p>{" ".join(render_inline(x, url_to_page_id) for x in p_lines)}</p>')

    return "\n".join(out), toc


HTML_TEMPLATE = r"""<!DOCTYPE html>
<html lang="vi" data-theme="light">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>__PAGE_TITLE__</title>
<style>
  :root {
    --bg: #f8fafc;
    --surface: #ffffff;
    --surface-2: #f1f5f9;
    --border: #e2e8f0;
    --text: #0f172a;
    --text-muted: #475569;
    --text-subtle: #64748b;
    --accent: #ea580c;
    --accent-soft: #fff7ed;
    --indigo: #4338ca;
    --indigo-soft: #eef2ff;
    --code-bg: #f1f5f9;
    --pre-bg: #0f172a;
    --pre-text: #e2e8f0;
    --badge-new-bg: #dcfce7;
    --badge-new-text: #166534;
    --badge-new-border: #86efac;
    --shadow: 0 4px 20px rgba(15, 23, 42, 0.08);
    --topbar-h: 60px;
    --sidebar-w: 330px;
  }
  [data-theme="dark"] {
    --bg: #0b1120;
    --surface: #111827;
    --surface-2: #1e293b;
    --border: #1f2937;
    --text: #f1f5f9;
    --text-muted: #cbd5e1;
    --text-subtle: #94a3b8;
    --accent: #fb923c;
    --accent-soft: rgba(251, 146, 60, 0.14);
    --indigo: #818cf8;
    --indigo-soft: rgba(129, 140, 248, 0.14);
    --code-bg: #1e293b;
    --pre-bg: #020617;
    --pre-text: #e2e8f0;
    --badge-new-bg: rgba(34, 197, 94, 0.18);
    --badge-new-text: #86efac;
    --badge-new-border: rgba(34, 197, 94, 0.35);
    --shadow: 0 6px 24px rgba(0, 0, 0, 0.4);
  }
  * { box-sizing: border-box; }
  html { scroll-behavior: smooth; }
  body {
    margin: 0;
    font-family: system-ui, -apple-system, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
    background: var(--bg);
    color: var(--text);
    line-height: 1.65;
  }
  .topbar {
    position: sticky;
    top: 0;
    z-index: 50;
    height: var(--topbar-h);
    background: var(--surface);
    border-bottom: 1px solid var(--border);
    display: flex;
    align-items: center;
    gap: 10px;
    padding: 0 16px;
  }
  .menu-btn {
    display: none;
    background: var(--surface-2);
    border: 1px solid var(--border);
    color: var(--text);
    border-radius: 8px;
    padding: 6px 10px;
    cursor: pointer;
    font-size: 16px;
  }
  .brand {
    display: flex;
    align-items: center;
    gap: 8px;
    font-weight: 700;
    font-size: 14px;
    white-space: nowrap;
  }
  .brand-badge {
    background: var(--accent);
    color: #fff;
    font-size: 11px;
    font-weight: 800;
    padding: 2px 7px;
    border-radius: 6px;
    letter-spacing: 0.3px;
  }
  .cross-links {
    display: flex;
    align-items: center;
    gap: 6px;
  }
  .cross-link {
    font-size: 12px;
    font-weight: 600;
    padding: 5px 9px;
    border-radius: 7px;
    border: 1px solid var(--border);
    background: var(--surface-2);
    color: var(--text);
    text-decoration: none;
    white-space: nowrap;
  }
  .cross-link:hover { border-color: var(--indigo); color: var(--indigo); }
  .search-box {
    position: relative;
    flex: 1;
    max-width: 380px;
    margin-left: auto;
  }
  .search-box input {
    width: 100%;
    padding: 7px 56px 7px 12px;
    border: 1px solid var(--border);
    border-radius: 8px;
    background: var(--surface-2);
    color: var(--text);
    font-size: 13px;
    outline: none;
  }
  .search-box input:focus {
    border-color: var(--indigo);
    background: var(--surface);
  }
  .search-kbd {
    position: absolute;
    right: 8px;
    top: 50%;
    transform: translateY(-50%);
    font-size: 11px;
    color: var(--text-subtle);
    border: 1px solid var(--border);
    background: var(--surface);
    padding: 1px 6px;
    border-radius: 4px;
    pointer-events: none;
  }
  .search-results {
    position: absolute;
    top: calc(100% + 6px);
    left: 0;
    right: 0;
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 10px;
    box-shadow: var(--shadow);
    max-height: 440px;
    overflow-y: auto;
    display: none;
    z-index: 100;
  }
  .search-results.open { display: block; }
  .search-item {
    padding: 9px 12px;
    border-bottom: 1px solid var(--border);
    cursor: pointer;
    font-size: 13px;
  }
  .search-item:last-child { border-bottom: none; }
  .search-item:hover { background: var(--surface-2); }
  .search-item-meta {
    font-size: 11px;
    font-weight: 700;
    color: var(--accent);
    margin-bottom: 2px;
  }
  .search-item-snippet { font-size: 12px; color: var(--text-muted); }
  .toolbar-actions { display: flex; align-items: center; gap: 8px; }
  .lang-switch {
    display: inline-flex;
    background: var(--surface-2);
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 2px;
  }
  .lang-switch button {
    border: none;
    background: transparent;
    color: var(--text-muted);
    font-size: 12px;
    font-weight: 700;
    padding: 4px 9px;
    border-radius: 6px;
    cursor: pointer;
    white-space: nowrap;
  }
  .lang-switch button.active {
    background: var(--surface);
    color: var(--text);
    box-shadow: 0 1px 3px rgba(0,0,0,0.12);
  }
  .pill-btn {
    border: 1px solid var(--border);
    background: var(--surface-2);
    color: var(--text);
    border-radius: 8px;
    padding: 6px 10px;
    font-size: 12.5px;
    font-weight: 600;
    cursor: pointer;
  }
  .layout {
    display: flex;
    min-height: calc(100vh - var(--topbar-h));
  }
  .sidebar {
    width: var(--sidebar-w);
    flex-shrink: 0;
    background: var(--surface);
    border-right: 1px solid var(--border);
    position: sticky;
    top: var(--topbar-h);
    height: calc(100vh - var(--topbar-h));
    overflow-y: auto;
    padding: 12px 10px 40px;
  }
  .progress-card {
    background: var(--surface-2);
    border: 1px solid var(--border);
    border-radius: 10px;
    padding: 10px;
    margin-bottom: 12px;
  }
  .progress-head {
    display: flex;
    justify-content: space-between;
    font-size: 12px;
    font-weight: 700;
    margin-bottom: 6px;
  }
  .progress-bar-bg {
    height: 7px;
    background: var(--border);
    border-radius: 999px;
    overflow: hidden;
  }
  .progress-bar-fill {
    height: 100%;
    width: 0%;
    background: linear-gradient(90deg, var(--accent), var(--indigo));
    transition: width 0.25s ease;
  }
  .folder-group { margin-bottom: 8px; }
  .folder-header {
    width: 100%;
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 6px;
    background: var(--surface-2);
    border: 1px solid var(--border);
    color: var(--text);
    border-radius: 8px;
    padding: 7px 10px;
    font-size: 12.5px;
    font-weight: 700;
    cursor: pointer;
    text-align: left;
  }
  .folder-header:hover { border-color: var(--indigo); }
  .folder-pages {
    display: flex;
    flex-direction: column;
    gap: 3px;
    padding: 5px 0 2px 4px;
  }
  .folder-group.collapsed .folder-pages { display: none; }
  .page-item {
    display: flex;
    align-items: flex-start;
    gap: 6px;
    padding: 6px 8px;
    border-radius: 7px;
    cursor: pointer;
    border: 1px solid transparent;
    font-size: 12.5px;
    line-height: 1.35;
  }
  .page-item:hover { background: var(--surface-2); }
  .page-item.active {
    background: var(--indigo-soft);
    color: var(--indigo);
    border-color: rgba(67, 56, 202, 0.25);
    font-weight: 600;
  }
  .page-item input[type="checkbox"] {
    margin-top: 2px;
    cursor: pointer;
    flex-shrink: 0;
  }
  .page-item-title { flex: 1; }
  .page-item-wc {
    font-size: 10.5px;
    color: var(--text-subtle);
    white-space: nowrap;
    margin-top: 1px;
  }

  .toc-box {
    margin-top: 14px;
    padding-top: 10px;
    border-top: 1px solid var(--border);
  }
  .sidebar-label {
    font-size: 11px;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.5px;
    color: var(--text-subtle);
    margin: 0 6px 6px;
  }
  .toc-link {
    display: block;
    font-size: 12px;
    color: var(--text-muted);
    text-decoration: none;
    padding: 3px 8px;
    border-radius: 6px;
    line-height: 1.35;
  }
  .toc-link:hover { background: var(--surface-2); color: var(--text); }
  .toc-link.lvl-2 { font-weight: 600; color: var(--text); margin-top: 3px; }
  .toc-link.lvl-3 { padding-left: 18px; }

  .main {
    flex: 1;
    min-width: 0;
    padding: 24px 32px 80px;
  }
  .content-card {
    max-width: 960px;
    margin: 0 auto;
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 14px;
    padding: 28px 36px;
    box-shadow: 0 1px 4px rgba(15, 23, 42, 0.04);
  }
  .page-meta-bar {
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    justify-content: space-between;
    gap: 10px;
    padding-bottom: 14px;
    margin-bottom: 18px;
    border-bottom: 2px solid var(--border);
  }
  .page-meta-title {
    margin: 0;
    font-size: 1.55rem;
    line-height: 1.25;
  }
  .page-meta-actions {
    display: flex;
    align-items: center;
    gap: 8px;
    flex-wrap: wrap;
    margin-top: 8px;
    width: 100%;
  }
  .meta-pill {
    font-size: 12px;
    font-weight: 600;
    padding: 3px 9px;
    border-radius: 999px;
    background: var(--surface-2);
    color: var(--text-muted);
    border: 1px solid var(--border);
  }
  .source-btn {
    font-size: 12px;
    font-weight: 700;
    padding: 4px 10px;
    border-radius: 7px;
    background: var(--indigo-soft);
    color: var(--indigo);
    text-decoration: none;
    border: 1px solid rgba(67, 56, 202, 0.25);
  }
  .source-btn:hover { text-decoration: underline; }
  .pager {
    display: flex;
    justify-content: space-between;
    gap: 12px;
    margin-top: 28px;
    padding-top: 16px;
    border-top: 1px solid var(--border);
  }
  .pager button {
    background: var(--surface-2);
    border: 1px solid var(--border);
    color: var(--text);
    padding: 8px 14px;
    border-radius: 8px;
    font-size: 13px;
    font-weight: 600;
    cursor: pointer;
    max-width: 48%;
    text-align: left;
  }
  .pager button:hover { border-color: var(--indigo); color: var(--indigo); }
  .pager button:disabled { opacity: 0.4; cursor: default; }

  .doc-body h1 { font-size: 1.45rem; margin: 18px 0 10px; }
  .doc-body h2 {
    font-size: 1.25rem;
    margin: 26px 0 10px;
    padding: 7px 12px;
    background: var(--surface-2);
    border-left: 4px solid var(--indigo);
    border-radius: 0 8px 8px 0;
    scroll-margin-top: 74px;
  }
  .doc-body h3 {
    font-size: 1.06rem;
    margin: 20px 0 8px;
    color: var(--indigo);
    scroll-margin-top: 74px;
  }
  .doc-body h4 { font-size: 0.96rem; margin: 14px 0 6px; }
  .doc-body p { margin: 8px 0 12px; }
  .doc-body ul, .doc-body ol { margin: 6px 0 12px; padding-left: 22px; }
  .doc-body li { margin: 4px 0; }
  .doc-body hr { border: none; border-top: 1px solid var(--border); margin: 20px 0; }
  .doc-body a { color: var(--indigo); text-decoration: none; font-weight: 600; }
  .doc-body a:hover { text-decoration: underline; }
  .doc-body code {
    font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
    font-size: 0.87em;
    background: var(--code-bg);
    padding: 1px 5px;
    border-radius: 4px;
  }
  .doc-body pre {
    background: var(--pre-bg);
    color: var(--pre-text);
    padding: 13px 16px;
    border-radius: 10px;
    overflow-x: auto;
    font-size: 0.86rem;
  }
  .doc-body pre code { background: transparent; padding: 0; color: inherit; }
  .doc-body blockquote.callout {
    margin: 12px 0;
    padding: 11px 15px;
    background: var(--indigo-soft);
    border-left: 4px solid var(--indigo);
    border-radius: 0 8px 8px 0;
    font-size: 0.93rem;
  }
  .table-wrap {
    width: 100%;
    overflow-x: auto;
    margin: 12px 0 16px;
    border: 1px solid var(--border);
    border-radius: 10px;
  }
  .doc-body table { width: 100%; border-collapse: collapse; font-size: 0.89rem; }
  .doc-body th {
    background: var(--surface-2);
    font-weight: 700;
    padding: 9px 12px;
    border-bottom: 2px solid var(--border);
  }
  .doc-body td {
    padding: 8px 12px;
    border-bottom: 1px solid var(--border);
    vertical-align: top;
  }
  .doc-body tr:last-child td { border-bottom: none; }
  .doc-body tbody tr:nth-child(even) { background: rgba(148, 163, 184, 0.06); }
  .badge-new {
    display: inline-block;
    background: var(--badge-new-bg);
    color: var(--badge-new-text);
    border: 1px solid var(--badge-new-border);
    font-size: 0.72rem;
    font-weight: 800;
    padding: 1px 6px;
    border-radius: 999px;
  }
  mark.search-hit { background: #fde047; color: #0f172a; padding: 0 2px; border-radius: 3px; }
  .back-top {
    position: fixed;
    right: 22px;
    bottom: 22px;
    background: var(--indigo);
    color: #fff;
    border: none;
    border-radius: 999px;
    width: 40px;
    height: 40px;
    font-size: 18px;
    cursor: pointer;
    box-shadow: var(--shadow);
    display: none;
  }
  .back-top.show { display: block; }
  @media (max-width: 960px) {
    .menu-btn { display: inline-block; }
    .cross-links { display: none; }
    .sidebar {
      position: fixed;
      left: -340px;
      top: var(--topbar-h);
      z-index: 60;
      transition: left 0.2s ease;
      box-shadow: var(--shadow);
    }
    .sidebar.open { left: 0; }
    .main { padding: 16px 14px 60px; }
    .content-card { padding: 18px 16px; }
  }
</style>
</head>
<body>

<header class="topbar">
  <button class="menu-btn" id="menuBtn" title="Menu">☰</button>
  <div class="brand">
    <span class="brand-badge">__BADGE__</span>
    <span class="brand-title">Official AWS Docs</span>
  </div>

  <div class="cross-links">
    <a class="cross-link" href="__OTHER_PART_HREF__">__OTHER_PART_LABEL__</a>
    <a class="cross-link" href="MLA-C02_Study_Hub.html">Study Hub (Slides)</a>
  </div>

  <div class="search-box">
    <input type="text" id="searchInput" placeholder="Tìm trong tất cả trang ở đây... (/)" autocomplete="off">
    <span class="search-kbd">/</span>
    <div class="search-results" id="searchResults"></div>
  </div>

  <div class="toolbar-actions">
    <div class="lang-switch" title="Chuyển nhanh giữa bản dịch song ngữ và bản gốc tiếng Anh">
      <button id="btnLangVi" class="active">VI Song ngữ</button>
      <button id="btnLangEn">EN gốc (100%)</button>
    </div>
    <button class="pill-btn" id="btnTheme" title="Sáng / Tối">🌙</button>
  </div>
</header>

<div class="layout">
  <aside class="sidebar" id="sidebar">
    <div class="progress-card">
      <div class="progress-head">
        <span>Tiến độ đọc tài liệu</span>
        <span id="progressText">0 / 0 (0%)</span>
      </div>
      <div class="progress-bar-bg"><div class="progress-bar-fill" id="progressFill"></div></div>
    </div>
    <div id="folderTree"></div>
    <div class="toc-box">
      <div class="sidebar-label">Mục lục trang đang xem</div>
      <div id="tocList"></div>
    </div>
  </aside>

  <main class="main">
    <article class="content-card">
      <div class="page-meta-bar">
        <h1 class="page-meta-title" id="pageTitle"></h1>
        <div class="page-meta-actions">
          <span class="meta-pill" id="folderPill"></span>
          <span class="meta-pill" id="langPill"></span>
          <span class="meta-pill" id="wordsPill"></span>
          <label class="meta-pill" style="cursor:pointer;display:inline-flex;align-items:center;gap:5px;">
            <input type="checkbox" id="doneCurrentChk"> Đã đọc xong trang này
          </label>
          <a class="source-btn" id="sourceUrlBtn" href="#" target="_blank" rel="noopener noreferrer">Xem trang gốc AWS Docs ↗</a>
        </div>
      </div>

      <div id="docView" class="doc-body"></div>

      <div class="pager">
        <button id="prevPageBtn">← Trang trước</button>
        <button id="nextPageBtn" style="text-align:right;">Trang tiếp →</button>
      </div>
    </article>
  </main>
</div>

<button class="back-top" id="backTop" title="Lên đầu trang">↑</button>

<script>
const DOC_DATA = __DOC_DATA_JSON__;
const STORAGE_PREFIX = "__STORAGE_PREFIX__";

const allPages = [];
for (const folder of DOC_DATA.folders) {
  for (const p of folder.pages) {
    allPages.push({ ...p, folderId: folder.id, folderTitle: folder.title });
  }
}

const state = {
  lang: localStorage.getItem(STORAGE_PREFIX + "lang") || "vi",
  pageId: localStorage.getItem(STORAGE_PREFIX + "page") || (allPages[0]?.id || ""),
  theme: localStorage.getItem("mla_theme") || "light",
  done: JSON.parse(localStorage.getItem(STORAGE_PREFIX + "done") || "{}"),
  collapsed: JSON.parse(localStorage.getItem(STORAGE_PREFIX + "collapsed") || "{}"),
};
if (!allPages.some((p) => p.id === state.pageId) && allPages.length) {
  state.pageId = allPages[0].id;
}

const el = (id) => document.getElementById(id);

function applyTheme() {
  document.documentElement.setAttribute("data-theme", state.theme);
  el("btnTheme").textContent = state.theme === "dark" ? "☀️" : "🌙";
}

function updateProgress() {
  const total = allPages.length;
  const doneCount = allPages.filter((p) => !!state.done[p.id]).length;
  const pct = total ? Math.round((doneCount / total) * 100) : 0;
  el("progressText").textContent = `${doneCount} / ${total} (${pct}%)`;
  el("progressFill").style.width = `${pct}%`;
}

function renderSidebar() {
  const tree = el("folderTree");
  tree.innerHTML = "";
  for (const folder of DOC_DATA.folders) {
    const grp = document.createElement("div");
    grp.className = "folder-group" + (state.collapsed[folder.id] ? " collapsed" : "");
    const doneInFolder = folder.pages.filter((p) => !!state.done[p.id]).length;

    const hdr = document.createElement("button");
    hdr.className = "folder-header";
    hdr.innerHTML = `<span>${folder.title}</span><span>${doneInFolder}/${folder.pages.length}</span>`;
    hdr.onclick = () => {
      state.collapsed[folder.id] = !state.collapsed[folder.id];
      localStorage.setItem(STORAGE_PREFIX + "collapsed", JSON.stringify(state.collapsed));
      grp.classList.toggle("collapsed");
    };
    grp.appendChild(hdr);

    const list = document.createElement("div");
    list.className = "folder-pages";
    for (const p of folder.pages) {
      const item = document.createElement("div");
      item.className = "page-item" + (state.pageId === p.id ? " active" : "");
      const titleText = p[state.lang].title || p.en.title;
      const wc = p[state.lang].words;

      const chk = document.createElement("input");
      chk.type = "checkbox";
      chk.checked = !!state.done[p.id];
      chk.onclick = (e) => {
        e.stopPropagation();
        state.done[p.id] = chk.checked;
        localStorage.setItem(STORAGE_PREFIX + "done", JSON.stringify(state.done));
        updateProgress();
        renderSidebar();
        if (state.pageId === p.id) el("doneCurrentChk").checked = chk.checked;
      };

      const spanTitle = document.createElement("span");
      spanTitle.className = "page-item-title";
      spanTitle.textContent = titleText;

      const spanWc = document.createElement("span");
      spanWc.className = "page-item-wc";
      spanWc.textContent = `${wc}w`;

      item.appendChild(chk);
      item.appendChild(spanTitle);
      item.appendChild(spanWc);
      item.onclick = () => selectPage(p.id);
      list.appendChild(item);
    }
    grp.appendChild(list);
    tree.appendChild(grp);
  }
}

function renderActivePage(anchorId) {
  const idx = allPages.findIndex((p) => p.id === state.pageId);
  const page = allPages[idx] || allPages[0];
  if (!page) return;
  const variant = page[state.lang];

  el("pageTitle").textContent = variant.title;
  el("folderPill").textContent = page.folderTitle;
  el("langPill").textContent = state.lang === "vi" ? "Bản dịch song ngữ (VI–EN)" : "Nguyên văn AWS Docs (EN 100%)";
  el("wordsPill").textContent = `${variant.words} từ`;
  el("doneCurrentChk").checked = !!state.done[page.id];
  el("doneCurrentChk").onchange = (e) => {
    state.done[page.id] = e.target.checked;
    localStorage.setItem(STORAGE_PREFIX + "done", JSON.stringify(state.done));
    updateProgress();
    renderSidebar();
  };

  el("sourceUrlBtn").href = page.sourceUrl || "#";
  el("docView").innerHTML = variant.html;

  // Bind internal page links
  el("docView").querySelectorAll("a.page-jump").forEach((a) => {
    a.onclick = (e) => {
      e.preventDefault();
      selectPage(a.getAttribute("data-page"));
    };
  });

  // Render TOC
  const tocEl = el("tocList");
  tocEl.innerHTML = "";
  for (const item of variant.toc) {
    const a = document.createElement("a");
    a.href = "#" + item.id;
    a.className = `toc-link lvl-${item.level}`;
    a.textContent = item.text;
    a.onclick = () => el("sidebar").classList.remove("open");
    tocEl.appendChild(a);
  }
  if (!variant.toc.length) {
    tocEl.innerHTML = `<div style="font-size:12px;color:var(--text-subtle);padding:4px 8px;">(Không có tiểu mục H2/H3)</div>`;
  }

  // Pager
  const prevBtn = el("prevPageBtn");
  const nextBtn = el("nextPageBtn");
  prevBtn.disabled = idx <= 0;
  nextBtn.disabled = idx >= allPages.length - 1;
  prevBtn.textContent = idx > 0 ? `← ${allPages[idx - 1][state.lang].title}` : "← Đầu mục";
  nextBtn.textContent = idx < allPages.length - 1 ? `${allPages[idx + 1][state.lang].title} →` : "Cuối mục →";
  prevBtn.onclick = () => idx > 0 && selectPage(allPages[idx - 1].id);
  nextBtn.onclick = () => idx < allPages.length - 1 && selectPage(allPages[idx + 1].id);

  if (anchorId) {
    setTimeout(() => document.getElementById(anchorId)?.scrollIntoView({ behavior: "smooth" }), 40);
  } else {
    window.scrollTo({ top: 0, behavior: "instant" });
  }
}

function selectPage(pageId, anchorId) {
  state.pageId = pageId;
  localStorage.setItem(STORAGE_PREFIX + "page", pageId);
  renderSidebar();
  renderActivePage(anchorId);
  el("sidebar").classList.remove("open");
}

function switchLang(lang) {
  state.lang = lang;
  localStorage.setItem(STORAGE_PREFIX + "lang", lang);
  el("btnLangVi").classList.toggle("active", lang === "vi");
  el("btnLangEn").classList.toggle("active", lang === "en");
  renderSidebar();
  renderActivePage();
}

function runSearch(query) {
  const resBox = el("searchResults");
  const q = query.trim().toLowerCase();
  if (q.length < 2) {
    resBox.classList.remove("open");
    resBox.innerHTML = "";
    return;
  }
  const hits = [];
  for (const p of allPages) {
    const v = p[state.lang];
    const tmp = document.createElement("div");
    tmp.innerHTML = v.html;
    const blocks = tmp.querySelectorAll("h2, h3, li, p, tr");
    let countForPage = 0;
    for (const blk of blocks) {
      const txt = blk.textContent.replace(/\s+/g, " ").trim();
      const idx = txt.toLowerCase().indexOf(q);
      if (idx !== -1) {
        const start = Math.max(0, idx - 30);
        const end = Math.min(txt.length, idx + 85);
        const snippet = (start > 0 ? "…" : "") + txt.slice(start, end) + (end < txt.length ? "…" : "");
        let anchorId = "";
        let cur = blk;
        while (cur && cur !== tmp) {
          if (cur.id) { anchorId = cur.id; break; }
          let prev = cur.previousElementSibling;
          while (prev) {
            if (prev.id) { anchorId = prev.id; break; }
            prev = prev.previousElementSibling;
          }
          if (anchorId) break;
          cur = cur.parentElement;
        }
        hits.push({ pageId: p.id, meta: `${p.folderTitle} · ${v.title}`, snippet, anchorId, q });
        countForPage++;
        if (countForPage >= 3) break;
      }
    }
    if (hits.length >= 25) break;
  }

  if (!hits.length) {
    resBox.innerHTML = `<div class="search-item">Không tìm thấy kết quả cho "${query.replace(/</g, "&lt;")}"</div>`;
  } else {
    resBox.innerHTML = "";
    for (const h of hits) {
      const div = document.createElement("div");
      div.className = "search-item";
      div.innerHTML = `<div class="search-item-meta">${h.meta.replace(/</g, "&lt;")}</div><div class="search-item-snippet">${h.snippet.replace(/</g, "&lt;")}</div>`;
      div.onclick = () => {
        resBox.classList.remove("open");
        selectPage(h.pageId, h.anchorId);
        highlightSearchInDoc(h.q);
      };
      resBox.appendChild(div);
    }
  }
  resBox.classList.add("open");
}

function highlightSearchInDoc(q) {
  if (!q) return;
  const root = el("docView");
  const walker = document.createTreeWalker(root, NodeFilter.SHOW_TEXT);
  const nodes = [];
  while (walker.nextNode()) {
    const n = walker.currentNode;
    if (n.parentElement && !["CODE", "PRE", "SCRIPT", "STYLE"].includes(n.parentElement.tagName)) {
      if (n.nodeValue.toLowerCase().includes(q)) nodes.push(n);
    }
  }
  for (const n of nodes.slice(0, 25)) {
    const val = n.nodeValue;
    const idx = val.toLowerCase().indexOf(q);
    if (idx === -1) continue;
    const span = document.createElement("span");
    span.appendChild(document.createTextNode(val.slice(0, idx)));
    const mark = document.createElement("mark");
    mark.className = "search-hit";
    mark.textContent = val.slice(idx, idx + q.length);
    span.appendChild(mark);
    span.appendChild(document.createTextNode(val.slice(idx + q.length)));
    n.parentNode.replaceChild(span, n);
  }
}

el("btnTheme").onclick = () => {
  state.theme = state.theme === "dark" ? "light" : "dark";
  localStorage.setItem("mla_theme", state.theme);
  applyTheme();
};
el("btnLangVi").onclick = () => switchLang("vi");
el("btnLangEn").onclick = () => switchLang("en");
el("menuBtn").onclick = () => el("sidebar").classList.toggle("open");
el("searchInput").addEventListener("input", (e) => runSearch(e.target.value));
document.addEventListener("click", (e) => {
  if (!e.target.closest(".search-box")) el("searchResults").classList.remove("open");
});
document.addEventListener("keydown", (e) => {
  if ((e.key === "/" || ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === "k")) && document.activeElement !== el("searchInput")) {
    e.preventDefault();
    el("searchInput").focus();
  }
  if (e.key === "Escape") {
    el("searchResults").classList.remove("open");
    el("searchInput").blur();
  }
});
window.addEventListener("scroll", () => {
  el("backTop").classList.toggle("show", window.scrollY > 360);
});
el("backTop").onclick = () => window.scrollTo({ top: 0, behavior: "smooth" });

applyTheme();
el("btnLangVi").classList.toggle("active", state.lang === "vi");
el("btnLangEn").classList.toggle("active", state.lang === "en");
updateProgress();
renderSidebar();
renderActivePage();
</script>
</body>
</html>
"""


def build_part(part_spec: dict):
    # First collect Source URL -> page_id map within this HTML part so internal AWS links jump inside the viewer
    url_to_page_id = {}
    folder_entries = []

    for folder_dir_name, folder_label in part_spec["folders"]:
        en_dir = os.path.join(DIR_EN, folder_dir_name)
        vi_dir = os.path.join(DIR_VI, folder_dir_name)
        files = sorted(
            f for f in os.listdir(en_dir)
            if f.endswith(".md") and f != "MLA-C02_Official_Exam_Guide_Full.md"
        )
        pages_meta = []
        for fname in files:
            en_path = os.path.join(en_dir, fname)
            vi_path = os.path.join(vi_dir, fname)
            if not os.path.exists(vi_path):
                raise FileNotFoundError(f"Missing VI translation for {folder_dir_name}/{fname}")
            en_raw = open(en_path, encoding="utf-8").read()
            vi_raw = open(vi_path, encoding="utf-8").read()
            en_title, src_url, en_body = parse_doc_metadata_and_body(en_raw)
            vi_title, _, vi_body = parse_doc_metadata_and_body(vi_raw)
            pid = f"{folder_dir_name}__{fname[:-3]}"
            if src_url:
                url_to_page_id[src_url.split("#")[0]] = pid
            pages_meta.append({
                "id": pid,
                "fname": fname,
                "sourceUrl": src_url,
                "en_title": en_title or fname,
                "vi_title": vi_title or en_title or fname,
                "en_body": en_body,
                "vi_body": vi_body,
            })
        folder_entries.append((folder_dir_name, folder_label, pages_meta))

    # Render HTML for both EN and VI
    folders_out = []
    total_pages = 0
    for folder_dir_name, folder_label, pages_meta in folder_entries:
        rendered_pages = []
        for pm in pages_meta:
            en_html, en_toc = markdown_to_html(pm["en_body"], f"en-{pm['id']}", url_to_page_id)
            vi_html, vi_toc = markdown_to_html(pm["vi_body"], f"vi-{pm['id']}", url_to_page_id)
            rendered_pages.append({
                "id": pm["id"],
                "sourceUrl": pm["sourceUrl"],
                "en": {
                    "title": pm["en_title"],
                    "words": len(pm["en_body"].split()),
                    "html": en_html,
                    "toc": en_toc,
                },
                "vi": {
                    "title": pm["vi_title"],
                    "words": len(pm["vi_body"].split()),
                    "html": vi_html,
                    "toc": vi_toc,
                },
            })
            total_pages += 1
        folders_out.append({
            "id": folder_dir_name,
            "title": folder_label,
            "pages": rendered_pages,
        })

    doc_data = {"folders": folders_out}
    json_str = json.dumps(doc_data, ensure_ascii=False).replace("</", "<\\/")

    final_html = (
        HTML_TEMPLATE
        .replace("__PAGE_TITLE__", html.escape(part_spec["title"]))
        .replace("__BADGE__", html.escape(part_spec["badge"]))
        .replace("__OTHER_PART_HREF__", html.escape(part_spec["other_part_href"], quote=True))
        .replace("__OTHER_PART_LABEL__", html.escape(part_spec["other_part_label"]))
        .replace("__STORAGE_PREFIX__", html.escape(part_spec["storage_prefix"]))
        .replace("__DOC_DATA_JSON__", json_str)
    )

    out_path = os.path.join(ROOT_DIR, part_spec["filename"])
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(final_html)
    print(f"Generated {out_path} | pages={total_pages} | bytes={os.path.getsize(out_path)}")


def main():
    for p in PARTS:
        build_part(p)


if __name__ == "__main__":
    main()
