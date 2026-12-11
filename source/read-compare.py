# -*- coding: utf-8 -*-
"""Compare each reading page's passage with the printed page, word for word."""
import re, sys, difflib
from html import unescape
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXP = Path("/tmp/exp402.txt")
EXAM = next((Path(x) for x in ("/tmp/qb2.txt", "/tmp/book_SparklesExamQuestionsBookTermpdf.txt") if Path(x).is_file()), None)


def norm(t):
    t = unescape(t)
    t = t.replace("\u2019", "'").replace("\u2018", "'").replace("\u201c", '"').replace("\u201d", '"')
    t = t.replace("\u2014", " ").replace("\u2013", " ")
    t = re.sub(r"<sup>\d{1,2}</sup>", "", t)
    t = re.sub(r"<[^>]+>", " ", t)
    t = re.sub(r"(?<=[A-Za-z])\d{1,2}\b", "", t)
    t = re.sub(r"[^A-Za-z' ]+", " ", t)
    return " ".join(t.lower().split())


def passage(path):
    s = path.read_text(encoding="utf-8", errors="ignore")
    m = re.search(r'<div class="passage[^"]*"[^>]*>(.*?)</div>', s, re.S)
    return norm(m.group(1)) if m else ""


def find_printed(probe, book):
    words = probe.split()
    for n in (12, 9, 6):
        key = " ".join(words[:n])
        if len(key) < 15:
            continue
        i = book.find(key)
        if i >= 0:
            return i
    return -1


def main():
    exp = norm(EXP.read_text(encoding="utf-8", errors="ignore"))
    exam = norm(EXAM.read_text(encoding="utf-8", errors="ignore")) if EXAM else ""
    rows = []
    for n in range(1, 21):
        p = HERE / "out" / ("l%d" % n) / "reading.html"
        if not p.is_file():
            continue
        site = passage(p)
        if not site:
            rows.append((n, 0, 0, 0, "no passage div"))
            continue
        best = None
        for book, tag in ((exp, "exp"), (exam, "q")):
            i = find_printed(site, book)
            if i < 0:
                continue
            printed = book[i:i + len(site) * 3]
            sm = difflib.SequenceMatcher(None, site.split(), printed.split())
            score = sm.ratio()
            if best is None or score > best[0]:
                best = (score, tag, i, sm)
        if not best:
            rows.append((n, len(site.split()), 0, 0, "not found in either book"))
            continue
        score, tag, i, sm = best
        missing = extra = 0
        for op, a1, a2, b1, b2 in sm.get_opcodes():
            if op in ("delete", "replace"):
                missing += a2 - a1
            if op in ("insert", "replace"):
                extra += b2 - b1
        rows.append((n, len(site.split()), round(score, 3), missing, tag))
    for r in rows:
        print("l%-3s words %-5s match %-6s words-not-in-print %-4s book %s" % r)


if __name__ == "__main__":
    main()
