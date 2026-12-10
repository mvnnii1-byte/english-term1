# -*- coding: utf-8 -*-
"""Two labelling fixes the grammar audit found.

1. l2/grammar.html: the p57 Grammar in Context item B carried the same answer as
   the Guide Answer Book prints, but labelled as ours. It is the book's.
2. l19/grammar.html: the counter still said four rules after the page was split
   into seven headed points.
"""
import os, re

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")

p = os.path.join(OUT, "l2", "grammar.html")
s = open(p, encoding="utf-8").read()
m = re.search(r'<article[^>]*id="qL2R-2".*?</article>', s, re.S)
if m:
    art = m.group(0)
    new = art.replace("Our answer · written by us", "From the book · the book answer")
    new = new.replace("Show our answer", "Show the book answer")
    if new != art:
        s = s[:m.start()] + new + s[m.end():]
        open(p, "w", encoding="utf-8").write(s)
        print("grammarfix2: p57 item B now labelled as the book's")
    else:
        print("grammarfix2: p57 item B already labelled")

p = os.path.join(OUT, "l19", "grammar.html")
s = open(p, encoding="utf-8").read()
if "4 rules in this lesson" in s:
    s = s.replace("4 rules in this lesson", "7 rules in this lesson")
    open(p, "w", encoding="utf-8").write(s)
    print("grammarfix2: L19 counter now says seven")
else:
    print("grammarfix2: L19 counter already right")
