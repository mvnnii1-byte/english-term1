# -*- coding: utf-8 -*-
"""The two exercises on p250 of the Final Review, with the book's own headings.

The page dropped the exercise headings, so the student saw 1, 1, 2, 3 with no
explanation. The book prints:

  1. Translation - Choose the correct translation from a, b, c, or d.  (items 1-3)
  2. Choose the correct answer from a, b, c, or d.                     (items 1-5)

Item 1 of exercise 2 is "Which statement best captures the idea of shared
responsibility?", so it sits under exercise 2, not with the translations.
"""
import os, re

HERE = os.path.dirname(os.path.abspath(__file__))
p = os.path.join(HERE, "out", "exam", "unit5-assessments.html")
s = open(p, encoding="utf-8").read()

def head(txt):
    return ('<div class="bpart"><div class="block-h"><span class="ins">Exam Questions Book · p250</span>'
            '<span class="ins" dir="ltr">%s</span></div></div>' % txt)

EX1 = head("1. Translation — Choose the correct translation from a, b, c, or d.")
EX2 = head("2. Choose the correct answer from a, b, c, or d.")

if "1. Translation" in s:
    print("p250fix: the two headings are already on the page")
else:
    def cut(qid):
        global s
        m = re.search(r'<article[^>]*id="q%s".*?</article>' % re.escape(qid), s, re.S)
        if not m:
            print("p250fix: missing", qid)
            return ""
        a = m.group(0)
        s = s[:m.start()] + s[m.end():]
        return a

    ex1_items = [cut(q) for q in ("A5-15-1", "A5-14-2-4", "A5-14-3")]
    ex2_items = [cut(q) for q in ("A5-15-1-2", "A5-15-2", "A5-15-3", "A5-15-4", "A5-15-5")]

    # the reading task on p259 goes back to its own number
    for i, a in enumerate(ex1_items + ex2_items):
        pass

    m = re.search(r'<div class="bpart"><div class="block-h"><span class="ins">Exam Questions Book · p250</span>'
                  r'<span class="ins" dir="ltr">Final Review – Units 1–5</span></div></div>', s)
    if not m:
        print("p250fix: Final Review heading not found")
    else:
        block = EX1 + "".join(ex1_items) + EX2 + "".join(ex2_items)
        s = s[:m.end()] + block + s[m.end():]
        print("p250fix: exercise 1 with", len([x for x in ex1_items if x]), "items and exercise 2 with",
              len([x for x in ex2_items if x]), "items placed under the Final Review heading")

# the reading task on p259 is item 3 again
s = s.replace('<div class="ins" dir="ltr">Read and answer</div>', '<div class="ins" dir="ltr">3</div>')
open(p, "w", encoding="utf-8").write(s)
