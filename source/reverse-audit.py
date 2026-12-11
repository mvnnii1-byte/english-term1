# -*- coding: utf-8 -*-
"""The other direction: what the books print that the site does not carry.

The site cites the printed question number on the cards that come from the
books ("Questions Book · Q 1.1.5.2"). Each lesson's cards therefore name the
book section they belong to. This script takes that section, counts the
question numbers the book prints in it, and lists the ones no card cites.
"""
import json, re, sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "out"
BOOKS = ["/tmp/book_SparklesQuestionsBookTermpdf.txt",
         "/tmp/book_SparklesExamQuestionsBookTermeepdf.txt",
         "/tmp/book_SparklesGuideAnswerBookTermpdf.txt",
         "/tmp/book_SparklesRevisionBookTermdpdf.txt",
         "/tmp/book_SparklesExplanationBookTermebpdf.txt"]
SECTIONS = ("vocab", "reading", "grammar", "skills", "listening")
CITE = re.compile(r"Q\s*(\d+\.\d+\.\d+(?:\.\d+)?)")
FULL = re.compile(r"\b(\d+\.\d+\.\d+\.\d+)\b")
PART = re.compile(r"\b(\d+\.\d+\.\d+)\b")


def main(lessons):
    printed = set()
    for p in BOOKS:
        t = Path(p).read_text(encoding="utf-8", errors="ignore")
        printed |= set(FULL.findall(t)) | set(PART.findall(t))
    rows = []
    for n in lessons:
        base = OUT / ("l%d" % n)
        if not base.is_dir():
            continue
        cited = set()
        for sec in SECTIONS:
            p = base / ("%s.html" % sec)
            if p.is_file():
                cited |= set(CITE.findall(p.read_text(encoding="utf-8")))
        if not cited:
            rows.append({"lesson": n, "cited": 0, "printed": 0, "missing": []})
            continue
        pref = Counter(".".join(c.split(".")[:2]) for c in cited).most_common(1)[0][0]
        in_section = {q for q in printed if q.startswith(pref + ".")}
        missing = sorted(in_section - cited, key=lambda s: [int(x) for x in s.split(".")])
        rows.append({"lesson": n, "section": pref, "cited": len(cited),
                     "printed": len(in_section), "missing": missing})
        print("L%-2d section %-5s | cited %3d | printed in that section %3d | not on the site %3d%s"
              % (n, pref, len(cited), len(in_section), len(missing),
                 ("  first: " + ", ".join(missing[:6])) if missing else ""))
    Path("/tmp/reverse-audit.json").write_text(json.dumps(rows, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main([int(a) for a in sys.argv[1:]] or list(range(1, 21)))
