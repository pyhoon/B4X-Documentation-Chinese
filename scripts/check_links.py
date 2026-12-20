#!/usr/bin/env python3
"""Check local links, anchors, images and search-index URLs in the built site."""
from __future__ import annotations

import json
import re
import sys
import urllib.parse
from pathlib import Path

from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
SITE = ROOT / "site"

SKIP_PREFIXES = ("http://", "https://", "mailto:", "tel:", "javascript:", "data:")


def is_external(value: str) -> bool:
    return not value or value.startswith(SKIP_PREFIXES)


def target_for(base_file: Path, href: str) -> tuple[Path, str]:
    base, _, frag = href.partition("#")
    base = urllib.parse.unquote(base.split("?", 1)[0])
    frag = urllib.parse.unquote(frag)
    if not base:
        return base_file, frag
    target = (base_file.parent / base).resolve()
    if target.is_dir():
        target = target / "index.html"
    return target, frag


def check_site() -> tuple[int, int, list[str]]:
    broken: list[str] = []
    checked = 0
    if not SITE.exists():
        return 0, 0, ["site/ does not exist; run scripts/build_site.py"]
    html_files = sorted(SITE.rglob("*.html"))
    ids_cache: dict[Path, set[str]] = {}

    def ids_of(path: Path) -> set[str]:
        if path not in ids_cache:
            soup = BeautifulSoup(path.read_text(encoding="utf-8"), "html.parser")
            ids_cache[path] = {tag.get("id") for tag in soup.find_all(id=True)}
        return ids_cache[path]

    for html_file in html_files:
        soup = BeautifulSoup(html_file.read_text(encoding="utf-8"), "html.parser")
        rel = html_file.relative_to(SITE)
        for tag in soup.find_all(["a", "link", "script", "img"]):
            attr = "href" if tag.name in ("a", "link") else "src"
            value = tag.get(attr)
            if not value or is_external(value):
                continue
            checked += 1
            target, frag = target_for(html_file, value)
            if not target.exists():
                broken.append(f"{rel}: missing {attr} target {value!r} -> {target}")
                continue
            if frag and target.suffix == ".html":
                if frag not in ids_of(target):
                    broken.append(f"{rel}: missing anchor #{frag} in {target.relative_to(SITE)}")

    # Search index URLs and anchors.
    index_path = SITE / "search-index.json"
    if index_path.exists():
        try:
            data = json.loads(index_path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            broken.append(f"search-index.json: invalid JSON: {exc}")
            data = {}
        for doc in data.get("docs", []):
            url = doc.get("url", "")
            if not url:
                broken.append(f"search-index.json: entry without url ({doc.get('section')})")
                continue
            checked += 1
            target, frag = target_for(SITE / "search.html", url)
            if not target.exists():
                broken.append(f"search-index.json: missing target {url!r}")
                continue
            if frag and target.suffix == ".html" and frag not in ids_of(target):
                broken.append(f"search-index.json: missing anchor #{frag} in {url!r}")
    else:
        broken.append("site/search-index.json is missing")
    return len(html_files), checked, broken


def check_markdown() -> tuple[int, list[str]]:
    broken: list[str] = []
    checked = 0
    md_files = sorted(DOCS.rglob("*.md"))
    readme = ROOT / "README.md"
    if readme.exists():
        md_files.insert(0, readme)
    for md_file in md_files:
        text = md_file.read_text(encoding="utf-8")
        # Strip fenced code blocks before looking for links.
        lines = []
        in_fence = False
        for line in text.splitlines():
            if line.lstrip().startswith("```"):
                in_fence = not in_fence
                continue
            if not in_fence:
                lines.append(line)
        clean = "\n".join(lines)
        # Inline code examples (e.g. in the style guide) are not real links.
        clean = re.sub(r"(`+)[^`\n]*?\1", "", clean)
        links = re.findall(r"(?<!!)\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)", clean)
        images = re.findall(r"!\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)", clean)
        for value in links + images:
            if value.startswith(("#",) + SKIP_PREFIXES):
                continue
            checked += 1
            base = value.split("#", 1)[0].split("?", 1)[0]
            if not base:
                continue
            target = (md_file.parent / urllib.parse.unquote(base)).resolve()
            if not target.exists():
                broken.append(f"{md_file.relative_to(ROOT)}: missing local target {value!r}")
    return checked, broken


def main() -> int:
    html_count, html_links, html_broken = check_site()
    md_links, md_broken = check_markdown()
    broken = html_broken + md_broken
    print("Link check")
    print(f"  HTML files: {html_count}")
    print(f"  HTML local links/images checked: {html_links}")
    print(f"  Markdown local links/images checked: {md_links}")
    print(f"  broken: {len(broken)}")
    for item in broken:
        print(f"  ERROR {item}", file=sys.stderr)
    return 1 if broken else 0


if __name__ == "__main__":
    raise SystemExit(main())
