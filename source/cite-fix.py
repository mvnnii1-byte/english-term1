# -*- coding: utf-8 -*-
"""Point every reading page's "Explanation Book · pN" label at the pages the passage is printed on.

The label was carried over from an older edition through a page map that turned
out to be wrong. The ranges below were read off the printed book: for each
lesson the passage's opening sentence sits on the first page of the range and
the rest of the passage inside it. This step checks that before it writes the
label, so a wrong range is reported instead of published.
"""
import re
from html import unescape
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "out"
EXP = Path("/tmp/exp402.txt")

# lesson: (first printed page, last printed page)
CITE = {
    "l1": (5, 6), "l2": (34, 35), "l3": (62, 63), "l4": (84, 85),
    "l5": (115, 116), "l6": (131, 132), "l7": (149, 150), "l8": (165, 166),
    "l9": (191, 191), "l10": (209, 210), "l11": (226, 227), "l12": (241, 242),
    "l13": (261, 263), "l14": (279, 280), "l15": (297, 298), "l16": (313, 314),
    "l17": (337, 339), "l18": (354, 356), "l19": (371, 372), "l20": (386, 387),
}

CUT = ("key facts for the exam", "think in english", "our addition", "glossary", "at a glance")


def norm(t):
    t = unescape(t)
    for a, b in ((chr(8217), "'"), (chr(8216), "'"), (chr(8220), '"'), (chr(8221), '"'),
                 (chr(8212), " "), (chr(8213), " ")):
        t = t.replace(a, b)
    t = re.sub(r"<sup>\d{1,2}</sup>", "", t)
    t = re.sub(r"<[^>]+>", " ", t)
    t = re.sub(r"(?<=[A-Za-z])\d{1,2}\b", "", t)
    t = re.sub(r"[^A-Za-z' ]+", " ", t)
    return " ".join(t.lower().split())


def passage_text(html):
    m = re.search(r'<div class="passage[^"]*"[^>]*>(.*?)</div>', html, re.S)
    t = norm(m.group(1)) if m else ""
    if not t:
        m2 = re.search(r'<div class="bpart">(.*?)<div class="qgroup">', html, re.S)
        t = norm(m2.group(1)) if m2 else ""
    k = t.find("questions are set on it")
    if k >= 0:
        t = t[k + len("questions are set on it"):]
    for c in CUT:
        j = t.find(c)
        if j > 0:
            t = t[:j]
    return t


def main():
    pages = [norm(p) for p in EXP.read_text(encoding="utf-8", errors="ignore").split("\f")] if EXP.is_file() else []
    fixed = bad = 0
    for n in range(1, 21):
        lesson = "l%d" % n
        page = OUT / lesson / "reading.html"
        if not page.is_file():
            continue
        s = page.read_text(encoding="utf-8", errors="ignore")
        a, b = CITE[lesson]
        cite = ("p%d" % a) if a == b else ("pp%d-%d" % (a, b))
        want = "Explanation Book " + chr(183) + " " + cite
        ws = passage_text(s).split()
        if pages and len(ws) > 20:
            rng = " ".join(pages[a + 1:b + 2]) if b + 2 <= len(pages) else ""
            opens = " ".join(ws[:12]) in (pages[a + 1] if a + 1 < len(pages) else "")
            wins = [" ".join(ws[i:i + 10]) for i in range(0, max(1, len(ws) - 10), 10)]
            cov = sum(1 for w in wins if w in rng) / max(1, len(wins))
            if not opens or cov < 0.80:
                print("cite-fix: %s NOT verified (opening on p%d: %s, coverage %.2f) - label left alone"
                      % (lesson, a, opens, cov))
                bad += 1
                continue
        m = re.search(r'<div class="passage[^"]*"[^>]*>', s)
        if m:
            bstart = s.rfind('<div class="bpart">', 0, m.start())
            bstart = 0 if bstart < 0 else bstart
            head = s[bstart:m.start()]
            tail = s[m.start():]
        else:
            # l1 has no passage div: its block header carries the label
            bstart = s.find('<div class="bpart">')
            if bstart < 0:
                print("cite-fix: %s has no block to label" % lesson)
                bad += 1
                continue
            nxt = s.find('<div class="bpart">', bstart + 1)
            head = s[bstart:nxt if nxt > 0 else len(s)]
            tail = s[nxt if nxt > 0 else len(s):]
        head2 = re.sub(r"(Explanation Book|Exam Questions Book) " + chr(183) + r" p{1,2}\d{1,3}(?:[\u2013-]\d+)?(?:,\s*p{0,2}\d{1,3}(?:[\u2013-]\d+)?)*",
                       lambda _mm: want, head, count=1)
        if head2 != head:
            s = s[:bstart] + head2 + tail
            page.write_text(s, encoding="utf-8")
            fixed += 1
    print("cite-fix: %d labels written, %d unverified" % (fixed, bad))


if __name__ == "__main__":
    main()
