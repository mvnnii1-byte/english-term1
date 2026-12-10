# -*- coding: utf-8 -*-
"""Every exam answer on every exam page: an answer that prints less than three
characters, or prints nothing but punctuation, is a defect. Multiple-choice
items are checked too (their answer is a letter or a word), but a short letter
is not a defect there.

Runs over every <article> element whatever its class, because the pages carry
several (class="q", class="q open", ...).
"""
import glob, html, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")

bad = []
total = 0
for page in sorted(glob.glob(os.path.join(OUT, "exam", "*.html"))):
    s = open(page, encoding="utf-8").read()
    for art in re.finditer(r"<article\b([^>]*)>(.*?)</article>", s, re.S):
        attrs, body = art.group(1), art.group(2)
        qid = re.search(r'id="q([^"]+)"', attrs)
        qid = qid.group(1) if qid else "?"
        mcq = 'class="opts"' in body
        m = re.search(r'<div class="bar"[^>]*>\s*<span[^>]*>(?:<b>)?(.*?)(?:</b>)?</span>', body, re.S)
        ans = html.unescape(re.sub("<[^>]+>", "", m.group(1))).strip() if m else ""
        total += 1
        if not ans:
            bad.append((os.path.basename(page), qid, "EMPTY", "mcq" if mcq else "open"))
        elif not re.search(r"[A-Za-z0-9\u0600-\u06FF]", ans):
            bad.append((os.path.basename(page), qid, repr(ans[:20]), "mcq" if mcq else "open"))
        elif not mcq and len(ans) < 3:
            bad.append((os.path.basename(page), qid, repr(ans[:20]), "open"))
print("exam answers checked:", total)
print("SHORT_OR_PUNCT_ONLY =", len(bad))
for row in bad:
    print("   ", row)
