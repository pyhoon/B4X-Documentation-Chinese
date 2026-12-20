#!/usr/bin/env python3
"""Quality checks for the Simplified Chinese B4X guide translations.

Checks metadata, Markdown structure, code fences, images, residual English
prose, and the presence of required project files.  Exits non-zero when an
error is found; warnings are printed but do not fail the check.
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
from typing import Any

import yaml

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
SOURCES = DOCS / "sources.yml"

REQUIRED_GUIDE_FIELDS = [
    "slug", "order", "phase", "title_zh", "title_en", "description_zh",
    "pages", "edition", "updated", "source_url", "status",
]
VALID_STATUSES = {"published", "in-progress", "review", "planned", "pilot"}
URL_RE = re.compile(r"https?://\S+")
MD_IMAGE_RE = re.compile(r"!\[([^\]]*)\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
MD_LINK_RE = re.compile(r"(?<!!)\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")


def parse_front_matter(text: str) -> tuple[dict[str, Any], str]:
    if text.startswith("---\n"):
        end = text.find("\n---", 4)
        if end != -1:
            meta = yaml.safe_load(text[4:end]) or {}
            return meta, text[end + 4:].lstrip("\n")
    return {}, text


def strip_code(md: str) -> str:
    """Replace fenced code blocks with blank lines for prose checks."""
    lines = md.splitlines()
    out: list[str] = []
    in_fence = False
    fence_char = ""
    for line in lines:
        stripped = line.lstrip()
        if not in_fence and re.match(r"^(`{3,}|~{3,})", stripped):
            in_fence = True
            fence_char = stripped[0]
            out.append("")
            continue
        if in_fence:
            if stripped.startswith(fence_char * 3) and stripped.strip(fence_char).strip() == "":
                in_fence = False
            out.append("")
            continue
        out.append(line)
    return "\n".join(out)


def cjk_ratio(text: str) -> float:
    chars = [c for c in text if not c.isspace()]
    if not chars:
        return 0.0
    return sum(1 for c in chars if "\u4e00" <= c <= "\u9fff") / len(chars)


def is_probably_untranslated(line: str) -> bool:
    text = line.strip()
    if not text or text.startswith(("#", ">", "<", "|", "!", "-", "*", "```")):
        return False
    if text.startswith(("http://", "https://")):
        return False
    # Platform rows, diagram labels and Windows paths are not prose.
    if "|" in text or "\\" in text:
        return False
    if len(URL_RE.sub("", text)) < 40:
        return False
    latin = sum(1 for c in text if ("a" <= c.lower() <= "z"))
    if latin < 25:
        return False
    if cjk_ratio(text) > 0.04:
        return False
    # Ignore obvious code / syntax examples and English-only source labels.
    if re.search(r"[=(){};]|^\s*(Sub|Private|Public|Dim|For|If|End|Select|Case)\b", text):
        return False
    return True


def check_sources(data: dict[str, Any], errors: list[str], warnings: list[str]) -> list[dict[str, Any]]:
    guides = data.get("guides") or []
    if len(guides) != 12:
        errors.append(f"sources.yml: expected 12 guides, found {len(guides)}")
    slugs = set()
    orders = []
    for i, g in enumerate(guides, 1):
        missing = [f for f in REQUIRED_GUIDE_FIELDS if f not in g]
        if missing:
            errors.append(f"sources.yml: guide #{i} missing fields: {', '.join(missing)}")
            continue
        slug = g["slug"]
        if slug in slugs:
            errors.append(f"sources.yml: duplicate slug {slug}")
        slugs.add(slug)
        orders.append(g["order"])
        if g["status"] not in VALID_STATUSES:
            errors.append(f"sources.yml: {slug}: invalid status {g['status']}")
        if not isinstance(g.get("pages"), int) or g["pages"] <= 0:
            errors.append(f"sources.yml: {slug}: pages must be a positive integer")
        if g["phase"] not in (0, 1, 2, 3):
            errors.append(f"sources.yml: {slug}: phase must be 0-3")
        if not str(g.get("source_url", "")).startswith("https://www.b4x.com/"):
            warnings.append(f"sources.yml: {slug}: unexpected source_url")
    if sorted(orders) != list(range(1, 13)):
        errors.append(f"sources.yml: order values should be 1..12, found {sorted(orders)}")
    return guides


def check_published_guide(guide: dict[str, Any], errors: list[str], warnings: list[str]) -> dict[str, Any]:
    slug = guide["slug"]
    path = DOCS / guide["path"]
    stats: dict[str, Any] = {"slug": slug}
    if not path.exists():
        errors.append(f"{slug}: published guide file missing: {path.relative_to(ROOT)}")
        return stats
    text = path.read_text(encoding="utf-8")
    meta, body = parse_front_matter(text)
    stats["chars"] = len(body)
    if not meta:
        errors.append(f"{slug}: missing YAML front matter")
    else:
        for key, expected in (
            ("title", guide["title_zh"]),
            ("source_title", guide["title_en"]),
            ("source_edition", guide["edition"]),
            ("source_url", guide["source_url"]),
        ):
            if str(meta.get(key, "")) != str(expected):
                errors.append(f"{slug}: front matter {key}={meta.get(key)!r}, expected {expected!r}")

    # Heading checks.
    headings = re.findall(r"^(#{1,6})\s+(.+?)\s*$", body, flags=re.M)
    h2 = [t for level, t in headings if len(level) == 2]
    stats["h2"] = len(h2)
    stats["headings"] = len(headings)
    if not h2:
        errors.append(f"{slug}: no level-2 headings found")
    empty = [t for _, t in headings if not t.strip("# ").strip()]
    if empty:
        errors.append(f"{slug}: {len(empty)} empty heading(s)")
    if any(re.search(r"仅限B4[ABJR]|仅限KeyPress", t) for _, t in headings):
        warnings.append(f"{slug}: heading platform qualifier spacing should be normalized")

    # Code fences.
    fences = re.findall(r"^(`{3,}|~{3,})(.*)$", body, flags=re.M)
    if len(fences) % 2 != 0:
        errors.append(f"{slug}: unbalanced fenced code blocks ({len(fences)} fence lines)")
    code_blocks = len(re.findall(r"^```b4x\s*$", body, flags=re.M))
    stats["code_blocks"] = code_blocks
    if code_blocks == 0:
        warnings.append(f"{slug}: no b4x code blocks found")

    # Images.
    images = MD_IMAGE_RE.findall(body)
    stats["images"] = len(images)
    missing_images = []
    empty_alt = 0
    for alt, target in images:
        if not alt.strip():
            empty_alt += 1
        if target.startswith(("http://", "https://", "data:")):
            continue
        if not (path.parent / target).exists():
            missing_images.append(target)
    if missing_images:
        errors.append(f"{slug}: missing image file(s): {', '.join(sorted(set(missing_images))[:8])}")
    if empty_alt:
        warnings.append(f"{slug}: {empty_alt} image(s) have empty alt text")

    # Markdown local links (excluding images).
    stripped = strip_code(body)
    missing_links = []
    for target in MD_LINK_RE.findall(stripped):
        if target.startswith(("#", "http://", "https://", "mailto:")):
            continue
        clean = target.split("#", 1)[0]
        if not clean:
            continue
        if not (path.parent / clean).exists():
            missing_links.append(target)
    if missing_links:
        warnings.append(f"{slug}: unresolved Markdown link(s): {', '.join(sorted(set(missing_links))[:6])}")

    # Residual English prose outside code blocks.
    english = []
    in_table = False
    for line in stripped.splitlines():
        if "<table" in line or "<div class=\"table-wrap\">" in line:
            in_table = True
        if "</table>" in line:
            in_table = False
            continue
        if in_table:
            continue
        if is_probably_untranslated(line):
            english.append(line.strip())
    stats["english_candidates"] = len(english)
    if english:
        warnings.append(
            f"{slug}: {len(english)} English-looking paragraph(s); first: {english[0][:90]}…"
        )

    # Guide-specific coverage for the pilot.
    if slug == "b4x-language":
        expected_titles = [
            "B4X 平台", "变量与对象", "程序流程", "B4X 语言", "查找对象方法",
            "代码片段", "代码异味", "Erel 建议避免的功能", "提示",
        ]
        for idx, expected in enumerate(expected_titles, 1):
            if not any(re.match(rf"^{idx}\s+", t) and expected in t for t in h2):
                errors.append(f"{slug}: missing expected chapter heading {idx} ({expected})")
        if stats.get("images", 0) < 60:
            errors.append(f"{slug}: expected at least 60 images, found {stats.get('images', 0)}")
        if stats.get("code_blocks", 0) < 200:
            errors.append(f"{slug}: expected at least 200 code blocks, found {stats.get('code_blocks', 0)}")

    return stats


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--strict", action="store_true", help="treat warnings as errors")
    args = ap.parse_args()
    errors: list[str] = []
    warnings: list[str] = []

    if not SOURCES.exists():
        print("ERROR: docs/sources.yml is missing", file=sys.stderr)
        return 1
    data = yaml.safe_load(SOURCES.read_text(encoding="utf-8")) or {}

    # Project files that must be preserved.
    for rel in ("B4X语言V2.5_简体.docx", "B4X语言V2.5_简体.pdf", "README.md", "LICENSE"):
        if not (ROOT / rel).exists():
            errors.append(f"required root file missing: {rel}")
    for rel in ("docs/index.md", "docs/glossary.md", "docs/style-guide.md", "docs/sources.yml",
                "docs/assets/css/style.css", "docs/assets/js/site.js", "scripts/build_site.py"):
        if not (ROOT / rel).exists():
            errors.append(f"required project file missing: {rel}")

    guides = check_sources(data, errors, warnings)
    stats: list[dict[str, Any]] = []
    for guide in guides:
        if guide.get("status") == "published" and guide.get("path"):
            stats.append(check_published_guide(guide, errors, warnings))

    # Built site sanity.
    site = ROOT / "site"
    if (site / "index.html").exists():
        for rel in ("index.html", "search.html", "search-index.json", "assets/css/style.css",
                    "assets/js/site.js", "glossary/index.html", "style-guide/index.html"):
            if not (site / rel).exists():
                errors.append(f"built site missing: site/{rel}")
    else:
        warnings.append("site/ has not been built yet; run scripts/build_site.py")

    print("Translation check")
    print(f"  guides: {len(guides)} (published: {sum(1 for g in guides if g.get('status') == 'published')})")
    for st in stats:
        print(
            f"  - {st['slug']}: {st.get('h2', 0)} chapters, {st.get('headings', 0)} headings, "
            f"{st.get('code_blocks', 0)} code blocks, {st.get('images', 0)} images, "
            f"{st.get('english_candidates', 0)} English candidates"
        )
    print(f"  warnings: {len(warnings)}, errors: {len(errors)}")
    for w in warnings:
        print(f"  WARN  {w}")
    for e in errors:
        print(f"  ERROR {e}", file=sys.stderr)
    if errors or (args.strict and warnings):
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
