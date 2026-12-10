# -*- coding: utf-8 -*-
"""Answer bars carry page furniture from the book and, sometimes, the start of
the next printed task. Keep only the book's own answer text."""
import os
import re

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
BAR = re.compile(r'(<div class="bar" dir="ltr"><span>)(.*?)(</span>)', re.S)
FURN = [
    (re.compile(r"\s*(?:S\s?P\s?A\s?R\s?K\s?L\s?E\s?S|SPARKLES)[^<]{0,120}?Term\s*1", re.S), " "),
    (re.compile(r"\s*\bN\s?O\s?T\s?E\s?S\b\s*"), " "),
    (re.compile(r"\s*(?:W\s+R\s+I\s+T\s+E\s+H\s+E\s+R\s+E|WRITE HERE)\s*"), " "),
]
NEXT = re.compile(
    r"\s+(?=(?:[A-H]\.\s)|(?:Choose the correct answer)|(?:Read and answer)|(?:Read the information)"
    r"|(?:Read the post)|(?:Complete the (?:following|text))|(?:Find (?:the )?word)|(?:Answer the following)"
    r"|(?:Write a 150)|(?:Group [A-C]\b)|(?:Section [A-C]:)|(?:JRE\b))")


def clean(t):
    o = t
    for rx, rep in FURN:
        t = rx.sub(rep, t)
    t = re.sub(r"\s{2,}", " ", t).strip()
    if len(t) > 12:
        m = NEXT.search(t, 12)
        if m:
            t = t[:m.start()].strip()
    t = re.sub(r"\s+[A-H]\.\s*$", "", t).strip()
    t = re.sub(r"\s+\d{1,3}\s*$", "", t).strip()
    return t if t else o


def run():
    n = 0
    for root, _d, files in os.walk(OUT):
        for f in files:
            if not f.endswith(".html"):
                continue
            p = os.path.join(root, f)
            s = open(p, encoding="utf-8").read()
            if 'class="bar" dir="ltr"' not in s:
                continue
            new = BAR.sub(lambda m: m.group(1) + clean(m.group(2)) + m.group(3), s)
            if new != s:
                open(p, "w", encoding="utf-8").write(new)
                n += 1
    print("cleanans: %d pages" % n)


if __name__ == "__main__":
    run()
