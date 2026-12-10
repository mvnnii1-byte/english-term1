# -*- coding: utf-8 -*-
"""Truncated section headings: the printed heading wraps and the parse keeps
the first line only. Put the rest of the book's own heading back."""
import os
import re

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")

FIX = [
    ("JRE Essay Questions: Renewable Energy: Powering a",
     "JRE Essay Questions: Renewable Energy: Powering a Sustainable Future"),
    ("JRE Essay Questions: Egypt\u2019s Journey Towards a",
     "JRE Essay Questions: Egypt\u2019s Journey Towards a Greener Future"),
    ("JRE Essay Questions: Young Egyptians Taking Action for",
     "JRE Essay Questions: Young Egyptians Taking Action for Our Planet"),
    ("Section C: Social Media and Historical Events. Inquiry and",
     "Section C: Social Media and Historical Events. Inquiry and discussion"),
]
TAIL = re.compile(r"(?![A-Za-z]|\s+(?:Sustainable|Greener|Our|discussion))")


def run():
    n = 0
    for root, _dirs, files in os.walk(OUT):
        for f in files:
            if not f.endswith(".html"):
                continue
            p = os.path.join(root, f)
            s = open(p, encoding="utf-8").read()
            o = s
            for bad, good in FIX:
                s = re.sub(re.escape(bad) + TAIL.pattern, good, s)
            if s != o:
                open(p, "w", encoding="utf-8").write(s)
                n += 1
    print("titlefix: %d pages" % n)


if __name__ == "__main__":
    run()
