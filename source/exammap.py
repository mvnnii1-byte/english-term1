# -*- coding: utf-8 -*-
"""Make the ministry/exam exercises reachable from the lesson the student is in.

Every block on exam/unitN.html is printed on a page of the Exam Questions Book,
and each lesson of the unit owns a run of those pages. Each block now says which
lesson it belongs to, gets an id, and every lesson page ends with a link to the
blocks of its own lesson.
"""
import os, re

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")

# printed page range each lesson owns, read off the book's own lesson headings
LESSON_PAGES = {
    1: [(1, 2, 7), (2, 8, 14), (3, 15, 20), (4, 21, 37)],
    2: [(1, 59, 63), (2, 64, 67), (3, 68, 71), (4, 72, 88)],
    3: [(1, 119, 122), (2, 123, 125), (3, 126, 128), (4, 129, 145)],
    4: [(1, 162, 165), (2, 166, 169), (3, 170, 173), (4, 174, 190)],
    5: [(1, 221, 224), (2, 225, 228), (3, 229, 231), (4, 232, 248)],
}

def lesson_for(unit, page):
    for k, lo, hi in LESSON_PAGES.get(unit, []):
        if lo <= page <= hi:
            return k
    return None

report = []
for unit in (1, 2, 3, 4, 5):
    p = os.path.join(OUT, "exam", "unit%d.html" % unit)
    if not os.path.exists(p):
        continue
    s = open(p, encoding="utf-8").read()
    if 'data-lesson' in s:
        continue
    n = 0
    def add_lesson(m):
        global n
        block = m.group(0)
        pg = re.search(r'Exam Questions Book · p(\d+)', block)
        if not pg:
            return block
        k = lesson_for(unit, int(pg.group(1)))
        if k is None:
            return block
        n += 1
        tag = ('<span class="ins" dir="ltr" data-lesson="%d">Unit %d · Lesson %d · p%s</span>'
               % (k, unit, k, pg.group(1)))
        return block.replace('<div class="block-h">', '<div class="block-h">' + tag, 1)
    s = re.sub(r'<div class="block-h">.*?</div>', add_lesson, s, flags=re.S)
    open(p, "w", encoding="utf-8").write(s)
    report.append((unit, n))

print("exammap: lesson tag on", report, "blocks")


# ---- ids on the blocks, then a link block at the end of each lesson page
LINKS = {}
for unit in (1, 2, 3, 4, 5):
    p = os.path.join(OUT, "exam", "unit%d.html" % unit)
    if not os.path.exists(p):
        continue
    s = open(p, encoding="utf-8").read()
    if 'id="b%d-' % unit not in s:
        seen = {}
        def give_id(m):
            block = m.group(0)
            k = re.search(r'data-lesson="(\d+)"', block)
            pg = re.search(r'Exam Questions Book · p(\d+)', block)
            if not k or not pg:
                return block
            k = int(k.group(1))
            seen[k] = seen.get(k, 0) + 1
            bid = "b%d-%d-%d" % (unit, k, seen[k])
            LINKS.setdefault((unit, k), []).append((bid, pg.group(1)))
            return block.replace('<div class="bpart">', '<div class="bpart" id="%s">' % bid, 1)
        s = re.sub(r'<div class="bpart"><div class="block-h">.*?</div></div>', give_id, s, flags=re.S)
        open(p, "w", encoding="utf-8").write(s)
    # collect the lesson blocks whether they were just tagged or tagged before
    for m in re.finditer(r'<div class="bpart" id="(b\d+-(\d+)-\d+)"><div class="block-h">.*?data-lesson="(\d+)".*?p(\d+)', s, re.S):
        LINKS.setdefault((unit, int(m.group(3))), []).append((m.group(1), m.group(4)))

for (unit, k), items in sorted(LINKS.items()):
    n = (unit - 1) * 4 + k
    p = os.path.join(OUT, "l%d" % n, "index.html")
    if not os.path.exists(p):
        continue
    s = open(p, encoding="utf-8").read()
    if "Ministry exercises for this unit" in s:
        continue
    rows = "".join('<a class="wide" href="../exam/unit%d.html#%s">Exam Questions Book · p%s</a>' % (unit, bid, pg)
                   for bid, pg in items)
    blk = ('<div class="bpart"><div class="block-h"><span class="ins">Ministry exercises for this unit</span>'
           '<span class="ins" dir="ltr">Unit %d · Lesson %d</span></div>'
           '<p class="bp">The ministry and exam exercises for this lesson are printed in the Exam Questions Book; '
           'these links open the blocks that belong to this lesson.</p>'
           '<div class="tbar" dir="ltr">%s</div></div>' % (unit, k, rows))
    i = s.find('<div class="nextbar">')
    if i < 0:
        i = s.find('<div class="sfin">')
    if i < 0:
        i = s.find('<script src="../app.js')
    if i > 0:
        s = s[:i] + blk + s[i:]
        open(p, "w", encoding="utf-8").write(s)
print("exammap: lesson links added for", len(LINKS), "lessons")
