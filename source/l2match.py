# -*- coding: utf-8 -*-
"""L2 p24: the seven-word match as real, tappable questions.

The Ministry Book prints a word list and meanings a-g. We first rendered it as
a static table, which a student cannot answer or have marked. This pass turns
the same pairing into seven question cards in the shape every other vocabulary
page uses: the word is the stem, four of the book's meanings are the options,
and the answer panel cites the book's own key (1 c, 2 a, 3 b, 4 e, 5 f, 6 g,
7 d). The book's instruction and its write-two-sentences task stay as printed.
"""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = os.path.join(HERE, "out", "l2", "vocab.html")
MARK = "data-l2match"

PAIRS = [
    ("well-being", "a state of being comfortable, healthy, and happy", "c"),
    ("sedentary", "involving little physical movement", "a"),
    ("mindfulness", "paying careful attention to the present moment", "b"),
    ("nutritionist", "a health expert who gives advice on what to eat to stay healthy", "e"),
    ("underestimated", "not valued enough", "f"),
    ("measurable", "noticeable or able to be tracked, counted, or seen", "g"),
    ("processed food", "any food that has been changed from its natural state often by adding sugar, salt or chemicals to make it last longer", "d"),
]
LETTERS = "abcd"


def esc(t):
    return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def cards():
    out = []
    n = len(PAIRS)
    for i, (word, meaning, key) in enumerate(PAIRS):
        opts = [meaning] + [PAIRS[(i + k) % n][1] for k in (1, 3, 5)]
        pos = i % 4
        opts = opts[1:pos] + [opts[0]] + opts[pos + 1:]
        qid = "l2.p24.%d" % (i + 1)
        o = "".join('<button class="opt" data-l="%s" data-q="%s"><span class="ltr">%s</span>'
                    '<span>%s</span></button>' % (LETTERS[j], qid, LETTERS[j], esc(t))
                    for j, t in enumerate(opts))
        out.append('<article class="q" data-q="%s" data-ans="%s" data-al="%s" id="q%s">'
                   '<div class="meta"><span class="ins" dir="ltr">Q%02d</span>'
                   '<span class="ins">Ministry Book \u00b7 p24</span></div>'
                   '<p class="stem"><b>%s</b></p><div class="opts">%s</div>'
                   '<div class="ans" data-panel="%s">'
                   '<div class="bar" dir="ltr"><span><b>%s</b></span>'
                   '<span class="verdict" data-verdict="%s"></span></div>'
                   '<div class="rule1">Answer from the Ministry Book, <span dir="ltr">p24</span>: '
                   '<span dir="ltr">%d %s</span>.</div>'
                   '<div class="more"><div class="ins">From the book</div>'
                   '<div class="where">Ministry Book \u00b7 p24 \u00b7 meaning %s</div></div>'
                   '<button class="btn-step" data-more="%s">Steps</button>'
                   '</div></article>'
                   % (qid, esc(meaning), LETTERS[pos], qid, i + 1, esc(word), o, qid,
                      esc(meaning), qid, i + 1, key, key, qid))
    return "".join(out)


def main():
    s = open(PAGE, encoding="utf-8").read()
    if MARK in s:
        print("l2match: already in place")
        return
    start = s.find('<table class="mb"><thead><tr><th>Words</th><th>Meanings</th>')
    if start < 0:
        raise SystemExit("l2match: the p24 match table is not on l2/vocab.html")
    end = s.find("</p>", s.find("The book\u2019s answers:", start))
    if end < 0:
        raise SystemExit("l2match: the answer key paragraph is not where expected")
    end += len("</p>")
    block = ('<div class="qgroup" %s><div class="qg-h">'
             '<span class="ins" dir="ltr">Match the word with its meaning</span>'
             '<span class="ins ar2 num">%d questions</span></div>'
             '<p class="bp">Tap the meaning that belongs to each word. '
             'The pairing is the Ministry Book\u2019s own answer key for p24.</p>%s</div>'
             % (MARK, len(PAIRS), cards()))
    s = s[:start] + block + s[end:]
    open(PAGE, "w", encoding="utf-8").write(s)
    print("l2match: l2/vocab.html -> %d answerable match questions" % len(PAIRS))


main()
