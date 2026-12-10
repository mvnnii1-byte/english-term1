# -*- coding: utf-8 -*-
"""Every number a lesson page shows about itself comes from the built pages.

The lesson page carries two kinds of count: the visible per-section labels and
an embedded JSON map (#pdata) the page's own script uses to work out progress.
Both were written by the page builder from the lesson data, before the post
passes added or dropped questions, so they drifted: l15 vocabulary advertised
129 questions on a page that holds 48, and l1 and l2 vocabulary advertised 69
and 56 on pages that hold none. A student who counts the page and gets another
number stops trusting the rest of the site.

This pass runs after every other pass and recounts from the pages themselves:
one card per data-q in each section page, the word cards on the vocabulary
page, and the lesson total. It rewrites the embedded map and the visible
labels, and prints every row where the old number was wrong.
"""
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")
SECS = ("skills", "grammar", "vocab", "reading", "listening")

PDATA = re.compile(r'(<script id="pdata"[^>]*>)(.*?)(</script>)', re.S)
LROW = re.compile(r'<div class="lrow" data-sec="(\w+)">.*?<div class="brow">', re.S)
# "12 questions", "12 questions · 6 rules in this lesson", "12 سؤال"
NUM = re.compile(r'<small>(\d+)(\s*(?:questions|سؤال))')
TOTLINE = re.compile(r'(<span class="num">)\d+(</span> أقسام · <span class="num">)\d+(</span> سؤال)')
TOTLINE_EN = re.compile(r'(<span class="num">)\d+(</span> sections · <span class="num">)\d+(</span> questions)')
REM = re.compile(r'(<span class="num" data-rem>)\d+(</span>)')


def cards(path):
    try:
        s = open(path, encoding="utf-8").read()
    except FileNotFoundError:
        return 0, [], []
    # one entry per question card: the options carry data-q too, so read the
    # article tags only
    open_ids = re.findall(r'<article\b(?=[^>]*data-kind="open")(?=[^>]*data-q="([^"]+)")[^>]*>', s)
    return (len(re.findall(r'<div class="vw"', s)),
            re.findall(r'<article[^>]*data-q="([^"]+)"', s), open_ids)


def fix_lesson(n):
    d = os.path.join(OUT, "l%d" % n)
    ip = os.path.join(d, "index.html")
    if not os.path.exists(ip):
        return []
    h = open(ip, encoding="utf-8").read()
    qsec, tot, drift, written = {}, {}, [], {}
    for sid in SECS:
        nwords, ids, opens = cards(os.path.join(d, sid + ".html"))
        if sid == "vocab":
            words = nwords
        for q in ids:
            qsec[q] = sid
        tot[sid] = len(ids)
        written.update(dict.fromkeys(opens, 1))

    m = PDATA.search(h)
    if not m:
        return []
    old = json.loads(m.group(2))
    total = sum(tot.values())
    new = {"qsec": qsec, "tot": tot, "words": words, "total": total, "written": written}
    for sid in SECS:
        if old.get("tot", {}).get(sid, 0) != tot[sid]:
            drift.append((sid, old.get("tot", {}).get(sid, 0), tot[sid]))
    if old.get("words") != words or old.get("total") != total:
        drift.append(("words/total", "%s/%s" % (old.get("words"), old.get("total")),
                      "%s/%s" % (words, total)))
    body = json.dumps(new, separators=(",", ":"), ensure_ascii=False)
    h = h[:m.start(2)] + body + h[m.end(2):]
    for sid in SECS:
        section = os.path.join(d, sid + '.html')
        if os.path.isfile(section):
            page = open(section, encoding='utf-8').read()
            new_page = PDATA.sub(lambda match: match[1] + body + match[3], page, count=1)
            if page != new_page:
                open(section, 'w', encoding='utf-8').write(new_page)

    # the visible per-section labels, same numbers
    def lrow(mm):
        sid = mm.group(1)
        seg = mm.group(0)
        if sid in tot:
            seg = NUM.sub(lambda x: '<small>%d%s' % (tot[sid], x.group(2)), seg, count=1)
        return seg

    h = LROW.sub(lrow, h)
    section_count = len(re.findall(r'<div class="lrow" data-sec="', h))
    h = TOTLINE.sub(lambda x: "%s%d%s%d%s" % (x.group(1), section_count, x.group(2), total, x.group(3)), h, count=1)
    h = TOTLINE_EN.sub(lambda x: "%s%d%s%d%s" % (x.group(1), section_count, x.group(2), total, x.group(3)), h, count=1)
    h = REM.sub(lambda x: "%s%d%s" % (x.group(1), total, x.group(2)), h, count=1)
    open(ip, "w", encoding="utf-8").write(h)
    return drift


def fix_units():
    """The unit pages carry one card per lesson with the lesson's question count."""
    rows = 0
    for u in range(1, 6):
        fp = os.path.join(OUT, "unit%d.html" % u)
        if not os.path.exists(fp):
            continue
        h = open(fp, encoding="utf-8").read()
        for k in range(1, 5):
            n = 4 * (u - 1) + k
            total = 0
            for sid in SECS:
                total += len(cards(os.path.join(OUT, "l%d" % n, sid + ".html"))[1])
            pat = re.compile(r'(<div class="kt">Unit %d \u00b7 Lesson %d</div>'
                             r'<div class="kp">)\d+(\s*questions?)' % (u, k))
            def sub(mm, total=total):
                return "%s%d%s" % (mm.group(1), total, mm.group(2))
            new, cnt = pat.subn(sub, h, count=1)
            if cnt:
                if new != h:
                    rows += 1
                h = new
        open(fp, "w", encoding="utf-8").write(h)
    print("secmap: %d unit lesson card(s) corrected" % rows)


def run():
    rows = 0
    for n in range(1, 21):
        drift = fix_lesson(n)
        for sid, a, b in drift:
            rows += 1
            print("secmap: l%d %-10s was %s, now %s" % (n, sid, a, b))
    fix_units()
    print("secmap: %d count row(s) corrected from the built pages" % rows)


run()
