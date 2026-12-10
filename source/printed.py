# -*- coding: utf-8 -*-
"""Inventory the printed exercise blocks that sit outside l6-l20.

For every printed question it records the page, the printed number, the
printed stem and answer, its kind, and whether the same question already
exists as an interactive one on that page.
"""
import difflib
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gramextract as G  # noqa: E402

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
BLOCKS = "/downloads/complete-or-rewrite-blocks-8ae0e976.json"
PAGE_OF = {22: "l1/grammar", 24: "l1/grammar", 25: "l1/grammar", 16: "l1/grammar",
           99: "l4/grammar", 100: "l4/grammar", 101: "l4/grammar", 103: "l4/grammar",
           270: "l13/grammar", 379: "l19/skills"}
FROM_PAGE = ("l1/vocab", "l2/grammar")


def norm(s):
    s = re.sub(r'^[\-\u2013\u2014\s]*\d{1,2}\.\s*', '', s or '')
    s = s.replace('…', '...').replace('……', '........')
    s = re.sub(r'[^a-z0-9\.\?\!]+', ' ', s.lower())
    return ' '.join(s.split())


def page_questions(page):
    """Printed items + answers read straight from the page (no extraction file)."""
    h = open(os.path.join(OUT, page + ".html"), encoding="utf-8").read()
    items, answers = [], {}
    for p in re.findall(r'<p class="bp">(.*?)</p>', h, re.S):
        t = G._text(p)
        if re.search(r'Answers?:', t, re.I):
            answers.update(G._answers(t))
        elif G.NUM.search(t) and len(G.NUM.findall(t)) >= 1:
            items.extend(G._items(t))
    return [{"n": n, "stem": s, "answer": answers.get(n, ""),
             "kind": G.kind_of(s, answers.get(n, ""))} for n, s in items]


def build():
    blocks = json.load(open(BLOCKS, encoding="utf-8"))["blocks"]
    per = {}
    for b in blocks:
        page = PAGE_OF.get(b["page"])
        if page:
            per.setdefault(page, []).extend(b["questions"])
    for page in FROM_PAGE:
        per[page] = page_questions(page)

    report = []
    for page, qs in per.items():
        h = open(os.path.join(OUT, page + ".html"), encoding="utf-8").read()
        stems = [norm(G._text(m)) for m in re.findall(r'<p class="stem">(.*?)</p>', h, re.S)]
        rows = []
        for q in qs:
            ns = norm(q["stem"])
            best = max((difflib.SequenceMatcher(None, ns, st).ratio() for st in stems), default=0)
            rows.append({"page": page, "n": q["n"], "stem": q["stem"],
                         "answer": q.get("answer", ""),
                         "kind": q.get("kind") or G.kind_of(q["stem"], q.get("answer", "")),
                         "duplicate": best >= 0.8})
        report.append({"page": page, "questions": rows})

    uniq = [q for r in report for q in r["questions"] if not q["duplicate"]]
    dups = [{k: q[k] for k in ("page", "n", "stem", "answer", "kind")}
            for r in report for q in r["questions"] if q["duplicate"]]
    data = {"source": "printed blocks outside l6-l20 (Explanation Book + Questions Book)",
            "unique": [{k: q[k] for k in ("page", "n", "stem", "answer", "kind")} for q in uniq],
            "duplicates": dups,
            "totals": {"printed": sum(len(r["questions"]) for r in report),
                       "duplicate": sum(1 for r in report for q in r["questions"] if q["duplicate"]),
                       "unique": len(uniq),
                       "unique_fill": sum(1 for q in uniq if q["kind"] == "fill"),
                       "unique_rewrite": sum(1 for q in uniq if q["kind"] == "rewrite")},
            "per_page": [{"page": r["page"], "printed": len(r["questions"]),
                          "duplicate": sum(1 for q in r["questions"] if q["duplicate"]),
                          "unique": sum(1 for q in r["questions"] if not q["duplicate"])}
                         for r in report]}
    p = "/downloads/printed-unique-questions.json"
    json.dump(data, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(json.dumps(data["totals"], ensure_ascii=False))
    for r in data["per_page"]:
        print("  %-14s printed=%3d dup=%2d unique=%2d" % (r["page"], r["printed"], r["duplicate"], r["unique"]))
    print("written", p)
    return data


if __name__ == "__main__":
    build()
