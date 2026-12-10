# -*- coding: utf-8 -*-
"""Assessments for unit 1 from the Exam Questions Book: the tasks as printed, with the
answer the book prints in 'Answers · Assessments Unit 1'."""
import re
import json

EXAM = "/tmp/exam.txt"


def norm(t):
    t = t.lower()
    t = re.sub(r"[^\w\s]", " ", t)
    return re.sub(r"\s+", " ", t).strip()


def pages():
    return open(EXAM, encoding="utf-8", errors="ignore").read().split("\f")


def clean(p):
    out = []
    for l in p.split("\n"):
        t = l.strip()
        if not t or "S PA R K L E S" in t or "Second Year Baccalaureate" in t:
            continue
        if t in ("WRITE HERE", "NOTES") or re.fullmatch(r"\d{1,3}", t):
            continue
        out.append(l.rstrip())
    return out


def blocks(pages_, lo, hi):
    """[(lesson, block, [lines])] for the assessment tasks."""
    out, lesson, block = [], "", ""
    for p in pages_[lo:hi]:
        for l in clean(p):
            t = l.strip()
            m = re.match(r"^Lesson (\d+):", t)
            if m:
                lesson, block = "Lesson " + m.group(1), ""
                continue
            if t in ("Class Performance", "Home Assessment", "Weekly Assessment"):
                block = t
                out.append((lesson, block, []))
                continue
            if out:
                out[-1][2].append(t)
    return out


if __name__ == "__main__":
    pg = pages()
    bs = blocks(pg, 34, 47)
    for lesson, block, lines in bs:
        print("==", lesson, "|", block, "|", len(lines), "lines")
        print("   ", " / ".join(lines[:6])[:200])
