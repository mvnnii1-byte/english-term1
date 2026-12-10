# -*- coding: utf-8 -*-
"""Give every question card an id (q<question id>) so a link can open one question."""
import glob, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")
RX = re.compile(r'<article class="q"([^>]*)>')


def run(out):
    n = 0
    for f in glob.glob(os.path.join(out, "**", "*.html"), recursive=True):
        h = open(f, encoding="utf-8").read()
        if 'class="q"' not in h or 'data-q=' not in h:
            continue
        def add(m):
            attrs = m.group(1)
            qid = re.search(r'data-q="([^"]+)"', attrs)
            if not qid:
                return m.group(0)
            return '<article class="q"%s id="q%s">' % (attrs, qid.group(1))
        new = RX.sub(add, h)
        if new != h:
            open(f, "w", encoding="utf-8").write(new)
            n += 1
    return n


if __name__ == "__main__":
    print("question anchors:", run(OUT))
