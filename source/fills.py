# -*- coding: utf-8 -*-
"""Give the printed fill questions their four options.

The options are ours (the book prints only the answer), so each converted
question carries the same label the lesson-1 questions use. The question text
stays exactly as printed on the page; the file's stem is only used to confirm
the match.
"""
import html
import json
import os
import re

sys_path = os.path.dirname(os.path.abspath(__file__))
import sys
sys.path.insert(0, sys_path)
import gramextract as G  # noqa: E402

OPTS = "/downloads/grammar-fills-options-639f5f42.json"
OUT = os.path.join(sys_path, "out")
LESSONS = range(6, 21)


def _esc(s):
    return html.escape(s or "", quote=False)


def _norm(s):
    s = re.sub(r'^[\-\u2013\u2014\s]*\d{1,2}\.\s*', '', s or '')
    s = s.replace('…', '...').replace('……', '........')
    return re.sub(r'[\s\.\,\;\:\-\u2013\u2014]+', ' ', s).strip().lower()


def article(lesson, n, stem, opt):
    qid = "F%d.%d" % (lesson, n)
    btns = "".join(
        '<button class="opt" data-l="%s" data-q="%s"><span class="ltr">%s</span><span>%s</span></button>'
        % (_esc(o["letter"]), qid, _esc(o["letter"]), _esc(o["text"])) for o in opt["options"])
    return (
        '\n<article class="q" data-q="%s" data-ans="%s" data-al="%s">'
        '<div class="meta"><span class="ins" dir="ltr">Q%02d</span>'
        '<span class="ins">زيادة · خيارات من عندنا</span></div>'
        '<p class="stem">%s</p><div class="opts">%s</div>'
        '<div class="ans" data-panel="%s"><div class="bar" dir="ltr"><span><b>%s</b></span>'
        '<span class="verdict" data-verdict="%s"></span></div></div></article>\n'
        % (qid, _esc(opt["answer"]), _esc(opt["answer_letter"]), n, _esc(stem), btns,
           qid, _esc(opt["answer"]), qid))


def convert(lesson, by_lesson):
    fp = os.path.join(OUT, "l%d" % lesson, "grammar.html")
    if not os.path.exists(fp) or lesson not in by_lesson:
        return 0, 0
    h = open(fp, encoding="utf-8").read()
    made = left = 0

    def one(m):
        nonlocal made, left
        body = m.group(1)
        t = G._text(body)
        if not (G.NUM.search(t) and len(G.NUM.findall(t)) >= 1):
            return m.group(0)
        items = G._items(t)
        if not items:
            return m.group(0)
        out, run = [], []
        for n, stem in items:
            opt = by_lesson[lesson].get(n)
            if opt and _norm(opt["stem"])[:40] == _norm(stem)[:40]:
                if run:
                    out.append('<p class="bp">%s</p>' % "   ".join(run))
                    run = []
                out.append(article(lesson, n, stem, opt))
                made += 1
            else:
                run.append("%d. %s" % (n, stem))
                left += 1
        if run:
            out.append('<p class="bp">%s</p>' % "   ".join(run))
        return "".join(out)

    h2 = re.sub(r'<p class="bp">(.*?)</p>', one, h, flags=re.S)
    if h2 != h:
        open(fp, "w", encoding="utf-8").write(h2)
    return made, left


def main():
    data = json.load(open(OPTS, encoding="utf-8"))
    by_lesson = {}
    for it in data:
        by_lesson.setdefault(int(it["lesson"]), {})[int(it["n"])] = it
    tot_made = tot_left = 0
    for n in LESSONS:
        made, left = convert(n, by_lesson)
        if made or left:
            print(" l%-3d %2d linked, %2d still printed" % (n, made, left))
        tot_made += made
        tot_left += left
    print("fills linked %d of %d | still printed %d" % (tot_made, len(data), tot_left))


if __name__ == "__main__":
    main()
