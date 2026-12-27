#!/usr/bin/env python3
"""Bring Dr Alfred Ang's "About the Trainer" slide in a built deck up to the current profile.

The canonical profile is defined here once: the badge row (reference/trainer/badge-*.png) and the
certifications line. A builder that draws the slide itself must NOT hard-code badges or the line (C740 and
C1098 did, and went stale when CCAR-P was added): import this module and call
    add_badges(slide, card_left_in, card_top_in, card_width_in)   # the badge row
    CERT_LINE                                                     # the certifications text
e.g. sys.path.insert(0, os.path.expanduser("~/.claude/skills/tertiary-ppt-design")); import trainer_badges as TB

    python3 trainer_badges.py DECK.pptx                       # report only: is the trainer slide current?
    python3 trainer_badges.py DECK.pptx --fix -o NEW.pptx     # rewrite badges + certifications line
    python3 trainer_badges.py DECK.pptx --fix -o NEW.pptx --version 3.4 --date "19 Nov 2026"
                                                              # also stamp the cover line and core title

Finds the slide with "Alfred Ang" and its card: a shape named "trainer card", else the largest auto shape around the
name box. Removes every picture named "Badge ..." on it, then lays the badges out centred across the card (up to
1.16 in each, shrunk so all of them fit inside the card with 0.11 in padding; 0.08 in gap), on the vertical centre of
the badges it replaced (none: the band at card top + 3.25 in), clamped inside the card. The certifications row is the text box starting "Certifications:" or "Claude Certified" that lists CKAD;
its first run keeps its formatting. Exit 0 = current (or fixed), 1 = stale (report mode), 2 = no trainer slide.
"""
import argparse, os, re, sys
from pptx import Presentation
from pptx.util import Inches

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.join(HERE, "reference", "trainer")
BADGES = [("badge-claude-certified-architect-professional.png", "Badge Claude Certified Architect Professional"),
          ("badge-claude-certified-architect-foundations.png", "Badge Claude Certified Architect Foundations"),
          ("badge-claude-certified-developer-foundations.png", "Badge Claude Certified Developer Foundations"),
          ("badge-claude-certified-associate.png", "Badge Claude Certified Associate")]
CERT_LINE = ("Claude Certified Architect and Claude Certified Developer (CCAR-P, CCAR-F, CCDV-F); "
             "also CCAO-F, PMP, AWS, Microsoft, CompTIA, CKA, CKAD.")
SIZE, GAP, DROP, PAD = 1.16, 0.08, 3.25, 0.11   # badge size shrinks so len(BADGES) fit inside the card (PAD each side)


def add_badges(s, x0, y0, w, h=None, cy=None):
    """Draw the canonical badge row inside a trainer card at (x0, y0) of width w (inches). Used by --fix and by builders.
    cy = the row's vertical centre (default: the 1.16 in band at card top + DROP); h = card height: the row is
    clamped inside the card (TGS-2025052468 v31: a 3.6 in card, where top + DROP put four badges under the card)."""
    n = len(BADGES)
    size = min(SIZE, (w - 2 * PAD - (n - 1) * GAP) / n)
    bx = x0 + (w - n * size - (n - 1) * GAP) / 2
    if cy is None:
        cy = y0 + DROP + SIZE / 2               # keep the row centred on the original 1.16 in band
    by = cy - size / 2
    if h is not None:
        by = max(y0 + PAD, min(by, y0 + h - PAD - size))
    for k, (img, nm) in enumerate(BADGES):
        s.shapes.add_picture(os.path.join(ART, img), Inches(bx + k * (size + GAP)), Inches(by),
                             Inches(size), Inches(size)).name = nm


def trainer_card(s):
    """The card shape: named "trainer card", else (decks edited in place, e.g. TGS-2025052468, whose card is an
    unnamed "Shape 2") the largest auto shape that encloses the "Dr. Alfred Ang" name box."""
    named = [sh for sh in s.shapes if sh.name == "trainer card"]
    if named:
        return named[0]
    name = next((sh for sh in s.shapes if sh.has_text_frame and sh.text_frame.text.strip() in
                 ("Alfred Ang", "Dr Alfred Ang", "Dr. Alfred Ang")), None)
    if name is None:
        return None
    cx, cy = name.left + name.width / 2, name.top + name.height / 2
    hits = [sh for sh in s.shapes if sh.shape_type == 1 and sh is not name and sh.left <= cx <= sh.left + sh.width
            and sh.top <= cy <= sh.top + sh.height and sh.width > name.width * 0.9]
    return max(hits, key=lambda sh: sh.width * sh.height) if hits else None


MC = "{http://schemas.openxmlformats.org/markup-compatibility/2006}"


def unwrap(s):
    """pptx_phone_safe.py wraps shapes in mc:AlternateContent, which python-pptx does not list: put each Choice shape back in
    memory, or a released deck reports "no trainer slide" (TGS-2024043854 v3.14). Report mode never saves this."""
    n = 0
    for ac in list(s.shapes._spTree.iter(MC + "AlternateContent")):
        ch = ac.find(MC + "Choice"); par = ac.getparent()
        if ch is None or par is None:
            continue
        for el in list(ch):
            ac.addprevious(el)
        par.remove(ac); n += 1
    return n


def trainer_slide(prs):
    for i, s in enumerate(prs.slides, 1):
        if "Alfred Ang" in "".join(x.text or "" for x in s._element.iter("{http://schemas.openxmlformats.org/drawingml/2006/main}t")):
            if unwrap(s) and "--fix" in sys.argv:
                print("note: phone-safe wrappers removed from this slide; run pptx_phone_safe.py --fix again after this")
        text = " ".join(sh.text_frame.text for sh in s.shapes if sh.has_text_frame)
        if "Alfred Ang" in text and trainer_card(s) is not None:
            return i, s
    return None, None


LABEL = re.compile(r"^\s*Certifications:?\s*")   # a row may carry its own label run ("Certifications  " + value, ccdeck.trainer)


def cert_box(s):
    for sh in s.shapes:
        t = sh.has_text_frame and sh.text_frame.text
        if t and re.match(r"\s*(Certifications\b|Claude Certified)", t) and "CKAD" in t:
            return sh


def cert_text(box):
    return LABEL.sub("", box.text_frame.text.strip())


def status(s):
    have = [sh.name for sh in s.shapes if sh.shape_type == 13 and sh.name.startswith("Badge ")]
    box = cert_box(s)
    return have == [n for _, n in BADGES] and box is not None and cert_text(box) == CERT_LINE, have, box


def fix(s):
    card = trainer_card(s)
    old = [sh for sh in s.shapes if sh.shape_type == 13 and sh.name.startswith("Badge ")]
    cy = sum(sh.top + sh.height / 2 for sh in old) / len(old) / 914400 if old else None   # keep the deck's own row
    for sh in old:
        sh._element.getparent().remove(sh._element)
    add_badges(s, card.left / 914400, card.top / 914400, card.width / 914400, card.height / 914400, cy)
    box = cert_box(s)
    if box is None:
        raise SystemExit("trainer slide has no certifications row ('Certifications:' / 'Claude Certified ...')")
    tf = box.text_frame
    for p in tf.paragraphs[1:]:
        p._p.getparent().remove(p._p)
    runs = tf.paragraphs[0].runs
    keep = 1 if len(runs) > 1 and LABEL.fullmatch(runs[0].text) else 0   # keep a separate label run and its bold style
    runs[keep].text = CERT_LINE
    for r in runs[keep + 1:]:
        r._r.getparent().remove(r._r)


def stamp(prs, version, date):
    """Cover line 'Trainer: … · Version X · <date>' and the core-properties title."""
    done = 0
    for sh in prs.slides[0].shapes:
        if sh.has_text_frame and "Version" in sh.text_frame.text:
            for p in sh.text_frame.paragraphs:
                for r in p.runs:
                    t = re.sub(r"Version \d+(\.\d+)*", f"Version {version}", r.text)
                    if date:
                        t = re.sub(r"\d{1,2} [A-Z][a-z]{2} \d{4}", date, t)
                    if t != r.text:
                        r.text = t; done += 1
    cp = prs.core_properties
    if cp.title:
        cp.title = re.sub(r"v\d+(\.\d+)*$", f"v{version}", cp.title)
    return done


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("deck"); ap.add_argument("--fix", action="store_true"); ap.add_argument("-o", "--out")
    ap.add_argument("--version"); ap.add_argument("--date")
    a = ap.parse_args()
    prs = Presentation(a.deck)
    n, s = trainer_slide(prs)
    if s is None:
        print(f"{a.deck}: no Dr Alfred Ang trainer slide"); return 2
    ok, have, box = status(s)
    print(f"slide {n}: badges {have}; certifications {'current' if box is not None and ok else repr(box.text_frame.text[:70]) if box is not None else 'missing'}")
    if not a.fix:
        print("CURRENT" if ok else "STALE"); return 0 if ok else 1
    fix(s)
    if a.version:
        print("cover runs stamped:", stamp(prs, a.version, a.date))
    out = a.out or a.deck
    prs.save(out)
    ok2, have2, _ = status(trainer_slide(Presentation(out))[1])
    print(f"saved {out}: {'CURRENT' if ok2 else 'STILL STALE'} {have2}")
    return 0 if ok2 else 1


if __name__ == "__main__":
    sys.exit(main())
