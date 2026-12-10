# -*- coding: utf-8 -*-
"""Convert the unique printed questions outside l6-l20.

Per printed item: a duplicate of a question the page already asks
interactively is dropped; a unique rewrite becomes a reveal-and-self-assess
block; a unique fill stays printed until its options arrive. The printed
answers line is removed on every page handled here.
"""
import difflib
import html
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gramextract as G  # noqa: E402

DATA = "/downloads/printed-unique-questions.json"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
SKIP = {"l13/grammar", "l4/grammar", "l2/grammar"}  # its printed block is really a table; handled separately
MATCH = 0.9
L19_Q8 = {"n": 8, "stem": "Put in order: goes / she / school / always / to",
          "answer": "She always goes to school.", "kind": "rewrite"}


def norm(s):
    s = re.sub(r'^[\-\u2013\u2014\s]*\d{1,2}\.\s*', '', s or '')
    s = s.replace('…', '...').replace('……', '........')
    s = re.sub(r'[^a-z0-9\.\?\!]+', ' ', s.lower())
    return ' '.join(s.split())


def _esc(s):
    return html.escape(s or "", quote=False)


def article(page, n, stem, answer):
    tag = page.replace('/', '-').replace('l1-', 'L1').replace('l2-', 'L2').replace('l4-', 'L4').replace('l19-', 'L19')
    qid = "P%s.%d" % (tag, n)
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


def _best(ns, rows):
    best, row = 0.0, None
    for q in rows:
        r = difflib.SequenceMatcher(None, ns, norm(q["stem"])).ratio()
        if r > best:
            best, row = r, q
    return best, row


def run():
    data = json.load(open(DATA, encoding="utf-8"))
    uniq, dups = {}, {}
    for q in data["unique"]:
        if q["page"] not in SKIP:
            uniq.setdefault(q["page"], []).append(q)
    for q in data.get("duplicates", []):
        dups.setdefault(q["page"], []).append(q)

    for page, rows in uniq.items():
        fp = os.path.join(OUT, page + ".html")
        if not os.path.exists(fp):
            continue
        h = open(fp, encoding="utf-8").read()
        counts = {"rewrite": 0, "fill": 0, "dropped": 0, "untouched": 0}

        def one(m):
            t = G._text(m.group(1))
            t = re.split(r'Answers?:', t, maxsplit=1, flags=re.I)[0]
            items = G._items(t) if G.NUM.search(t) else []
            if not items:
                return m.group(0)
            # only a paragraph that really is the printed exercise block
            hits = 0
            for n, stem in items:
                ns0 = norm(stem)
                if max(_best(ns0, rows)[0], _best(ns0, dups.get(page, []))[0]) >= MATCH:
                    hits += 1
            if hits < 0.8 * len(items):
                return m.group(0)
            out, run_items = [], []
            for n, stem in items:
                ns = norm(stem)
                ru, urow = _best(ns, rows)
                du, drow = _best(ns, dups.get(page, []))
                if ru >= MATCH and ru >= du:
                    if urow["kind"] == "rewrite" and urow.get("answer"):
                        if run_items:
                            out.append('<p class="bp">%s</p>' % "   ".join(run_items))
                            run_items = []
                        out.append(article(page, urow["n"], stem, urow["answer"]))
                        counts["rewrite"] += 1
                    else:
                        run_items.append("%d. %s" % (n, stem))
                        counts["fill"] += 1
                elif du >= MATCH:
                    counts["dropped"] += 1
                else:
                    run_items.append("%d. %s" % (n, stem))
                    counts["untouched"] += 1
            if run_items:
                out.append('<p class="bp">%s</p>' % "   ".join(run_items))
            return "".join(out)

        h2 = re.sub(r'<p class="bp">(.*?)</p>', one, h, flags=re.S)

        def drop_answers(m):
            t = m.group(1)
            if not re.search(r'Answers?:', G._text(t), re.I):
                return m.group(0)
            head = re.split(r'Answers?:', t, maxsplit=1, flags=re.I)[0]
            head = head.strip()
            return ('<p class="bp">%s</p>' % head) if head and G._items(G._text(head)) else ""

        h2 = re.sub(r'<p\b[^>]*>(.*?)</p>', drop_answers, h2, flags=re.S)
        if page == "l19/skills":
            h2 = _insert_l19_q8(h2)
        open(fp, "w", encoding="utf-8").write(h2)
        print(" %-14s %s" % (page, counts))


def _insert_l19_q8(h):
    """The page jumps from 7 to 9; the book has an eighth question."""
    if 'data-q="PL19skills.8"' in h or 'Q08' in h and 'goes / she' in h:
        return h
    m9 = re.search(r'<article[^>]*data-q="P[^"]*\.9"', h)
    block = article("l19/skills", 8, L19_Q8["stem"], L19_Q8["answer"])
    if m9:
        return h[:m9.start()] + block + h[m9.start():]
    return h


if __name__ == "__main__":
    run()
