# -*- coding: utf-8 -*-
"""Last pass: a printed paragraph whose text is already an answerable question
on the same page is dropped. Runs after dedupe, which handles runs of items."""
import glob, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gramextract as G
import dedupe as D

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")


def run():
    n = 0
    for fp in sorted(glob.glob(os.path.join(OUT, "**", "*.html"), recursive=True)):
        h = open(fp, encoding="utf-8").read()
        if '<p class="bp">' not in h:
            continue
        stems = {D.norm(G._text(m.group(1))) for m in re.finditer(r'<p class="stem">(.*?)</p>', h, re.S)}
        stems.discard("")

        def one(m):
            nonlocal n
            items = G._items(G._text(m.group(1)))
            if not items:
                return m.group(0)
            keep = []
            for num, st in items:
                if D.norm(st) in stems:
                    n += 1
                else:
                    keep.append("%d. %s" % (num, st))
            if len(keep) == len(items):
                return m.group(0)
            return ('<p class="bp">%s</p>' % "   ".join(keep)) if keep else ""

        h2 = re.sub(r'<p class="bp">(.*?)</p>', one, h, flags=re.S)

        def li_one(m):
            nonlocal n
            inner = m.group(3)
            t = G._text(inner)
            if re.search(r'Answers?:', t, re.I):
                n += 1
                return ""
            items = G._items(t)
            if not items:
                return m.group(0)
            keep = ["%d. %s" % (num, st) for num, st in items if D.norm(st) not in stems]
            if len(keep) == len(items):
                return m.group(0)
            n += len(items) - len(keep)
            return ('<li class="qwrap"><p class="bp">%s</p></li>' % "   ".join(keep)) if keep else ""

        h2 = re.sub(r'<(li)(\s[^>]*)?>(.*?)</\1>', li_one, h2, flags=re.S)
        if h2 != h:
            open(fp, "w", encoding="utf-8").write(h2)
    print("trim: dropped %d printed paragraphs already answerable" % n)


if __name__ == "__main__":
    run()
