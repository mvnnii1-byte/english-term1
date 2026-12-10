# -*- coding: utf-8 -*-
"""l1/grammar block 2 item 4: the book prints three possible answers, so it
cannot be a single-button question. Turn the printed item into a reveal block
with the book's own answer line. Runs after fillsall, so the item may sit in
the middle of a printed run and has to be lifted out of it.
"""
import html
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gramextract as G  # noqa: E402

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
PAGE = "l1/grammar"
STEM = "The man ........ I spoke to is the principal. (who / whom / that, choose all possible)"
ANS = "who / whom / that (or no pronoun)"
QID = "l1-grammar-b2-4"


def _esc(s):
    return html.escape(s or "", quote=False)


ARTICLE = (
    '\n<article class="q qopen" data-q="%s" data-kind="open">'
    '<div class="meta"><span class="ins" dir="ltr">Q04</span>'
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
    % (QID, _esc(STEM), QID, _esc(ANS), QID, QID, QID))


def run():
    fp = os.path.join(OUT, PAGE + ".html")
    h = open(fp, encoding="utf-8").read()
    if 'data-q="%s"' % QID in h:
        print("l1special already applied")
        return

    def one(m):
        items = G._items(G._text(m.group(1)))
        if not any("choose all possible" in st for _, st in items):
            return m.group(0)
        keep = ["%d. %s" % (n, st) for n, st in items if "choose all possible" not in st]
        head = ('<p class="bp">%s</p>' % "   ".join(keep)) if keep else ""
        return head + ARTICLE

    h2 = re.sub(r'<p class="bp">(.*?)</p>', one, h, flags=re.S)
    if h2 == h:
        print("l1special: item not found")
        return
    open(fp, "w", encoding="utf-8").write(h2)
    print("l1special: item 4 -> reveal block")


if __name__ == "__main__":
    run()
