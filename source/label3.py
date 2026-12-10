# -*- coding: utf-8 -*-
"""Answer bars say where the answer really comes from.

The review found two labels that claimed more than the books give:
  * the 207 story questions were stamped "Answer from the Answer Book", but the
    Guide Answer Book prints no story answers at all - those answers are ours;
  * the reading questions in l9 and l10-l14, l17 were printed as open questions
    and we turned them into multiple choice and chose the answers - the badge
    said "From the book".
Both now say "Our answer". Everything the books do print keeps its own label.
"""
import glob
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")
READING = [9, 10, 11, 12, 13, 14, 17]
OURS = "Our answer"


def main():
    n_story = n_read = 0
    for f in sorted(glob.glob(OUT + "/story/*.html")):
        s = open(f, encoding="utf-8").read()
        s2, k = re.subn(r"Answer from the Answer Book\.?", OURS, s)
        if k:
            open(f, "w", encoding="utf-8").write(s2)
            n_story += k
    for n in READING:
        f = os.path.join(OUT, "l%d" % n, "reading.html")
        if not os.path.exists(f):
            continue
        s = open(f, encoding="utf-8").read()
        s2, k = re.subn(r'<div class="ins">From the book</div>',
                        '<div class="ins">%s</div>' % OURS, s)
        if k:
            open(f, "w", encoding="utf-8").write(s2)
            n_read += k
    print("label3: story answers marked ours %d, reading answers marked ours %d" % (n_story, n_read))


if __name__ == "__main__":
    main()
