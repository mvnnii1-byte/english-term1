# -*- coding: utf-8 -*-
"""Lesson 3 reading: the eight comprehension questions the book prints.

The Questions Book prints 1.3.9.1 to 1.3.9.8 after the passage (Unit 1, pp57-58)
and the GuideAnswer Book prints their answers. The site carried the passage's
vocabulary items and its True/False pair but none of these eight. Everything
below is the book's wording; the Arabic is ours and says so.
"""
import re
from html import escape
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "out"
PAGE = OUT / "l3" / "reading.html"
PAGE_NO = "57-58"

OURS = '<small lang="en" dir="ltr">Our Arabic</small>'

CARDS = [
    ("1.3.9.1", "Which behavior is linked to the risk of becoming passive?",
     [("a", "Considering the cost of fresh vegetables"),
      ("b", "Attributing one's choices entirely to outside forces"),
      ("c", "Exercising regularly in a safe public park"),
      ("d", "Supporting shared public-health measures")], "b",
     "قد يصبح الشخص سلبيا إذا نسب كل اختياراته إلى عوامل خارجية.",
     "The book's answer is b: blaming every choice on outside forces is what the passage links to passivity."),
    ("1.3.9.2", "What does the expression \u201cstructural barriers\u201d mean in this passage?",
     [("a", "Buildings designed to prevent people from entering"),
      ("b", "Personal habits that are difficult to change"),
      ("c", "Rules that remove people's freedom of choice"),
      ("d", "Social, economic or environmental conditions that restrict choice")], "d",
     "الحواجز البنيوية هي الظروف الاجتماعية أو الاقتصادية أو البيئية التي تحد من الخيارات.",
     "The book's answer is d: the barriers are conditions, not buildings or habits."),
    ("1.3.9.3", "What can be inferred about the writer's attitude?",
     [("a", "Individuals alone should be held responsible for their health."),
      ("b", "Governments should control every personal health decision."),
      ("c", "Healthy behavior is shaped by both personal agency and external conditions."),
      ("d", "People have almost no ability to improve their own behavior.")], "c",
     "موقف الكاتب أن السلوك الصحي يتشكل بالاختيار الشخصي والظروف الخارجية معا.",
     "The book's answer is c: the passage keeps both personal agency and outside conditions in view."),
    ("1.3.9.4", "Which title best captures the debate presented in the passage?",
     [("a", "Personal Choice and Shared Responsibility in Healthy Living"),
      ("b", "Why Willpower Has No Influence on Human Behavior"),
      ("c", "How Advertising Helps Teenagers Make Healthy Choices"),
      ("d", "Government Control: The Only Route to Better Health")], "a",
     "أفضل عنوان هو الاختيار الشخصي والمسؤولية المشتركة في الحياة الصحية.",
     "The book's answer is a: the passage weighs personal choice against shared responsibility."),
]

OPEN = [
    ("1.3.9.5", "Find evidence from the text: Find one sentence showing that the final perspective balances personal freedom with outside support.",
     "أوجد من النص جملة توازن بين الحرية الشخصية والدعم الخارجي.",
     "\u201cProponents argue that these measures do not remove individual freedom \u2014 they reshape the environment so that the healthier choice becomes the easier choice.\u201d"),
    ("1.3.9.6", "How does the final section respond to the opposing views presented in the first two sections?",
     "كيف ترد الفقرة الأخيرة على الرأيين المتعارضين في الفقرتين الأولى والثانية؟",
     "It combines the two views by arguing that responsibility is shared. Individuals still make their own choices, but families, schools, communities and wider structures should create conditions that make healthy choices easier and more accessible."),
    ("1.3.9.7", "To what extent do you agree that responsibility for healthy living should be shared? Give two reasons.",
     "إلى أي مدى توافق أن مسؤولية الحياة الصحية يجب أن تكون مشتركة؟ أعط سببا."[:0] or "إلى أي مدى توافق أن مسؤولية الحياة الصحية مشتركة؟ اذكر سببين.",
     "I strongly agree that responsibility should be shared. First, individuals have agency and must make healthy choices for themselves. Second, social and economic conditions, such as income and access to safe facilities or healthy food, can limit the choices available to them."),
    ("1.3.9.8", "Suggest one practical way to help teenagers make healthier choices without removing their freedom.",
     "اقترح طريقة عملية لمساعدة المراهقين على اختيار الأصح دون سلب حريتهم.",
     "Schools could place healthier food in more visible and convenient positions while still allowing students to choose other options. This acts as a nudge rather than a ban."),
]


def card_mcq(qid, stem, opts, ans, ar, why):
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
            '<div class="rule1">Answer from section <span dir="ltr">Listening and Reading: Whose Responsibility Is It?</span>.</div>\n'
            '    <div class="more"><div class="ins">From the book</div><div class="where">Listening and Reading \u00b7 p%s</div></div>'
            '<button class="btn-step" data-more="%s">Steps</button>\n'
            '  </div>\n</article>\n') % (
        qid, escape(text_ans), ans, qid, qid, escape(stem), escape(ar), OURS, letters,
        qid, escape(text_ans), qid, escape(why), PAGE_NO, qid)


def card_open(qid, stem, ar, model):
    return ('<article class="q" data-q="%s" data-open="1" id="q%s">\n'
            '  <div class="meta"><span class="ins" dir="ltr">%s</span><span class="ins">Open answer \u00b7 from the book</span></div>\n'
            '  <p class="stem">%s</p><p class="bp" dir="rtl" lang="ar">%s<br>%s</p>\n'
            '  <div class="ans" data-panel="%s">\n'
            '    <p class="bp" dir="ltr"><small>Our note \u00b7 Why</small><br>Open question, so nothing is scored here. The book\'s own model answer: %s</p>'
            '<div class="more"><div class="ins">From the book</div><div class="where">GuideAnswer \u00b7 p%s</div></div>\n'
            '  </div>\n</article>\n') % (qid, qid, qid, escape(stem), escape(ar), OURS, qid, escape(model), PAGE_NO)


def main():
    s = PAGE.read_text(encoding="utf-8")
    if 'data-q="1.3.9.1"' in s:
        print("l3-reading: already present")
        return
    block = "".join(card_mcq(*c) for c in CARDS) + "".join(card_open(*c) for c in OPEN)
    i = s.rfind("</article>")
    if i < 0:
        print("l3-reading: no anchor")
        return
    i += len("</article>")
    s = s[:i] + "\n" + block + s[i:]
    PAGE.write_text(s, encoding="utf-8")
    print("l3-reading: 8 printed questions added (4 multiple choice, 4 open with the book's model answer)")


if __name__ == "__main__":
    main()
