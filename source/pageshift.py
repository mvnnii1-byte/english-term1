# -*- coding: utf-8 -*-
"""Printed-page labels the review found one page short.

Every entry here was checked against the book's printed page: the vocabulary
table of the lesson starts on the page given on the left of the arrow, and the
"Expressions and idioms" table sits on its own page, not on the vocabulary
range. Wired last in make.sh so a rebuild cannot undo it.
"""
import os, re

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")

# (file, block title that carries the label, old label, new label)
FIX = [
    ("l6/vocab.html",  None, "Explanation Book · pp124-126", "Explanation Book · pp123-126"),
    ("l8/vocab.html",  None, "Explanation Book · pp156-157", "Explanation Book · pp155-157"),
    ("l10/vocab.html", None, "Explanation Book · pp196-197", "Explanation Book · pp195-197"),
    ("l13/vocab.html", None, "Explanation Book · pp244-245", "Explanation Book · pp243-245"),
    ("l14/vocab.html", None, "Explanation Book · pp261-262", "Explanation Book · pp260-262"),
    ("l15/vocab.html", None, "Explanation Book · p278",      "Explanation Book · p277"),
    ("l17/vocab.html", None, "Explanation Book · pp315-316", "Explanation Book · pp314-316"),
    ("l18/vocab.html", None, "Explanation Book · pp331-332", "Explanation Book · pp330-332"),
    # the idioms table has its own printed page, not the vocabulary range
    ("l1/vocab.html", "Expressions and idioms", "Explanation Book · pp4-10", "Explanation Book · p13"),
    ("l3/vocab.html", "Expressions and idioms", "Explanation Book · pp60-62", "Explanation Book · p68"),
    ("l4/vocab.html", "Expressions and idioms", "Explanation Book · pp82-84", "Explanation Book · p87"),
]

HDR = re.compile(r'<div class="block-h">(.*?)</div>', re.S)


def run():
    done = 0
    for f, title, old, new in FIX:
        p = os.path.join(OUT, f)
        if not os.path.exists(p):
            print("pageshift: missing", f)
            continue
        h = open(p, encoding="utf-8").read()
        if title is None:
            if old in h:
                h = h.replace(old, new, 1)
                done += 1
            else:
                print("pageshift: label not found", f, old)
        else:
            hit = False
            def sub(m):
                nonlocal hit
                blk = m.group(1)
                if title in blk and old in blk:
                    hit = True
                    return '<div class="block-h">' + blk.replace(old, new, 1) + "</div>"
                return m.group(0)
            h = HDR.sub(sub, h)
            if hit:
                done += 1
            else:
                print("pageshift: block not found", f, title, old)
        open(p, "w", encoding="utf-8").write(h)
    print("pageshift: labels fixed", done)


if __name__ == "__main__":
    run()
