# -*- coding: utf-8 -*-
"""Arabic counted nouns in the built pages: 3-10 takes the plural.

The counters write "<span class=num>5</span> سؤال"; the user's rule is
1 واحد, 2 مثنى, 3-10 جمع, 11+ مفرد. This fixes the جمع case (and 2) everywhere
in the built HTML, in the two shapes the pages use.
"""
import glob
import os
import re

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
NOUNS = [("سؤال", "أسئلة", "سؤالين"), ("يوم", "أيام", "يومين"), ("صفحة", "صفحات", "صفحتين"),
         ("كلمة", "كلمات", "كلمتين"), ("قاعدة", "قواعد", "قاعدتين")]


def noun(n, one, many, two):
    if n == 2:
        return two
    if 3 <= n <= 10:
        return many
    return one


def run():
    total = 0
    for fp in glob.glob(os.path.join(OUT, "**", "*.html"), recursive=True):
        h = open(fp, encoding="utf-8").read()
        orig = h
        for one, many, two in NOUNS:
            def span(m):
                n = int(m.group(2))
                w = noun(n, one, many, two)
                return m.group(1) + ' ' + w
            h = re.sub(r'(<span class="num">(\d+)</span>) ?' + one + r'(?![\u0621-\u064A])', span, h)

            def plain(m):
                n = int(m.group(1))
                return m.group(1) + ' ' + noun(n, one, many, two)
            h = re.sub(r'(?<![\u0621-\u064A\d])(\d+) +' + one + r'(?![\u0621-\u064A])', plain, h)
        if h != orig:
            open(fp, "w", encoding="utf-8").write(h)
            total += 1
    print("arplural: %d pages fixed" % total)


if __name__ == "__main__":
    run()
