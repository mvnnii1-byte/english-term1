# -*- coding: utf-8 -*-
"""Unit 1 assessments, Exam Questions Book p36: the five-blank answer was cut to one.

The book prints: 1. who follow 2. Choosing 3. encouraged 4. that reduces / reducing
5. who practice.  The page showed only "who practice", and its prompt was our own
wording instead of the book's instruction.
"""
import os, re
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
P = os.path.join(OUT, "exam", "unit1-assessments.html")

INSTR = "Complete the following text with the appropriate structure."
KEY = "1. who follow · 2. Choosing · 3. encouraged · 4. that reduces / reducing · 5. who practice"

s = open(P, encoding="utf-8").read()
m = re.search(r'<article[^>]*data-id="A1-4-1[^"]*".*?</article>', s, re.S)
if not m:
    print("unit1assess: item not found")
else:
    art = m.group(0)
    new = art.replace("Write the correct form for blanks 1 to 5", INSTR)
    new = re.sub(r'(<div class="bar" dir="ltr"><span>)[^<]*(</span>)', r'\g<1>' + KEY + r'\2', new, count=1)
    if new == art:
        print("unit1assess: nothing to change (already fixed)")
    else:
        s = s[:m.start()] + new + s[m.end():]
        open(P, "w", encoding="utf-8").write(s)
        print("unit1assess: five-blank answer restored, book instruction used")
