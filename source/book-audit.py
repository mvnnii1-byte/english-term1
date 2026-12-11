# -*- coding: utf-8 -*-
"""What the Sparkles books print against what the site carries, per lesson.

For every card on a lesson's pages: is its wording in the books, and is its
answer in the books? Counts only, plus the list of what does not match, so the
difference can be read rather than argued about.
"""
import json, re, sys
from html import unescape
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "out"
BOOKS = ["/tmp/book_SparklesExplanationBookTermebpdf.txt",
         "/tmp/book_SparklesExamQuestionsBookTermeepdf.txt",
         "/tmp/book_SparklesQuestionsBookTermpdf.txt",
         "/tmp/book_SparklesGuideAnswerBookTermpdf.txt",
         "/tmp/book_SparklesRevisionBookTermdpdf.txt"]
ART = re.compile(r'<article\b(?=[^>]*data-q="([^"]+)")([^>]*)>(.*?)</article>', re.S)
SECTIONS = ("vocab", "reading", "grammar", "skills", "listening")


def norm(s):
    s = s.replace("’", "'").replace("“", '"').replace("”", '"')
    s = re.sub(r"[^a-z0-9 ]", " ", s.lower())
    return re.sub(r"\s+", " ", s).strip()


def load_books():
    return norm(" ".join(Path(p).read_text(encoding="utf-8", errors="ignore")
                         for p in BOOKS if Path(p).exists()))


def in_book(st, B):
    """The books' PDF layout breaks sentences across columns, so a sentence
    counts as printed when its opening words are followed by its closing words
    within a short window of the book text."""
    if len(st) <= 12:
        return False
    if st[:45] in B:
        return True
    words = st.split()
    if len(words) < 6:
        return False
    head = " ".join(words[:4])
    tail = " ".join(words[-4:])
    i = B.find(head)
    while i >= 0:
        if tail in B[i:i + 420]:
            return True
        i = B.find(head, i + 1)
    return False


def text(s):
    return " ".join(unescape(re.sub(r"<[^>]+>", " ", s)).split())


def check_lesson(n, B):
    base = OUT / ("l%d" % n)
    if not base.is_dir():
        return None
    row = {"lesson": n, "cards": 0, "wording_in_book": 0, "answer_in_book": 0,
           "wording_missing": [], "answer_missing": []}
    for sec in SECTIONS:
        p = base / ("%s.html" % sec)
        if not p.is_file():
            continue
        s = p.read_text(encoding="utf-8")
        for m in ART.finditer(s):
            q = m[1]
            body = m[3]
            stem = re.search(r'<p\b[^>]*class="stem"[^>]*>(.*?)</p>', body, re.S)
            if not stem:
                continue
            row["cards"] += 1
            st = norm(text(stem.group(1)))
            ok_st = in_book(st, B)
            if ok_st:
                row["wording_in_book"] += 1
            else:
                row["wording_missing"].append((q, sec, text(stem.group(1))[:110]))
            ans = re.search(r'data-ans="([^"]*)"', m[2])
            if ans and len(ans.group(1).split()) <= 6:
                a = norm(ans.group(1))
                if a and len(a) > 2:
                    if a[:35] in B:
                        row["answer_in_book"] += 1
                    else:
                        row["answer_missing"].append((q, sec, ans.group(1)[:60]))
    return row


if __name__ == "__main__":
    B = load_books()
    lessons = [int(x) for x in sys.argv[1:]] or list(range(1, 21))
    out = []
    for n in lessons:
        r = check_lesson(n, B)
        if r:
            out.append(r)
            print("L%-2d cards %3d | wording in book %3d | missing %3d | answers missing %2d"
                  % (r["lesson"], r["cards"], r["wording_in_book"],
                     len(r["wording_missing"]), len(r["answer_missing"])))
    Path("/tmp/book-audit.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print("saved /tmp/book-audit.json")
