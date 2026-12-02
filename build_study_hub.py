import html
import json
import os
import re
import unicodedata

ROOT_DIR = r"e:\Learning\AWS_MLA_C002"
DIR_VI = os.path.join(ROOT_DIR, "Study_Notes_VI")
DIR_EN = os.path.join(ROOT_DIR, "Study_Notes")
OUT_HTML = os.path.join(ROOT_DIR, "MLA-C02_Study_Hub.html")

DOCS = [
    ("index", "00_MLA-C02_Exam_Summary_Index.md", "Tổng quan & Cheat Sheets", "Overview & Cheat Sheets", "100%"),
    ("d1", "Domain_1_Data_Preparation_28pct.md", "Domain 1 · Data Prep", "Domain 1 · Data Prep", "28%"),
    ("d2", "Domain_2_Model_and_FM_Development_24pct.md", "Domain 2 · Model & FM", "Domain 2 · Model & FM", "24%"),
    ("d3", "Domain_3_Deployment_and_Orchestration_24pct.md", "Domain 3 · Deploy & MLOps", "Domain 3 · Deploy & MLOps", "24%"),
    ("d4", "Domain_4_Operations_Monitoring_Security_24pct.md", "Domain 4 · Ops & Security", "Domain 4 · Ops & Security", "24%"),
]

FILE_TO_TAB = {
    "00_MLA-C02_Exam_Summary_Index.md": "index",
    "Domain_1_Data_Preparation_28pct.md": "d1",
    "Domain_2_Model_and_FM_Development_24pct.md": "d2",
    "Domain_3_Deployment_and_Orchestration_24pct.md": "d3",
    "Domain_4_Operations_Monitoring_Security_24pct.md": "d4",
}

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


def render_inline(text: str) -> str:
    placeholders = []

    def put_placeholder(rendered: str) -> str:
        token = f"\x00PH{len(placeholders)}\x00"
        placeholders.append(rendered)
        return token

    # 1. Protect inline code spans first (clean escaped currency \$digit inside code spans)
    def repl_code(m):
        code_inner = re.sub(r"\\\$(\d)", r"$\1", m.group(1))
        return put_placeholder(f"<code>{html.escape(code_inner, quote=False)}</code>")

    s = re.sub(r"`([^`\n]+)`", repl_code, text)

    # 2. Protect escaped currency \$ so it never triggers math mode
    s = s.replace(r"\$", "\x00DOLLAR\x00")

    # 3. Protect intentional <br> tags (common in GFM table cells)
    s = re.sub(r"<br\s*/?>", lambda _: put_placeholder("<br>"), s, flags=re.IGNORECASE)

    # 4. Convert inline math $...$
    def repl_math(m):
        return put_placeholder(convert_latex_expr(m.group(1)))

    s = re.sub(r"\$([^$\n]+?)\$", repl_math, s)

    # 5. Convert Markdown links [label](url)
    def repl_link(m):
        label = m.group(1)
        url = m.group(2).strip()
        # Rewrite links pointing to any of our 5 Study Notes files
        matched_tab = None
        for fname, tid in FILE_TO_TAB.items():
            if url.endswith(fname) or url.endswith(fname + "/"):
                matched_tab = tid
                break
        if url.endswith("Study_Notes/") or url.endswith("Study_Notes_VI/"):
            matched_tab = "index"

        inner_html = render_inline_basic(label)
        if matched_tab:
            return put_placeholder(
                f'<a href="#tab-{matched_tab}" class="tab-jump" data-tab="{matched_tab}">{inner_html}</a>'
            )
        safe_url = html.escape(url, quote=True)
        return put_placeholder(
            f'<a href="{safe_url}" target="_blank" rel="noopener noreferrer">{inner_html}</a>'
        )

    s = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", repl_link, s)

    # 6. Escape remaining HTML safely & apply inline styling
    s = render_inline_basic(s)

    # 7. Restore placeholders and dollar signs
    for i, val in enumerate(placeholders):
        s = s.replace(f"\x00PH{i}\x00", val)
    s = s.replace("\x00DOLLAR\x00", "$")
    return s


def render_inline_basic(s: str) -> str:
    # Preserve placeholder markers \x00PHn\x00 and \x00DOLLAR\x00 across escaping
    s = html.escape(s, quote=False)
    # Badges for [NEW MLA-C02] / [NEW]
    s = s.replace("[NEW MLA-C02]", '<span class="badge-new">NEW MLA-C02</span>')
    s = s.replace("[NEW]", '<span class="badge-new">NEW</span>')
    # Slide citation pills e.g. (PDF1 p.42) or (PDF1 p.548-551, p.588-589) or (PDF2 p.95)
    s = re.sub(
        r"\((PDF[12]\s+p\.[^)]+)\)",
        lambda m: f'<span class="cite-pill">{m.group(1)}</span>',
        s,
    )
    # Bold & Italic
    s = re.sub(r"\*\*([^\n*]+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<!\*)\*([^\n*]+?)\*(?!\*)", r"<em>\1</em>", s)
    return s


def split_table_row(line: str) -> list:
    stripped = line.strip()
    if stripped.startswith("|"):
        stripped = stripped[1:]
    if stripped.endswith("|"):
        stripped = stripped[:-1]
    # Split on unescaped |
    parts = re.split(r"(?<!\\)\|", stripped)
    return [p.replace(r"\|", "|").strip() for p in parts]


def is_table_sep(line: str) -> bool:
    stripped = line.strip()
    if "|" not in stripped:
        return False
    cells = split_table_row(stripped)
    if not cells:
        return False
    return all(bool(re.match(r"^:?-{2,}:?$", c)) for c in cells)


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


def markdown_to_html(md_text: str, doc_id: str) -> tuple:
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

        # Fenced code block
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

        # Horizontal rule
        if re.match(r"^([-*_])\1{2,}$", stripped):
            out.append("<hr>")
            i += 1
            continue

        # Heading H1-H4
        hm = re.match(r"^(#{1,4})\s+(.+)$", stripped)
        if hm:
            level = len(hm.group(1))
            raw_title = hm.group(2).strip()
            slug = f"{doc_id}-{slugify(raw_title, used_slugs)}"
            rendered = render_inline(raw_title)
            out.append(f'<h{level} id="{slug}">{rendered}</h{level}>')
            if level in (2, 3):
                toc_text = re.sub(r"<[^>]+>", "", rendered)
                toc.append({"level": level, "id": slug, "text": toc_text})
            i += 1
            continue

        # Blockquote
        if stripped.startswith(">"):
            bq_lines = []
            while i < n and lines[i].strip().startswith(">"):
                bq_lines.append(re.sub(r"^>\s?", "", lines[i].strip()))
                i += 1
            inner = "<br>".join(render_inline(x) for x in bq_lines if x)
            out.append(f'<blockquote class="callout">{inner}</blockquote>')
            continue

        # GFM Table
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
                tbl.append(f'<th style="text-align:{al}">{render_inline(hcell)}</th>')
            tbl.append("</tr></thead><tbody>")
            for row in rows:
                tbl.append("<tr>")
                for idx_c in range(len(headers)):
                    cell = row[idx_c] if idx_c < len(row) else ""
                    al = aligns[idx_c] if idx_c < len(aligns) else "left"
                    tbl.append(f'<td style="text-align:{al}">{render_inline(cell)}</td>')
                tbl.append("</tr>")
            tbl.append("</tbody></table></div>")
            out.append("".join(tbl))
            continue

        # Lists (indent-aware)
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
                    # Continuation line
                    ind, lt, prev = list_items[-1]
                    list_items[-1] = (ind, lt, prev + " " + cur.strip())
                    i += 1
                else:
                    break

            def build_nested_list(items):
                html_parts = []
                stack = []  # (indent, ltype, li_open)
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

                    html_parts.append(f"<li>{render_inline(text)}")
                    stack[-1][2] = True

                while stack:
                    if stack[-1][2]:
                        html_parts.append("</li>")
                    html_parts.append(f"</{stack[-1][1]}>")
                    stack.pop()
                return "".join(html_parts)

            out.append(build_nested_list(list_items))
            continue

        # Paragraph
        p_lines = [stripped]
        i += 1
        while i < n and not is_block_start(i):
            p_lines.append(lines[i].strip())
            i += 1
        out.append(f'<p>{" ".join(render_inline(x) for x in p_lines)}</p>')

    return "\n".join(out), toc


def build_payload() -> dict:
    payload = {"vi": {}, "en": {}}
    for doc_id, fname, label_vi, label_en, weight in DOCS:
        for lang, folder in (("vi", DIR_VI), ("en", DIR_EN)):
            path = os.path.join(folder, fname)
            with open(path, "r", encoding="utf-8") as f:
                md_text = f.read()
            rendered_html, toc = markdown_to_html(md_text, f"{lang}-{doc_id}")
            plain_text = re.sub(r"<[^>]+>", " ", rendered_html)
            plain_text = re.sub(r"\s+", " ", html.unescape(plain_text)).strip()
            payload[lang][doc_id] = {
                "id": doc_id,
                "label": label_vi if lang == "vi" else label_en,
                "weight": weight,
                "html": rendered_html,
                "toc": toc,
                "searchText": plain_text,
            }
    return payload


HTML_TEMPLATE = r"""<!DOCTYPE html>
<html lang="vi" data-theme="light">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>AWS MLA-C02 Study Hub — Song Ngữ Việt–Anh</title>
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
    --cite-bg: #f1f5f9;
    --cite-text: #64748b;
    --shadow: 0 4px 20px rgba(15, 23, 42, 0.08);
    --topbar-h: 60px;
    --sidebar-w: 300px;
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
    --cite-bg: #1e293b;
    --cite-text: #94a3b8;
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
  /* Topbar */
  .topbar {
    position: sticky;
    top: 0;
    z-index: 50;
    height: var(--topbar-h);
    background: var(--surface);
    border-bottom: 1px solid var(--border);
    display: flex;
    align-items: center;
    gap: 12px;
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
    gap: 10px;
    font-weight: 700;
    font-size: 15px;
    white-space: nowrap;
  }
  .brand-badge {
    background: var(--accent);
    color: #fff;
    font-size: 11px;
    font-weight: 800;
    padding: 2px 7px;
    border-radius: 6px;
    letter-spacing: 0.4px;
  }
  .search-box {
    position: relative;
    flex: 1;
    max-width: 440px;
    margin-left: auto;
  }
  .search-box input {
    width: 100%;
    padding: 7px 64px 7px 12px;
    border: 1px solid var(--border);
    border-radius: 8px;
    background: var(--surface-2);
    color: var(--text);
    font-size: 13.5px;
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
    max-height: 420px;
    overflow-y: auto;
    display: none;
    z-index: 100;
  }
  .search-results.open { display: block; }
  .search-item {
    padding: 10px 12px;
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
    text-transform: uppercase;
    margin-bottom: 2px;
  }
  .search-item-title { font-weight: 600; color: var(--text); }
  .search-item-snippet { font-size: 12px; color: var(--text-muted); margin-top: 2px; }
  .toolbar-actions {
    display: flex;
    align-items: center;
    gap: 8px;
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
    white-space: nowrap;
  }
  .pill-btn:hover { border-color: var(--indigo); }
  .pill-btn.active {
    background: var(--indigo);
    color: #fff;
    border-color: var(--indigo);
  }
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
  }
  .lang-switch button.active {
    background: var(--surface);
    color: var(--text);
    box-shadow: 0 1px 3px rgba(0,0,0,0.12);
  }

  /* Layout */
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
    padding: 14px 12px 32px;
  }
  .sidebar-section-label {
    font-size: 11px;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.6px;
    color: var(--text-subtle);
    margin: 14px 8px 6px;
  }
  .nav-tabs { display: flex; flex-direction: column; gap: 4px; }
  .nav-tab {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 8px;
    width: 100%;
    text-align: left;
    padding: 8px 10px;
    border-radius: 8px;
    border: 1px solid transparent;
    background: transparent;
    color: var(--text);
    font-size: 13px;
    font-weight: 600;
    cursor: pointer;
  }
  .nav-tab:hover { background: var(--surface-2); }
  .nav-tab.active {
    background: var(--indigo-soft);
    color: var(--indigo);
    border-color: rgba(67, 56, 202, 0.25);
  }
  .nav-weight {
    font-size: 11px;
    font-weight: 700;
    padding: 1px 6px;
    border-radius: 999px;
    background: var(--surface-2);
    color: var(--text-muted);
  }
  .nav-tab.active .nav-weight {
    background: var(--indigo);
    color: #fff;
  }
  .nav-tab.quiz-tab .nav-weight {
    background: var(--accent-soft);
    color: var(--accent);
  }

  /* Progress tracker */
  .progress-card {
    background: var(--surface-2);
    border: 1px solid var(--border);
    border-radius: 10px;
    padding: 10px;
    margin-top: 8px;
  }
  .progress-head {
    display: flex;
    justify-content: space-between;
    align-items: center;
    font-size: 12px;
    font-weight: 700;
    margin-bottom: 6px;
  }
  .progress-bar-bg {
    height: 7px;
    background: var(--border);
    border-radius: 999px;
    overflow: hidden;
    margin-bottom: 8px;
  }
  .progress-bar-fill {
    height: 100%;
    width: 0%;
    background: linear-gradient(90deg, var(--accent), var(--indigo));
    transition: width 0.25s ease;
  }
  .task-checks {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 4px;
  }
  .task-check {
    display: flex;
    align-items: center;
    gap: 4px;
    font-size: 11.5px;
    color: var(--text-muted);
    cursor: pointer;
    padding: 2px 4px;
    border-radius: 4px;
  }
  .task-check:hover { background: var(--surface); }

  /* Quick jumps & TOC */
  .quick-jumps {
    display: flex;
    gap: 6px;
    margin: 6px 0 8px;
  }
  .quick-jumps button {
    flex: 1;
    font-size: 11.5px;
    font-weight: 600;
    padding: 5px 6px;
    border-radius: 6px;
    border: 1px solid var(--border);
    background: var(--surface-2);
    color: var(--text);
    cursor: pointer;
  }
  .quick-jumps button:hover { border-color: var(--accent); color: var(--accent); }
  .toc-list {
    display: flex;
    flex-direction: column;
    gap: 2px;
  }
  .toc-link {
    display: block;
    font-size: 12.5px;
    color: var(--text-muted);
    text-decoration: none;
    padding: 4px 8px;
    border-radius: 6px;
    line-height: 1.35;
  }
  .toc-link:hover { background: var(--surface-2); color: var(--text); }
  .toc-link.lvl-2 { font-weight: 600; color: var(--text); margin-top: 4px; }
  .toc-link.lvl-3 { padding-left: 18px; font-size: 12px; }

  /* Main content */
  .main {
    flex: 1;
    min-width: 0;
    padding: 28px 36px 80px;
  }
  .content-card {
    max-width: 960px;
    margin: 0 auto;
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 14px;
    padding: 32px 38px;
    box-shadow: 0 1px 4px rgba(15, 23, 42, 0.04);
  }
  .planned-banner {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 12px;
    background: var(--accent-soft);
    border: 1px solid rgba(234, 88, 12, 0.3);
    border-radius: 10px;
    padding: 10px 14px;
    margin-bottom: 20px;
    font-size: 13.5px;
  }
  .planned-banner button {
    background: var(--accent);
    color: #fff;
    border: none;
    border-radius: 7px;
    padding: 6px 12px;
    font-size: 12.5px;
    font-weight: 700;
    cursor: pointer;
    white-space: nowrap;
  }

  /* Typography inside rendered markdown */
  .doc-body h1 {
    font-size: 1.75rem;
    line-height: 1.25;
    margin: 0 0 16px;
    padding-bottom: 12px;
    border-bottom: 2px solid var(--border);
  }
  .doc-body h2 {
    font-size: 1.35rem;
    margin: 30px 0 12px;
    padding: 8px 12px;
    background: var(--surface-2);
    border-left: 4px solid var(--indigo);
    border-radius: 0 8px 8px 0;
    scroll-margin-top: 74px;
  }
  .doc-body h3 {
    font-size: 1.1rem;
    margin: 22px 0 8px;
    color: var(--indigo);
    scroll-margin-top: 74px;
  }
  .doc-body h4 {
    font-size: 0.98rem;
    margin: 16px 0 6px;
    color: var(--text);
  }
  .doc-body p { margin: 8px 0 12px; }
  .doc-body ul, .doc-body ol {
    margin: 6px 0 12px;
    padding-left: 22px;
  }
  .doc-body li { margin: 4px 0; }
  .doc-body hr {
    border: none;
    border-top: 1px solid var(--border);
    margin: 24px 0;
  }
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
    padding: 14px 16px;
    border-radius: 10px;
    overflow-x: auto;
    font-size: 0.88rem;
  }
  .doc-body pre code { background: transparent; padding: 0; color: inherit; }
  .doc-body blockquote.callout {
    margin: 14px 0;
    padding: 12px 16px;
    background: var(--indigo-soft);
    border-left: 4px solid var(--indigo);
    border-radius: 0 8px 8px 0;
    font-size: 0.94rem;
  }

  /* Tables */
  .table-wrap {
    width: 100%;
    overflow-x: auto;
    margin: 14px 0 18px;
    border: 1px solid var(--border);
    border-radius: 10px;
  }
  .doc-body table {
    width: 100%;
    border-collapse: collapse;
    font-size: 0.9rem;
  }
  .doc-body th {
    background: var(--surface-2);
    font-weight: 700;
    padding: 10px 12px;
    border-bottom: 2px solid var(--border);
    white-space: nowrap;
  }
  .doc-body td {
    padding: 9px 12px;
    border-bottom: 1px solid var(--border);
    vertical-align: top;
  }
  .doc-body tr:last-child td { border-bottom: none; }
  .doc-body tbody tr:nth-child(even) { background: rgba(148, 163, 184, 0.06); }

  /* Pills & Badges */
  .badge-new {
    display: inline-block;
    background: var(--badge-new-bg);
    color: var(--badge-new-text);
    border: 1px solid var(--badge-new-border);
    font-size: 0.72rem;
    font-weight: 800;
    padding: 1px 6px;
    border-radius: 999px;
    vertical-align: middle;
    letter-spacing: 0.3px;
  }
  .cite-pill {
    display: inline-block;
    background: var(--cite-bg);
    color: var(--cite-text);
    font-size: 0.74rem;
    font-weight: 500;
    padding: 0 5px;
    border-radius: 4px;
    margin-left: 2px;
  }
  .math {
    font-family: "Cambria Math", "Times New Roman", serif;
    font-style: italic;
    padding: 0 2px;
  }

  /* Highlight [NEW MLA-C02] mode */
  body.highlight-new .doc-body li:has(.badge-new),
  body.highlight-new .doc-body tr:has(.badge-new),
  body.highlight-new .doc-body h3:has(.badge-new) {
    background: var(--badge-new-bg) !important;
    border-radius: 6px;
    padding: 3px 6px;
  }

  /* Search term highlight */
  mark.search-hit {
    background: #fde047;
    color: #0f172a;
    padding: 0 2px;
    border-radius: 3px;
  }

  /* Quiz Roadmap Tab */
  .quiz-roadmap {
    display: none;
  }
  .quiz-roadmap.active { display: block; }
  .quiz-hero {
    background: linear-gradient(135deg, var(--indigo-soft), var(--accent-soft));
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 22px 24px;
    margin-bottom: 20px;
  }
  .quiz-status-pill {
    display: inline-block;
    background: var(--accent);
    color: #fff;
    font-size: 11px;
    font-weight: 800;
    padding: 3px 9px;
    border-radius: 999px;
    margin-bottom: 8px;
  }
  .quiz-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));
    gap: 14px;
    margin: 18px 0;
  }
  .quiz-card {
    background: var(--surface-2);
    border: 1px solid var(--border);
    border-radius: 10px;
    padding: 14px 16px;
  }
  .quiz-card h4 { margin: 0 0 6px; color: var(--indigo); }
  .quiz-card p { margin: 0; font-size: 0.9rem; color: var(--text-muted); }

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

  @media (max-width: 920px) {
    .menu-btn { display: inline-block; }
    .sidebar {
      position: fixed;
      left: -320px;
      top: var(--topbar-h);
      z-index: 60;
      transition: left 0.2s ease;
      box-shadow: var(--shadow);
    }
    .sidebar.open { left: 0; }
    .main { padding: 16px 14px 60px; }
    .content-card { padding: 20px 18px; }
    .brand-title { display: none; }
  }
</style>
</head>
<body>

<header class="topbar">
  <button class="menu-btn" id="menuBtn" title="Menu">☰</button>
  <div class="brand">
    <span class="brand-badge">MLA-C02</span>
    <span class="brand-title">AWS ML Engineer Study Hub</span>
  </div>

  <div class="search-box">
    <input type="text" id="searchInput" placeholder="Tìm nhanh dịch vụ, thuật toán, bẫy đề... (nhấn /)" autocomplete="off">
    <span class="search-kbd">/</span>
    <div class="search-results" id="searchResults"></div>
  </div>

  <div class="toolbar-actions">
    <div class="lang-switch" title="Chuyển ngôn ngữ tài liệu">
      <button id="btnLangVi" class="active">VI Song ngữ</button>
      <button id="btnLangEn">EN</button>
    </div>
    <button class="pill-btn" id="btnHighlightNew" title="Làm nổi bật các mục mới của MLA-C02">NEW MLA-C02</button>
    <button class="pill-btn" id="btnTheme" title="Sáng / Tối">🌙</button>
  </div>
</header>

<div class="layout">
  <aside class="sidebar" id="sidebar">
    <div class="sidebar-section-label">Nội dung ôn thi</div>
    <nav class="nav-tabs" id="navTabs"></nav>

    <div class="sidebar-section-label">Tiến độ 12 Task Statements</div>
    <div class="progress-card">
      <div class="progress-head">
        <span>Đã ôn tập</span>
        <span id="progressText">0 / 12 (0%)</span>
      </div>
      <div class="progress-bar-bg"><div class="progress-bar-fill" id="progressFill"></div></div>
      <div class="task-checks" id="taskChecks"></div>
    </div>

    <div class="sidebar-section-label">Mục lục trang hiện tại</div>
    <div class="quick-jumps" id="quickJumps" style="display:none;">
      <button id="jumpRules">Quy tắc chọn đáp án</button>
      <button id="jumpTraps">Bẫy đề thi</button>
    </div>
    <div class="toc-list" id="tocList"></div>
  </aside>

  <main class="main">
    <article class="content-card">
      <div class="planned-banner" id="plannedBanner">
        <div>
          <strong>Ghi chú tính năng tương lai:</strong> Module <strong>Trắc nghiệm ôn kiến thức (Interactive Quiz &amp; Mock Exam)</strong> đã được thiết kế chỗ sẵn và sẽ triển khai thêm khi có thời gian.
        </div>
        <button id="openQuizPlanBtn">Xem kế hoạch Quiz →</button>
      </div>

      <div id="docView" class="doc-body"></div>

      <section id="quizRoadmapView" class="quiz-roadmap">
        <div class="quiz-hero">
          <span class="quiz-status-pill">PLANNED · SẼ IMPLEMENT SAU</span>
          <h1 style="margin:0 0 8px;border:none;padding:0;font-size:1.6rem;">Chức năng Trắc Nghiệm Ôn Kiến Thức (`MLA-C02`)</h1>
          <p style="margin:0;color:var(--text-muted);">
            Mục này được đặt sẵn làm roadmap &amp; khung mã nguồn (`QUIZ_BANK` scaffold) để sau này khi có thời gian sẽ bổ sung ngân hàng câu hỏi tình huống sát đề thi thật <strong>AWS Certified Machine Learning Engineer – Associate (`MLA-C02`)</strong> ngay trong file HTML offline này.
          </p>
        </div>

        <div class="quiz-grid">
          <div class="quiz-card">
            <h4>1. Luyện theo Domain hoặc Full Mock</h4>
            <p>Chọn lọc câu hỏi riêng cho Domain 1 (28%), Domain 2 (24%), Domain 3 (24%), Domain 4 (24%) hoặc thi thử <strong>65 câu · 130 phút</strong> tính điểm theo thang <strong>720/1000</strong>.</p>
          </div>
          <div class="quiz-card">
            <h4>2. Chế độ giải thích chi tiết (Practice Mode)</h4>
            <p>Hiện ngay giải thích vì sao 1 đáp án đúng và 3 đáp án kia sai, kèm link nhảy thẳng về mục lý thuyết + trích dẫn slide `(PDF1 p.X)`.</p>
          </div>
          <div class="quiz-card">
            <h4>3. Bộ lọc `[NEW MLA-C02]` &amp; Câu hay sai</h4>
            <p>Ôn tập trung mảng GenAI mới (Bedrock, RAG/S3 Vectors, LoRA, AgentCore, MCP, Guardrails, Token Efficiency) và lưu danh sách câu làm sai vào `localStorage`.</p>
          </div>
        </div>

        <h3>Schema dữ liệu đã chuẩn bị sẵn trong `MLA-C02_Study_Hub.html`</h3>
        <pre><code>// Chỉ cần thêm object câu hỏi vào mảng QUIZ_BANK trong thẻ &lt;script&gt;:
{
  id: "d1-001",
  domain: "d1",              // "d1" | "d2" | "d3" | "d4"
  task: "1.1",               // "1.1" .. "4.3"
  isNewC02: true,            // gắn nhãn câu hỏi mới của MLA-C02
  question: "...",
  options: ["A...", "B...", "C...", "D..."],
  correctIndex: 1,
  explanation: "Giải thích đáp án đúng và loại trừ 3 đáp án nhiễu...",
  refTab: "d1",
  refAnchor: "vi-d1-...",
  slideRef: "PDF1 p.578-579"
}</code></pre>
      </section>
    </article>
  </main>
</div>

<button class="back-top" id="backTop" title="Lên đầu trang">↑</button>

<script>
const STUDY_DATA = __STUDY_DATA_JSON__;

// Scaffold cho tính năng trắc nghiệm ôn kiến thức (sẽ implement UI + thêm câu hỏi sau)
const QUIZ_BANK = [
  /*
  {
    id: "sample-01",
    domain: "d1",
    task: "1.1",
    isNewC02: true,
    question: "Sample MLA-C02 scenario placeholder",
    options: ["Option A", "Option B", "Option C", "Option D"],
    correctIndex: 0,
    explanation: "Explanation & distractor elimination",
    refTab: "d1",
    slideRef: "PDF1 p.578"
  }
  */
];

const TASKS = ["1.1","1.2","1.3","2.1","2.2","2.3","3.1","3.2","3.3","4.1","4.2","4.3"];
const state = {
  lang: localStorage.getItem("mla_lang") || "vi",
  tab: localStorage.getItem("mla_tab") || "index",
  theme: localStorage.getItem("mla_theme") || "light",
  highlightNew: localStorage.getItem("mla_hl_new") === "1",
  doneTasks: JSON.parse(localStorage.getItem("mla_tasks") || "{}"),
};

const el = (id) => document.getElementById(id);

function applyTheme() {
  document.documentElement.setAttribute("data-theme", state.theme);
  el("btnTheme").textContent = state.theme === "dark" ? "☀️" : "🌙";
}

function applyHighlightNew() {
  document.body.classList.toggle("highlight-new", state.highlightNew);
  el("btnHighlightNew").classList.toggle("active", state.highlightNew);
}

function renderNavTabs() {
  const nav = el("navTabs");
  nav.innerHTML = "";
  const docs = STUDY_DATA[state.lang];
  const order = ["index", "d1", "d2", "d3", "d4"];
  for (const id of order) {
    const doc = docs[id];
    const btn = document.createElement("button");
    btn.className = "nav-tab" + (state.tab === id ? " active" : "");
    btn.innerHTML = `<span>${doc.label}</span><span class="nav-weight">${id === "index" ? "HUB" : doc.weight}</span>`;
    btn.onclick = () => switchTab(id);
    nav.appendChild(btn);
  }
  const qBtn = document.createElement("button");
  qBtn.className = "nav-tab quiz-tab" + (state.tab === "quiz" ? " active" : "");
  qBtn.innerHTML = `<span>${state.lang === "vi" ? "Trắc nghiệm ôn tập" : "Practice Quiz"}</span><span class="nav-weight">SOON</span>`;
  qBtn.onclick = () => switchTab("quiz");
  nav.appendChild(qBtn);
}

function renderProgress() {
  const wrap = el("taskChecks");
  wrap.innerHTML = "";
  let doneCount = 0;
  for (const t of TASKS) {
    const checked = !!state.doneTasks[t];
    if (checked) doneCount++;
    const label = document.createElement("label");
    label.className = "task-check";
    label.innerHTML = `<input type="checkbox" ${checked ? "checked" : ""}><span>${t}</span>`;
    label.querySelector("input").onchange = (e) => {
      state.doneTasks[t] = e.target.checked;
      localStorage.setItem("mla_tasks", JSON.stringify(state.doneTasks));
      renderProgress();
    };
    wrap.appendChild(label);
  }
  const pct = Math.round((doneCount / TASKS.length) * 100);
  el("progressText").textContent = `${doneCount} / ${TASKS.length} (${pct}%)`;
  el("progressFill").style.width = `${pct}%`;
}

function renderActiveView(scrollAnchor) {
  const isQuiz = state.tab === "quiz";
  el("docView").style.display = isQuiz ? "none" : "block";
  el("quizRoadmapView").classList.toggle("active", isQuiz);
  el("plannedBanner").style.display = (!isQuiz && state.tab === "index") ? "flex" : "none";

  const tocEl = el("tocList");
  const jumps = el("quickJumps");

  if (isQuiz) {
    tocEl.innerHTML = `<div style="font-size:12px;color:var(--text-muted);padding:4px 8px;">Module Quiz đang ở trạng thái Planned.</div>`;
    jumps.style.display = "none";
    return;
  }

  const doc = STUDY_DATA[state.lang][state.tab];
  el("docView").innerHTML = doc.html;

  // Bind internal cross-tab links
  el("docView").querySelectorAll("a.tab-jump").forEach((a) => {
    a.onclick = (e) => {
      e.preventDefault();
      switchTab(a.getAttribute("data-tab"));
    };
  });

  // Render TOC
  tocEl.innerHTML = "";
  let rulesId = null, trapsId = null;
  for (const item of doc.toc) {
    const a = document.createElement("a");
    a.href = "#" + item.id;
    a.className = `toc-link lvl-${item.level}`;
    a.textContent = item.text;
    a.onclick = () => el("sidebar").classList.remove("open");
    tocEl.appendChild(a);

    const low = item.text.toLowerCase();
    if (low.includes("decision rules") || low.includes("quy tắc chọn")) rulesId = item.id;
    if (low.includes("exam traps") || low.includes("bẫy đề")) trapsId = item.id;
  }

  if (rulesId || trapsId) {
    jumps.style.display = "flex";
    el("jumpRules").style.display = rulesId ? "block" : "none";
    el("jumpTraps").style.display = trapsId ? "block" : "none";
    el("jumpRules").onclick = () => rulesId && document.getElementById(rulesId)?.scrollIntoView({ behavior: "smooth" });
    el("jumpTraps").onclick = () => trapsId && document.getElementById(trapsId)?.scrollIntoView({ behavior: "smooth" });
  } else {
    jumps.style.display = "none";
  }

  if (scrollAnchor) {
    setTimeout(() => document.getElementById(scrollAnchor)?.scrollIntoView({ behavior: "smooth" }), 40);
  } else {
    window.scrollTo({ top: 0, behavior: "instant" });
  }
}

function switchTab(tabId, anchorId) {
  state.tab = tabId;
  localStorage.setItem("mla_tab", tabId);
  renderNavTabs();
  renderActiveView(anchorId);
  el("sidebar").classList.remove("open");
}

function switchLang(lang) {
  state.lang = lang;
  localStorage.setItem("mla_lang", lang);
  el("btnLangVi").classList.toggle("active", lang === "vi");
  el("btnLangEn").classList.toggle("active", lang === "en");
  renderNavTabs();
  renderActiveView();
}

// Global instant search across all 5 docs
function runSearch(query) {
  const resBox = el("searchResults");
  const q = query.trim().toLowerCase();
  if (q.length < 2) {
    resBox.classList.remove("open");
    resBox.innerHTML = "";
    return;
  }
  const docs = STUDY_DATA[state.lang];
  const hits = [];
  for (const docId of ["index", "d1", "d2", "d3", "d4"]) {
    const doc = docs[docId];
    // Search matching headings first, then text snippets
    const tmp = document.createElement("div");
    tmp.innerHTML = doc.html;
    const blocks = tmp.querySelectorAll("h2, h3, li, p, tr");
    let countForDoc = 0;
    for (const blk of blocks) {
      const txt = blk.textContent.replace(/\s+/g, " ").trim();
      const idx = txt.toLowerCase().indexOf(q);
      if (idx !== -1) {
        const start = Math.max(0, idx - 35);
        const end = Math.min(txt.length, idx + 85);
        const snippet = (start > 0 ? "…" : "") + txt.slice(start, end) + (end < txt.length ? "…" : "");
        // Find nearest preceding heading with an id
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
        hits.push({ docId, label: doc.label, snippet, anchorId, q });
        countForDoc++;
        if (countForDoc >= 5) break;
      }
    }
  }
  if (!hits.length) {
    resBox.innerHTML = `<div class="search-item"><div class="search-item-title">Không tìm thấy kết quả cho "${query.replace(/</g, "&lt;")}"</div></div>`;
  } else {
    resBox.innerHTML = "";
    for (const h of hits.slice(0, 20)) {
      const div = document.createElement("div");
      div.className = "search-item";
      div.innerHTML = `<div class="search-item-meta">${h.label}</div><div class="search-item-snippet">${h.snippet.replace(/</g, "&lt;")}</div>`;
      div.onclick = () => {
        resBox.classList.remove("open");
        switchTab(h.docId, h.anchorId);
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

// Event bindings
el("btnTheme").onclick = () => {
  state.theme = state.theme === "dark" ? "light" : "dark";
  localStorage.setItem("mla_theme", state.theme);
  applyTheme();
};
el("btnHighlightNew").onclick = () => {
  state.highlightNew = !state.highlightNew;
  localStorage.setItem("mla_hl_new", state.highlightNew ? "1" : "0");
  applyHighlightNew();
};
el("btnLangVi").onclick = () => switchLang("vi");
el("btnLangEn").onclick = () => switchLang("en");
el("menuBtn").onclick = () => el("sidebar").classList.toggle("open");
el("openQuizPlanBtn").onclick = () => switchTab("quiz");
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

// Init
applyTheme();
applyHighlightNew();
el("btnLangVi").classList.toggle("active", state.lang === "vi");
el("btnLangEn").classList.toggle("active", state.lang === "en");
renderProgress();
renderNavTabs();
renderActiveView();
</script>
</body>
</html>
"""


def main():
    payload = build_payload()
    json_str = json.dumps(payload, ensure_ascii=False).replace("</", "<\\/")
    final_html = HTML_TEMPLATE.replace("__STUDY_DATA_JSON__", json_str)
    with open(OUT_HTML, "w", encoding="utf-8") as f:
        f.write(final_html)
    print(f"Generated {OUT_HTML} ({os.path.getsize(OUT_HTML)} bytes)")


if __name__ == "__main__":
    main()
