# -*- coding: utf-8 -*-
"""Point every reading page's "Explanation Book · pN" at the pages the passage is really printed on.

The citation was carried over from an older edition and mapped by a table that
turned out to be wrong for at least two lessons. This finds the passage in the
printed book by its opening words, then by its closing words, and rewrites the
label with the printed page numbers those two land on.
"""
import re, sys
from html import unescape
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "out"
EXP = Path("/tmp/exp402.txt")
EXAM = Path("/tmp/qb2.txt")


def norm(t):
    t = unescape(t)
    t = t.replace("\u2019", "'").replace("\u2018", "'").replace("\u201c", '"').replace("\u201d", '"')
    t = t.replace("\u2014", " ").replace("\u2013", " ")
    t = re.sub(r"<sup>\d{1,2}</sup>", "", t)
    t = re.sub(r"<[^>]+>", " ", t)
    t = re.sub(r"(?<=[A-Za-z])\d{1,2}\b", "", t)
    t = re.sub(r"[^A-Za-z' ]+", " ", t)
    return " ".join(t.lower().split())


def pages_of(path):
    if not path.is_file():
        return []
    return [norm(p) for p in path.read_text(encoding="utf-8", errors="ignore").split("\f")]


def locate(pages, probe):
    words = probe.split()
    for n in (12, 9, 6):
        key = " ".join(words[:n])
        if len(key) < 15:
            continue
        for i, pg in enumerate(pages):
            if key in pg:
                return i
    return -1


def main():
    books = [("exp", pages_of(EXP)), ("exam", pages_of(EXAM))]
    fixed = 0
    for n in range(1, 21):
        page = OUT / ("l%d" % n) / "reading.html"
        if not page.is_file():
            continue
        s = page.read_text(encoding="utf-8", errors="ignore")
        m = re.search(r'(<div class="passage[^"]*"[^>]*>)(.*?)(</div>)', s, re.S)
        if not m:
            print("l%-3d no passage div" % n)
            continue
        text = norm(m.group(2))
        ws = text.split()
        if len(ws) < 20:
            continue
        best = None
        for tag, pages in books:
            if not pages:
                continue
            first = locate(pages, " ".join(ws[:14]))
            if first < 0:
                continue
            tail = " ".join(ws[-8:])
            last = first
            for i in range(first, min(first + 4, len(pages))):
                if tail in pages[i]:
                    last = i
                    break
            span = (first, last)
            if best is None:
                best = (tag, span)
        if not best:
            print("l%-3d passage not found in the printed books" % n)
            continue
        tag, (first, last) = best
        # pdf index -> printed page number
        p1, p2 = first - 1, last - 1
        cite = ("p%d" % p1) if p1 == p2 else ("pp%d-%d" % (p1, p2))
        book = "Explanation Book" if tag == "exp" else "Exam Questions Book"
        want = book + " " + chr(183) + " " + cite
        # rewrite only the label inside the block that holds the passage
        start = s.rfind('<div class="bpart">', 0, m.start())
        head = s[start if start >= 0 else 0:m.start()]
        new_head = re.sub(r"(Explanation Book|Exam Questions Book) \u00b7 p\d{1,3}(?:[\u2013-]\d+)?", lambda _m: want, head, count=1)
        if new_head != head:
            s = s[:start if start >= 0 else 0] + new_head + s[m.start():]
            page.write_text(s, encoding="utf-8")
            fixed += 1
            print("l%-3d cited %s (printed pages of the passage)" % (n, cite))
    print("cite-fix: %d pages relabelled" % fixed)


if __name__ == "__main__":
    main()
