# -*- coding: utf-8 -*-
"""Printed questions the site had not carried.

The twenty-lesson check compares each printed question with the site. This file
adds the ones found absent, in the site's own card markup, with the book's own
wording and the GuideAnswer Book's model answer. Nothing here is written by us
except the Arabic, which is labelled.
"""
import re
from html import escape
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "out"
OURS = '<small lang="en" dir="ltr">Our Arabic</small>'

# page, question id, stem, our Arabic, the book's model answer, printed page
CARDS = [
    ("l8", "skills.html", "2.4.7.3",
     "Do you agree that comfort is not always the best kind of leisure? Give a reason and evidence from the text.",
     "هل توافق أن الراحة ليست دائما أفضل نوع من وقت الفراغ؟ أعط سببا ودليلا من النص.",
     "Claim: Yes, comfort is not always the best kind of leisure. Reason: This is because effort can give a deeper sense of satisfaction than rest. Evidence: The text says that after the long ride he felt a sense of achievement that no quiet afternoon at home could ever have given him. Explanation: This suggests that challenge can make free time more meaningful. Conclusion: Therefore, comfort is pleasant, but effort can be more rewarding.",
     "160"),
]


def card(qid, stem, ar, model, page):
    return ('<article class="q" data-q="%s" data-open="1" id="q%s">\n'
            '  <div class="meta"><span class="ins" dir="ltr">%s</span><span class="ins">Open answer \u00b7 from the book</span></div>\n'
            '  <p class="stem">%s</p><p class="bp" dir="rtl" lang="ar">%s<br>%s</p>\n'
            '  <div class="ans" data-panel="%s">\n'
            '    <p class="bp" dir="ltr"><small>Our note \u00b7 Why</small><br>Open question, so nothing is scored here. '
            'The book\'s own model answer: %s</p>'
            '<div class="more"><div class="ins">From the book</div><div class="where">GuideAnswer \u00b7 p%s</div></div>\n'
            '  </div>\n</article>\n') % (qid, qid, qid, escape(stem), escape(ar), OURS, qid, escape(model), page)


def main():
    added = 0
    for lesson, page, qid, stem, ar, model, pg in CARDS:
        p = OUT / lesson / page
        if not p.is_file():
            continue
        s = p.read_text(encoding="utf-8")
        if 'data-q="%s"' % qid in s:
            continue
        i = s.rfind("</article>")
        if i < 0:
            continue
        i += len("</article>")
        s = s[:i] + "\n" + card(qid, stem, ar, model, pg) + s[i:]
        p.write_text(s, encoding="utf-8")
        added += 1
    print("missing-cards:", added, "printed question(s) added")


if __name__ == "__main__":
    main()
