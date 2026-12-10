# -*- coding: utf-8 -*-
"""Remove the placeholder rows ("Blank (1)" ... "Blank (5)").

They are the leftovers of a fill-in-the-blank parse: the sentence never made it
into the page, so all the student sees is the word "Blank" over four options.
The audit lists them in six files.
"""
import os, re

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")
FILES = ["l1/grammar.html", "l4/grammar.html", "l2/grammar.html",
         "unit1-summative.html", "exam/unit2.html", "exam/unit3.html"]

total = 0
for rel in FILES:
    p = os.path.join(OUT, rel)
    if not os.path.exists(p):
        print("blanks: missing", rel); continue
    s = open(p, encoding="utf-8").read()
    n = 0
    def drop(m):
        global n
        art = m.group(0)
        if re.search(r'<p class="stem">\s*Blank \(\d\)\s*</p>', art):
            n += 1
            return ""
        return art
    s2 = re.sub(r'<article[^>]*>.*?</article>', drop, s, flags=re.S)
    # a real question whose stem kept the parse prefix: "Blank (5) Find the mistakes ..."
    s2 = re.sub(r'(<p class="stem">\s*)Blank \(\d\)\s+(?=\S)', r'\1', s2)
    s2 = re.sub(r'(<div class="bar"[^>]*><span>\s*)Blank \(\d\)\s+(?=\S)', r'\1', s2)
    if n:
        open(p, "w", encoding="utf-8").write(s2)
    print("blanks: removed %d from %s" % (n, rel))
    total += n
print("blanks: %d placeholder rows removed" % total)
