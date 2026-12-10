# -*- coding: utf-8 -*-
"""Turn the printed rewrite questions into reveal-and-self-assess blocks.

The pages l6-l20 print their grammar exercises as prose followed by an
"Answers:" line. The rewrite questions become answerable blocks (the book's
own wording and answer, hidden until the reader taps). The fill questions stay
printed for now; their options come later. The printed answers line goes.
"""
import html
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gramextract as G  # noqa: E402

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
LESSONS = range(6, 21)


def _esc(s):
    return html.escape(s or "", quote=False)


def article(lesson, idx, num, stem, answer):
    qid = "RW%d.%d" % (lesson, idx)
    return (
        '\n<article class="q qopen" data-q="%s" data-kind="open">'
        '<div class="meta"><span class="ins" dir="ltr">Q%02d</span>'
        '<span class="ins">إجابة من كتاب الإجابات</span></div>'
        '<p class="stem">%s</p>'
        '<button class="btn-step rev" type="button">شوف إجابة الكتاب</button>'
        '<div class="ans" data-panel="%s">'
        '<div class="bar" dir="ltr"><span>correct <b>%s</b></span>'
        '<span class="verdict" data-verdict="%s"></span></div>'
        '<div class="self"><span class="ins">قيّم نفسك</span>'
        '<button class="btn-step" type="button" data-self="ok" data-for="%s">أجبتها صح</button>'
        '<button class="btn-step" type="button" data-self="no" data-for="%s">أجبتها غلط</button>'
        '</div></div></article>\n'
        % (qid, num, _esc(stem), qid, _esc(answer), qid, qid, qid))


def convert(lesson):
    fp = os.path.join(OUT, "l%d" % lesson, "grammar.html")
    if not os.path.exists(fp):
        return 0, 0
    h = open(fp, encoding="utf-8").read()
    paras = list(re.finditer(r'<p class="bp">(.*?)</p>', h, re.S))
    ans_i = next((i for i, m in enumerate(paras) if re.search(r'Answers?:', G._text(m.group(1)), re.I)), None)
    if ans_i is None:
        return 0, 0
    # walk back over the numbered item paragraphs that belong to this block
    start = ans_i
    items = []
    while start > 0:
        t = G._text(paras[start - 1].group(1))
        if G.NUM.search(t) and len(G.NUM.findall(t)) >= 1:
            items = G._items(t) + items
            start -= 1
        else:
            break
    ans_text = G._text(paras[ans_i].group(1))
    parts = re.split(r'Answers?:', ans_text, maxsplit=1, flags=re.I)
    head = parts[0].strip()
    ans_text = ("Answers: " + parts[1]) if len(parts) > 1 else ""
    if head and G.NUM.search(head):
        items = G._items(head) + items
    answers = G._answers(ans_text)
    if not items:
        return 0, 0
    out, run, made = [], [], 0
    for n, stem in items:
        a = answers.get(n, "")
        if G.kind_of(stem, a) == "rewrite" and a:
            if run:
                out.append('<p class="bp">%s</p>' % "   ".join(run))
                run = []
            made += 1
            out.append(article(lesson, n, n, stem, a))
        else:
            run.append("%d. %s" % (n, stem))
    if run:
        out.append('<p class="bp">%s</p>' % "   ".join(run))
    first, last = paras[start], paras[ans_i]
    h = h[:first.start()] + "".join(out) + h[last.end():]
    open(fp, "w", encoding="utf-8").write(h)
    return made, len(items) - made


def allowed_lessons():
    """Skip a lesson whose printed block did not parse cleanly (flagged in the report)."""
    try:
        d = json.load(open("/downloads/grammar-printed-questions.json", encoding="utf-8"))
    except Exception:
        return set(LESSONS)
    ok = set()
    for r in d.get("scope_l6_l20", []):
        if any(b.get("parsed", True) for b in r["blocks"]):
            ok.add(int(r["lesson"]))
    return ok


def main():
    tot_rw = tot_fill = 0
    skip = set(LESSONS) - allowed_lessons()
    for n in sorted(skip):
        print(" l%-3d skipped: its printed block did not parse cleanly" % n)
    for n in [x for x in LESSONS if x not in skip]:
        rw, fl = convert(n)
        if rw or fl:
            print(" l%-3d %2d rewrite -> answerable, %2d fill still printed" % (n, rw, fl))
        tot_rw += rw
        tot_fill += fl
    print("rewrite converted %d | fill left printed %d" % (tot_rw, tot_fill))


if __name__ == "__main__":
    main()
