#!/usr/bin/env python3
"""Build the static Simplified Chinese B4X documentation site.

The project intentionally has no third-party build tool dependency beyond the
Python packages already available in the environment (markdown-it-py, PyYAML,
BeautifulSoup).  Running this script regenerates ``site/`` from ``docs/``.
"""
from __future__ import annotations

import html
import json
import re
import shutil
from pathlib import Path
from typing import Any

import yaml
from bs4 import BeautifulSoup, Tag
from markdown_it import MarkdownIt

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
SITE = ROOT / "site"
SOURCES = DOCS / "sources.yml"

REPO_URL = "https://github.com/pyhoon/B4X-Documentation-Chinese"

# ---------------------------------------------------------------------------
# B4X syntax highlighting
# ---------------------------------------------------------------------------
B4X_KEYWORDS = [
    "End Sub", "End If", "End Select", "End Try", "Else If", "Wait For",
    "For Each", "Do While", "Do Until", "End Type", "End Class",
    "Sub", "End", "Private", "Public", "Dim", "Const", "As", "If", "Then",
    "Else", "ElseIf", "For", "To", "Step", "Next", "Each", "In", "Do",
    "While", "Until", "Loop", "Select", "Case", "Return", "Try", "Catch",
    "Type", "Declare", "True", "False", "Null", "And", "Or", "Not", "Mod",
    "Continue", "Exit", "ExitApplication", "CallSub", "CallSub2",
    "CallSub3", "CallSubDelayed", "CallSubDelayed2", "CallSubDelayed3",
]
B4X_TYPES = [
    "Int", "Double", "Float", "Long", "Byte", "Short", "Boolean", "String",
    "Char", "Object", "List", "Map", "Array", "Button", "Label", "Panel",
    "EditText", "TextView", "ImageView", "Timer", "SQL", "ResultSet",
    "Cursor", "Exception", "B4XView", "XUI", "Activity", "Service",
    "Starter", "ResumableSub", "StringBuilder", "CharSequence", "Bitmap",
]
_KEYWORD_ALT = "|".join(re.escape(k) for k in sorted(B4X_KEYWORDS, key=len, reverse=True))
_TYPE_ALT = "|".join(re.escape(k) for k in sorted(B4X_TYPES, key=len, reverse=True))
TOKEN_RE = re.compile(
    rf"(?P<comment>'[^\n]*)"
    rf"|(?P<string>\"(?:[^\"\\]|\\.)*\")"
    rf"|(?P<number>\b\d+(?:\.\d+)?\b)"
    rf"|(?P<keyword>\b(?:{_KEYWORD_ALT})\b)"
    rf"|(?P<type>\b(?:{_TYPE_ALT})\b)"
    rf"|(?P<func>\b[A-Za-z_]\w*(?=\s*\())"
)
TOKEN_CLASS = {
    "comment": "tok-c", "string": "tok-s", "number": "tok-n",
    "keyword": "tok-k", "type": "tok-t", "func": "tok-f",
}


def highlight_b4x(code: str) -> str:
    out: list[str] = []
    pos = 0
    for match in TOKEN_RE.finditer(code):
        out.append(html.escape(code[pos:match.start()]))
        kind = match.lastgroup or ""
        out.append(f'<span class="{TOKEN_CLASS.get(kind, "")}">{html.escape(match.group())}</span>')
        pos = match.end()
    out.append(html.escape(code[pos:]))
    return "".join(out)


def highlight_code(code: str, lang: str, attrs: str = "") -> str:
    clean = code.rstrip("\n")
    if lang.lower() in ("b4x", "basic", "vb", "b4a", "b4i", "b4j", "b4r"):
        inner = highlight_b4x(clean)
        language = "b4x"
    else:
        inner = html.escape(clean)
        language = lang or "text"
    return f'<pre class="code-pre"><code class="language-{html.escape(language)}">{inner}</code></pre>'


def make_markdown() -> MarkdownIt:
    md = MarkdownIt("commonmark", {"html": True, "highlight": highlight_code})
    md.enable("table")
    md.enable("strikethrough")
    return md


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------
def load_sources() -> dict[str, Any]:
    data = yaml.safe_load(SOURCES.read_text(encoding="utf-8"))
    guides = data.get("guides", [])
    if not guides:
        raise SystemExit("No guides found in docs/sources.yml")
    guides.sort(key=lambda g: g.get("order", 999))
    return data


def parse_front_matter(text: str) -> tuple[dict[str, Any], str]:
    if text.startswith("---\n"):
        end = text.find("\n---", 4)
        if end != -1:
            meta_text = text[4:end]
            body = text[end + 4:]
            if body.startswith("\n"):
                body = body[1:]
            try:
                meta = yaml.safe_load(meta_text) or {}
            except yaml.YAMLError:
                meta = {}
            return meta, body
    return {}, text


def strip_first_h1(text: str) -> str:
    return re.sub(r"^\s*#\s+[^\n]+\n+", "", text, count=1)


def slugify_heading(text: str, used: set[str]) -> str:
    base = re.sub(r"[^\w\u4e00-\u9fff-]+", "-", text.strip().lower(), flags=re.UNICODE)
    base = re.sub(r"-+", "-", base).strip("-") or "section"
    if base[0].isdigit():
        base = "sec-" + base
    slug = base
    n = 2
    while slug in used:
        slug = f"{base}-{n}"
        n += 1
    used.add(slug)
    return slug


def rel_root_for(out_rel: Path) -> str:
    return "../" * len(out_rel.parent.parts)


def rewrite_href(href: str, root: str, guide_slugs: set[str]) -> str:
    if not href or href.startswith(("#", "http://", "https://", "mailto:", "tel:", "javascript:")):
        return href
    base, _, frag = href.partition("#")
    suffix = ("#" + frag) if frag else ""
    clean = base.lstrip("./") if base.startswith("./") else base
    if clean in ("glossary.md",):
        return root + "glossary/index.html" + suffix
    if clean in ("style-guide.md",):
        return root + "style-guide/index.html" + suffix
    if clean in ("index.md", "../index.md"):
        return root + "index.html" + suffix
    if clean in ("sources.yml", "../sources.yml"):
        return root + "sources.yml" + suffix
    if clean in ("../LICENSE", "LICENSE"):
        return root + "LICENSE" + suffix
    if base.endswith(".md"):
        m = re.match(r"^(?:\.\./)*([\w-]+)/index\.md$", base)
        if m and m.group(1) in guide_slugs:
            return root + f"zh-CN/{m.group(1)}/index.html" + suffix
        m = re.match(r"^(?:\.\./)*([\w-]+)/?$", base)
        if m and m.group(1) in guide_slugs:
            return root + f"zh-CN/{m.group(1)}/index.html" + suffix
    return href


def render_markdown(
    md: MarkdownIt,
    text: str,
    root: str,
    guide_slugs: set[str],
    *,
    mark_first_quote: bool = False,
) -> tuple[str, list[dict[str, Any]], BeautifulSoup]:
    raw_html = md.render(text)
    soup = BeautifulSoup(raw_html, "html.parser")

    # Heading anchors + table of contents.
    used: set[str] = set()
    toc: list[dict[str, Any]] = []
    for heading in soup.find_all(["h2", "h3", "h4", "h5", "h6"]):
        if heading.find_parent(class_="guide-card") or heading.find_parent(class_="guide-grid"):
            continue
        title = heading.get_text(" ", strip=True)
        existing = heading.get("id")
        if existing and existing not in used:
            hid = existing
            used.add(hid)
        else:
            hid = slugify_heading(title, used)
        heading["id"] = hid
        anchor = soup.new_tag("a", href=f"#{hid}", **{"class": "heading-anchor", "aria-hidden": "true"})
        anchor.string = "#"
        heading.insert(0, anchor)
        if heading.name in ("h2", "h3"):
            toc.append({"level": int(heading.name[1]), "id": hid, "text": title})

    # Normalize tables and wrap them for horizontal scrolling.
    for table in soup.find_all("table"):
        classes = table.get("class", [])
        if isinstance(classes, str):
            classes = [classes]
        if "doc-table" not in classes:
            table["class"] = classes + ["doc-table"]
        if not table.find_parent("div", class_="table-wrap"):
            wrap = soup.new_tag("div", **{"class": "table-wrap"})
            table.wrap(wrap)

    # Links.
    for link in soup.find_all("a", href=True):
        href = link["href"]
        link["href"] = rewrite_href(href, root, guide_slugs)
        if href.startswith(("http://", "https://")):
            link["target"] = "_blank"
            link["rel"] = "noopener"

    # Images.
    for img in soup.find_all("img"):
        img["loading"] = "lazy"
        img["decoding"] = "async"

    if mark_first_quote:
        first_quote = soup.find("blockquote")
        if first_quote is not None:
            classes = first_quote.get("class", [])
            if isinstance(classes, str):
                classes = [classes]
            first_quote["class"] = classes + ["source-note"]

    return str(soup), toc, soup


def build_toc_html(entries: list[dict[str, Any]]) -> str:
    if not entries:
        return '<p class="toc-empty">本页没有目录。</p>'
    tree: list[dict[str, Any]] = []
    stack: list[tuple[int, list[dict[str, Any]]]] = [(0, tree)]
    for entry in entries:
        node = {"level": entry["level"], "id": entry["id"], "text": entry["text"], "children": []}
        while stack and stack[-1][0] >= entry["level"]:
            stack.pop()
        if stack:
            stack[-1][1].append(node)
        else:
            tree.append(node)
        stack.append((entry["level"], node["children"]))

    def render(nodes: list[dict[str, Any]], is_root: bool = False) -> str:
        parts = ['<ul class="toc-list">' if is_root else "<ul>"]
        for node in nodes:
            parts.append(
                f'<li class="toc-l{node["level"]}"><a href="#{html.escape(node["id"])}">'
                f'{html.escape(node["text"])}</a>'
            )
            if node["children"]:
                parts.append(render(node["children"]))
            parts.append("</li>")
        parts.append("</ul>")
        return "".join(parts)

    return render(tree, True)


def build_sidebar(guides: list[dict[str, Any]], root: str, active_slug: str | None = None,
                  active_doc: str | None = None) -> str:
    published = [g for g in guides if g.get("status") == "published"]
    total_pages = sum(int(g.get("pages", 0)) for g in guides)
    published_pages = sum(int(g.get("pages", 0)) for g in published)
    pct = round(100 * published_pages / total_pages) if total_pages else 0

    parts = ['<aside class="sidebar" id="sidebar" aria-label="站点导航">']
    parts.append('<div class="sidebar-section">')
    parts.append('<div class="sidebar-title">官方手册</div>')
    parts.append('<ul class="guide-nav">')
    for guide in guides:
        slug = guide["slug"]
        num = f'{int(guide.get("order", 0)):02d}'
        title = html.escape(guide.get("title_zh") or guide["slug"])
        if guide.get("status") == "published":
            href = root + f"zh-CN/{slug}/index.html"
            active = " active" if slug == active_slug else ""
            badge = '<span class="badge badge-published">已发布</span>'
            parts.append(
                f'<li><a class="nav-item{active}" href="{href}">'
                f'<span class="nav-num">{num}</span><span class="nav-label">{title}</span>{badge}</a></li>'
            )
        else:
            parts.append(
                f'<li><span class="nav-item disabled" title="计划中">'
                f'<span class="nav-num">{num}</span><span class="nav-label">{title}</span>'
                f'<span class="badge badge-planned">计划中</span></span></li>'
            )
    parts.append("</ul></div>")

    parts.append('<div class="sidebar-section">')
    parts.append('<div class="sidebar-title">项目文档</div>')
    parts.append('<ul class="doc-nav">')
    docs = [
        ("glossary", "术语表", "glossary/index.html"),
        ("style-guide", "翻译与排版风格指南", "style-guide/index.html"),
        (None, "手册源信息 (YAML)", "sources.yml"),
        (None, "GitHub 仓库 ↗", REPO_URL),
    ]
    for doc_id, label, path in docs:
        href = path if path.startswith("http") else root + path
        active = " active" if doc_id and doc_id == active_doc else ""
        extra = ' target="_blank" rel="noopener"' if path.startswith("http") else ""
        parts.append(
            f'<li><a class="nav-item{active}" href="{href}"{extra}>'
            f'<span class="nav-label">{html.escape(label)}</span></a></li>'
        )
    parts.append("</ul></div>")

    parts.append(
        '<div class="sidebar-progress">'
        f'<strong>翻译进度</strong>'
        f'<p>已发布 {len(published)} / {len(guides)} 本，约 {published_pages:,} / {total_pages:,} 页。</p>'
        f'<div class="mini-bar"><span style="width:{pct}%"></span></div>'
        '</div>'
    )
    parts.append("</aside>")
    return "\n".join(parts)


def header_html(root: str, *, has_sidebar: bool) -> str:
    return f"""
<a class="skip-link" href="#main">跳到正文</a>
<div class="progress-bar" id="reading-progress"></div>
<header class="site-header">
  <div class="header-inner">
    {('<button class="nav-toggle" type="button" aria-label="打开导航" aria-expanded="false" aria-controls="sidebar">☰</button>' if has_sidebar else '')}
    <a class="brand" href="{root}index.html" aria-label="B4X 手册简体中文 首页">
      <span class="brand-mark">B4X</span>
      <span class="brand-text">手册简体中文</span>
    </a>
    <form class="search-form" action="{root}search.html" method="get" role="search">
      <input type="search" name="q" placeholder="搜索手册、章节或术语…" title="按 / 聚焦搜索" aria-label="搜索本站" autocomplete="off">
      <button type="submit">搜索</button>
    </form>
    <a class="header-link" href="{root}glossary/index.html">术语表</a>
    <a class="header-link" href="{root}style-guide/index.html">风格指南</a>
    <a class="header-link" href="{REPO_URL}" target="_blank" rel="noopener">GitHub ↗</a>
  </div>
</header>
"""


def document_page(
    *,
    title: str,
    description: str,
    body_html: str,
    toc_entries: list[dict[str, Any]],
    root: str,
    guides: list[dict[str, Any]],
    page_class: str,
    active_slug: str | None = None,
    active_doc: str | None = None,
    breadcrumbs: list[tuple[str, str | None]],
    doc_header_html: str,
    footer_html: str,
    toc_enabled: bool = True,
) -> str:
    has_sidebar = True
    sidebar = build_sidebar(guides, root, active_slug=active_slug, active_doc=active_doc)
    crumbs = []
    for label, href in breadcrumbs:
        if href:
            crumbs.append(f'<a href="{href}">{html.escape(label)}</a>')
        else:
            crumbs.append(f'<span aria-current="page">{html.escape(label)}</span>')
    crumbs_html = '<span class="sep">/</span>'.join(crumbs)
    layout_class = "layout has-toc" if toc_enabled else "layout"
    toc_html = ""
    if toc_enabled:
        toc_html = f"""
  <aside class="toc" id="toc" aria-label="本页目录">
    <div class="toc-title">本页目录</div>
    {build_toc_html(toc_entries)}
  </aside>"""
    return f"""<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{html.escape(title)} · B4X 手册简体中文</title>
  <meta name="description" content="{html.escape(description)}">
  <link rel="icon" href="{root}assets/favicon.svg" type="image/svg+xml">
  <link rel="stylesheet" href="{root}assets/css/style.css">
</head>
<body class="{page_class}" data-root="{root}">
{header_html(root, has_sidebar=has_sidebar)}
<div class="sidebar-backdrop"></div>
<div class="{layout_class}">
  {sidebar}
  <main class="main" id="main">
    <div class="content-wrap">
      <nav class="breadcrumbs" aria-label="面包屑导航">{crumbs_html}</nav>
      {doc_header_html}
      <article class="doc-content">
        {body_html}
      </article>
      <footer class="page-footer">
        {toc_html}
        {footer_html}
      </footer>
    </div>
  </main>
</div>
<dialog class="lightbox" id="lightbox" aria-label="图片预览">
  <button class="lightbox-close" type="button" aria-label="关闭图片预览">×</button>
  <img src="" alt="">
</dialog>
<script src="{root}assets/js/site.js" defer></script>
</body>
</html>
"""


def chunk_search_docs(
    soup: BeautifulSoup,
    *,
    guide_title: str,
    site_url: str,
    guide_field: str | None = None,
) -> list[dict[str, Any]]:
    """Split rendered content into section-sized search entries."""
    docs: list[dict[str, Any]] = []
    section_title = guide_title
    section_id = ""
    buffer: list[str] = []
    buffer_len = 0

    def flush() -> None:
        nonlocal buffer, buffer_len
        text = re.sub(r"\s+", " ", " ".join(buffer)).strip()
        if len(text) >= 12:
            url = site_url + (("#" + section_id) if section_id else "")
            docs.append({
                "guide": guide_field or guide_title,
                "title": guide_title,
                "section": section_title,
                "url": url,
                "text": text[:4500],
            })
        buffer = []
        buffer_len = 0

    for el in soup.children:
        if not isinstance(el, Tag):
            continue
        if el.name in ("h2", "h3", "h4"):
            flush()
            # The anchor "#" is inserted at the start; get_text would include it.
            anchor = el.find("a", class_="heading-anchor")
            if anchor is not None:
                anchor.extract()
            section_title = el.get_text(" ", strip=True)
            section_id = el.get("id", "")
            continue
        if el.name == "h5" or el.name == "h6":
            continue
        text = el.get_text(" ", strip=True)
        if not text:
            continue
        # Split very long sections at block boundaries so results stay relevant.
        if buffer_len + len(text) > 1800 and buffer:
            flush()
        buffer.append(text)
        buffer_len += len(text)
    flush()
    return docs


def guide_card(guide: dict[str, Any], root: str = "") -> str:
    slug = guide["slug"]
    title = html.escape(guide.get("title_zh") or slug)
    en = html.escape(guide.get("title_en") or "")
    desc = html.escape(guide.get("description_zh") or "")
    pages = guide.get("pages", "")
    edition = html.escape(str(guide.get("edition", "")))
    phase = guide.get("phase", "")
    order = int(guide.get("order", 0))
    if guide.get("status") == "published":
        href = root + f"zh-CN/{slug}/index.html"
        tag = "a"
        extra = f' href="{href}"'
        cls = "guide-card"
        badge = '<span class="badge badge-published">已发布</span>'
        open_text = "开始阅读 →"
    else:
        tag = "div"
        extra = ""
        cls = "guide-card is-planned"
        badge = '<span class="badge badge-planned">计划中</span>'
        open_text = "尚未发布"
    return (
        f'<{tag} class="{cls}"{extra}>'
        f'<div class="guide-card-top"><span class="guide-order">NO. {order:02d}</span>{badge}</div>'
        f'<h3>{title}</h3><p class="en">{en}</p>'
        f'<p class="desc">{desc}</p>'
        f'<div class="meta"><span>{pages} 页</span><span>Edition {edition}</span>'
        f'<span>第 {phase} 阶段</span></div>'
        f'<span class="open">{open_text}</span>'
        f'</{tag}>'
    )


def landing_page(md: MarkdownIt, data: dict[str, Any], guides: list[dict[str, Any]]) -> tuple[str, list[dict[str, Any]]]:
    site = data.get("site", {})
    raw = (DOCS / "index.md").read_text(encoding="utf-8")
    raw = strip_first_h1(raw)
    cards = "\n".join(guide_card(g, root="") for g in guides)
    raw = raw.replace("<!-- GUIDE_CARDS -->", f'<div class="guide-grid">\n{cards}\n</div>')

    # Render; pass a blank guide slug set so ordinary relative links stay as-is.
    body_html, _toc, soup = render_markdown(md, raw, "", set(), mark_first_quote=True)
    # Fix links inside the landing page.
    soup = BeautifulSoup(body_html, "html.parser")
    for link in soup.find_all("a", href=True):
        link["href"] = rewrite_href(link["href"], "", {g["slug"] for g in guides if g.get("status") == "published"})
    body_html = str(soup)

    # Search entries for landing page sections.
    search_docs = chunk_search_docs(soup, guide_title="首页", site_url="index.html", guide_field="站点首页")

    published = [g for g in guides if g.get("status") == "published"]
    total_pages = sum(int(g.get("pages", 0)) for g in guides)
    published_pages = sum(int(g.get("pages", 0)) for g in published)
    title = html.escape(site.get("title", "B4X 手册简体中文"))
    desc = html.escape(site.get("description", "B4X 官方手册简体中文版"))
    page = f"""<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title} · B4X 官方手册简体中文版</title>
  <meta name="description" content="{desc}">
  <link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
  <link rel="stylesheet" href="assets/css/style.css">
</head>
<body class="page-home" data-root="">
{header_html("", has_sidebar=False)}
<main class="landing" id="main">
  <section class="hero">
    <p class="hero-kicker">B4X 官方手册 · 简体中文</p>
    <h1>把 B4X 官方手册<br>读成中文</h1>
    <p>B4A、B4i、B4J、B4R 官方手册的简体中文 Markdown 与静态站点。保留原始截图、示意图和代码，提供中文搜索、章节导航与可复制的代码块。</p>
    <div class="hero-actions">
      <a class="btn btn-primary" href="zh-CN/b4x-language/index.html">开始阅读《B4X 语言》→</a>
      <a class="btn btn-ghost" href="glossary/index.html">查看术语表</a>
      <a class="btn btn-ghost" href="{REPO_URL}" target="_blank" rel="noopener">GitHub 仓库 ↗</a>
    </div>
  </section>

  <section class="stats-row" aria-label="项目进度">
    <div class="stat-card"><span class="num">{len(published)} / {len(guides)}</span><span class="label">已发布手册</span></div>
    <div class="stat-card"><span class="num">{published_pages:,} / {total_pages:,}</span><span class="label">已整理页数</span></div>
    <div class="stat-card"><span class="num">4</span><span class="label">翻译阶段</span></div>
    <div class="stat-card"><span class="num">2.5 / 2.6</span><span class="label">原文版本（Edition）</span></div>
  </section>

  <div class="landing-content">
    {body_html}
  </div>

  <footer class="landing-footer">
    <p>英文原文与截图版权归 Anywhere Software 及其作者所有。中文译文与站点代码遵循仓库 <a href="LICENSE">LICENSE</a>。官方文档：<a href="https://www.b4x.com/android/documentation.html" target="_blank" rel="noopener">b4x.com/android/documentation.html</a></p>
  </footer>
</main>
<dialog class="lightbox" id="lightbox" aria-label="图片预览">
  <button class="lightbox-close" type="button" aria-label="关闭图片预览">×</button>
  <img src="" alt="">
</dialog>
<script src="assets/js/site.js" defer></script>
</body>
</html>
"""
    return page, search_docs


def build_guide_page(
    md: MarkdownIt,
    guide: dict[str, Any],
    guides: list[dict[str, Any]],
    published: list[dict[str, Any]],
) -> tuple[Path, str, list[dict[str, Any]]]:
    src_rel = Path(guide["path"])
    src = DOCS / src_rel
    text = src.read_text(encoding="utf-8")
    meta, body = parse_front_matter(text)
    body = strip_first_h1(body)
    out_rel = src_rel.with_suffix(".html")
    root = rel_root_for(out_rel)
    guide_slugs = {g["slug"] for g in guides if g.get("status") == "published"}

    body_html, toc_entries, soup = render_markdown(md, body, root, guide_slugs, mark_first_quote=True)

    title = meta.get("title") or guide.get("title_zh") or guide["slug"]
    description = meta.get("description") or guide.get("description_zh") or ""
    source_title = meta.get("source_title") or guide.get("title_en") or ""
    edition = meta.get("source_edition") or guide.get("edition") or ""
    updated = meta.get("source_updated") or guide.get("updated") or ""
    source_url = meta.get("source_url") or guide.get("source_url") or ""
    pages = guide.get("pages", "")

    header = f"""
<header class="doc-header">
  <p class="eyebrow">B4X 手册 · 简体中文</p>
  <h1>{html.escape(title)}</h1>
  <p class="lead">{html.escape(description)}</p>
  <div class="meta-chips">
    <span class="chip chip-strong">已发布</span>
    <span class="chip">Edition {html.escape(str(edition))}</span>
    <span class="chip">更新 {html.escape(str(updated))}</span>
    <span class="chip">{html.escape(str(pages))} 页</span>
    <span class="chip"><a href="{html.escape(source_url)}" target="_blank" rel="noopener">官方英文版 ↗</a></span>
  </div>
</header>
"""

    # Previous / next published guide navigation.
    pub_slugs = [g["slug"] for g in published]
    idx = pub_slugs.index(guide["slug"]) if guide["slug"] in pub_slugs else -1
    prev_link = '<span class="placeholder"></span>'
    next_link = '<span class="placeholder"></span>'
    if idx > 0:
        prev = published[idx - 1]
        prev_link = (
            f'<a class="prev" href="{root}zh-CN/{prev["slug"]}/index.html">'
            f'<span class="dir">← 上一本</span>{html.escape(prev["title_zh"])}</a>'
        )
    else:
        prev_link = f'<a class="prev" href="{root}index.html"><span class="dir">← 返回</span>首页</a>'
    if 0 <= idx < len(published) - 1:
        nxt = published[idx + 1]
        next_link = (
            f'<a class="next" href="{root}zh-CN/{nxt["slug"]}/index.html">'
            f'<span class="dir">下一本 →</span>{html.escape(nxt["title_zh"])}</a>'
        )
    else:
        next_link = f'<a class="next" href="{root}glossary/index.html"><span class="dir">继续阅读 →</span>术语表</a>'

    source_pdf = meta.get("source_pdf") or "https://www.b4x.com/android/files/Booklets.zip"
    footer = f"""
<section class="source-box">
  <h2>来源与版本</h2>
  <p>英文原文：<a href="{html.escape(source_url)}" target="_blank" rel="noopener">{html.escape(source_title)}</a> · Edition {html.escape(str(edition))} · 更新 {html.escape(str(updated))}</p>
  <p>官方手册与源码压缩包：<a href="{html.escape(str(source_pdf))}" target="_blank" rel="noopener">Booklets.zip</a> · 元数据见 <a href="{root}sources.yml">sources.yml</a></p>
  <p>版权：© 2024 Anywhere Software。主要作者：Klaus Christl（klaus）、Erel Uziel（Erel）。中文译文基于现有译稿整理，保留原文截图与代码；完整来源与许可说明见 <a href="{root}index.html">首页</a>。</p>
</section>
<div class="prev-next">
  {prev_link}
  {next_link}
</div>
"""

    breadcrumbs = [("首页", root + "index.html"), (title, None)]
    page = document_page(
        title=title,
        description=description,
        body_html=body_html,
        toc_entries=toc_entries,
        root=root,
        guides=guides,
        page_class="page-guide",
        active_slug=guide["slug"],
        breadcrumbs=breadcrumbs,
        doc_header_html=header,
        footer_html=footer,
    )
    site_url = out_rel.as_posix()
    search_docs = chunk_search_docs(soup, guide_title=title, site_url=site_url)
    return out_rel, page, search_docs


def build_doc_page(
    md: MarkdownIt,
    *,
    src_rel: Path,
    out_rel: Path,
    doc_id: str,
    title: str,
    description: str,
    guides: list[dict[str, Any]],
    eyebrow: str = "项目文档",
) -> tuple[Path, str, list[dict[str, Any]]]:
    src = DOCS / src_rel
    text = strip_first_h1(src.read_text(encoding="utf-8"))
    root = rel_root_for(out_rel)
    guide_slugs = {g["slug"] for g in guides if g.get("status") == "published"}
    body_html, toc_entries, soup = render_markdown(md, text, root, guide_slugs, mark_first_quote=True)

    header = f"""
<header class="doc-header">
  <p class="eyebrow">{html.escape(eyebrow)}</p>
  <h1>{html.escape(title)}</h1>
  <p class="lead">{html.escape(description)}</p>
</header>
"""
    footer = f"""
<section class="source-box">
  <h2>相关文档</h2>
  <p>本页是 B4X 手册简体中文项目的共享规范，适用于全部 12 本手册。查看 <a href="{root}glossary/index.html">术语表</a>、<a href="{root}style-guide/index.html">翻译与排版风格指南</a> 或 <a href="{root}sources.yml">手册源信息</a>。</p>
</section>
<div class="prev-next">
  <a class="prev" href="{root}index.html"><span class="dir">← 返回</span>首页</a>
  <a class="next" href="{root}glossary/index.html"><span class="dir">项目文档 →</span>术语表</a>
</div>
"""
    breadcrumbs = [("首页", root + "index.html"), (title, None)]
    page = document_page(
        title=title,
        description=description,
        body_html=body_html,
        toc_entries=toc_entries,
        root=root,
        guides=guides,
        page_class="page-doc",
        active_doc=doc_id,
        breadcrumbs=breadcrumbs,
        doc_header_html=header,
        footer_html=footer,
    )
    search_docs = chunk_search_docs(soup, guide_title=title, site_url=out_rel.as_posix(), guide_field=title)
    return out_rel, page, search_docs


def build_search_page(guides: list[dict[str, Any]]) -> str:
    root = ""
    sidebar = build_sidebar(guides, root)
    body = """
<div class="search-page">
  <header class="search-hero">
    <p class="eyebrow">全站搜索</p>
    <h1>搜索手册</h1>
    <p>支持中文标题、正文关键词与英文 API 名称。例如：<code>Wait For</code>、<code>B4XPages</code>、<code>数据库</code>、<code>Process_Globals</code>。</p>
  </header>
  <form class="search-page-form" id="search-page-form" role="search">
    <input type="search" id="search-page-input" name="q" placeholder="输入关键词…" aria-label="搜索关键词" autocomplete="off" autofocus>
    <button type="submit">搜索</button>
  </form>
  <p class="search-summary" id="search-summary" aria-live="polite"></p>
  <div class="search-results" id="search-results">
    <div class="search-empty">输入关键词开始搜索。</div>
  </div>
</div>
"""
    return f"""<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>搜索 · B4X 手册简体中文</title>
  <meta name="description" content="搜索 B4X 手册简体中文版">
  <link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
  <link rel="stylesheet" href="assets/css/style.css">
</head>
<body class="page-search" data-root="" data-index="search-index.json">
{header_html("", has_sidebar=True)}
<div class="sidebar-backdrop"></div>
<div class="layout">
  {sidebar}
  <main class="main" id="main">
    <div class="content-wrap">
      <nav class="breadcrumbs" aria-label="面包屑导航"><a href="index.html">首页</a><span class="sep">/</span><span aria-current="page">搜索</span></nav>
      {body}
    </div>
  </main>
</div>
<script src="assets/js/site.js" defer></script>
</body>
</html>
"""


def copy_assets(guides: list[dict[str, Any]]) -> None:
    assets_src = DOCS / "assets"
    if assets_src.exists():
        shutil.copytree(assets_src, SITE / "assets", dirs_exist_ok=True)
    for name in ("LICENSE",):
        src = ROOT / name
        if src.exists():
            shutil.copy2(src, SITE / name)
    if SOURCES.exists():
        shutil.copy2(SOURCES, SITE / "sources.yml")
    for guide in guides:
        if guide.get("status") != "published" or not guide.get("path"):
            continue
        src_md = DOCS / guide["path"]
        images_src = src_md.parent / "images"
        if images_src.exists():
            out_dir = SITE / src_md.relative_to(DOCS).parent
            shutil.copytree(images_src, out_dir / "images", dirs_exist_ok=True)


def main() -> None:
    data = load_sources()
    guides = data["guides"]
    published = [g for g in guides if g.get("status") == "published" and g.get("path")]
    md = make_markdown()

    if SITE.exists():
        shutil.rmtree(SITE)
    SITE.mkdir(parents=True)
    copy_assets(guides)

    search_docs: list[dict[str, Any]] = []
    pages: list[str] = []

    # Landing page.
    landing_html, _landing_docs = landing_page(md, data, guides)
    (SITE / "index.html").write_text(landing_html, encoding="utf-8")
    pages.append("index.html")

    # Published guides.
    for guide in published:
        out_rel, page, docs = build_guide_page(md, guide, guides, published)
        out_path = SITE / out_rel
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(page, encoding="utf-8")
        search_docs.extend(docs)
        pages.append(out_rel.as_posix())

    # Shared project docs.
    doc_pages = [
        (Path("glossary.md"), Path("glossary/index.html"), "glossary", "术语表",
         "12 本 B4X 手册统一使用的中英文术语与界面标签对照。"),
        (Path("style-guide.md"), Path("style-guide/index.html"), "style-guide", "翻译与排版风格指南",
         "翻译范围、代码与界面标签格式、图片与表格处理、质量检查。"),
    ]
    for src_rel, out_rel, doc_id, title, desc in doc_pages:
        if not (DOCS / src_rel).exists():
            continue
        out_rel, page, docs = build_doc_page(
            md, src_rel=src_rel, out_rel=out_rel, doc_id=doc_id,
            title=title, description=desc, guides=guides,
        )
        out_path = SITE / out_rel
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(page, encoding="utf-8")
        search_docs.extend(docs)
        pages.append(out_rel.as_posix())

    # Search page + index.
    (SITE / "search.html").write_text(build_search_page(guides), encoding="utf-8")
    pages.append("search.html")
    index_payload = {
        "generated_by": "scripts/build_site.py",
        "language": "zh-CN",
        "docs": search_docs,
    }
    (SITE / "search-index.json").write_text(
        json.dumps(index_payload, ensure_ascii=False, separators=(",", ":")),
        encoding="utf-8",
    )

    (SITE / ".nojekyll").write_text("", encoding="utf-8")
    total_pages = sum(int(g.get("pages", 0)) for g in guides)
    published_pages = sum(int(g.get("pages", 0)) for g in published)
    print(f"Built {len(pages)} HTML pages into {SITE}")
    print(f"  published guides: {len(published)}/{len(guides)} ({published_pages}/{total_pages} pages)")
    print(f"  search entries: {len(search_docs)}")
    for page in pages:
        print(f"  - {page}")


if __name__ == "__main__":
    main()
