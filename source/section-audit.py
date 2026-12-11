# -*- coding: utf-8 -*-
"""Section by section: what each book sub-section prints, and what the site has.

For every printed question (numbered x.y.z.n) the script records whether its
wording is on the site, then groups by the sub-section it belongs to (x.y.z) and
by the lesson that section belongs to. A sub-section with anything untraced is
listed with the items, so a human can read those few instead of the whole book.
"""
import json, re, sys
from html import unescape
from pathlib import Path
from collections import defaultdict

HERE = Path(__file__).resolve().parent
OUT = HERE / "out"
BOOK = "/tmp/book_SparklesQuestionsBookTermpdf.txt"
NOISE = {"easy", "medium", "hard"}
ITEM = re.compile(r"(?m)^\s*(\d\.\d\.\d\.\d+)\s+")


def norm(s):
    s = unescape(s).replace("’", "'").replace("“", '"').replace("”", '"')
    s = re.sub(r"<[^>]+>", " ", s)
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9 ]", " ", s.lower())).strip()


def site_text():
    return norm(" ".join(p.read_text(encoding="utf-8", errors="ignore")
                         for p in OUT.rglob("*.html")))


def items():
    t = Path(BOOK).read_text(encoding="utf-8", errors="ignore")
    marks = [(m.start(), m.group(1)) for m in ITEM.finditer(t)]
    for i, (pos, num) in enumerate(marks):
        end = marks[i + 1][0] if i + 1 < len(marks) else pos + 700
        words = norm(t[pos:min(end, pos + 700)]).split()
        parts = num.split(".")
        if words[:len(parts)] == parts:
            words = words[len(parts):]
        words = [w for w in words if w not in NOISE]
        cut = len(words)
        for j, w in enumerate(words):
            if w in ("a", "b", "c", "d") and j >= 1:
                cut = j
                break
        words = words[:cut]
        if len(words) < 4:
            continue
        yield num, " ".join(words)


def main(lessons):
    S = site_text()
    per = defaultdict(lambda: {"items": 0, "on": 0, "missing": []})
    for num, text in items():
        frag = " ".join(text.split()[:6])
        if "pa r k l e s" in frag or "vocabulary study" in frag:
            continue
        sec = ".".join(num.split(".")[:3])
        per[sec]["items"] += 1
        if frag in S:
            per[sec]["on"] += 1
        else:
            per[sec]["missing"].append((num, text[:100]))
    out = {}
    for sec, d in sorted(per.items(), key=lambda kv: [int(x) for x in kv[0].split(".")]):
        out[sec] = d
    Path("/tmp/section-audit.json").write_text(json.dumps(out, indent=1, ensure_ascii=False), encoding="utf-8")
    for sec, d in out.items():
        if d["missing"]:
            print("%-8s printed %3d on site %3d | untraced %2d  first: %s"
                  % (sec, d["items"], d["on"], len(d["missing"]),
                     ", ".join(n for n, _ in d["missing"][:4])))
    print("sections with untraced items:", sum(1 for d in out.values() if d["missing"]),
          "of", len(out))


if __name__ == "__main__":
    main([int(a) for a in sys.argv[1:]] or list(range(1, 21)))
