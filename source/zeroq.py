# -*- coding: utf-8 -*-
"""A section the book prints without questions says so.

Lesson 3's grammar part is a table of verb patterns: the Explanation Book
prints it (pp76-77) and the Exam Questions Book prints no questions on it at
all. The page used to promise "questions after each part" and show 0 / 0, which
reads as a broken section. This pass runs last: where a section page carries no
question card, the subtitle stops promising questions and the grade slot says
the book prints rules only.
"""
import glob, os, re

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")

PROMISE = "and Questions Book questions after each part"
HONEST = "the book prints this part as a table, with no questions"
NOTE = "Rules only \u00b7 the book prints no questions on this part"

GRADE = re.compile(r'<span class="pct" data-p>0%</span>\s*<span class="bar"><i></i></span>\s*<span class="gr" data-gr></span>', re.S)


def run():
    n = 0
    for f in glob.glob(os.path.join(OUT, "l*", "*.html")):
        base = os.path.basename(f)
        if base not in ("skills.html", "grammar.html", "vocab.html", "reading.html", "listening.html"):
            continue
        s = open(f, encoding="utf-8").read()
        if '<article class="q' in s:
            continue
        o = s
        if PROMISE in s:
            s = s.replace(PROMISE, HONEST, 1)
        s = GRADE.sub('<span class="pct">' + NOTE + '</span>', s, count=1)
        if s != o:
            open(f, "w", encoding="utf-8").write(s)
            n += 1
    print("zeroq: %d section page(s) with no printed questions" % n)


if __name__ == "__main__":
    run()
