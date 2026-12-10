# -*- coding: utf-8 -*-
"""Rebuild the three printed exercise blocks on l2/grammar from the book.

The page had block 1 reading block 3's answers from item 7 on. This replaces
the printed block region with the corrected 30 questions: rewrite questions
become reveal blocks, fill questions stay printed for the options pass.
"""
import html
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gramextract as G  # noqa: E402

BLOCKS = "/downloads/l2-grammar-blocks-575025cc.json"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
PAGE = "l2/grammar"


def _esc(s):
    return html.escape(s or "", quote=False)


def article(block, n, stem, answer):
    qid = "l2-grammar-b%d-%d" % (block, n)
    return (
        '\n<article class="q qopen" data-q="%s" data-kind="open">'
        '<div class="meta"><span class="ins" dir="ltr">Q%02d</span>'
        '<span class="ins">إجابة من كتاب الإجابات</span></div>'
        '<p class="stem">%s</p>'
        '<button class="btn-step rev" type="button">شوف إجابة الكتاب</button>'
        '<div class="ans" data-panel="%s">'
        '<div class="bar" dir="ltr"><span>correct <b>%s</b></span>'
        '<span class="verdict" data-verdict="%s"></span></div>'
        '<div class="self"><span class="ins">قيّم نفسك</span>'
        '<button class="btn-step" type="button" data-self="ok" data-for="%s">أجبتها صح</button>'
        '<button class="btn-step" type="button" data-self="no" data-for="%s">أجبتها غلط</button>'
        '</div></div></article>\n' % (qid, n, _esc(stem), qid, _esc(answer), qid, qid, qid))


def run():
    rows = json.load(open(BLOCKS, encoding="utf-8"))
    fp = os.path.join(OUT, PAGE + ".html")
    h = open(fp, encoding="utf-8").read()

    # drop anything an earlier pass made out of these blocks
    h = re.sub(r'<article[^>]*data-q="P?l2-grammar[^"]*".*?</article>', "", h, flags=re.S)

    by_block = {}
    for r in rows:
        by_block.setdefault(int(r.get("block") or 1), []).append(r)

    built = []
    for b in sorted(by_block):
        out, run_items = [], []
        for r in sorted(by_block[b], key=lambda x: x["n"]):
            if r.get("kind") == "rewrite" and r.get("answer"):
                if run_items:
                    out.append('<p class="bp">%s</p>' % "   ".join(run_items))
                    run_items = []
                out.append(article(b, r["n"], r["stem"], r["answer"]))
            else:
                run_items.append("%d. %s" % (r["n"], r["stem"]))
        if run_items:
            out.append('<p class="bp">%s</p>' % "   ".join(run_items))
        title = next((r.get("section") for r in sorted(by_block[b], key=lambda x: x["n"])
                      if (r.get("section") or "").strip()), "") or ("Block %d" % b)
        built.append('<div class="qgroup"><div class="qg-h">'
                     '<span class="ins" dir="ltr">%s</span></div>%s</div>' % (_esc(title), "".join(out)))

    # the old printed paragraphs for these blocks go; the rebuilt ones take their place
    import difflib

    def _n(x):
        x = re.sub(r'^[\-\s]*\d{1,2}\.\s*', '', x or '')
        return re.sub(r'[^a-z0-9]+', ' ', x.lower()).strip()

    want = [_n(r["stem"]) for r in rows]
    old = []
    for m in re.finditer(r'<p class="bp">(.*?)</p>', h, re.S):
        items = G._items(G._text(m.group(1)))
        if not items:
            continue
        hits = sum(1 for _, st in items
                   if max(difflib.SequenceMatcher(None, _n(st), w).ratio() for w in want) >= 0.8)
        if hits >= 0.6 * len(items):
            old.append(m)
    if old:
        first = old[0].start()
        for m in reversed(old):
            h = h[:m.start()] + h[m.end():]
        h = h[:first] + "".join(built) + h[first:]
    else:
        i = h.find('<div class="qgroup"')
        h = h[:i] + "".join(built) + h[i:]
    open(fp, "w", encoding="utf-8").write(h)
    print("l2fix rebuilt %d blocks, %d questions" % (len(by_block), len(rows)))


if __name__ == "__main__":
    run()
