# -*- coding: utf-8 -*-
"""Link the printed fill questions to their four options.

Every entry carries the site id it belongs to, so the key is the file's own
`id`, never the printed number. When the book prints the alternatives itself
(from_book) the trailing bracket leaves the stem and the "our options" label
is dropped; otherwise both stay.
"""
import difflib
import html
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gramextract as G  # noqa: E402

OPTS = ("/downloads/fills-options-all-312869df.json",
        "/downloads/l2-frombook-fills-e0f114e0.json")
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
MATCH = 0.90
TRAIL = re.compile(r'\s*\(([^()]*)\)\s*$')


def norm(s):
    s = re.sub(r'^[\-\u2013\u2014\s]*\d{1,2}\.\s*', '', s or '')
    s = s.replace('…', '...').replace('……', '........')
    s = re.sub(r'[^a-z0-9\.\?\!]+', ' ', s.lower())
    return ' '.join(s.split())


def _esc(s):
    return html.escape(s or "", quote=False)


def article(entry, stem):
    qid = entry["id"]
    from_book = bool(entry.get("from_book"))
    body_stem = stem
    if from_book:
        body_stem = TRAIL.sub("", stem).rstrip()
    label = "" if from_book else '<span class="ins">زيادة · خيارات من عندنا</span>'
    btns = "".join(
        '<button class="opt" data-l="%s" data-q="%s"><span class="ltr">%s</span><span>%s</span></button>'
        % (_esc(o["letter"]), _esc(qid), _esc(o["letter"]), _esc(o["text"])) for o in entry["options"])
    return (
        '\n<article class="q" data-q="%s" data-ans="%s" data-al="%s">'
        '<div class="meta"><span class="ins" dir="ltr">Q%02d</span>%s</div>'
        '<p class="stem">%s</p><div class="opts">%s</div>'
        '<div class="ans" data-panel="%s"><div class="bar" dir="ltr"><span><b>%s</b></span>'
        '<span class="verdict" data-verdict="%s"></span></div></div></article>\n'
        % (_esc(qid), _esc(entry["answer"]), _esc(entry["answer_letter"]), entry["n"], label,
           _esc(body_stem), btns, _esc(qid), _esc(entry["answer"]), _esc(qid)))


def _best(stem, entries):
    ns = norm(stem)
    bare = norm(TRAIL.sub('', stem))
    for e in entries:
        es = norm(e["stem"])
        if es in (ns, bare) or norm(TRAIL.sub('', e["stem"])) in (ns, bare):
            return 1.0, e
    best, hit = 0.0, None
    for e in entries:
        r = max(difflib.SequenceMatcher(None, ns, norm(e["stem"])).ratio(),
                difflib.SequenceMatcher(None, ns, norm(TRAIL.sub('', e["stem"]))).ratio())
        if r > best:
            best, hit = r, e
    return best, hit


def run():
    data = []
    for path in OPTS:
        data.extend(json.load(open(path, encoding="utf-8")))
    by_page, used = {}, {}
    for e in data:
        by_page.setdefault(e["page"], []).append(e)
    linked = clash = 0
    for page, entries in by_page.items():
        fp = os.path.join(OUT, page + ".html")
        if not os.path.exists(fp):
            print("  missing page", page)
            continue
        h = open(fp, encoding="utf-8").read()
        page_linked = 0

        def one(m):
            nonlocal page_linked, linked, clash
            tag, attrs, inner = m.group(1), m.group(2), m.group(3)
            t = G._text(inner)
            if not (G.NUM.search(t) and G._items(t)):
                return m.group(0)
            out, run_items = [], []
            for n, stem in G._items(t):
                r, e = _best(stem, entries)
                if r >= MATCH and e["id"] not in used:
                    if run_items:
                        out.append('<p class="bp">%s</p>' % "   ".join(run_items))
                        run_items = []
                    out.append(article(e, stem))
                    used[e["id"]] = page
                    linked += 1
                    page_linked += 1
                else:
                    if r >= MATCH:
                        clash += 1
                    run_items.append("%d. %s" % (n, stem))
            if run_items:
                out.append('<p class="bp">%s</p>' % "   ".join(run_items))
            body = "".join(out)
            if tag == "li":
                return '<li class="qwrap">%s</li>' % body
            return body

        h2 = re.sub(r'<(p|li)(\s[^>]*)>(.*?)</\1>', one, h, flags=re.S)

        def drop_answers(m):
            t = m.group(3)
            if not re.search(r'Answers?:', G._text(t), re.I):
                return m.group(0)
            head = re.split(r'Answers?:', t, maxsplit=1, flags=re.I)[0].strip()
            return ('<p class="bp">%s</p>' % head) if head and G._items(G._text(head)) else ""

        h2 = re.sub(r'<(p|li)(\s[^>]*)>(.*?)</\1>', drop_answers, h2, flags=re.S)
        open(fp, "w", encoding="utf-8").write(h2)
        print(" %-14s %2d linked of %2d" % (page, page_linked, len(entries)))
    missing = [e["id"] for e in data if e["id"] not in used]
    print("linked %d of %d | clashes %d | not found %d %s" % (linked, len(data), clash, len(missing), missing[:10]))


if __name__ == "__main__":
    run()
