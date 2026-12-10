# -*- coding: utf-8 -*-
"""Two of the vocabulary complaints from the 2319-row review.

The page-level source label on the vocabulary pages from lesson 5 on pointed at
the previous lesson's pages. Each now carries the pages the book prints for its
own lesson. And one junk row on lesson 20 had swallowed a table header
("Word affordable commitment determination", no Arabic, a sentence made of
antonyms); it is removed.
"""
import os, re

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")

PAGES = {5: "pp117-120", 6: "pp133-137", 7: "pp151-154", 8: "pp167-169", 9: "pp193-195",
         10: "pp211-213", 11: "pp228-230", 12: "pp243-245", 13: "pp263-265", 14: "pp281-283",
         15: "pp299-300", 16: "pp315-317", 17: "pp339-342", 18: "pp356-359", 19: "pp373-374",
         20: "pp388-389"}

n = 0
for lesson, rng in PAGES.items():
    p = os.path.join(OUT, "l%d" % lesson, "vocab.html")
    if not os.path.exists(p):
        print("pagefix: no l%d" % lesson); continue
    s = open(p, encoding="utf-8").read()
    new = re.sub(r'(<div class="block-h"><span class="ins" dir="ltr">Vocabulary: word tables</span>'
                 r'<span class="ins">)[^<]*(</span>)', lambda m: m.group(1) + rng + m.group(2), s, count=1)
    if new != s:
        open(p, "w", encoding="utf-8").write(new)
        n += 1
print("pagefix: page labels corrected on", n, "vocabulary pages")

# the junk row on lesson 20
p = os.path.join(OUT, "l20", "vocab.html")
s = open(p, encoding="utf-8").read()
m = re.search(r'<div class="vw" data-w="word affordable commitment determination">.*?</div>\s*(?=<div class="vw"|</div>)',
              s, re.S)
if m:
    s = s[:m.start()] + s[m.end():]
    open(p, "w", encoding="utf-8").write(s)
    print("pagefix: removed the junk row on l20")
else:
    print("pagefix: junk row not found")
