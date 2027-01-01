#!/usr/bin/env python3
"""Keep the version-control record on page 2 when its history is too long for one page (TOC stays on page 3).

    split_version_record.py <keep> <doc.docx>...     keep the newest <keep> rows on page 2; move the older rows,
                                                     word for word, to a last section "EARLIER VERSIONS"

Use it when tighten_vc.py cannot fit the record (TGS-2024043854: 42 rows, 33,000 characters, 11 pages before the TOC).
No row is rewritten or dropped: the script counts rows and characters before and after and stops on a difference.
Run it after the builder and before the TOC page numbers are written (or run fix_typed_toc.py afterwards).
Running it twice changes nothing."""
import copy, sys
from docx import Document
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

HEAD = "DOCUMENT VERSION CONTROL RECORD: EARLIER VERSIONS"
txt = lambda e: "".join(t.text or "" for t in e.iter(qn("w:t")))


def set_text(p, s):
    runs = p.findall(qn("w:r"))
    for r in runs[1:]: p.remove(r)
    for c in list(runs[0]):
        if c.tag != qn("w:rPr"): runs[0].remove(c)
    t = OxmlElement("w:t"); t.text = s; runs[0].append(t)


def split(fn, keep):
    d = Document(fn); body = d.element.body
    if any(txt(p).strip() == HEAD for p in body.iterchildren(qn("w:p"))): return "already split"
    tbl = d.tables[0]._tbl; rows = tbl.findall(qn("w:tr")); head, data = rows[0], rows[1:]
    assert "ersion" in txt(head), "first table is not the version record"
    if len(data) <= keep: return f"{len(data)} rows: nothing to move"
    before = [txt(r) for r in data]; old = data[:-keep]
    first, last = (txt(r.find(qn("w:tc"))).strip() for r in (old[0], old[-1]))
    new = copy.deepcopy(tbl)
    nr = new.findall(qn("w:tr"))
    for r in nr[1 + len(old):]: new.remove(r)
    for r in old: tbl.remove(r)
    trpr = nr[0].get_or_add_trPr()
    if trpr.find(qn("w:tblHeader")) is None: trpr.append(OxmlElement("w:tblHeader"))
    title = tbl.getprevious()
    while title is not None and "VERSION CONTROL" not in txt(title).upper(): title = title.getprevious()
    h = copy.deepcopy(title); set_text(h, HEAD); ppr = h.get_or_add_pPr()
    if ppr.find(qn("w:pageBreakBefore")) is None:
        b = OxmlElement("w:pageBreakBefore"); st = ppr.find(qn("w:pStyle")); ppr.insert(0 if st is None else 1, b)
    # one line under the page-2 table that says where the rest is, in the record's own text style
    note = OxmlElement("w:p"); r = OxmlElement("w:r"); cell_r = data[-1].find(".//" + qn("w:r")); rp = cell_r.find(qn("w:rPr"))
    if rp is not None: r.append(copy.deepcopy(rp))
    t = OxmlElement("w:t"); t.text = f"Versions {first} to {last} are recorded in full in the last section of this document."; r.append(t); note.append(r)
    # the empty page-break paragraph after a full page 2 lands alone on page 3: let the next heading break before itself
    brk = tbl.getnext()
    if brk is not None and brk.tag == qn("w:p") and not txt(brk).strip() and any(b.get(qn("w:type")) == "page" for b in brk.iter(qn("w:br"))):
        nxt = brk.getnext()
        if nxt is not None and nxt.tag == qn("w:p"):
            brk.getparent().remove(brk); pp = nxt.get_or_add_pPr()
            if pp.find(qn("w:pageBreakBefore")) is None:
                st = pp.find(qn("w:pStyle")); pp.insert(0 if st is None else 1, OxmlElement("w:pageBreakBefore"))
    tbl.addnext(note)
    sect = body.find(qn("w:sectPr")); sect.addprevious(h); sect.addprevious(new); sect.addprevious(OxmlElement("w:p"))
    after = [txt(r) for r in new.findall(qn("w:tr"))[1:]] + [txt(r) for r in tbl.findall(qn("w:tr"))[1:]]
    if after != before: sys.exit(f"STOP {fn}: rows changed; file not saved")
    d.save(fn); return f"{keep} newest rows on page 2, {len(old)} older rows moved to the last section, text identical"


if __name__ == "__main__":
    if len(sys.argv) < 3: sys.exit(__doc__)
    for f in sys.argv[2:]: print(f"{f.split('/')[-1]}: {split(f, int(sys.argv[1]))}")
