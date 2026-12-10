# -*- coding: utf-8 -*-
"""Every question group's counter is the number of questions actually in it."""
import glob, os, re

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")


def run():
    changed = 0
    for f in sorted(glob.glob(os.path.join(OUT, "l*", "*.html")) + glob.glob(os.path.join(OUT, "story", "*.html"))):
        s = open(f, encoding="utf-8").read()
        head, *groups = s.split('<div class="qgroup">')
        out = [head]
        for g in groups:
            ids = set(re.findall(r'<article class="q[^"]*" data-q="([^"]+)"', g))
            m = re.search(r'(<span class="ins[^"]*num">)(\d+)( questions| سؤال| أسئلة)(</span>)', g)
            if m and ids and int(m.group(2)) != len(ids):
                g = g[:m.start(2)] + str(len(ids)) + g[m.end(2):]
                changed += 1
            out.append(g)
        new = '<div class="qgroup">'.join(out)
        if new != s:
            open(f, "w", encoding="utf-8").write(new)
    print("counters: %d group headers corrected" % changed)


if __name__ == "__main__":
    run()
