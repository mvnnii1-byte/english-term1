# -*- coding: utf-8 -*-
"""Make every counter on the site read the built pages, not the lesson data.

The lesson JSON carries the counts from before the printed blocks were added,
so the dashboard and the lesson indexes drifted behind the pages. This pass
runs last: it counts `data-q` in the section pages themselves and rewrites the
numbers the interface shows.
"""
import glob
import os
import re

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
SECS = ("skills", "grammar", "vocab", "reading", "listening")


def count(path):
    try:
        return len(re.findall(r'<article[^>]*data-q="', open(path, encoding="utf-8").read()))
    except FileNotFoundError:
        return 0


def lesson_counts(n):
    d = os.path.join(OUT, "l%d" % n)
    return {s: count(os.path.join(d, s + ".html")) for s in SECS}


def run():
    lessons = sorted(int(m.group(1)) for m in
                     (re.match(r'l(\d+)$', os.path.basename(p))
                      for p in glob.glob(os.path.join(OUT, "l*"))) if m)
    per = {n: lesson_counts(n) for n in lessons}

    # ---- lesson index pages
    for n in lessons:
        fp = os.path.join(OUT, "l%d" % n, "index.html")
        if not os.path.exists(fp):
            continue
        h = open(fp, encoding="utf-8").read()
        c = per[n]
        total = sum(c.values())

        def row(m):
            sid = m.group(1)
            if sid not in c:
                return m.group(0)
            seg = m.group(0)
            seg = re.sub(r'<small>\d+ سؤال</small>',
                         '<small>%d سؤال</small>' % c[sid], seg)
            if '<small>' not in seg:
                seg = seg.replace('</div><div class="brow">',
                                  '<small>%d سؤال</small></div><div class="brow">' % c[sid], 1)
            return seg

        h = re.sub(r'<div class="lrow" data-sec="(\w+)">.*?<div class="brow">', row, h, flags=re.S)
        # a rule count is not a question count: show the questions, keep the rules as a note
        def rule(m):
            sid = m.group(1)
            if sid not in c:
                return m.group(0)
            seg = m.group(0)
            mm = re.search(r'<small>(\d+) قاعدة</small>', seg)
            if not mm:
                return seg
            return seg.replace(mm.group(0), '<small>%d سؤال · %s قاعدة</small>' % (c[sid], mm.group(1)))
        h = re.sub(r'<div class="lrow" data-sec="(\w+)">.*?<div class="brow">', rule, h, flags=re.S)
        h = re.sub(r'<span class="num">\d+</span> أقسام · <span class="num">\d+</span> سؤال',
                   '<span class="num">%d</span> أقسام · <span class="num">%d</span> سؤال'
                   % (len(re.findall(r'<div class="lrow" data-sec="', h)), total), h)
        h = re.sub(r'(<span class="num" data-rem>)\d+(</span>)', r'\g<1>%d\g<2>' % total, h)
        open(fp, "w", encoding="utf-8").write(h)

    # ---- unit pages and the front page
    for u in range(1, 6):
        ns = [4 * (u - 1) + i for i in range(1, 5)]
        ut = sum(sum(per.get(n, {}).values()) for n in ns)
        fp = os.path.join(OUT, "unit%d.html" % u)
        if os.path.exists(fp):
            h = open(fp, encoding="utf-8").read()
            h = re.sub(r'(data-total=")\d+(")', r'\g<1>%d\g<2>' % ut, h)
            h = re.sub(r'(4 دروس · <span class="num">)\d+(</span> سؤال)',
                       r'\g<1>%d\g<2>' % ut, h)
            # each lesson card shows that lesson's own total
            def lcard(m):
                n = int(m.group(1))
                return m.group(0)
            for n in ns:
                lt = sum(per.get(n, {}).values())
                h = re.sub(r'(<div class="kp">)\d+( سؤال</div>(?:(?!</div></div>).)*?href="l%d/")'
                           % n, r'\g<1>%d\g<2>' % lt, h, flags=re.S)
            open(fp, "w", encoding="utf-8").write(h)

    fp = os.path.join(OUT, "index.html")
    if os.path.exists(fp):
        h = open(fp, encoding="utf-8").read()
        grand = 0

        def card(m):
            nonlocal grand
            u = int(m.group(1))
            ns = [4 * (u - 1) + i for i in range(1, 5)]
            ut = sum(sum(per.get(n, {}).values()) for n in ns)
            grand += ut
            seg = m.group(0)
            seg = re.sub(r'(data-total=")\d+(")', r'\g<1>%d\g<2>' % ut, seg)
            seg = re.sub(r'(/\s*)\d+( سؤال)', r'\g<1>%d\g<2>' % ut, seg)
            return seg

        h = re.sub(r'<div class="kcard" data-unit="(\d)".*?</div></div>', card, h, flags=re.S)
        h = re.sub(r'(خمس وحدات · <span class="num">)\d+(</span> سؤال)',
                   r'\g<1>%d\g<2>' % grand, h)
        h = re.sub(r'(<span class="num" data-of>)\d+(</span>)', r'\g<1>%d\g<2>' % grand, h)
        story = sum(count(os.path.join(OUT, "story", "ch%d.html" % i)) for i in range(1, 11))
        term = sum(count(os.path.join(OUT, "story", "ch%d.html" % i)) for i in range(1, 6))
        h = re.sub(r'(data-story-term>)\d+(<)', r'\g<1>%d\g<2>' % term, h)
        open(fp, "w", encoding="utf-8").write(h)

    tot = sum(sum(c.values()) for c in per.values())
    print("counters: lessons %d questions, story term %d of %d"
          % (tot, term if 'term' in dir() else 0, story if 'story' in dir() else 0))
    for n in lessons:
        print("  l%d %d" % (n, sum(per[n].values())))


if __name__ == "__main__":
    run()
