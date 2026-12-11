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


MCQ = [
    ("l1", "reading.html", "1.1.9.1",
     "The teacher ............. explains grammar lessons clearly is popular with students.",
     [("a", "where"), ("b", "who"), ("c", "when"), ("d", "which")], "b",
     "المدرس الذي يشرح دروس القواعد بوضوح محبوب بين الطلاب. الضمير الموصول للعاقل في محل الفاعل هو who.",
     "The noun is a person and the pronoun is the subject of explains, so the book's answer is who.",
     "57"),
    ("l1", "reading.html", "1.1.9.7",
     "The boy ............. I met at the library is in my class.",
     [("a", "where"), ("b", "when"), ("c", "why"), ("d", "whom")], "d",
     "الولد الذي قابلته في المكتبة في صفي. الضمير الموصول للعاقل في محل المفعول هو whom.",
     "I met the boy: the pronoun is the object, so the book's answer is whom.",
     "57"),
    ("l4", "vocab.html", "4.2.2.11",
     "An ............. can be hard to resist.",
     [("a", "advertisement"), ("b", "finding"), ("c", "product"), ("d", "brain")], "a",
     "الإعلان قد يكون صعب المقاومة.",
     "The sentence describes something that pulls you in; the book's answer is advertisement.",
     "90"),
    ("l4", "vocab.html", "4.2.2.42",
     "The ............. is easy to remember.",
     [("a", "consumer"), ("b", "product"), ("c", "designer"), ("d", "slogan")], "d",
     "الشعار سهل التذكر.",
     "A slogan is the short phrase made to be remembered; the book's answer is slogan.",
     "90"),
    ("unit3", "grammar.html", "3.5.4.3",
     "He worked hard; however he succeeded.",
     [("a", "He worked hard; however, he succeeded."),
      ("b", "He worked hard, however he succeeded."),
      ("c", "He worked hard however; he succeeded."),
      ("d", "He worked hard. However he succeeded.")], "a",
     "الجملة تحتاج فاصلة بعد however عندما تأتي في وسط الجملة.",
     "The book's correction is a: however takes a comma after it when it joins two clauses.",
     "155"),
    ("unit5", "grammar.html", "5.5.5.3",
     "The exam was very ........ (hard / hardly).",
     [("a", "hard"), ("b", "hardly")], "a",
     "نستخدم hard لأنها صفة تصف الامتحان، و hardly معناها بالكاد.",
     "The book's answer is hard: hardly means almost not, which is not what the sentence says.",
     "330"),
    ("unit5", "grammar.html", "5.5.6.4",
     "I have eaten hard anything today.",
     [("a", "I have eaten hardly anything today."),
      ("b", "I have eaten hard anything today."),
      ("c", "I have ate hardly anything today."),
      ("d", "I have been eaten hardly anything today.")], "a",
     "الصواب hardly أي بالكاد، وهي الظرف المناسب هنا.",
     "The book's correction is hardly anything: the adverb, not the adjective hard.",
     "331"),
]

# page, question id, stem, our Arabic, the book's model answer, printed page
CARDS = [
    ("l8", "skills.html", "2.4.7.4",
     "How did the narrator's idea of leisure change by the end of the text? Support your answer.",
     "كيف تغيرت فكرة الراوي عن وقت الفراغ في نهاية النص؟ ادعم إجابتك.",
     "Claim: His idea of leisure changed from stillness to effort. Reason: This is because the cycling trip showed him a different kind of enjoyment. Evidence: The text says he used to believe the best free day was completely quiet, but after the ride he felt a satisfaction that rest had never given him.",
     "160"),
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


def card_mcq(qid, stem, opts, ans, ar, why, page):
    letters = "".join('<button class="opt" data-l="%s" data-q="%s"><span class="ltr">%s</span><span>%s</span></button>'
                      % (l, qid, l, escape(t)) for l, t in opts)
    text_ans = dict(opts)[ans]
    return ('<article class="q" data-q="%s" data-ans="%s" data-al="%s" id="q%s">\n'
            '  <div class="meta"><span class="ins" dir="ltr">%s</span></div>\n'
            '  <p class="stem">%s</p><p class="bp" dir="rtl" lang="ar">%s<br>%s</p>\n'
            '  <div class="opts">%s</div>\n'
            '  <div class="ans" data-panel="%s">\n'
            '    <div class="bar" dir="ltr"><span><b>%s</b></span><span class="verdict" data-verdict="%s"></span></div>\n'
            '    <p class="bp" dir="ltr"><small>Our note \u00b7 Why</small><br>%s</p>'
            '<div class="more"><div class="ins">From the book</div><div class="where">Questions Book \u00b7 p%s</div></div>'
            '<button class="btn-step" data-more="%s">Steps</button>\n'
            '  </div>\n</article>\n') % (
        qid, escape(text_ans), ans, qid, qid, escape(stem), escape(ar), OURS, letters,
        qid, escape(text_ans), qid, escape(why), page, qid)


def main():
    added = 0
    for lesson, page, qid, stem, opts, ans, ar, why, pg in MCQ:
        p = OUT / ("%s-grammar.html" % lesson) if lesson.startswith("unit") else OUT / lesson / page
        if not p.is_file():
            continue
        s = p.read_text(encoding="utf-8")
        if 'data-q="%s"' % qid in s:
            continue
        i = s.rfind("</article>")
        if i < 0:
            continue
        i += len("</article>")
        s = s[:i] + "\n" + card_mcq(qid, stem, opts, ans, ar, why, pg) + s[i:]
        p.write_text(s, encoding="utf-8")
        added += 1
    for lesson, page, qid, stem, ar, model, pg in CARDS:
        p = OUT / ("%s-grammar.html" % lesson) if lesson.startswith("unit") else OUT / lesson / page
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
