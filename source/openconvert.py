# -*- coding: utf-8 -*-
"""Restore the book's open-ended form for the items that were turned into
multiple choice with options we added.

The audit matched 169 live site questions whose stems are the book's own but
which carry four options the book never prints. This pass turns each one back
into the book's item type: the stem stays as printed, the options go, a writing
box takes their place, and the answer panel shows the GuideAnswer's model answer
where the book prints one and says plainly that it prints none where it does
not. Every converted item counts as a question and is never scored.

The list comes from /downloads/open-items-restore-b98978b4.csv (section A only;
section B's True/False items are the book's own form and are left alone). The
book's instruction line for each exercise is kept above its group.
"""
import csv
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")
CSV = "/downloads/open-items-restore-b98978b4.csv"
LESSONS = ("l4",)
MARK = "openconvert"
import json
# whole model answers read from the printed GuideAnswer pages (no cut)
ITEMS = json.load(open(os.path.join(HERE, "openconvert-items.json"), encoding="utf-8"))

FOOTER = re.compile(r'\s*S\s?PA\s?R\s?K\s?L\s?E\s?S.*$', re.S)
TRAIL = re.compile(r'\s*(Guide Answer Book|Explanation Book|Questions Book)\s*·[^.]*$', re.S)


def clean(t):
    t = FOOTER.sub('', t)
    t = TRAIL.sub('', t)
    t = re.sub(r'\s+', ' ', t).strip()
    t = re.sub(r'\s+\d{1,3}$', '', t)
    return t.strip(' .')


def short(t, limit=215):
    """The audit cut model answers at 220 characters. Keep a whole sentence."""
    if len(t) < limit:
        return t, False
    cut = max(t.rfind('. '), t.rfind('; '))
    if cut > len(t) * 0.6:
        return t[:cut + 1].strip(), True
    return t, True


def article(qid, stem, model, book, ref, page, meta):
    if model:
        panel = ('<div class="ans" data-panel="%s">'
                 '<div class="ins">From the book · the GuideAnswer\u2019s model answer</div>'
                 '<div class="bar" dir="ltr"><span><b>%s</b></span>'
                 '<span class="verdict"></span></div>'
                 '<div class="rule1">Answer from the book \u00b7 <span dir="ltr">%s</span> '
                 '\u00b7 <span dir="ltr">p%s</span>.</div>' % (qid, model, ref, page))
    else:
        panel = ('<div class="ans" data-panel="%s">'
                 '<div class="ins">From the book</div>'
                 '<div class="bar" dir="ltr"><span>The book prints no model answer for this task.</span>'
                 '<span class="verdict"></span></div>'
                 '<div class="rule1">Printed in the book \u00b7 <span dir="ltr">%s</span> '
                 '\u00b7 <span dir="ltr">p%s</span>.</div>' % (qid, ref, page))
    panel += ('<div class="more"><div class="ins">From the book</div>'
              '<div class="where">%s \u00b7 %s \u00b7 p%s</div></div>'
              '<button class="btn-step" data-more="%s">Steps</button></div></article>'
              % (book, ref, page, qid))
    return ('<article class="q qopen" data-kind="open" data-q="%s" id="q%s">'
            '<div class="meta"><span class="ins">%s</span>'
            '<span class="ins">Open answer \u00b7 from the book</span></div>'
            '<p class="stem">%s</p>'
            '<textarea class="wans" rows="3" placeholder="Write your answer here"></textarea>'
            '%s' % (qid, qid, meta, stem, panel))


def convert_page(page, rows):
    path = os.path.join(OUT, page)
    s = open(path, encoding="utf-8").read()
    done = 0
    first_of = {}
    for r in rows:
        qid = r["site_question_id"]
        m = re.search(r'<article class="q" data-q="%s".*?</article>' % re.escape(qid), s, re.S)
        if not m:
            print("openconvert: %s missing on %s" % (qid, page))
            continue
        blk = m.group(0)
        stem = re.search(r'<p class="stem">(.*?)</p>', blk, re.S)
        meta = re.search(r'<span class="ins">([^<]*)</span>', blk.split('<p class="stem">')[0])
        model = ITEMS.get(qid, {}).get('model') or clean(r["guideanswer_model_answer"])
        new = article(qid, stem.group(1).strip() if stem else "",
                      model, r["book"], r["book_ref"], r["book_page"],
                      meta.group(1) if meta else "From the book")
        s = s[:m.start()] + new + s[m.end():]
        done += 1
        first_of.setdefault(r["book_item_type"], qid)
    # the book's own instruction line above the first item of each exercise
    for itype, qid in first_of.items():
        head, _, rest = itype.partition(" - ")
        line = (head + (": " + rest if rest else "")).strip()
        anchor = '<article class="q qopen" data-kind="open" data-q="%s"' % qid
        i = s.find(anchor)
        if i < 0:
            continue
        note = ('<p class="bp" data-%s="%s"><b>%s</b> \u2014 the book\u2019s instruction for this exercise.</p>'
                % (MARK, qid, line))
        if note not in s[:i]:
            s = s[:i] + note + s[i:]
    open(path, "w", encoding="utf-8").write(s)
    return done


# ---- L4 Text A: the five gaps the book prints and the site never had --------
TEXTA = [
    ("If he (1) ............. (skip) breakfast, he feels tired before noon.", "skips"),
    ("If he (2) ............. (have) enough food with him tomorrow, he will not need to buy snacks.", "has"),
    ("He has promised that if the bus is delayed, he will (3) ............. (call) his family immediately.", "call"),
    ("If you feel dizzy, do not (4) ............. (continue) walking; stop and rest.", "continue"),
    ("She also puts a light jacket in his bag (5) ............. (case) the weather turns cold.", "in case"),
]


def add_texta(page="l4/grammar.html"):
    path = os.path.join(OUT, page)
    s = open(path, encoding="utf-8").read()
    if 'data-%s="4.grammar.36"' % MARK in s:
        return 0
    i = s.find("Text A: Conditionals")
    if i < 0:
        return 0
    j = s.find("</p></div>", i)
    if j < 0:
        return 0
    j += len("</p></div>")
    out = []
    for n, (stem, ans) in enumerate(TEXTA, start=36):
        qid = "4.grammar.%d" % n
        k = n - 35
        out.append(
            '<article class="q qopen" data-kind="open" data-q="' + qid + '" data-' + MARK + '="' + qid + '" id="q' + qid + '">'
            '<div class="meta"><span class="ins">From the book</span>'
            '<span class="ins">Open answer \u00b7 from the book</span></div>'
            '<p class="stem">' + stem + '</p>'
            '<textarea class="wans" rows="2" placeholder="Write the missing structure"></textarea>'
            '<div class="ans" data-panel="' + qid + '">'
            '<div class="ins">From the book \u00b7 the GuideAnswer\u2019s model answer</div>'
            '<div class="bar" dir="ltr"><span><b>' + ans + '</b></span><span class="verdict"></span></div>'
            '<div class="rule1">Answer from <span dir="ltr">Q 1.4.12.' + str(k) + '</span>, '
            '<span dir="ltr">73</span>.</div>'
            '<div class="more"><div class="ins">From the book</div>'
            '<div class="where">Questions Book \u00b7 Q 1.4.12.' + str(k) + ' \u00b7 p73</div></div>'
            '<button class="btn-step" data-more="' + qid + '">Steps</button></div></article>'
        )
    s = s[:j] + "".join(out) + s[j:]
    open(path, "w", encoding="utf-8").write(s)
    return len(out)



def main():
    rows = [r for r in csv.DictReader(open(CSV, encoding="utf-8-sig"))
            if r["group"].startswith("A") and r["lesson"] in LESSONS]
    pages = {}
    for r in rows:
        pages.setdefault(r["site_page"], []).append(r)
    total = 0
    for page, prs in pages.items():
        n = convert_page(page, prs)
        total += n
        print("openconvert: %s -> %d item(s) back to the book's open form" % (page, n))
    n = add_texta()
    total += n
    if n:
        print("openconvert: l4/grammar.html -> %d Text A gap item(s) added" % n)
    print("openconvert: %d of %d listed item(s) converted" % (total, len(rows)))


main()
