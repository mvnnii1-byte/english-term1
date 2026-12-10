# -*- coding: utf-8 -*-
"""Apply the Arabic gloss corrections to the twenty vocabulary pages.

Each fix names the lesson, the word and the gloss to replace, so a fix can
never land on the wrong row: the word's own block has to contain that exact
old gloss.
"""
import html
import json
import os
import re

FIXES = "/downloads/gloss-fixes-d6ade6f0.json"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")


def _block(h, word):
    """The <div class="vw" data-w="..."> block for one headword."""
    m = re.search(r'<div class="vw" data-w="%s">.*?(?=<div class="vw" data-w="|\Z)'
                  % re.escape(word.lower()), h, re.S)
    return m


def run(out=OUT):
    fixes = json.load(open(FIXES, encoding="utf-8"))
    by_lesson = {}
    for f in fixes:
        by_lesson.setdefault(int(f["lesson"]), []).append(f)
    changed = notfound = 0
    missed = []
    for lesson, items in sorted(by_lesson.items()):
        fp = os.path.join(out, "l%d" % lesson, "vocab.html")
        if not os.path.exists(fp):
            notfound += len(items)
            missed.extend((lesson, i["word"], "no page") for i in items)
            continue
        h = open(fp, encoding="utf-8").read()
        for it in items:
            word, old, new = it["word"], it["old"], it["new"]
            m = _block(h, word)
            if not m:
                notfound += 1
                missed.append((lesson, word, "no block"))
                continue
            block = m.group(0)
            pat = '<span class="arv">%s</span>' % html.escape(old, quote=False)
            if pat not in block:
                notfound += 1
                missed.append((lesson, word, "gloss differs"))
                continue
            newblock = block.replace(pat, '<span class="arv">%s</span>' % html.escape(new, quote=False), 1)
            h = h[:m.start()] + newblock + h[m.end():]
            changed += 1
        open(fp, "w", encoding="utf-8").write(h)
    print("gloss changed %d | not found %d" % (changed, notfound))
    for x in missed[:15]:
        print("   missed", x)
    return changed, notfound, missed


if __name__ == "__main__":
    run()
