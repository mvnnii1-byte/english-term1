# -*- coding: utf-8 -*-
"""Unit 5, printed p159: the vocabulary exercise is a match, not six fill-ins.

The page carried "awareness -> ......" six times, which turns a matching task
into six one-word blanks. The book prints the words beside meanings a-f; that is
what this restores, with the book's answers behind the reveal.
"""
import os, re

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")
P = os.path.join(OUT, "exam", "unit5.html")

WORDS = ["awareness", "sustainability", "initiative", "recycling", "emissions", "efficiency"]
MEANINGS = [("a", "the process of converting waste materials into new, reusable products"),
            ("b", "a plan or program introduced to achieve a specific goal"),
            ("c", "gases released into the atmosphere, especially those causing pollution"),
            ("d", "the ability to perform a task with minimum waste of time and resources"),
            ("e", "the state of knowing about and understanding a particular issue"),
            ("f", "the ability to meet present needs without harming future generations")]
KEY = {"awareness": "e", "sustainability": "f", "initiative": "b",
       "recycling": "a", "emissions": "c", "efficiency": "d"}

s = open(P, encoding="utf-8").read()
if 'id="q5.3.match"' in s:
    print("unit5match: already a match exercise")
else:
    ids = ["5.3.21", "5.3.22", "5.3.23", "5.3.24", "5.3.25", "5.3.26"]
    start = None
    for qid in ids:
        m = re.search(r'<article[^>]*data-id="%s".*?</article>' % re.escape(qid), s, re.S)
        if not m:
            continue
        if start is None:
            start = m.start()
        s = s[:m.start()] + s[m.end():]
    meanings = "".join('<p class="bp"><b>%s.</b> %s</p>' % (l, t) for l, t in MEANINGS)
    rows = "".join('<p class="bp"><b>%s</b> ...... <input class="wans" type="text" inputmode="latin" '
                   'aria-label="letter for %s" style="max-width:90px"></p>' % (w, w) for w in WORDS)
    answer = ", ".join("%s → %s" % (w, KEY[w]) for w in WORDS)
    art = ('<article class="q qopen" data-kind="open" data-id="5.3.match" id="q5.3.match">'
           '<div class="ins" dir="ltr">5.3.21-26</div>'
           '<p class="stem">Match the words with their meanings: write the letter (a-f) beside each word.</p>'
           '<div class="meanings">%s</div>%s'
           '<button class="btn-step rev" type="button">Show the book answer</button>'
           '<div class="ans" data-panel style="display:none"><div class="ins">From the book · Exam Questions '
           'Book answers</div><div class="bar" dir="ltr"><span>%s</span><span class="verdict"></span></div>'
           '<div class="self"><span class="ins">Rate yourself</span>'
           '<button class="btn-step" type="button" data-self="ok">I got it right</button>'
           '<button class="btn-step" type="button" data-self="no">I got it wrong</button></div></div></article>'
           % (meanings, rows, answer))
    if start is None:
        print("unit5match: the six fill-ins were not found")
    else:
        s = s[:start] + art + s[start:]
        print("unit5match: six fill-ins replaced by the book's match exercise")
open(P, "w", encoding="utf-8").write(s)
