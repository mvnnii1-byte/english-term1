# -*- coding: utf-8 -*-
"""Rebuild the printed "Complete or rewrite" blocks from the extraction file.

`complete-or-rewrite-blocks-8ae0e976.json` carries every printed block with its
own answers, keyed by the page it belongs to. Building the blocks from it is
what keeps them honest: one block per printed block (so l4's ten-item block and
its twenty-item review stay apart), rewrites become reveal blocks with the
book's answer, and fills stay printed for the options pass that follows.

A fill whose printed answer is not one of the alternatives it offers (the book
prints "who / whom / that (or no pronoun)") cannot be a single-button question,
so it becomes a reveal block too.
"""
import html
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gramextract as G  # noqa: E402

BLOCKS = "/downloads/complete-or-rewrite-blocks-8ae0e976.json"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
PAGES = ("l1/grammar", "l4/grammar", "l13/grammar", "l19/skills")
TRAIL = re.compile(r'\s*\(([^()]*)\)\s*$')


def _esc(s):
    return html.escape(s or "", quote=False)


def norm(s):
    s = TRAIL.sub("", s or "")
    s = re.sub(r'[\._]{2,}', ' ', s)
    s = re.sub(r'^[\-\u2013\u2014\s]*\d{1,2}\.\s*', '', s)
    s = re.sub(r'[^a-z0-9]+', ' ', s.lower())
    return ' '.join(s.split())


def _alts(stem):
    m = TRAIL.search(stem or "")
    if not m:
        return []
    inner = m.group(1)
    if "/" not in inner:
        return []
    return [a.strip().lower() for a in inner.split("/")]


def _single(answer, stem):
    a = (answer or "").strip().lower()
    alts = _alts(stem)
    if not alts:
        return True
    return a in alts


def reveal(qid, n, stem, answer):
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


USED = set()


def build(page, blocks, used=None):
    used = USED if used is None else used
    out = []
    for bi, blk in enumerate(blocks, 1):
        title = blk.get("section") or ""
        if not title.strip() or re.search(r'candidate|^block\s*\d', title.strip(), re.I):
            # a build label, not a heading the book prints: use the block's own title
            title = blk.get("block_title") or ("Block %d" % bi)
        head = ('<div class="qgroup"><div class="qg-h"><span class="ins" dir="ltr">%s</span>'
                '</div>' % _esc(title))
        parts, run = [], []
        for q in sorted(blk["questions"], key=lambda x: x["n"]):
            n, stem, ans, kind = q["n"], q["stem"], q.get("answer") or "", q.get("kind")
            if kind == "rewrite" or not _single(ans, stem):
                if run:
                    parts.append('<p class="bp">%s</p>' % "   ".join(run))
                    run = []
                qid = "%s-b%d-%d" % (page.replace("/", "-"), bi, n)
                k = n
                while qid in used:      # never reuse an id that is already on the page
                    k += 1
                    qid = "%s-b%d-%d" % (page.replace("/", "-"), bi, k)
                used.add(qid)
                parts.append(reveal(qid, n, stem, ans))
            else:
                run.append("%d. %s" % (n, stem))
        if run:
            parts.append('<p class="bp">%s</p>' % "   ".join(run))
        out.append(head + "".join(parts) + "</div>")
    return "".join(out)


def run():
    data = json.load(open(BLOCKS, encoding="utf-8"))["blocks"]
    by_page = {}
    for blk in data:
        page = (blk.get("requested_for") or "").split(".html")[0]
        if page in PAGES:
            by_page.setdefault(page, []).append(blk)

    for page, blocks in by_page.items():
        fp = os.path.join(OUT, page + ".html")
        if not os.path.exists(fp):
            print("  missing page", page)
            continue
        h = open(fp, encoding="utf-8").read()
        wanted = {}
        for blk in blocks:
            for q in blk["questions"]:
                wanted.setdefault(norm(q["stem"]), True)

        def hit(text):
            n = norm(text)
            if not n:
                return False
            if n in wanted:
                return True
            return any(abs(len(n) - len(w)) < 12 and _ratio(n, w) >= 0.85 for w in wanted)

        inserted = [False]

        def one(m):
            tag, inner = m.group(1), m.group(3)
            if tag == "article":
                st = re.search(r'<p class="stem">(.*?)</p>', inner, re.S)
                if st and hit(G._text(st.group(1))):
                    return _mark(inserted, page, blocks)
                return m.group(0)
            items = G._items(G._text(inner))
            if not items:
                return m.group(0)
            keep = ["%d. %s" % (n, st) for n, st in items if not hit(st)]
            if len(keep) == len(items):
                return m.group(0)
            if not keep:
                return _mark(inserted, page, blocks)
            return '<p class="bp">%s</p>' % "   ".join(keep)

        global USED
        USED = set(re.findall(r'data-q="([^"]+)"', h))
        h = re.sub(r'<(article|p)(\s[^>]*)>(.*?)</\1>', one, h, flags=re.S)
        if not inserted[0]:
            # no printed block found on the page: put it before the first question
            i = h.find('<div class="qgroup"')
            if i < 0:
                i = h.find('<article')
            h = h[:i] + build(page, blocks) + h[i:]
        open(fp, "w", encoding="utf-8").write(h)
        print("blocksfix %s: %d blocks, %d questions"
              % (page, len(blocks), sum(len(b["questions"]) for b in blocks)))


def _mark(inserted, page, blocks):
    if not inserted[0]:
        inserted[0] = True
        return build(page, blocks)
    return ""


def _ratio(a, b):
    import difflib
    return difflib.SequenceMatcher(None, a, b).ratio()


if __name__ == "__main__":
    run()
