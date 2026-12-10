# -*- coding: utf-8 -*-
"""Items whose options are printed only in Arabic.

The Exam Questions Book prints these as "choose the correct Arabic translation"
with four Arabic options. Its Arabic font is not embedded, so every page renders
the options as empty boxes and the extracted text comes out in visual order.
None of them appears in the Explanation Book, so there is no second printing to
read. The scrambled Arabic is removed, the English prompt stays as a written
question, and the page names the printed page where the options are.
"""
import os, re

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")

ITEMS = {
    "A2-17-2": ("A structural barrier may limit a young person\u2019s choices even "
                "when that person is highly motivated to live healthily.", "99",
                "exam/unit2-assessments.html"),
    "A5-15-1": ("Institutions can widen genuine choice by removing barriers, but "
                "individuals are still responsible for the decisions they make within "
                "those opportunities.", "250", "exam/unit5-assessments.html"),
    "A5-14-2-4": ("Renewable energy can reduce dependence on fossil fuels, although "
                  "large-scale transition also requires investment, infrastructure, "
                  "and reliable storage.", "250", "exam/unit5-assessments.html"),
}

NOTE = ('<p class="noar">The four Arabic options are printed in the book on page %s. '
        'They are not available as text here. Check them in your book.</p>')
ANS = ('Reference: the four Arabic options are printed on page %s of the Exam '
       'Questions Book.')

for qid, (prompt, page, rel) in ITEMS.items():
    path = os.path.join(OUT, rel)
    if not os.path.exists(path):
        print("artrans:", qid, "page missing")
        continue
    s = open(path, encoding="utf-8").read()
    m = re.search(r'(<article[^>]*id="q%s".*?</article>)' % re.escape(qid), s, re.S)
    if not m:
        print("artrans:", qid, "not on page")
        continue
    art = m.group(1)
    new = re.sub(r'<p class="stem">.*?</p>',
                 '<p class="stem">%s</p>%s' % (prompt, NOTE % page), art, count=1, flags=re.S)
    new = re.sub(r'(<div class="bar"[^>]*>\s*<span[^>]*>)(?:<b>)?.*?(?:</b>)?(</span>)',
                 lambda mm: mm.group(1) + (ANS % page) + mm.group(2), new, count=1, flags=re.S)
    if new != art:
        s = s.replace(art, new, 1)
        open(path, "w", encoding="utf-8").write(s)
        print("artrans:", qid, "rewritten")
    else:
        print("artrans:", qid, "unchanged")
