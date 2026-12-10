# -*- coding: utf-8 -*-
"""Replace lesson-1 stems, answers and options with the book's printed text.

The patch file maps our local question ids (V1.17, G3.11, R.2, ...) to the
book's own stem, answer, answer letter and printed options. Anything the
patch does not carry is left exactly as built.
"""
import html
import json
import os
import re

PATCH = "/downloads/l1-full-patch-9069b728.json"
PAGES = ("vocab", "grammar", "skills", "reading", "listening")

# book text that is really page furniture, never part of a question
JUNK = re.compile(r"Baccalaureate|SPARKLES|Guide Answer|Second Year|Term 1", re.I)


def _esc(s):
    return html.escape(s or "", quote=False)


def _attr(s):
    return html.escape(s or "", quote=True)


def _opts(qid, options):
    return "".join(
        f'<button class="opt" data-l="{_attr(o["letter"])}" data-q="{_attr(qid)}">'
        f'<span class="ltr">{_esc(o["letter"])}</span><span>{_esc(o["text"])}</span></button>'
        for o in options)


def _patch_article(art, item):
    """Return the patched article, or None when nothing could be applied."""
    qid = item["site_id"]
    before = art
    art = re.sub(r'(<p class="stem">).*?(</p>)',
                 lambda m: m.group(1) + _esc(item["stem"]) + m.group(2), art, count=1, flags=re.S)
    art = re.sub(r'data-ans="[^"]*"', lambda m: 'data-ans="%s"' % _attr(item["answer"]), art, count=1)
    if item.get("answer_letter"):
        if 'data-al="' in art:
            art = re.sub(r'data-al="[^"]*"', 'data-al="%s"' % _attr(item["answer_letter"]), art, count=1)
        else:
            art = art.replace('data-ans="', 'data-al="%s" data-ans="' % _attr(item["answer_letter"]), 1)
    # the answer bar repeats the answer as its own text
    art = re.sub(r'(<div class="bar"[^>]*>\s*<span><b>).*?(</b></span>)',
                 lambda m: m.group(1) + _esc(item["answer"]) + m.group(2), art, count=1, flags=re.S)
    # printed options: keep our own for the open questions the book prints without any
    if item.get("book_options") and qid != "R.2":
        new = '<div class="opts">%s</div>' % _opts(qid, item["book_options"])
        art, n = re.subn(r'<div class="opts">.*?</div>', lambda m: new, art, count=1, flags=re.S)
        if not n:
            art = art.replace('<div class="ans"', new + '<div class="ans"', 1)
    return art if art != before else None


def run(out):
    items = json.load(open(PATCH, encoding="utf-8"))
    by_page = {}
    for it in items:
        by_page.setdefault(it.get("page") or "grammar", []).append(it)
    changed, missing = 0, []
    for page in PAGES:
        fp = os.path.join(out, "l1", page + ".html")
        if not os.path.exists(fp):
            continue
        h = open(fp, encoding="utf-8").read()
        for it in by_page.get(page, []):
            pat = re.compile(r'<article[^>]*data-q="%s"[^>]*>.*?</article>' % re.escape(it["site_id"]), re.S)
            m = pat.search(h)
            if not m:
                missing.append(it["site_id"])
                continue
            new = _patch_article(m.group(0), it)
            if new:
                h = h[:m.start()] + new + h[m.end():]
                changed += 1
        open(fp, "w", encoding="utf-8").write(h)
    print("l1patch %d changed, %d missing%s" % (changed, len(missing),
                                                (" " + ",".join(missing[:8])) if missing else ""))
    return changed, missing


def check(out):
    """Report anything the book does not print: page furniture left, empty option blocks."""
    bad, noopts = [], []
    for page in PAGES:
        fp = os.path.join(out, "l1", page + ".html")
        if not os.path.exists(fp):
            continue
        h = open(fp, encoding="utf-8").read()
        for m in re.finditer(r'<article[^>]*data-q="([^"]+)"[^>]*>.*?</article>', h, re.S):
            art = m.group(0)
            if JUNK.search(art):
                bad.append(m.group(1))
            stem = re.search(r'<p class="stem">(.*?)</p>', art, re.S)
            if stem and JUNK.search(stem.group(1)):
                bad.append(m.group(1) + ":stem")
            opts = re.search(r'<div class="opts">(.*?)</div>', art, re.S)
            if not opts or opts.group(1).count("<button") < 2:
                noopts.append(m.group(1))
    return bad, noopts


if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    o = os.path.join(here, "out")
    run(o)
    b, n = check(o)
    print("junk left:", len(b), b[:10])
    print("no options:", len(n), n[:10])
