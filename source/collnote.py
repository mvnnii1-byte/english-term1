# -*- coding: utf-8 -*-
"""Cards that carry the book's collocation list and no Arabic.

The book prints its collocation tables as word + collocates only: printed page
93, for example, lists "provide support, counselling, guidance, access" and
"reduce stress, anxiety, pressure, the risk" with no Arabic beside them. The
card said nothing, which reads as a missing translation, so it now says what
the book does. Nothing is added to the card itself.
"""
import glob, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")

NOTE = ('<div class="arnone">No Arabic here: the book prints this collocation '
        'list without a translation.</div>')

CARD = re.compile(r'<div class="vw" data-w="[^"]*">.*?(?=<div class="vw"|</div></div>|\Z)', re.S)

added = 0
for page in sorted(glob.glob(os.path.join(OUT, "l*", "vocab.html"))):
    s = open(page, encoding="utf-8").read()
    out = []
    pos = 0
    changed = False
    for m in CARD.finditer(s):
        body = m.group(0)
        if ('class="arv"' in body or 'arnone' in body
                or 'From the book' not in body):
            continue
        if 'class="coll' not in body:
            continue
        # insert the note right after the source row
        new = re.sub(r'(<div class="srcrow">.*?</div>)', r'\1' + NOTE, body, count=1, flags=re.S)
        if new != body:
            out.append((m.start(), m.end(), new))
            changed = True
    for start, end, new in reversed(out):
        s = s[:start] + new + s[end:]
    if changed:
        open(page, "w", encoding="utf-8").write(s)
        added += len(out)
print("collnote: %d cards now say the book prints no Arabic" % added)
