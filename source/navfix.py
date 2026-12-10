# -*- coding: utf-8 -*-
"""The drawer's "lesson page" link must stay inside the lesson folder."""
import glob
import os
import re

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")


def run():
    n = 0
    for fp in sorted(glob.glob(os.path.join(OUT, "l*", "index.html"))):
        u = (int(re.search(r"/l(\d+)/", fp).group(1)) - 1) // 4 + 1
        s = open(fp, encoding="utf-8").read()
        o = s
        s = s.replace('<div class="mfoot"><a href="../index.html">صفحة الدرس</a>',
                      '<div class="mfoot"><a href="./index.html">صفحة الدرس</a>')
        s = re.sub(r'(<div class="mfoot"><a href="\./index\.html">صفحة الدرس</a><a href=")[^"]*(">الوحدة)',
                   r'\g<1>../unit%d.html\g<2>' % u, s)
        if s != o:
            open(fp, "w", encoding="utf-8").write(s)
            n += 1
    n += italic_with()
    print("navfix: %d pages fixed" % n)




def italic_with():
    """The book's own heading "Participle clauses with with" reads as a typo; the
    second with is the preposition the rule teaches, so set it in italics."""
    n = 0
    for fp in glob.glob(os.path.join(OUT, "l*", "grammar.html")):
        s = open(fp, encoding="utf-8").read()
        o = s
        s = s.replace("Participle clauses with with</span>",
                      "Participle clauses with <i>with</i></span>")
        if s != o:
            open(fp, "w", encoding="utf-8").write(s)
            n += 1
    return n

if __name__ == "__main__":
    run()
