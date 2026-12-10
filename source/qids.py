# -*- coding: utf-8 -*-
"""No page may carry the same question id twice.

Different build steps add questions to a page at different times (printed blocks
early, options and rewrites later), so an id generated early can collide with one
added later. This pass runs last, keeps the first article's id, and gives each
later duplicate the next free number inside the same block, rewriting every
reference inside that article (data-q, data-panel, data-verdict, data-for).
"""
import glob
import os
import re

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
ART = re.compile(r'<article class="q[^"]*" data-q="([^"]+)".*?</article>', re.S)
NUM = re.compile(r'^(.*-b\d+-)(\d+)$')


def fix_page(path):
    s = open(path, encoding="utf-8").read()
    seen, changed = set(), 0
    for m in list(ART.finditer(s)):
        qid = m.group(1)
        if qid not in seen:
            seen.add(qid)
            continue
        mm = NUM.match(qid)
        if not mm:
            continue
        head, n = mm.group(1), int(mm.group(2))
        while True:
            n += 1
            new = head + str(n)
            if new not in seen:
                break
        seen.add(new)
        block = m.group(0).replace('"%s"' % qid, '"%s"' % new)
        s = s[:m.start()] + block + s[m.end():]
        changed += 1
    if changed:
        open(path, "w", encoding="utf-8").write(s)
    return changed


def run():
    total = 0
    for f in sorted(glob.glob(os.path.join(OUT, "**", "*.html"), recursive=True)):
        c = fix_page(f)
        if c:
            print("qids %s: %d renumbered" % (os.path.relpath(f, OUT), c))
            total += c
    print("qids: %d duplicate ids renumbered" % total)


if __name__ == "__main__":
    run()
