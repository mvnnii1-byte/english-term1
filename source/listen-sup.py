# -*- coding: utf-8 -*-
"""Superscript the printed footnote numbers on a listening page's passage.

The book prints a footnote marker glued to its word (nationwide1, expectations2).
The old extraction split some of them off with a space, so matching bare digits
is unsafe: real numbers (2023, 450, 68%) sit beside words too. This walks the
printed markers in reading order and superscripts the same word in the passage.
"""
import re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXP = Path("/tmp/exp402.txt")

REGION = {
    "l4": ("2. Listening text: Under Pressure", "Lesson 5 ·"),
}


def printed_markers(first, last):
    txt = EXP.read_text(encoding="utf-8", errors="ignore")
    i = txt.find(first)
    j = txt.find(last, i + len(first)) if last else len(txt)
    body = txt[i:j]
    out = []
    for w, n in re.findall(r"([A-Za-z][A-Za-z'’\-]*)(\d{1,2})(?=[\s,.;:)])", body):
        out.append((w, n))
    return out


def apply(lesson):
    path = HERE / "out" / lesson / "reading.html"
    s = path.read_text(encoding="utf-8")
    m = re.search(r'(<div class="passage[^"]*"[^>]*>)(.*?)(</div>)', s, re.S)
    if not m:
        print(lesson, "no passage div")
        return 0
    first, last = REGION[lesson]
    marks = printed_markers(first, last)
    body = m.group(2)
    cursor, done = 0, 0
    for w, n in marks:
        pat = re.compile(r"\b" + re.escape(w) + r"\s?" + n + r"(?=[\s,.;:)])")
        hit = pat.search(body, cursor)
        if not hit:
            continue
        body = body[:hit.start()] + w + "<sup>" + n + "</sup>" + body[hit.end():]
        cursor = hit.start() + len(w) + len(n) + 11
        done += 1
    s = s[:m.start(2)] + body + s[m.end(2):]
    path.write_text(s, encoding="utf-8")
    print(lesson, "superscripted", done, "of", len(marks))
    return done


if __name__ == "__main__":
    for lesson in sys.argv[1:]:
        apply(lesson)
