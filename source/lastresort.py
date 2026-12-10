# -*- coding: utf-8 -*-
"""Two printed items the options pass cannot reach, as reveal blocks.

Both answers are the book's, taken from the delivered files:
  l17/grammar  entry l17-g-1  -> "Due to"
  l4/grammar   blocks page 101 item 2 -> "were"
"""
import html, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gramextract as G

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")

CASES = [
    ("l17/grammar", "the heat, crops failed", "Due to", "l17-g-1"),
    ("l4/grammar", "(be) you, I would apologise", "were", "l4-grammar-b3-2x"),
]


def art(qid, n, stem, ans):
    return ('\n<article class="q qopen" data-q="%s" data-kind="open">'
            '<div class="meta"><span class="ins" dir="ltr">Q%02d</span>'
            '<span class="ins">إجابة من كتاب الإجابات</span></div>'
            '<p class="stem">%s</p>'
            '<button class="btn-step rev" type="button">شوف إجابة الكتاب</button>'
            '<div class="ans" data-panel="%s"><div class="bar" dir="ltr"><span>correct <b>%s</b></span>'
            '<span class="verdict" data-verdict="%s"></span></div>'
            '<div class="self"><span class="ins">قيّم نفسك</span>'
            '<button class="btn-step" type="button" data-self="ok" data-for="%s">أجبتها صح</button>'
            '<button class="btn-step" type="button" data-self="no" data-for="%s">أجبتها غلط</button>'
            '</div></div></article>\n'
            % (qid, n, html.escape(stem, quote=False), qid, html.escape(ans, quote=False), qid, qid, qid))


def run():
    for page, needle, ans, qid in CASES:
        fp = os.path.join(OUT, page + ".html")
        h = open(fp, encoding="utf-8").read()
        if 'data-q="%s"' % qid in h:
            continue

        def one(m):
            items = G._items(G._text(m.group(1)))
            if not items:
                return m.group(0)
            keep, out = [], []
            for n, st in items:
                if needle in st:
                    if keep:
                        out.append('<p class="bp">%s</p>' % "   ".join(keep))
                        keep = []
                    out.append(art(qid, n, st, ans))
                else:
                    keep.append("%d. %s" % (n, st))
            if keep:
                out.append('<p class="bp">%s</p>' % "   ".join(keep))
            return "".join(out)

        h2 = re.sub(r'<p class="bp">(.*?)</p>', one, h, flags=re.S)
        if h2 != h:
            open(fp, "w", encoding="utf-8").write(h2)
            print("lastresort: %s -> reveal" % page)
        else:
            print("lastresort: %s not found" % page)


if __name__ == "__main__":
    run()
