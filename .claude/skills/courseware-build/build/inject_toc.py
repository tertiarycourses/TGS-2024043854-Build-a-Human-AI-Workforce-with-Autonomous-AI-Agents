#!/usr/bin/env python3
"""Replace the placeholder TOC in a DOCX with a static, page-numbered TOC.

Page numbers are read from the already-rendered PDF (same basename) so the
TOC in the re-rendered PDF shows real page numbers. Assumes the TOC occupies
a single page in both passes (true when entry count is small), so body page
numbers do not shift between passes.

Usage: python3 inject_toc.py <docx> <pdf> [maxlevel]
"""
import sys, re
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_TAB_ALIGNMENT, WD_TAB_LEADER
from docx.oxml.ns import qn
from pypdf import PdfReader

def norm(s):
    return re.sub(r'[^a-z0-9]', '', s.lower())

def main():
    docx_path, pdf_path = sys.argv[1], sys.argv[2]
    maxlevel = int(sys.argv[3]) if len(sys.argv) > 3 else 2

    doc = Document(docx_path)

    # 1) collect heading paragraphs (in order) up to maxlevel
    heads = []
    for p in doc.paragraphs:
        sn = p.style.name
        if sn.startswith("Heading"):
            try:
                lvl = int(sn.split()[-1])
            except ValueError:
                continue
            if lvl <= maxlevel and p.text.strip():
                heads.append((lvl, p.text.strip()))

    # 2) page text from the rendered PDF
    reader = PdfReader(pdf_path)
    raw = [pg.extract_text() or "" for pg in reader.pages]
    pages = [norm(t) for t in raw]
    lines = [{norm(l) for l in t.splitlines()} for t in raw]

    # 3) map each heading -> first page (>= cursor) whose text contains it
    entries = []
    cursor = 0
    for lvl, text in heads:
        key = norm(text)[:24]
        page = None
        for i in range(cursor, len(pages)):
            if key and key in pages[i]:
                page = i + 1  # 1-based, matches footer "Page N"
                cursor = i
                break
        if page is None:  # fallback: search from start
            for i in range(len(pages)):
                if key and key in pages[i]:
                    page = i + 1
                    break
        entries.append((lvl, text, page or 1))

    # backward pass (9 Dec 2026, TGS-2025060034 LP): headings are in document order, so each heading sits
    # on or before the next heading's page. Take the LAST page up to that bound where the heading stands
    # alone on a line. A short heading ("Assessment") otherwise matches body text or a wrapped table cell
    # on an earlier page and the TOC points one page too early.
    toc_pages = {i for i, t in enumerate(raw) if "tableofcontents" in norm(t)}
    bound = len(pages) - 1
    for k in range(len(entries) - 1, -1, -1):
        lvl, text, pg = entries[k]
        hits = [i for i in range(0, bound + 1) if i not in toc_pages and norm(text) in lines[i]]
        if hits:
            entries[k] = (lvl, text, hits[-1] + 1)
        bound = max(0, entries[k][2] - 1)

    # 3b) a multi-page static TOC pushes every body page down between passes
    #     (the pass-1 PDF was measured with the ~1-page placeholder). Offset by
    #     the extra pages the injected TOC occupies. offset is 0 for small TOCs
    #     (e.g. the Lesson Plan), so this never regresses single-page documents.
    LINES_PER_PAGE = 44
    toc_lines = len(entries) + 2            # "Contents" heading + spacing
    toc_pages = max(1, -(-toc_lines // LINES_PER_PAGE))
    offset = toc_pages - 1
    if offset:
        entries = [(lvl, text, pg + offset) for lvl, text, pg in entries]

    # 4) find the placeholder TOC paragraph (contains a TOC field or the hint text)
    placeholder = None
    for p in doc.paragraphs:
        xml = p._p.xml
        if ("Update Field" in p.text) or ("TOC " in xml and 'instrText' in xml) or ("fldSimple" in xml and "TOC" in xml):
            placeholder = p
            break
    if placeholder is None:
        print("  [inject_toc] no TOC placeholder found in", docx_path); return

    # 5) build static TOC paragraphs, insert before placeholder, then delete it
    anchor = placeholder._p
    GREY = RGBColor(0x33, 0x33, 0x33)
    from docx.oxml import OxmlElement
    def _fld(run, kind):
        fc = OxmlElement("w:fldChar"); fc.set(qn("w:fldCharType"), kind); run._r.append(fc)
    paras = []
    compact = len(entries) > 30   # long TOC: tighter rows so it stays on one page (TGS-2023037472 v46)
    for lvl, text, page in entries:
        new_p = anchor.makeelement(qn('w:p'), {})
        anchor.addprevious(new_p)
        from docx.text.paragraph import Paragraph
        para = Paragraph(new_p, placeholder._parent)
        pf = para.paragraph_format
        pf.tab_stops.add_tab_stop(Inches(6.3), WD_TAB_ALIGNMENT.RIGHT, WD_TAB_LEADER.DOTS)
        if lvl >= 2:
            pf.left_indent = Inches(0.3)
        pf.space_after = Pt(1 if compact else 3)
        r = para.add_run(text + "\t" + str(page))
        r.font.size = Pt((10 if lvl == 1 else 9.5) if compact else (11 if lvl == 1 else 10.5))
        r.font.name = "Arial"
        r.bold = (lvl == 1)
        r.font.color.rgb = GREY
        paras.append(para)
    # Wrap the static entries as the cached result of a real Word TOC field:
    # Word sees an updatable TOC (right-click > Update Field); LibreOffice/PDF show these page numbers.
    if paras:
        first = paras[0]; first_run = first.runs[0]
        b_run = first.add_run(); _fld(b_run, "begin")
        it_run = first.add_run(); it = OxmlElement("w:instrText"); it.set(qn("xml:space"), "preserve")
        it.text = ' TOC \\o "1-3" \\h \\z \\u '; it_run._r.append(it)
        s_run = first.add_run(); _fld(s_run, "separate")
        for rr in (b_run, it_run, s_run):           # move the field start before the visible text
            first_run._r.addprevious(rr._r)
        e_run = paras[-1].add_run(); _fld(e_run, "end")
    nxt = anchor.getnext()
    anchor.getparent().remove(anchor)
    # A TOC that exactly fills its page pushes the trailing "page break" paragraph onto a page of its own,
    # leaving a BLANK page and every TOC number one short (QA v43 LG p5). Replace that paragraph with
    # page-break-before on the first body paragraph so the break can never spill.
    if nxt is not None and nxt.tag == qn("w:p"):
        from docx.text.paragraph import Paragraph
        bp = Paragraph(nxt, placeholder._parent)
        if not bp.text.strip() and 'w:type="page"' in nxt.xml:
            body = nxt.getnext(); nxt.getparent().remove(nxt)
            while body is not None and body.tag != qn("w:p"): body = body.getnext()
            if body is not None: Paragraph(body, placeholder._parent).paragraph_format.page_break_before = True

    doc.save(docx_path)
    print(f"  [inject_toc] {docx_path}: wrote {len(entries)} TOC entries "
          f"(pages {entries[0][2]}..{entries[-1][2]})")

if __name__ == "__main__":
    main()
