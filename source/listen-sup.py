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
    "l4": ("2. Listening text: Under Pressure", r"\n\s*Lesson \d+ ·"),
    "l2": ("2. Reading: Habits for a Healthy Lifestyle", r"\n\s*Lesson \d+ ·"),
    "l3": ("2. Reading: Perspectives on Responsibility and Well-being", r"\n\s*Lesson \d+ ·"),
    "l6": ("2. Reading text: Creative Arts as Leisure Activities", r"\n\s*Lesson \d+ ·"),
    "l13": ("2. Reading text: The Causes of Food Waste in Egyptian Homes", r"\n\s*Lesson \d+ ·"),
    "l17": ("2. Reading text: The Climate Crisis", r"\n\s*Lesson \d+ ·"),
}


def printed_markers(first, last):
    txt = EXP.read_text(encoding="utf-8", errors="ignore")
    i = txt.find(first)
    if last.startswith("\\n") or last.startswith("\\s"):
        m = re.search(last, txt[i + len(first):])
        j = i + len(first) + m.start() if m else len(txt)
    else:
        j = txt.find(last, i + len(first)) if last else len(txt)
    body = txt[i:j]
    out = []
    for w, n in re.findall(r"([A-Za-z][A-Za-z'’\-]*)(\d{1,2})(?=[\s,.;:)])", body):
        out.append((w, n))
    return out


TARGET = {"l4": "reading.html"}


def apply(lesson):
    path = HERE / "out" / lesson / TARGET.get(lesson, "listening.html")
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
        # the printed marker may already be a sup, may survive as a bare digit,
        # or may have been lost by the old extraction; handle all three
        pat = re.compile(r"\b" + re.escape(w) + r"(<sup>\d{1,2}</sup>|\s?\d{1,2})?(?=[\s,.;:)])")
        hit = pat.search(body, cursor)
        if not hit:
            continue
        got = hit.group(1) or ""
        if got.startswith("<sup>"):
            cursor = hit.end()
            continue
        if got.strip() and got.strip() != n:
            cursor = hit.end()
            continue
        repl = w + "<sup>" + n + "</sup>"
        body = body[:hit.start()] + repl + body[hit.end():]
        cursor = hit.start() + len(repl)
        done += 1
    s = s[:m.start(2)] + body + s[m.end(2):]
    if lesson == "l4" and "no separate reading text" not in s:
        label = ('<p class="bp" dir="ltr"><small>Our note</small><br>This lesson has no separate '
                 'reading text. The text below is the listening text of this lesson, printed in the '
                 'Explanation Book under Lesson 4 \u00b7 Living Under Pressure, pp83-84, and the '
                 'listening questions are set on it.</p>')
        s = re.sub(r'(<div class="passage[^"]*"[^>]*>)', r'\1' + label, s, count=1)
    path.write_text(s, encoding="utf-8")
    print(lesson, "superscripted", done, "of", len(marks))
    return done


if __name__ == "__main__":
    for lesson in sys.argv[1:]:
        apply(lesson)
