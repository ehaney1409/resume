#!/usr/bin/env python3
"""Fill Eric's Google Docs format masters with Markdown content.

Usage:
  python3 scripts/make_docx.py resume       <resume.md>       <out.docx>
  python3 scripts/make_docx.py cover-letter <cover-letter.md> <out.docx>

The masters in templates/google-docs/ are exports of the live Google Docs, so the
output keeps their exact fonts, spacing, tab-aligned headers and bullets. Only text
changes: summary, every bullet list (resume) or the role/date/salutation/body
(cover letter). Company names, titles, dates and education come from the master,
so change those in the Google Doc and re-export the master if they ever change.

Embedded fonts are stripped (Carlito ships with Google Docs) so uploads stay small.
"""
import copy, re, sys, zipfile, shutil, tempfile, os
import docx
from docx.enum.text import WD_TAB_ALIGNMENT
from docx.shared import Inches

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MASTERS = os.path.join(ROOT, "templates", "google-docs")
W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"


# ---------- markdown helpers ----------
def front_matter(text):
    meta = {}
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if m:
        for line in m.group(1).splitlines():
            if ":" in line:
                k, v = line.split(":", 1)
                meta[k.strip()] = v.split("#")[0].strip()
        text = text[m.end():]
    return meta, text


def clean(s):
    s = re.sub(r"<[^>]+>", "", s)            # html spans
    s = s.replace("\\(", "(").replace("\\)", ")").replace("\\$", "$")
    return s.strip()


def segments(s):
    """'**Label:** rest' -> [('Label:', True), (' rest', False)]"""
    out = []
    for i, part in enumerate(re.split(r"\*\*(.+?)\*\*", clean(s))):
        if part:
            out.append((part, i % 2 == 1))
    return out


def parse_resume_md(path):
    text = open(path, encoding="utf-8").read()
    _, text = front_matter(text)
    summary = re.search(r"## Executive Summary\s*\n+(.+?)\n\s*\n", text, re.S).group(1)
    lists, cur = [], None
    for line in text.splitlines():
        if line.startswith("- "):
            if cur is None:
                cur = []
                lists.append(cur)
            cur.append(line[2:])
        elif line.strip() == "" and cur is not None:
            continue                       # blank line inside/after a list
        else:
            cur = None
    return " ".join(summary.split()), lists


# ---------- docx helpers ----------
def is_bullet(p):
    return p._p.find(f"{W}pPr/{W}numPr") is not None


def replace_block(paras, items):
    """Replace a run of consecutive paragraphs with one paragraph per item,
    cloning the first paragraph's formatting."""
    proto = paras[0]
    proto_xml = copy.deepcopy(proto._p)
    # pick the run formatting of the first non-bold run (body text), else first run
    rprs = [r._r.find(f"{W}rPr") for r in proto.runs]
    body_rpr = next((x for x in rprs if x is None or x.find(f"{W}b") is None), rprs[0] if rprs else None)
    anchor = proto._p
    for p in paras[1:]:
        p._p.getparent().remove(p._p)
    new_ps = []
    for i, item in enumerate(items):
        if i == 0:
            el = anchor
        else:
            el = copy.deepcopy(proto_xml)
            new_ps[-1].addnext(el)
        new_ps.append(el)
        para = docx.text.paragraph.Paragraph(el, proto._parent)
        for r in list(para.runs):
            r._r.getparent().remove(r._r)
        for text, bold in segments(item) if isinstance(item, str) else item:
            run = para.add_run(text)
            if body_rpr is not None:
                run._r.insert(0, copy.deepcopy(body_rpr))
            if bold:
                run.bold = True
    return new_ps


def strip_fonts(path):
    tmp = path + ".tmp"
    with zipfile.ZipFile(path) as zin, zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            if item.filename.startswith("word/fonts/"):
                continue
            data = zin.read(item.filename)
            if item.filename == "word/fontTable.xml":
                data = re.sub(rb"<w:embed(Regular|Bold|Italic|BoldItalic)[^>]*/>", b"", data)
            if item.filename == "word/_rels/fontTable.xml.rels":
                data = re.sub(rb"<Relationship [^>]*fonts/[^>]*/>", b"", data)
            zout.writestr(item, data)
    shutil.move(tmp, path)


def normalize_experience_bullets(d, keep=True):
    """Give every Experience bullet the same format (learned 2026-12-26).

    The master came from Eric's original Google Doc, where each role's bullets had
    different right indents (Sprout's was 56 pt) and line spacing. Use the
    Crescendo / Monte Carlo format everywhere: 24 pt right indent, single spacing,
    1 pt above, 0 below. Also keep each role heading with its first bullet so a
    heading never sits alone at the bottom of a page.
    """
    from docx.shared import Pt
    blocks, cur, prev, heads = [], [], None, []
    for p in d.paragraphs:
        if p.text.strip().upper().startswith("EDUCATION"):
            break
        if is_bullet(p):
            if not cur and prev is not None:
                heads.append(prev)
            cur.append(p)
        else:
            if cur:
                blocks.append(cur); cur = []
            prev = p
    if cur:
        blocks.append(cur)
    for block in blocks:
        for p in block:
            f = p.paragraph_format
            f.right_indent = Pt(24)
            f.line_spacing = 1.0
            f.space_before = Pt(1)
            f.space_after = Pt(0)
            f.keep_with_next = None
    if keep:
        for h in heads:
            h.paragraph_format.keep_with_next = True


# ---------- builders ----------
def build_resume(md, out):
    summary, lists = parse_resume_md(md)
    d = docx.Document(os.path.join(MASTERS, "resume-master.docx"))
    ps = d.paragraphs

    # summary: the long run in the EXECUTIVE SUMMARY paragraph
    sp = next(p for p in ps if p.text.startswith("EXECUTIVE SUMMARY"))
    runs = sp.runs
    longest = max(range(len(runs)), key=lambda i: len(runs[i].text))
    runs[longest].text = summary
    for r in runs[longest + 1:]:
        r.text = ""

    # bullet blocks in document order
    blocks, cur = [], []
    for p in ps:
        if is_bullet(p):
            cur.append(p)
        elif cur:
            blocks.append(cur); cur = []
    if cur:
        blocks.append(cur)
    if len(blocks) != len(lists):
        sys.exit(f"resume.md has {len(lists)} bullet lists but the master has {len(blocks)} "
                 "bullet blocks. Keep one list per role plus Additional Information.")
    for block, items in zip(blocks, lists):
        replace_block(block, items)

    # don't strand a second title line (Crescendo, Sprout) at the bottom of a page
    for p in d.paragraphs:
        if p.text.startswith(("Sales Operations Analyst", "Sr. Analyst, GTM Strategy")):
            p.paragraph_format.keep_with_next = True

    normalize_experience_bullets(d)

    d.save(out)
    strip_fonts(out)


def build_cover_letter(md, out):
    meta, body = front_matter(open(md, encoding="utf-8").read())
    paras = [" ".join(p.split()) for p in re.split(r"\n\s*\n", body.strip()) if p.strip()]
    for key in ("role", "date"):
        if not meta.get(key):
            sys.exit(f"cover-letter.md front matter needs '{key}:'")
    salutation = meta.get("salutation") or "Dear Hiring Team,"

    d = docx.Document(os.path.join(MASTERS, "cover-letter-master.docx"))
    ps = d.paragraphs
    hdr = next(p for p in ps if p.text.startswith("Application for"))
    sal = next(p for p in ps if p.text.startswith("Dear"))
    sign = next(p for p in ps if p.text.strip() == "Sincerely,")

    # header line: role on the left, date right-aligned on a tab stop at the margin
    sec = d.sections[0]
    width = sec.page_width - sec.left_margin - sec.right_margin
    hdr.paragraph_format.tab_stops.add_tab_stop(width, WD_TAB_ALIGNMENT.RIGHT)
    hdr.runs[0].text = f"Application for {meta['role']}\t"
    hdr.runs[1].text = meta["date"]
    for r in hdr.runs[2:]:
        r.text = ""
    sal.runs[0].text = salutation
    for r in sal.runs[1:]:
        r.text = ""

    # body = everything between salutation and "Sincerely,"
    all_ps = list(d.paragraphs)
    idx_s = [p._p for p in all_ps].index(sal._p)
    idx_e = [p._p for p in all_ps].index(sign._p)
    body_ps = all_ps[idx_s + 1: idx_e]
    replace_block(body_ps, paras)

    d.save(out)
    strip_fonts(out)


if __name__ == "__main__":
    if len(sys.argv) != 4 or sys.argv[1] not in ("resume", "cover-letter"):
        sys.exit(__doc__)
    kind, md, out = sys.argv[1:]
    (build_resume if kind == "resume" else build_cover_letter)(md, out)
    print(f"built {out}")
