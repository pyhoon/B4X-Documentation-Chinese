#!/usr/bin/env python3
"""Extract the Simplified Chinese B4X Language DOCX into Markdown + images.

The DOCX was produced from a translated Word file.  It contains headings,
inline images, native tables (some with coloured cells), and code that is
sometimes styled as "Code" and sometimes only marked by a monospace font.
This script turns that structure into readable Markdown without changing the
translation text.
"""
from __future__ import annotations

import argparse
import html
import io
import json
import re
import shutil
import subprocess
import tempfile
import zipfile
from dataclasses import dataclass, field
from pathlib import Path
from typing import Iterable

from lxml import etree
from PIL import Image, ImageChops

W_NS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
R_NS = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
A_NS = "http://schemas.openxmlformats.org/drawingml/2006/main"
WP_NS = "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing"
V_NS = "urn:schemas-microsoft-com:vml"
NS = {"w": W_NS, "r": R_NS, "a": A_NS, "wp": WP_NS, "v": V_NS}
W = "{%s}" % W_NS

HEADING_LEVELS = {f"Heading{i}": i for i in range(1, 7)}
MONO_FONTS = ("consolas", "courier new", "courier", "monospace", "lucida console")
CODE_KEYWORDS = (
    "Sub ", "End Sub", "Private ", "Public ", "Dim ", "For ", "Next", "If ", "Else",
    "ElseIf", "End If", "Select ", "Case ", "End Select", "Do While", "Do Until",
    "Loop", "Wait For", "Return", "Try", "Catch", "End Try", "Type ", "Declare ",
    "Log(", "LogColor(", "Sleep(", "CallSub", "Continue", "Exit", "ExitApplication",
)
SMALL_ICON_PX = 24


def qn(local: str) -> str:
    return W + local


def attr(el, local: str, default=""):
    if el is None:
        return default
    return el.get(qn(local), default)


def has_on(el) -> bool:
    if el is None:
        return False
    val = el.get(qn("val"))
    return val not in ("0", "false", "off")


def clean_text(s: str) -> str:
    return (s.replace("\u00a0", " ").replace("\u200b", "")
             .replace("\ufeff", "")).strip()


def norm_match(s: str) -> str:
    return re.sub(r"\s+", "", s).replace("，", ",").replace("：", ":").lower()


def escape_md(text: str) -> str:
    """Escape characters that would become Markdown syntax in prose."""
    text = text.replace("\\", "\\\\")
    for ch in ("*", "_", "`", "[", "]", "<", ">"):
        text = text.replace(ch, "\\" + ch)
    return text


def slugify(text: str) -> str:
    s = text.lower()
    s = re.sub(r"[^\w\u4e00-\u9fff-]+", "-", s)
    return s.strip("-") or "section"


def cell_text(tc) -> str:
    paras = []
    for p in tc.xpath("./w:p", namespaces=NS):
        t = "".join(p.xpath(".//w:t/text()", namespaces=NS))
        t = clean_text(t)
        if t:
            paras.append(t)
    return "\n".join(paras)


@dataclass
class Run:
    text: str = ""
    bold: bool = False
    italic: bool = False
    link: str | None = None
    image: str | None = None  # relationship id
    small_icon: bool = False
    media: str | None = None  # resolved media path


@dataclass
class Block:
    kind: str
    text: str = ""
    level: int = 0
    style: str = ""
    list_kind: str | None = None
    list_level: int = 0
    code: str = ""
    html: str = ""
    runs: list[Run] = field(default_factory=list)


class DocxExtractor:
    def __init__(self, docx_path: Path, out_md: Path, images_dir: Path):
        self.docx_path = docx_path
        self.out_md = out_md
        self.images_dir = images_dir
        self.zip = zipfile.ZipFile(docx_path)
        self.root = etree.fromstring(self.zip.read("word/document.xml"))
        self.body = self.root.find(W + "body")
        self.rels = self._load_rels()
        self.image_sizes = {}
        self.media_to_out = {}
        self.image_counter = 0
        self.emf_to_convert: dict[str, Path] = {}
        self.toc = []
        self.keyword_titles: set[str] = set()
        self.numbering = self._load_numbering()
        self.current_section = ""
        self.section_page = ""
        self.unresolved_images: list[str] = []

    # ---------- package helpers ----------
    def _load_rels(self):
        rels = {}
        path = "word/_rels/document.xml.rels"
        if path not in self.zip.namelist():
            return rels
        root = etree.fromstring(self.zip.read(path))
        for r in root:
            rels[r.get("Id")] = (r.get("Target"), r.get("TargetMode"))
        return rels

    def _load_numbering(self):
        result = {}
        if "word/numbering.xml" not in self.zip.namelist():
            return result
        root = etree.fromstring(self.zip.read("word/numbering.xml"))
        abstract = {}
        for an in root.xpath("//w:abstractNum", namespaces=NS):
            aid = attr(an, "abstractNumId")
            lvl = an.find(W + "lvl")
            fmt = "bullet"
            if lvl is not None:
                nf = lvl.find(W + "numFmt")
                if nf is not None:
                    fmt = attr(nf, "val", "bullet")
            abstract[aid] = fmt
        for num in root.xpath("//w:num", namespaces=NS):
            nid = attr(num, "numId")
            aid_el = num.find(W + "abstractNumId")
            aid = attr(aid_el, "val") if aid_el is not None else ""
            result[nid] = "ordered" if abstract.get(aid) in ("decimal", "lowerLetter", "upperLetter", "lowerRoman", "upperRoman") else "bullet"
        return result

    def media_path(self, rid: str) -> str | None:
        target = self.rels.get(rid, (None, None))[0]
        if not target:
            return None
        target = target.lstrip("/")
        if not target.startswith("word/"):
            target = "word/" + target
        return target

    def image_size(self, media: str) -> tuple[int, int] | None:
        if media in self.image_sizes:
            return self.image_sizes[media]
        try:
            data = self.zip.read(media)
            if media.lower().endswith((".emf", ".wmf")):
                # Rough dimensions from the EMF header if available; PIL cannot read it.
                size = (400, 300)
            else:
                im = Image.open(io.BytesIO(data))
                size = im.size
        except Exception:
            size = (0, 0)
        self.image_sizes[media] = size
        return size

    # ---------- TOC & heading numbers ----------
    def parse_toc(self):
        entries = []
        for p in self.body.findall(W + "p"):
            ppr = p.find(W + "pPr")
            style = "Normal"
            if ppr is not None:
                st = ppr.find(W + "pStyle")
                if st is not None:
                    style = attr(st, "val", "Normal")
            if not style.startswith("TOC"):
                continue
            txt = clean_text("".join(p.xpath(".//w:t/text()", namespaces=NS)))
            if not txt:
                continue
            # TOC5 contains both numbered sub-subsections and keyword entries.
            if style == "TOC5" and not re.match(r"^\d+\.\d", txt):
                m = re.match(r"^(.*?)(\d+)$", txt)
                if m:
                    self.keyword_titles.add(norm_match(m.group(1)))
                continue
            m = re.match(r"^(\d+(?:\.\d+)*)\s*(.*?)(\d+)$", txt)
            if m:
                entries.append({"num": m.group(1), "title": m.group(2).strip(), "page": int(m.group(3))})
        self.toc = entries

    def number_headings(self, paragraphs: list[Block]) -> dict[int, tuple[str, str]]:
        """Return body-index -> (number, page) by matching headings to TOC entries."""
        result = {}
        ti = 0
        for idx, b in paragraphs:
            if b.kind != "heading":
                continue
            target = norm_match(b.text)
            found = None
            for j in range(ti, len(self.toc)):
                if norm_match(self.toc[j]["title"]) == target:
                    found = j
                    break
            if found is not None:
                result[idx] = (self.toc[found]["num"], str(self.toc[found]["page"]))
                ti = found + 1
        return result

    # ---------- paragraph analysis ----------
    def paragraph_style(self, p) -> str:
        ppr = p.find(W + "pPr")
        if ppr is not None:
            st = ppr.find(W + "pStyle")
            if st is not None:
                return attr(st, "val", "Normal")
        return "Normal"

    def paragraph_num(self, p):
        ppr = p.find(W + "pPr")
        if ppr is None:
            return None, 0
        np = ppr.find(W + "numPr")
        if np is None:
            return None, 0
        nid = np.find(W + "numId")
        ilvl = np.find(W + "ilvl")
        return (attr(nid, "val") if nid is not None else None,
                int(attr(ilvl, "val", "0")) if ilvl is not None else 0)

    def _run_from_el(self, r, link=None) -> Run | None:
        rpr = r.find(W + "rPr")
        bold = False
        italic = False
        font_names = []
        if rpr is not None:
            bold = has_on(rpr.find(W + "b"))
            italic = has_on(rpr.find(W + "i"))
            rf = rpr.find(W + "rFonts")
            if rf is not None:
                for key in ("ascii", "hAnsi", "cs", "eastAsia"):
                    v = rf.get(qn(key))
                    if v:
                        font_names.append(v.lower())
        # Text, tabs and breaks in document order.
        parts = []
        for el in r.iter():
            tag = etree.QName(el).localname
            if tag == "t":
                parts.append(el.text or "")
            elif tag == "tab":
                parts.append(" ")
            elif tag == "br":
                parts.append(" ")
        text = "".join(parts)
        run = Run(text=text, bold=bold, italic=italic, link=link)
        run.fonts = font_names  # type: ignore[attr-defined]
        # Images (DrawingML and legacy VML)
        blips = r.xpath(".//a:blip/@r:embed", namespaces=NS)
        vml = r.xpath(".//v:imagedata/@r:id", namespaces=NS)
        for rid in list(blips) + list(vml):
            media = self.media_path(rid)
            if not media:
                continue
            size = self.image_size(media)
            if size and max(size) <= SMALL_ICON_PX:
                # Tiny icons are kept as markers while analysing a paragraph.
                run.small_icon = True
                if not run.image:
                    run.image = rid
                    run.media = media
            else:
                if not run.image:
                    run.image = rid
                    run.media = media
                    run.small_icon = False
        return run

    def paragraph_runs(self, p) -> list[Run]:
        runs: list[Run] = []

        def walk(node, link=None):
            for child in node:
                tag = etree.QName(child).localname
                if tag == "r":
                    r = self._run_from_el(child, link)
                    if r is not None:
                        runs.append(r)
                elif tag == "hyperlink":
                    rid = child.get("{%s}id" % R_NS)
                    url = None
                    if rid and rid in self.rels:
                        target, mode = self.rels[rid]
                        if mode == "External" or re.match(r"^[a-z]+://", target or ""):
                            url = target
                    walk(child, url)
                elif tag in ("ins", "smartTag", "sdt", "sdtContent", "fldSimple"):
                    walk(child, link)
                # deleted text and field instructions are intentionally skipped
        walk(p)
        return runs

    def runs_text(self, runs: Iterable[Run], *, keep_icons: bool = False) -> str:
        out = []
        for r in runs:
            if r.image and not keep_icons:
                continue
            out.append(r.text)
        return "".join(out)

    def dominant_mono(self, runs: list[Run]) -> float:
        total = 0
        mono = 0
        for r in runs:
            if r.image:
                continue
            n = len(r.text.strip())
            if not n:
                continue
            total += n
            if any(any(m in f for m in MONO_FONTS) for f in getattr(r, "fonts", [])):
                mono += n
        return mono / total if total else 0.0

    def is_cjk(self, ch: str) -> bool:
        return "\u4e00" <= ch <= "\u9fff"

    def cjk_ratio(self, text: str) -> float:
        letters = [c for c in text if not c.isspace()]
        if not letters:
            return 0.0
        return sum(1 for c in letters if self.is_cjk(c)) / len(letters)

    def looks_like_code(self, text: str, runs: list[Run], style: str) -> bool:
        t = clean_text(text)
        if not t:
            return False
        if style in ("Code", "HTMLPreformatted"):
            return True
        stripped = t.lstrip()
        # Explicit comments are always code.
        if (stripped.startswith("'") and not stripped.startswith("''")) or stripped.startswith("//"):
            return True
        mono = self.dominant_mono(runs)
        cjk = self.cjk_ratio(t)
        # Strong code starts.  A bare identifier followed by Chinese prose
        # (e.g. "CallSub 允许...") is not code.
        strong = re.match(
            r"^(?:(?:Sub|End Sub|Private|Public|Dim|Const|For|Next|If|Else|Else If|End If|"
            r"Select|Case|End Select|Do While|Do Until|Loop|Wait For|Return|Try|Catch|"
            r"End Try|Type|Declare|Continue|Exit|ExitApplication)(?=\s|\(|$)|"
            r"(?:Log|LogColor|Sleep|CallSub\w*)\()",
            stripped,
        )
        if strong:
            # A paragraph starting with a keyword is code unless it is a long
            # Chinese explanation that merely begins with an API name.
            if cjk < 0.20 or mono >= 0.45 or not re.search(r"[，。；！？]", t):
                return True
        # Mostly Chinese prose is never code, even when it was accidentally
        # formatted in a monospace font.
        if cjk >= 0.20 and re.search(r"[，。；！？]", t) and mono < 0.70:
            return False
        if cjk >= 0.35 and re.search(r"[，。；！？]", t):
            return False
        code_part = t.split("'", 1)[0]
        if code_part.strip() and self.cjk_ratio(code_part) < 0.05:
            if mono >= 0.45:
                return True
            if re.search(r"(\(|\)|=|\.|\bAs\b|\bDim\b|\bSub\b)", code_part) and len(code_part) <= 240:
                if re.match(r"^\s*[A-Za-z_][\w.\[\]]*\s*[.(=]", code_part):
                    return True
        return False

    def paragraph_is_keyword_signature(self, text: str, runs: list[Run]) -> bool:
        """True for an entry in section 4.2 (the standard keyword list)."""
        if "标准关键字" not in self.current_section:
            return False
        if any(r.image and not r.small_icon for r in runs):
            return False
        t = clean_text(text)
        if not t or self.cjk_ratio(t) > 0.01 or len(t) > 180:
            return False
        small_icons = [r for r in runs if r.small_icon and r.image]
        if len(small_icons) > 1:
            return False  # compact keyword index at the start of the section
        if len(small_icons) == 1 and re.match(r"^[A-Za-z_][A-Za-z0-9_]*(?:\s.*)?$", t):
            return True
        return norm_match(t) in self.keyword_titles

    def split_code_prose(self, text: str) -> list[tuple[str, str]]:
        """Split a monospace paragraph into code and Chinese explanation parts.

        The source translation sometimes places the translated explanation that
        used to sit in the right-hand column directly after a code line.  Keeping
        such text inside a code fence makes the snippet invalid, so pull the
        explanation out as prose.  Chinese comments introduced by an apostrophe
        and Chinese string literals are left untouched.
        """
        t = text.replace("\u00a0", " ").strip("\n")
        if not t.strip():
            return []
        stripped = t.lstrip()

        # "例子： <code>" / "例子: <code>"
        m = re.match(r"^(例子[：:])\s*(.*)$", stripped, re.S)
        if m:
            rest = m.group(2).strip()
            out: list[tuple[str, str]] = [("prose", m.group(1))]
            if rest:
                out.extend(self.split_code_prose(rest))
            return out

        # Walk the line, respecting B4X strings.  The first CJK character that
        # is outside a string and before any comment starts the explanation.
        in_string = False
        split_at = None
        for i, ch in enumerate(t):
            if ch == '"':
                in_string = not in_string
            elif not in_string:
                if ch == "'":
                    break  # rest of the line is a comment
                if self.is_cjk(ch):
                    split_at = i
                    break
        if split_at is None:
            return [("code", t.rstrip())]
        code_part = t[:split_at].rstrip()
        prose_part = t[split_at:].strip()
        # If there is no meaningful code before the Chinese text, treat the
        # whole paragraph as prose.
        if not code_part or not re.search(r"[A-Za-z0-9_)\]]", code_part):
            return [("prose", t.strip())]
        # If the explanation starts with an ASCII token that duplicates the end
        # of the code line (a common PDF column artefact), move it to prose.
        tm = re.search(r"([A-Za-z_][A-Za-z0-9_]*)$", code_part)
        if tm:
            word = tm.group(1)
            pm = re.match(rf"^{re.escape(word)}(?=\s|[\u4e00-\u9fff])", prose_part)
            if pm and len(code_part) > len(word) + 1:
                code_part = code_part[: tm.start()].rstrip()
                prose_part = t[tm.start():].strip()
        if not code_part:
            return [("prose", t.strip())]
        # Column-aligned notes often leave a duplicated token after two or more
        # spaces (e.g. "Select TestExpression   TestExpression 是...").  Move
        # that trailing column to the prose side.
        if re.search(r"\s{2,}", code_part):
            head, tail = re.split(r"\s{2,}", code_part, maxsplit=1)
            if head.strip() and tail.strip():
                code_part = head.rstrip()
                prose_part = f"{tail.strip()} {prose_part}".strip()
        # A complete statement (assignment, declaration, call, End Sub, ...)
        # can keep its explanation as a trailing B4X comment.  This preserves
        # contiguous code blocks in sections where the translation put the
        # original right-column note directly after the code line.
        looks_complete = (
            bool(re.search(r"[=()]", code_part))
            or bool(re.match(r"^(?:Private|Public|Dim|Const|End Sub|Next|Loop|Return|Exit|Continue)\b", code_part))
        ) and not re.search(
            r"(?:\bThen|\bElse|\bWait For|\bDo While|\bDo Until|\bFor|\bFor Each|\bStep)$", code_part
        )
        if looks_complete:
            return [("code", f"{code_part}  ' {prose_part}".rstrip())]
        return [("code", code_part), ("prose", prose_part)]

    def normalize_heading(self, text: str) -> str:
        text = clean_text(text)
        text = re.sub(r"\s+", " ", text)
        text = re.sub(r"仅限\s*(B4[ABJR])", r"仅限 \1", text)
        text = re.sub(r"仅限\s*KeyPress", "仅限 KeyPress", text)
        text = re.sub(r"\s+仅限", " 仅限", text)
        text = re.sub(r"\s+", " ", text).strip()
        return text

    def inline_markdown(self, runs: list[Run], *, in_table: bool = False) -> str:
        """Convert runs to inline Markdown, dropping tiny icons and extracting images."""
        out = []
        for r in runs:
            if r.image:
                if r.small_icon:
                    continue
                md = self.register_image(r)
                if md:
                    out.append(md)
                continue
            if not r.text:
                continue
            text = r.text.replace("\u00a0", " ").replace("\u200b", "")
            if not text:
                continue
            # Collapse runs of whitespace in prose (tables use <br> later).
            text = re.sub(r"[ \t\r\n]+", " ", text)
            if not text:
                continue
            escaped = escape_md(text)
            if r.bold and escaped.strip():
                escaped = self.wrap_emphasis(escaped, "**")
            if r.italic and escaped.strip():
                escaped = self.wrap_emphasis(escaped, "*")
            if r.link:
                label = escaped.strip() or r.link
                escaped = f"[{label}]({r.link})"
            out.append(escaped)
        s = "".join(out)
        # Tidy spaces around CJK punctuation and collapse duplicated spaces.
        s = re.sub(r"[ \t]+", " ", s)
        s = re.sub(r"\s+([，。；：！？、）】》])", r"\1", s)
        s = re.sub(r"([（【《])\s+", r"\1", s)
        # Keep a space between an inline image and adjacent text.
        s = re.sub(r"(!\[[^\]]*\]\([^)]*\))(?=[^\s)\]])", r"\1 ", s)
        return s.strip()

    @staticmethod
    def wrap_emphasis(text: str, marker: str) -> str:
        lead = text[: len(text) - len(text.lstrip())]
        trail = text[len(text.rstrip()):]
        core = text.strip()
        if not core:
            return text
        return f"{lead}{marker}{core}{marker}{trail}"

    def register_image(self, r: Run) -> str:
        media = r.media
        if not media or media not in self.zip.namelist():
            return ""
        if media in self.media_to_out:
            name = self.media_to_out[media]
        else:
            self.image_counter += 1
            ext = Path(media).suffix.lower()
            out_ext = ".png" if ext in (".emf", ".wmf") else ext
            name = f"fig-{self.image_counter:03d}{out_ext}"
            self.media_to_out[media] = name
            target = self.images_dir / name
            target.parent.mkdir(parents=True, exist_ok=True)
            if ext in (".emf", ".wmf"):
                self.emf_to_convert[media] = target
            else:
                target.write_bytes(self.zip.read(media))
        alt = (self.current_section or "示意图").replace("[", "(").replace("]", ")")
        return f"![{alt}](images/{name})"

    def convert_emf_images(self):
        if not self.emf_to_convert:
            return
        with tempfile.TemporaryDirectory(prefix="b4x-emf-") as td:
            td_path = Path(td)
            for media in self.emf_to_convert:
                src = td_path / Path(media).name
                src.write_bytes(self.zip.read(media))
            cmd = ["soffice", "--headless", "--convert-to", "png", "--outdir", str(td_path)]
            cmd += [str(td_path / Path(m).name) for m in self.emf_to_convert]
            subprocess.run(cmd, check=False, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=180)
            for media, target in self.emf_to_convert.items():
                produced = td_path / (Path(media).stem + ".png")
                if produced.exists():
                    # LibreOffice renders EMF files onto a full A4 page.  Crop
                    # the white margin so the diagram is readable in the guide.
                    im = Image.open(produced).convert("RGB")
                    bg = Image.new("RGB", im.size, (255, 255, 255))
                    diff = ImageChops.difference(im, bg).convert("L").point(lambda p: 255 if p > 12 else 0)
                    bbox = diff.getbbox()
                    if bbox:
                        pad = 16
                        box = (max(0, bbox[0] - pad), max(0, bbox[1] - pad),
                               min(im.width, bbox[2] + pad), min(im.height, bbox[3] + pad))
                        im = im.crop(box)
                    im.save(target, "PNG", optimize=True)
                else:
                    self.unresolved_images.append(media)

    # ---------- tables ----------
    def render_table(self, tbl, table_index: int) -> str:
        rows = tbl.xpath("./w:tr", namespaces=NS)
        header_rows = 0
        if table_index == 1:
            header_rows = 0
        elif table_index in (5, 6, 7, 8):
            header_rows = 2
        else:
            header_rows = 1 if rows else 0
        # Build a grid so vertical merges can be represented with rowspan.
        grid: list[list[dict]] = []
        for tr in rows:
            row = []
            for tc in tr.xpath("./w:tc", namespaces=NS):
                tcPr = tc.find(W + "tcPr")
                span = 1
                vm = None
                fill = None
                if tcPr is not None:
                    gs = tcPr.find(W + "gridSpan")
                    if gs is not None:
                        span = int(attr(gs, "val", "1"))
                    v = tcPr.find(W + "vMerge")
                    if v is not None:
                        vm = attr(v, "val", "continue")
                    shd = tcPr.find(W + "shd")
                    if shd is not None:
                        fill = attr(shd, "fill", "").lower()
                txt = cell_text(tc)
                green = fill not in (None, "", "auto", "ffffff", "fff")
                if green and not txt:
                    txt = "✓"
                cell = {"text": txt, "span": span, "vm": vm, "green": green, "rowspan": 1}
                row.append(cell)
            grid.append(row)
        # Resolve vertical merges (continue cells merge into the cell above).
        for ri in range(1, len(grid)):
            for ci, cell in enumerate(grid[ri]):
                if cell["vm"] == "continue" and ci < len(grid[ri - 1]):
                    above = grid[ri - 1][ci]
                    if above["vm"] in ("restart", "continue") or above["rowspan"] > 1:
                        above["rowspan"] += 1
                        cell["skip"] = True

        def render_cell(cell, tag="td"):
            if cell.get("skip"):
                return ""
            cls = []
            if cell["green"]:
                cls.append("cell-yes")
            if cell["span"] > 1:
                cls.append("cell-wide")
            attrs = []
            if cls:
                attrs.append(f'class="{" ".join(cls)}"')
            if cell["span"] > 1:
                attrs.append(f'colspan="{cell["span"]}"')
            if cell["rowspan"] > 1:
                attrs.append(f'rowspan="{cell["rowspan"]}"')
            text = cell["text"]
            body = html.escape(text).replace("\n", "<br>")
            if cell["green"]:
                body = f'<span class="check" aria-label="支持">✓</span>'
            return f'<{tag} {" ".join(attrs)}>{body}</{tag}>'

        out = ['<div class="table-wrap">', '<table class="doc-table">']
        if header_rows:
            out.append("<thead>")
            for ri in range(min(header_rows, len(grid))):
                cells = "".join(render_cell(c, "th") for c in grid[ri])
                out.append(f"<tr>{cells}</tr>")
            out.append("</thead>")
        out.append("<tbody>")
        for ri in range(header_rows, len(grid)):
            cells = "".join(render_cell(c) for c in grid[ri])
            out.append(f"<tr>{cells}</tr>")
        out.append("</tbody>")
        out.append("</table>")
        out.append("</div>")
        return "\n".join(out)

    # ---------- main ----------
    def extract(self, title: str, source_title: str, edition: str, updated: str, source_url: str,
                source_pdf: str, versions: str):
        self.parse_toc()
        children = list(self.body)
        # Skip cover + table of contents: start at the first Heading1.
        start = None
        for i, ch in enumerate(children):
            if ch.tag == W + "p" and self.paragraph_style(ch) == "Heading1":
                start = i
                break
        if start is None:
            raise SystemExit("No Heading1 found in DOCX")

        items: list[tuple[int, Block]] = []
        heading_indices = []
        for idx in range(start, len(children)):
            ch = children[idx]
            tag = etree.QName(ch).localname
            if tag == "tbl":
                table_index = sum(1 for j in range(start, idx) if children[j].tag == W + "tbl")
                items.append((idx, Block(kind="table", html=self.render_table(ch, table_index))))
                continue
            if tag != "p":
                continue
            style = self.paragraph_style(ch)
            runs = self.paragraph_runs(ch)
            raw_text = clean_text("".join(r.text for r in runs if not r.image))
            large_imgs = [r for r in runs if r.image and not r.small_icon]
            small_imgs = [r for r in runs if r.image and r.small_icon]
            has_text = bool(raw_text)

            if style in HEADING_LEVELS and has_text:
                b = Block(kind="heading", text=self.normalize_heading(raw_text),
                          level=HEADING_LEVELS[style], style=style)
                self.current_section = b.text
                items.append((idx, b))
                heading_indices.append((idx, b))
                continue
            if style in HEADING_LEVELS and not has_text:
                # Empty heading paragraphs in the source are artefacts.
                continue
            if not has_text and not large_imgs:
                items.append((idx, Block(kind="blank", style=style)))
                continue
            # Compact keyword index (many icons in one paragraph) is redundant
            # with the individual keyword entries that follow.
            if len(small_imgs) >= 5 and not large_imgs and self.cjk_ratio(raw_text) < 0.05:
                continue
            if self.paragraph_is_keyword_signature(raw_text, runs):
                items.append((idx, Block(kind="keyword", text=clean_text(raw_text), style=style, runs=runs)))
                continue
            if self.looks_like_code(raw_text, runs, style):
                code_text = "".join(r.text for r in runs if not r.image).replace("\u00a0", " ")
                for seg_kind, seg_text in self.split_code_prose(code_text):
                    if not seg_text.strip():
                        continue
                    if seg_kind == "code":
                        items.append((idx, Block(kind="code", code=seg_text.rstrip(), style=style)))
                    else:
                        items.append((idx, Block(kind="prose", text=escape_md(seg_text.strip()), style=style)))
                continue
            inline = self.inline_markdown(runs)
            if not inline:
                continue
            list_kind = None
            list_level = 0
            if style == "ListParagraph":
                nid, ilvl = self.paragraph_num(ch)
                list_kind = self.numbering.get(nid or "", "bullet")
                list_level = ilvl
            items.append((idx, Block(kind="prose", text=inline, style=style,
                                     list_kind=list_kind, list_level=list_level)))

        # Match headings to the table of contents and assign section numbers.
        heading_blocks = [(idx, b) for idx, b in items if b.kind == "heading"]
        numbers = self.number_headings(heading_blocks)

        # Update section context in document order and number headings.
        out: list[str] = []
        out.append("---")
        out.append(f'title: "{title}"')
        out.append(f'description: "{title}（B4X 手册简体中文版）"')
        out.append(f'source_title: "{source_title}"')
        out.append(f'source_edition: "{edition}"')
        out.append(f'source_updated: "{updated}"')
        out.append(f'source_url: "{source_url}"')
        out.append(f'source_pdf: "{source_pdf}"')
        out.append('translation_status: "pilot"')
        out.append("---")
        out.append("")
        out.append(f"# {title}")
        out.append("")
        out.append("> **B4X 手册 · 简体中文版**")
        out.append(">")
        out.append(f"> 原文版本：Edition {edition} · 最后更新：{updated}  ")
        out.append(f"> 适用版本：{versions}  ")
        out.append("> 主要作者：Klaus Christl（klaus）、Erel Uziel（Erel）  ")
        out.append("> 版权：© 2024 Anywhere Software  ")
        out.append(f"> 英文原版：[{source_title}]({source_url})")
        out.append("")
        out.append("本中文版由现有《B4X语言 V2.5 简体》译稿整理为 Markdown，保留原文截图与代码。"
                   "代码、关键字和 API 名称保持英文；界面标签首次出现时附英文原文。")
        out.append("")

        n = len(items)
        i = 0
        pending_blank = False
        last_was_list = False
        while i < n:
            idx, b = items[i]
            if b.kind == "heading":
                num = numbers.get(idx, ("", ""))[0]
                text = clean_text(b.text)
                if num and not text.startswith(num + " "):
                    text = f"{num} {text}"
                self.current_section = text
                self.section_page = numbers.get(idx, ("", ""))[1]
                level = min(6, b.level + 1)
                if out and out[-1] != "":
                    out.append("")
                out.append("#" * level + " " + escape_md(text))
                out.append("")
                pending_blank = False
                last_was_list = False
                i += 1
                continue

            if b.kind == "blank":
                pending_blank = True
                i += 1
                continue

            if b.kind == "code":
                # Gather a contiguous code block. Blank paragraphs between two
                # code paragraphs are kept as blank lines inside the block.
                code_lines = [b.code]
                j = i + 1
                pending_blanks = 0
                while j < n:
                    kind = items[j][1].kind
                    if kind == "blank":
                        pending_blanks += 1
                        j += 1
                        continue
                    if kind == "code":
                        code_lines.extend([""] * pending_blanks)
                        code_lines.append(items[j][1].code)
                        pending_blanks = 0
                        j += 1
                        continue
                    break
                # Trim trailing blank lines and strip common indentation.
                while code_lines and not code_lines[-1].strip():
                    code_lines.pop()
                while code_lines and not code_lines[0].strip():
                    code_lines.pop(0)
                nonempty = [len(l) - len(l.lstrip(" ")) for l in code_lines if l.strip()]
                common = min(nonempty) if nonempty else 0
                if common:
                    code_lines = [l[common:] if len(l) >= common else l.lstrip(" ") for l in code_lines]
                fence = "````" if any("```" in l for l in code_lines) else "```"
                if out and out[-1] != "":
                    out.append("")
                out.append(fence + "b4x")
                out.extend(code_lines)
                out.append(fence)
                out.append("")
                pending_blank = False
                last_was_list = False
                i = j
                continue

            if b.kind == "table":
                if out and out[-1] != "":
                    out.append("")
                out.append(b.html)
                out.append("")
                pending_blank = False
                last_was_list = False
                i += 1
                continue

            if b.kind == "keyword":
                if out and out[-1] != "":
                    out.append("")
                out.append(f"**{escape_md(clean_text(b.text))}**")
                out.append("")
                pending_blank = False
                last_was_list = False
                i += 1
                continue

            # prose
            if b.list_kind:
                indent = "  " * b.list_level
                marker = "1. " if b.list_kind == "ordered" else "- "
                out.append(f"{indent}{marker}{b.text}")
                last_was_list = True
                pending_blank = False
                i += 1
                continue
            if last_was_list:
                out.append("")
            out.append(b.text)
            out.append("")
            pending_blank = False
            last_was_list = False
            i += 1

        # Collapse multiple blank lines outside fenced code.
        md = "\n".join(out)
        md = re.sub(r"\n{3,}", "\n\n", md).strip() + "\n"
        self.convert_emf_images()
        self.out_md.parent.mkdir(parents=True, exist_ok=True)
        self.out_md.write_text(md, encoding="utf-8")
        print(f"Wrote {self.out_md} ({len(md):,} chars, {self.image_counter} images, "
              f"{sum(1 for _, b in items if b.kind == 'table')} tables, "
              f"{sum(1 for _, b in items if b.kind == 'code')} code paragraphs)")
        if self.unresolved_images:
            print("WARNING: could not convert:", ", ".join(self.unresolved_images))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--docx", default="B4X语言V2.5_简体.docx")
    ap.add_argument("--out", default="docs/zh-CN/b4x-language/index.md")
    ap.add_argument("--images", default="docs/zh-CN/b4x-language/images")
    args = ap.parse_args()
    ex = DocxExtractor(Path(args.docx), Path(args.out), Path(args.images))
    ex.extract(
        title="B4X 语言",
        source_title="B4X Language",
        edition="2.5",
        updated="2024-01-05",
        source_url="https://www.b4x.com/guides/B4XLanguage.html",
        source_pdf="https://www.b4x.com/android/files/Booklets.zip",
        versions="B4A 12.80 · B4i 8.50 · B4J 10.00 · B4R 4.00",
    )


if __name__ == "__main__":
    main()
