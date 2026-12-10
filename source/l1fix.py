# -*- coding: utf-8 -*-
"""Two post-build fixes for lesson 1.

1. Every question's source line gets the printed page number the extraction
   confirmed (site id -> book id -> printed page).
2. The three JRE question blocks that sit in the middle of the reading passage
   move to one block just before the questions; the words are untouched.
"""
import json
import os
import re

PATCH = "/downloads/l1-full-patch-9069b728.json"
PAGES = "/downloads/l1-question-pages-07823668.json"
L1 = ("vocab", "grammar", "skills", "reading", "listening")


def page_numbers():
    site_to_book = {i["site_id"]: i["book_id"] for i in json.load(open(PATCH, encoding="utf-8"))}
    book_page = {q["id"]: q["page"] for q in json.load(open(PAGES, encoding="utf-8"))["questions"]}
    return {s: book_page.get(b) for s, b in site_to_book.items()}


def fill_pages(out):
    pages = page_numbers()
    filled = missing = 0
    for page in L1:
        fp = os.path.join(out, "l1", page + ".html")
        if not os.path.exists(fp):
            continue
        h = open(fp, encoding="utf-8").read()

        def one(m):
            nonlocal filled, missing
            art = m.group(0)
            qid = re.search(r'data-q="([^"]+)"', art).group(1)
            p = pages.get(qid)
            sec = re.search(r'<div class="where">(.*?)</div>', art, re.S)
            if not sec:
                return art
            name = re.sub(r'<[^>]+>', '', sec.group(1))
            name = re.sub(r'\s*·\s*ص\s*\d*\s*$', '', name).strip()
            if not p:
                missing += 1
                new = '<div class="where">%s</div>' % name
            else:
                filled += 1
                new = ('<div class="where"><span dir="ltr">%s</span> · ص%s</div>' % (name, p))
            return art.replace(sec.group(0), new, 1)

        h2 = re.sub(r'<article[^>]*data-q="[^"]+"[^>]*>.*?</article>', one, h, flags=re.S)
        if h2 != h:
            open(fp, "w", encoding="utf-8").write(h2)
    return filled, missing


def move_jre(out):
    fp = os.path.join(out, "l1", "reading.html")
    if not os.path.exists(fp):
        return 0
    h = open(fp, encoding="utf-8").read()
    calls = re.findall(r'<p class="bp callout">.*?</p>', h, re.S)
    if not calls:
        return 0
    for c in calls:
        h = h.replace(c, "", 1)
    block = '<div class="jreblock">%s</div>' % "".join(calls)
    i = h.find('<div class="qgroup"')
    if i < 0:
        return 0
    h = h[:i] + block + h[i:]
    open(fp, "w", encoding="utf-8").write(h)
    return len(calls)


if __name__ == "__main__":
    o = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
    f, m = fill_pages(o)
    j = move_jre(o)
    print("l1fix pages %d filled, %d without a page | jre blocks moved %d" % (f, m, j))
