# -*- coding: utf-8 -*-
"""The seventeen exam answers that print a single punctuation mark.

ansfix.py builds its map from the book automatically and missed these, so each
one is fixed here by id, with the answer text taken verbatim from the Exam
Questions Book (the line the book prints after the question) and stored in
ans17.json. Nothing is generated, and no pattern decides an answer.
"""
import glob, html, json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")
ANS = json.load(open(os.path.join(HERE, "ans17.json"), encoding="utf-8"))

fixed = 0
missing = []
for page in glob.glob(os.path.join(OUT, "exam", "*.html")):
    s = open(page, encoding="utf-8").read()
    orig = s
    for qid, text in ANS.items():
        m = re.search(r'(id="q%s".*?<div class="bar"[^>]*>\s*<span[^>]*>(?:<b>)?)(.*?)((?:</b>)?</span>)'
                      % re.escape(qid), s, re.S)
        if not m:
            missing.append(qid)
            continue
        s = s[:m.start(2)] + html.escape(text, quote=False) + s[m.end(2):]
        fixed += 1
    if s != orig:
        open(page, "w", encoding="utf-8").write(s)
print("ans17: %d answers written; %d ids not on any page" % (fixed, len(missing)))
