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
    "help-tools": "Booklets/HelpTools/B4XHelpToolsV2_5.pdf",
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
    fontspecs = {}
    for fm in re.finditer(
        r'<fontspec id="(\d+)" size="([^"]+)" family="([^"]+)"', xml
    ):
        fontspecs[fm.group(1)] = (float(fm.group(2)), fm.group(3))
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
            attrs, raw = tm.group(1), tm.group(2)
            top = re.search(r'top="(-?\d+)"', attrs)
            if not top:
                continue
            font = re.search(r'font="(\d+)"', attrs)
            size, family = fontspecs.get(font.group(1), (None, "")) if font else (None, "")
            bold = "<b>" in raw or "<b " in raw
            content = re.sub(r"<[^>]+>", "", raw)
            texts.append({"top": int(top.group(1)), "text": content,
                          "bold": bold, "font_family": family,
                          "font_size": size})
        pages[pno] = {"images": imgs, "texts": texts}
    return pages


def pdf_heading_number(t):
    """Return the section number if this text node is a real PDF heading.

    Real headings use bold Arial (sizes 18-24).  Numbered body text, circuit
    labels and bold captions use Times/Arial 18 non-heading fonts, and the
    running page header sits above top=60.
    """
    if t.get("top", 0) < 60:
        return None
    if not t.get("bold"):
        return None
    if not (t.get("font_family") or "").startswith("Arial"):
        return None
    m = re.match(r"^(\d+(?:\.\d+){0,4})(?=\s|$)", t["text"].strip())
    return m.group(1) if m else None


def build_section_map(pages, initial_active=None):
    """Return dict (page, N) -> PDF section string, and per-page defaults."""
    page_events = {}
    for pno, data in pages.items():
        events = []
        for t in data["texts"]:
            num = pdf_heading_number(t)
            if num:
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
            elif active is not None:
                section_of[(pno, val)] = active
        if active is not None:
            page_default[pno] = active
    return section_of, page_default


def _heading_at_body_parse(body):
    headings = []
    for i, l in enumerate(body):
        m = HEADING_RE.match(l)
        if m:
            num = m.group(2)
            headings.append((i, len(m.group(1)),
                             tuple(int(x) for x in num.split(".")), num))
    return headings


def collapse_blank_lines(lines):
    out = []
    in_code = False
    prev_blank = False
    for line in lines:
        if line.lstrip().startswith("```"):
            in_code = not in_code
            prev_blank = False
            out.append(line)
            continue
        if not in_code and line.strip() == "":
            if prev_blank:
                continue
            prev_blank = True
        else:
            prev_blank = False
        out.append(line)
    return out


def body_heading_at(headings, nlines):
    hidx = {h[0]: h[3] for h in headings}
    out = []
    cur = None
    for i in range(nlines):
        if i in hidx:
            cur = hidx[i]
        out.append(cur)
    return out


def collect_bad_images(body, headings, target_of):
    """Remove only standalone image lines that sit in the wrong section.

    Inline images (icons in sentences/bullets, multi-image logo rows) are part
    of the running text and are always preserved verbatim.  A line containing
    a single standalone image is kept when it is already in the target section
    and removed otherwise so it can be re-inserted at the correct place.
    Returns the cleaned body, the set of image names kept in place, and the
    removed images with their old alt text.
    """
    heading_at = body_heading_at(headings, len(body))
    clean = []
    kept = set()
    removed = {}  # name -> original alt (first removed occurrence)
    in_code = False
    for i, line in enumerate(body):
        if line.lstrip().startswith("```"):
            in_code = not in_code
            clean.append(line)
            continue
        if in_code:
            clean.append(line)
            continue
        matches = [m for m in IMG_RE.finditer(line)
                   if IMG_FILE_RE.search(Path(m.group(2)).name)]
        if not matches:
            clean.append(line)
            continue
        standalone = (len(matches) == 1 and
                      IMG_RE.sub("", line).strip() == "")
        if not standalone:
            # Inline image(s): keep the whole line untouched.
            for m in matches:
                kept.add(Path(m.group(2)).name)
            clean.append(line)
            continue
        m = matches[0]
        name = Path(m.group(2)).name
        cur = heading_at[i]
        tgt = target_of.get(name)
        if tgt and cur != tgt:
            removed.setdefault(name, m.group(1))
            continue
        kept.add(name)
        clean.append(line)
    return collapse_blank_lines(clean), kept, removed


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("slug", choices=sorted(GUIDES))
    ap.add_argument("--all", action="store_true",
                    help="reposition all images, not only those in the appendix")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--verbose", action="store_true")
    args = ap.parse_args()

    root = Path(".").resolve()
    pdf = root / GUIDES[args.slug]
    md_path = root / "docs/zh-CN" / args.slug / "index.md"
    img_dir = md_path.parent / "images"

    lines, orig_body, appendix_idx, orig_headings = parse_markdown(md_path)
    if appendix_idx is None and not args.all:
        print(f"[{args.slug}] no appendix found; skipping")
        return
    appendix_lines = lines[appendix_idx:] if appendix_idx is not None else []
    alt_map = parse_appendix_images(appendix_lines)

    # image names referenced in the body (and their original alt texts)
    body_alt = {}
    body_names = []
    in_code = False
    for line in orig_body:
        if line.lstrip().startswith("```"):
            in_code = not in_code
            continue
        if in_code:
            continue
        for m in IMG_RE.finditer(line):
            name = Path(m.group(2)).name
            if IMG_FILE_RE.search(name) and name not in body_alt:
                body_alt[name] = m.group(1)
                body_names.append(name)

    if args.all:
        target_names = list(dict.fromkeys(list(alt_map.keys()) + body_names))
    else:
        target_names = list(alt_map.keys())

    headings = orig_headings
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
    mode = "all" if args.all else "appendix"
    print(f"[{args.slug}] mode={mode}, appendix={'line ' + str(appendix_idx + 1) if appendix_idx is not None else 'none'}, "
          f"refs={len(target_names)}, pages={len(pages_needed)}")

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
        section_of, page_default = build_section_map(pages, initial_active=initial_active)

    # assign each image a section
    # filename -> (page, top, section)
    placed = {}
    no_section = []
    for name in target_names:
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
                        "section": sec, "alt": alt_map.get(name)}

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

    target_section = {}
    for name, info in placed.items():
        target_section[name] = resolve(info["section"])

    kept_names = set()
    removed_alt = {}
    if args.all:
        target_of = {n: t for n, t in target_section.items() if t}
        body, kept_names, removed_alt = collect_bad_images(
            orig_body, orig_headings, target_of
        )
        headings = _heading_at_body_parse(body)
        md_by_num = {}
        for h in headings:
            md_by_num.setdefault(h[3], h)
    else:
        body = orig_body

    # group images by target heading number (skip images already in place)
    groups = {}
    unresolved = []
    for name, info in placed.items():
        if args.all and name in kept_names:
            continue
        tgt = target_section.get(name)
        if tgt is None:
            unresolved.append(name)
            continue
        groups.setdefault(tgt, []).append((info["page"], info["top"], name))
    for tgt in groups:
        groups[tgt].sort(key=lambda x: (x[0], x[1]))

    def alt_for(name, page, tgt):
        if not args.all:
            return alt_map.get(name) or f"第 {page} 页截图"
        if name in alt_map and alt_map[name]:
            return alt_map[name]
        a = removed_alt.get(name) or body_alt.get(name)
        if a:
            return a
        return f"第 {page} 页截图"

    print(f"  placed={len(placed)}, groups={len(groups)}, no_section={len(no_section)}, unresolved={len(unresolved)}")

    if args.verbose:
        for tgt in sorted(groups):
            print(f"    section {tgt}: {len(groups[tgt])} imgs")

    if args.dry_run:
        print("  DRY RUN - not writing")
        return

    # Build insertion map: heading line idx -> list of image md lines.
    # A section ends at the next heading that is not a numeric descendant
    # (handles duplicate/mis-nested headings in the condensed Markdown).
    sorted_headings = sorted(headings, key=lambda h: h[0])

    def section_end(heading):
        line_idx, _, _, num = heading
        for hh in sorted_headings:
            if hh[0] <= line_idx:
                continue
            if not hh[3].startswith(num + "."):
                return hh[0]
        return len(body)

    insert_at = {}  # end line idx -> list of lines
    for tgt, items in groups.items():
        h = md_by_num[tgt]
        end = section_end(h)
        # Prefer placing images at the end of the section's own text, before
        # its first numbered subheading (PDF images occur before the next
        # heading in the original).
        insert_idx = end
        for hh in sorted_headings:
            if h[0] < hh[0] < end and hh[3].startswith(tgt + "."):
                insert_idx = hh[0]
                break
        block = []
        for page, top, name in items:
            alt_text = alt_for(name, page, tgt)
            block.append(f"![{alt_text}](images/{name})")
            block.append("")
        insert_at.setdefault(insert_idx, []).extend(block)

    # leftover: no_section/unresolved -> append to last body section (before appendix)
    if args.all:
        placed_names = {name for items in groups.values() for _, _, name in items}
        leftovers = [n for n in target_names
                     if n not in kept_names and n not in placed_names]
    else:
        leftovers = [n for n in target_names if n not in placed or n in unresolved]
        # exclude those already referenced inline in body (legacy non-all mode)
        body_text = "\n".join(body)
        leftovers = [n for n in leftovers if f"images/{n}" not in body_text]
    if leftovers:
        last_end = len(body)
        block = ["", "<!-- 未能定位的截图 -->"]
        for name in leftovers:
            alt_text = alt_map.get(name) or removed_alt.get(name) or body_alt.get(name, "原文截图")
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
