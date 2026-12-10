# -*- coding: utf-8 -*-
"""The page label on lesson 3's grammar block.

The block is the book's own section 8, "Verb patterns: Verbs that change
meaning", which starts on printed page 76 and prints its table on page 77. The
label passes upstream guess from the text and land on another page that repeats
the same examples, so this runs last and writes the printed pages the book's own
footers show.
"""
import os, re

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
P = os.path.join(OUT, "l3", "grammar.html")
LABEL = "Explanation Book \u00b7 pp76-77"

RX = re.compile(r'(<span class="ins">)Explanation Book \u00b7 p[0-9-]+(</span>'
                r'<span class="ins" dir="ltr">Verb patterns)', re.S)


def run():
    if not os.path.exists(P):
        print("l3label: no l3 grammar page")
        return
    s = open(P, encoding="utf-8").read()
    new, n = RX.subn(lambda m: m.group(1) + LABEL + m.group(2), s, count=1)
    if n:
        open(P, "w", encoding="utf-8").write(new)
    print("l3label: %d label(s) set to %s" % (n, LABEL))


if __name__ == "__main__":
    run()
