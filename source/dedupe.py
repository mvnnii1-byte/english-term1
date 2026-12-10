# -*- coding: utf-8 -*-
"""Drop printed copies of questions that already exist as answerable articles.

The printed blocks were rebuilt from the extraction file, but the same item can
still sit in an older paragraph elsewhere on the page. Two copies of one
question, one of them unanswerable, is a defect; the article wins.
"""
import glob
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gramextract as G  # noqa: E402
import fillsall  # noqa: E402

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
TRAIL = re.compile(r'\s*\(([^()]*)\)\s*$')


def norm(s):
    s = TRAIL.sub("", s or "")
    s = re.sub(r'[\._]{2,}', ' ', s)
    s = re.sub(r'^[\-\u2013\u2014\s]*\d{1,2}\.\s*', '', s)
    s = re.sub(r'[^a-z0-9]+', ' ', s.lower())
    return ' '.join(s.split())


def _entries():
    out = []
    for path in fillsall.OPTS:
        if os.path.exists(path):
            out.extend(json.load(open(path, encoding="utf-8")))
    return out


def run():
    entries = _entries()
    dropped = 0
    built = 0
    for fp in sorted(glob.glob(os.path.join(OUT, "**", "*.html"), recursive=True)):
        h = open(fp, encoding="utf-8").read()
        if '<article' not in h or '<p class="bp">' not in h:
            continue
        stems = {norm(G._text(m.group(1))) for m in
                 re.finditer(r'<p class="stem">(.*?)</p>', h, re.S)}
        stems.discard("")

        def one(m):
            nonlocal dropped, built
            items = G._items(G._text(m.group(1)))
            if not items:
                return m.group(0)
            keep = []
            for n, st in items:
                if norm(st) in stems:
                    dropped += 1
                    continue
                r, e = fillsall._best(st, entries)
                if r >= 0.95:
                    keep.append(fillsall.article(e, st))
                    built += 1
                else:
                    keep.append("%d. %s" % (n, st))
            if len(keep) == len(items):
                return m.group(0)
            run_keep, out = [], []
            for x in keep:
                if x.lstrip().startswith("<article"):
                    if run_keep:
                        out.append('<p class="bp">%s</p>' % "   ".join(run_keep))
                        run_keep = []
                    out.append(x)
                else:
                    run_keep.append(x)
            if run_keep:
                out.append('<p class="bp">%s</p>' % "   ".join(run_keep))
            return "".join(out)

        h2 = re.sub(r'<p class="bp">(.*?)</p>', one, h, flags=re.S)
        if h2 != h:
            open(fp, "w", encoding="utf-8").write(h2)
    print("dedupe: removed %d duplicate printed items, linked %d stragglers" % (dropped, built))


if __name__ == "__main__":
    run()
