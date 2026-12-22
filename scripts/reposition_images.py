#!/usr/bin/env python3
"""Move appendix page-screenshots inline to the section they belong to.

Strategy:
  * PDF page text (pdftohtml -xml) gives the vertical position (top) of every
    section heading and every figure on a page.
  * pdfimages gives the raw embedded images in stream order; we hash their
    pixels to match the already-extracted `images/img-<page>-<seq>.png` files.
  * Each figure is assigned to the nearest preceding section heading (carrying
    the "active section" across page boundaries).
  * Images are inserted at the end of the matching Markdown section; the page
    appendix is removed.
"""
from __future__ import annotations

import argparse
import hashlib
import re
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image

GUIDES = {
    "b4r-example-projects": "Booklets/B4R/B4RExampleProjectsV2_5.pdf",
    "b4x-custom-views": "Booklets/CustomViews/B4XCustomViewsV2_5.pdf",
    "b4x-graphics": "Booklets/Graphics/B4XGraphicsV2_5.pdf",
    "b4x-ide": "Booklets/IDE/B4XIDEV2_6.pdf",
    "b4x-visual-designer": "Booklets/VisualDesigner/B4XVisualDesignerV2_5.pdf",
    "b4xpages": "Booklets/B4XPagesCrossPlatformProjects/B4XPagesCrossPlatformProjectsV2_5.pdf",
    "getting-started": "Booklets/GettingStarted/B4XGettingStartedV2_5.pdf",
    "sqlite-database": "Booklets/SQLiteDatabase/B4XSQLiteDatabaseV2_5.pdf",
    "xui": "Booklets/XUI/B4XXUIV2_5.pdf",
    "javaobject-nativeobject": "Booklets/JavaObjectNativeObject/B4XJavaObject_NativeObjectV2_5.pdf",
}

APPENDIX_RE = re.compile(
    r"^#{2,4}\s*.*(原文截图|原文补充截图|按页补充|截图（按页|截图\(按页)"
)
HEADING_RE = re.compile(r"^(#{2,6})\s+(\d+(?:\.\d+){0,4})\b")
IMG_RE = re.compile(r"!\[([^\]]*)\]\(([^)]+)\)")
IMG_FILE_RE = re.compile(r"img-(\d+)-(\d+)\.(?:png|jpe?g|gif)", re.I)


def run(cmd, **kw):
    return subprocess.run(cmd, capture_output=True, text=True, **kw)


def pixhash(path: str) -> str:
    im = Image.open(path).convert("RGB")
    return hashlib.md5(im.tobytes()).hexdigest()


def parse_markdown(md_path: Path):
    lines = md_path.read_text(encoding="utf-8").split("\n")
    appendix_idx = None
    for i, l in enumerate(lines):
        if APPENDIX_RE.match(l):
            appendix_idx = i
            break
    body = lines if appendix_idx is None else lines[:appendix_idx]

    headings = []  # (line_idx, level, number_tuple, number_str)
    for i, l in enumerate(body):
        m = HEADING_RE.match(l)
        if m:
            num = m.group(2)
            headings.append((i, len(m.group(1)), tuple(int(x) for x in num.split(".")), num))
    return lines, body, appendix_idx, headings


def parse_appendix_images(appendix_lines):
    """filename -> original alt text"""
    alt = {}
    for l in appendix_lines:
        m = IMG_RE.search(l)
        if not m:
            continue
        alt_text, src = m.group(1), m.group(2)
        fm = IMG_FILE_RE.search(src)
        if fm:
            alt[Path(src).name] = alt_text
    return alt


def pdfimages_list(pdf: Path):
    out = run(["pdfimages", "-list", str(pdf)]).stdout
    rows = []
    for line in out.splitlines():
        parts = line.split()
        if len(parts) < 4 or not parts[0].isdigit():
            continue
        # page num type width height ...
        rows.append({"page": int(parts[0]), "num": int(parts[1]), "type": parts[2],
                     "w": int(parts[3]), "h": int(parts[4])})
    return rows


def pdftohtml_xml(pdf: Path, workdir: Path):
    prefix = workdir / "doc"
    run(["pdftohtml", "-xml", "-hidden", "-q", str(pdf), str(prefix)])
    xml = (workdir / "doc.xml").read_text(encoding="utf-8", errors="replace")
    pages = {}
    for m in re.finditer(r'<page number="(\d+)"[^>]*>(.*?)</page>', xml, re.S):
        pno = int(m.group(1))
        body = m.group(2)
        imgs = []
        for im in re.finditer(r'<image\b([^>]*)>', body):
            attrs = im.group(1)
            top = re.search(r'top="(-?\d+)"', attrs)
            left = re.search(r'left="(-?\d+)"', attrs)
            src = re.search(r'src="([^"]+)"', attrs)
            if not (top and src):
                continue
            n = re.search(r'_(\d+)\.(?:png|jpg|jpeg)$', src.group(1))
            imgs.append({"top": int(top.group(1)),
                         "left": int(left.group(1)) if left else 0,
                         "n": int(n.group(1)) if n else None})
        texts = []
        for tm in re.finditer(r'<text\b([^>]*)>(.*?)</text>', body, re.S):
            attrs, content = tm.group(1), tm.group(2)
            top = re.search(r'top="(-?\d+)"', attrs)
            if not top:
                continue
            content = re.sub(r"<[^>]+>", "", content)
            texts.append({"top": int(top.group(1)), "text": content})
        pages[pno] = {"images": imgs, "texts": texts}
    return pages


def build_section_map(pages, md_numbers, md_number_set, initial_active=None):
    """Return dict (page, N) -> section_str, plus set of all section strings seen."""
    # collect heading events per page (number must be a markdown heading)
    page_events = {}
    for pno, data in pages.items():
        events = []
        for t in data["texts"]:
            txt = t["text"].strip()
            m = re.match(r"^(\d+(?:\.\d+){0,4})\b", txt)
            if not m:
                continue
            num = m.group(1)
            if num not in md_number_set:
                continue
            # require a dot (subsection) or top-level followed by a space + capital
            rest = txt[m.end():].strip()
            if "." not in num:
                if not rest or not rest[0].isupper():
                    continue
            events.append((t["top"], "h", num))
        for im in data["images"]:
            if im["n"] is not None:
                events.append((im["top"], "i", im["n"]))
        events.sort(key=lambda e: (e[0], 0 if e[1] == "h" else 1))
        page_events[pno] = events

    active = initial_active
    section_of = {}
    page_default = {}
    for pno in sorted(page_events):
        page_default[pno] = active
        for top, kind, val in page_events[pno]:
            if kind == "h":
                active = val
            else:
                if active is not None:
                    section_of[(pno, val)] = active
        if active is not None:
            page_default[pno] = active
    return section_of, page_default


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("slug", choices=sorted(GUIDES))
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--verbose", action="store_true")
    args = ap.parse_args()

    root = Path(".").resolve()
    pdf = root / GUIDES[args.slug]
    md_path = root / "docs/zh-CN" / args.slug / "index.md"
    img_dir = md_path.parent / "images"

    lines, body, appendix_idx, headings = parse_markdown(md_path)
    if appendix_idx is None:
        print(f"[{args.slug}] no appendix found; skipping")
        return
    appendix_lines = lines[appendix_idx:]
    alt_map = parse_appendix_images(appendix_lines)

    md_number_set = {h[3] for h in headings}
    md_by_num = {}
    for h in headings:
        md_by_num.setdefault(h[3], h)  # first occurrence

    # my files
    my_files = {}
    for p in img_dir.glob("img-*-*.png"):
        m = IMG_FILE_RE.search(p.name)
        if m:
            my_files[p.name] = (int(m.group(1)), int(m.group(2)), p)

    pages_needed = sorted({v[0] for v in my_files.values()})
    print(f"[{args.slug}] appendix at line {appendix_idx+1}, appendix imgs={len(alt_map)}, pages={len(pages_needed)}")

    with tempfile.TemporaryDirectory(dir="/tmp/opencode") as td:
        td = Path(td)
        print("  running pdftohtml ...")
        pages = pdftohtml_xml(pdf, td)
        print("  running pdfimages -list ...")
        rows = pdfimages_list(pdf)

        # hash pdfimages extraction per page -> hash -> list of N (stream order)
        hash_to_pos = {}  # (page, hash) -> list of N
        for pno in pages_needed:
            page_rows = [r for r in rows if r["page"] == pno]
            if not page_rows:
                continue
            out_prefix = td / f"p{pno}"
            run(["pdfimages", "-f", str(pno), "-l", str(pno), str(pdf), str(out_prefix)])
            files = sorted(td.glob(f"p{pno}-*"))
            img_counter = 0
            for i, r in enumerate(page_rows):
                if i >= len(files):
                    break
                if r["type"] == "image":
                    img_counter += 1
                    try:
                        h = pixhash(str(files[i]))
                    except Exception:
                        continue
                    hash_to_pos.setdefault((pno, h), []).append(img_counter)

        # map my files -> (page,N), matching only within the file's own page
        pos_of_file = {}
        unmatched = []
        used = set()
        for name in sorted(my_files, key=lambda n: (my_files[n][1])):
            page, seq, path = my_files[name]
            if page not in pages_needed:
                continue
            try:
                h = pixhash(str(path))
            except Exception:
                unmatched.append(name)
                continue
            cands = [n for n in hash_to_pos.get((page, h), []) if (page, n) not in used]
            if cands:
                pos_of_file[name] = (page, cands[0])
                used.add((page, cands[0]))
            else:
                unmatched.append(name)
        if unmatched:
            print(f"  WARN unmatched by hash: {len(unmatched)} (e.g. {unmatched[:5]})")

        # positions from pdftohtml
        pos_lookup = {}
        for pno, data in pages.items():
            for im in data["images"]:
                if im["n"] is not None:
                    pos_lookup[(pno, im["n"])] = im["top"]

        initial_active = headings[0][3] if headings else None
        section_of, page_default = build_section_map(pages, None, md_number_set, initial_active=initial_active)

    # assign each appendix image a section
    # filename -> (page, top, section)
    placed = {}
    no_section = []
    for name in alt_map:
        if name not in my_files:
            continue
        page, seq, path = my_files[name]
        top = None
        sec = None
        if name in pos_of_file:
            page, n = pos_of_file[name]
            top = pos_lookup.get((page, n))
            sec = section_of.get((page, n))
        if sec is None:
            sec = page_default.get(page) or initial_active
        if sec is None:
            no_section.append(name)
            continue
        placed[name] = {"page": page, "top": top if top is not None else 0,
                        "section": sec, "alt": alt_map[name]}

    # resolve target heading for each section (with fallback)
    def resolve(num):
        if num in md_by_num:
            return num
        parts = num.split(".")
        while len(parts) > 1:
            parts = parts[:-1]
            cand = ".".join(parts)
            if cand in md_by_num:
                return cand
        # numeric-nearest lower
        target = tuple(int(x) for x in num.split("."))
        best = None
        for h in headings:
            if h[2] < target:
                if best is None or h[2] > best[2]:
                    best = h
        return best[3] if best else None

    # group images by target heading number
    groups = {}
    unresolved = []
    for name, info in placed.items():
        tgt = resolve(info["section"])
        if tgt is None:
            unresolved.append(name)
            continue
        groups.setdefault(tgt, []).append((info["page"], info["top"], name, info["alt"]))
    for tgt in groups:
        groups[tgt].sort(key=lambda x: (x[0], x[1]))

    print(f"  placed={len(placed)}, groups={len(groups)}, no_section={len(no_section)}, unresolved={len(unresolved)}")

    if args.verbose:
        for tgt in sorted(groups):
            print(f"    section {tgt}: {len(groups[tgt])} imgs")

    if args.dry_run:
        print("  DRY RUN - not writing")
        return

    # Build insertion map: heading line idx -> list of image md lines
    # section end = line index of next heading (any level) or body end
    heading_line_level = {h[0]: h[1] for h in headings}
    sorted_heading_lines = sorted(heading_line_level)

    def section_end(line_idx, level):
        # end of section = next heading with level <= this heading's level
        for li in sorted_heading_lines:
            if li > line_idx and heading_line_level[li] <= level:
                return li
        return len(body)

    insert_at = {}  # end line idx -> list of lines
    for tgt, items in groups.items():
        h = md_by_num[tgt]
        end = section_end(h[0], h[1])
        block = []
        for page, top, name, alt in items:
            alt_text = alt or f"第 {page} 页截图"
            block.append(f"![{alt_text}](images/{name})")
            block.append("")
        insert_at.setdefault(end, []).extend(block)

    # leftover: no_section/unresolved -> append to last body section (before appendix)
    leftovers = [n for n in alt_map if n not in placed or n in unresolved]
    # exclude those already referenced inline in body
    body_text = "\n".join(body)
    leftovers = [n for n in leftovers if f"images/{n}" not in body_text]
    if leftovers:
        last_end = len(body)
        block = ["", "<!-- 未能定位的截图 -->"]
        for name in leftovers:
            alt_text = alt_map.get(name, "原文截图")
            page = my_files[name][0] if name in my_files else "?"
            block.append(f"![{alt_text}](images/{name})")
            block.append("")
        insert_at.setdefault(last_end, []).extend(block)

    # assemble new body
    out = []
    for i in range(len(body)):
        out.extend(insert_at.get(i, []))
        out.append(body[i])
    # trailing insert at len(body)
    out.extend(insert_at.get(len(body), []))

    # trim trailing blank lines to a tidy single newline
    while out and out[-1].strip() == "":
        out.pop()
    new_md = "\n".join(out) + "\n"
    md_path.write_text(new_md, encoding="utf-8")
    print(f"  WROTE {md_path} ({len(out)} lines), inserted {sum(len(v) for v in insert_at.values())} md lines")


if __name__ == "__main__":
    main()
