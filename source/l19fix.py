# -*- coding: utf-8 -*-
"""l19/skills: rebuild the "Complete or rewrite" block.

The source page held this exercise as ~20 loose <p class="bp"> fragments with
the item numbers glued onto the end of the previous fragment, so no numbered
item was ever found and the answers leaked as "· 7 He swims well." text. This
rebuilds the ten printed items from the book, and turns the three open ones
(rewrite / put in order) into reveal blocks with the book's own answers.
"""
import html
import os
import re

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
PAGE = "l19/skills"

FILLS = ["1. He ........ (never / hardly) eats junk food. Choose the adverb of frequency.",
         "2. She sings ........ (beautiful). Give the adverb.",
         "3. The exam was very ........ (hard / hardly).",
         "4. I have ........ (late / lately) been to the club.",
         "5. The film was ........ (very / absolutely) wonderful."]
TAIL = ["9. Egypt has ........ reduced its reliance on fossil fuels. (significantly / hardly)",
        "10. ...... , I found my keys. (Luckily / Lately)"]
OPEN = [(6, "Rewrite: She is a good speaker. (use an adverb)", "She speaks well."),
        (7, "Rewrite: He is good at swimming. (use an adverb)", "He swims well."),
        (8, "Put in order: goes / she / school / always / to", "She always goes to school.")]


def _esc(s):
    return html.escape(s or "", quote=False)


def article(n, stem, answer):
    qid = "l19-skills-b1-%d" % n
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
        '</div></div></article>\n' % (qid, n, _esc(stem), qid, _esc(answer), qid, qid, qid))


def run():
    fp = os.path.join(OUT, PAGE + ".html")
    h = open(fp, encoding="utf-8").read()

    built = ('<p class="bp">%s</p>' % "   ".join(FILLS)
             + "".join(article(n, s, a) for n, s, a in OPEN)
             + '<p class="bp">%s</p>' % "   ".join(TAIL))

    # the shattered block: from the "Complete or rewrite: 1." fragment to the
    # fragment that still carries the leaked answer line
    m = re.search(r'<p class="bp">Complete or rewrite:\s*1\..*?·\s*9 significantly[^<]*</p>', h, re.S)
    if not m:
        print("l19fix: block not found")
        return
    h = h[:m.start()] + built + h[m.end():]
    open(fp, "w", encoding="utf-8").write(h)
    print("l19fix rebuilt 10 items (7 fills, 3 reveal)")


if __name__ == "__main__":
    run()
