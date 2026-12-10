# -*- coding: utf-8 -*-
"""A5-14-3: the one bilingual item whose options cannot be published.

The book prints the four Arabic options for this item, but the PDF's Arabic
font is not embedded: every page renders them as empty boxes (checked by
rendering printed page 266 to an image at 150 dpi), so they cannot be read by
eye, and the extracted text comes out in visual order, which is not Arabic a
reader can use. The English prompt stays as a written question, the scrambled
Arabic is removed, and the page says plainly where the options are.
"""
import os, re

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = os.path.join(HERE, "out", "exam", "unit5-assessments.html")

PROMPT = ("Scientific curiosity can lead to important discoveries, but evidence "
          "from the story also shows that curiosity without practical caution may "
          "create serious danger.")

NOTE = ('<p class="noar">The four options (a to d) are printed in Arabic in the '
        'book. They are not available as text here: the book\u2019s page does not '
        'give them as readable text. Answer from the book\u2019s page.</p>')

ANSWER = ('Options a to d are printed in Arabic in the book and are not available '
          'as text here.')

if not os.path.exists(PAGE):
    print("a5143: page missing")
    raise SystemExit
s = open(PAGE, encoding="utf-8").read()
m = re.search(r'(<article[^>]*id="qA5-14-3".*?</article>)', s, re.S)
if not m:
    print("a5143: item not on the page")
    raise SystemExit
art = m.group(1)
new = art
# 1. the stem: the English prompt, then the note; the scrambled Arabic goes
new = re.sub(r'<p class="stem">.*?</p>',
             '<p class="stem">%s</p>%s' % (PROMPT, NOTE), new, count=1, flags=re.S)
# 2. the answer bar says where the options are instead of a bare letter
new = re.sub(r'(<div class="bar"[^>]*>\s*<span[^>]*>)(?:<b>)?.*?(?:</b>)?(</span>)',
             lambda mm: mm.group(1) + ANSWER + mm.group(2), new, count=1, flags=re.S)
if new != art:
    s = s.replace(art, new, 1)
    open(PAGE, "w", encoding="utf-8").write(s)
    print("a5143: item rewritten")
else:
    print("a5143: nothing to change")
