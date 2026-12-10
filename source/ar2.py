# -*- coding: utf-8 -*-
"""Two cards whose Arabic the book does print, so the "no Arabic" note goes.

The Explanation Book prints "take up (phr v) ‫يبدأ هواية‬" (printed page 92) and
"overcome (v) ‫يتغلب على‬" (printed page 91). The cards carried the book's
collocations but no Arabic, so collnote.py had told the reader the book prints
none. Both now carry the book's own Arabic, and the note is removed.
"""
import glob, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")

AR = {"take up": "يبدأ هواية", "overcome": "يتغلب على"}

fixed = 0
for page in glob.glob(os.path.join(OUT, "l*", "vocab.html")):
    s = open(page, encoding="utf-8").read()
    orig = s
    for word, ar in AR.items():
        m = re.search(r'(<div class="vw" data-w="%s">)(.*?)(?=<div class="vw" data-w="|</div></div>|\Z)'
                      % re.escape(word), s, re.S)
        if not m:
            continue
        body = m.group(2)
        if 'class="arv"' in body:
            continue
        body = re.sub(r'<div class="arnone">.*?</div>', '', body, flags=re.S)
        body = re.sub(r'(<div class="srcrow">)',
                      '<div class="armean"><span class="arv">%s</span></div>\\1' % ar, body, count=1)
        if 'class="armean"' not in body:      # no source row: put it after the collocations
            body = re.sub(r'(<div class="coll">.*?</div>)', r'\1<div class="armean"><span class="arv">%s</span></div>' % ar,
                          body, count=1, flags=re.S)
        s = s[:m.start()] + m.group(1) + body + s[m.end():]
        fixed += 1
    if s != orig:
        open(page, "w", encoding="utf-8").write(s)
print("ar2: %d cards now carry the book's Arabic" % fixed)
