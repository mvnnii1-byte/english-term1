# -*- coding: utf-8 -*-
"""Two repairs on the built pages, run before the question bank reads them.

1. The answer bar on every open question read "correct <b>answer</b>". The word
   tells the reader the answer is right instead of showing the book's answer, so
   it goes; the bar keeps the answer in bold.
2. An answer that prints a quotation mark ("He says, "You were right."") used to
   cut its data-ans attribute short, so the bank carried an empty or half
   answer. Every raw quote inside data-ans is escaped.
"""
import glob, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
LABEL = re.compile(r'(<div class="bar"[^>]*><span>)correct\s+<b>')
ATTR = re.compile(r'(data-ans=")(.*?)(" data-al=")', re.S)


def _attr(m):
    v = m.group(2)
    if '"' not in v:
        return m.group(0)
    _attr.n += 1
    return m.group(1) + v.replace('"', "&quot;") + m.group(3)


_attr.n = 0


def run(out):
    nbar = natt = 0
    for f in sorted(glob.glob(os.path.join(out, "**", "*.html"), recursive=True)):
        h = open(f, encoding="utf-8").read()
        o = h
        h, k = LABEL.subn(lambda m: m.group(1) + "<b>", h)
        nbar += k
        before = _attr.n
        h = ATTR.sub(_attr, h)
        natt += _attr.n - before
        if h != o:
            open(f, "w", encoding="utf-8").write(h)
    print("anslabel", nbar, "bars,", natt, "attributes repaired")


if __name__ == "__main__":
    run(os.path.join(HERE, "out"))
