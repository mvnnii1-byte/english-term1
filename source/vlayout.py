# -*- coding: utf-8 -*-
"""The word card on the vocabulary pages: the word and its sound on one line,
the Arabic meaning on its own line, then the example sentence with its own
sound button, then the derivatives. One style rule per page, no markup change."""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")
CSS = ('<style id="vlayout">'
       '.armean{display:block}'
       '.armean .arv{display:block}'
       '.armean .src{display:block;margin-top:3px;font-size:9px;letter-spacing:.05em;'
       'text-transform:uppercase;color:var(--dim)}'
       '</style>')
n = 0
for i in range(1, 21):
    p = os.path.join(OUT, "l%d" % i, "vocab.html")
    if not os.path.exists(p):
        continue
    s = open(p, encoding="utf-8").read()
    if 'id="vlayout"' in s:
        continue
    s = s.replace("</head>", CSS + "</head>", 1)
    open(p, "w", encoding="utf-8").write(s)
    n += 1
print("vlayout: word card layout applied on", n, "vocabulary pages")
