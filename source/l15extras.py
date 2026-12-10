# -*- coding: utf-8 -*-
"""L15: the three p302 tables, as Extra blocks, and the p301 citation fix.

The Explanation Book's page 302 prints three tables the site had nothing like:
Expressions and idioms (12 rows with Arabic), Verb + preposition (10 rows with
Arabic) and Do not mix: confusable words (6 rows, the difference spelled out in
English, the book prints no Arabic there). They sit on l15/vocab.html after the
word tables and before the quiz, labelled Extra, with the book's own Arabic.

The section label on the same page said the word tables run to p299-300; Table B
ends on p301, so the citation is corrected here too.
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = os.path.join(HERE, "out", "l15", "vocab.html")
MARK = "data-l15extras"

IDIOMS = [
    ("if you are not paying for the product, you are the product", "إذا لم تدفع ثمن المنتج فأنت المنتج"),
    ("keep users online", "إبقاء المستخدمين متصلين"),
    ("take up mental energy", "يستهلك طاقة ذهنية"),
    ("stay connected", "ابَق على اتصال"),
    ("in control of", "متحكم في"),
    ("not truly free", "ليس مجانيًا حقا"),
    ("at first glance", "للوهلة الأولى"),
    ("it is worth noting that", "من الجدير بالذكر أن"),
    ("a significant drawback is that", "عيب كبير هو أن"),
    ("it is not without its flaws", "ليس خاليًا من العيوب"),
    ("as long as possible", "لأطول وقت ممكن"),
    ("the first step to", "الخطوة الأولى نحو"),
]

PREP = [
    ("focus on", "يركز على"),
    ("react to", "يتفاعل مع"),
    ("take up", "يستهلك / يشغل"),
    ("wait for", "ينتظر"),
    ("benefit from", "يستفيد من"),
    ("access to", "الوصول إلى"),
    ("attention to", "الانتباه إلى"),
    ("depend on", "يعتمد على"),
    ("protect from", "يحمي من"),
    ("in control of", "متحكم في"),
]

CONFUSE = [
    ("app", "website",
     "An app is a program installed on a device. A website is a set of pages opened in a browser."),
    ("application", "app",
     "Application is the formal word. App is the short everyday word. They mean the same."),
    ("concentration", "conservation",
     "Concentration is focus. Conservation is protecting nature or resources."),
    ("notification", "notice",
     "A notification is an alert sent to a device. A notice is a written sign or announcement."),
    ("scroll", "stroll",
     "Scroll is to move through a screen. Stroll is to walk slowly for pleasure."),
    ("attention", "intention",
     "Attention is focus. Intention is a plan or aim."),
]

CSS = ('<style id="l15extras">'
       '.xar{font-family:var(--ar);direction:rtl;text-align:right;font-size:13px}'
       '</style>')


def table(headers, rows, ar_cols=()):
    head = "".join("<th>%s</th>" % h for h in headers)
    body = []
    for r in rows:
        cells = []
        for i, c in enumerate(r):
            cls = ' class="xar"' if i in ar_cols else ""
            cells.append("<td%s>%s</td>" % (cls, c))
        body.append("<tr>%s</tr>" % "".join(cells))
    return ('<table class="mb"><thead><tr>%s</tr></thead><tbody>%s</tbody></table>'
            % (head, "".join(body)))


def part(title, ref, inner):
    return ('<div class="bpart"><div class="block-h"><span class="ins" dir="ltr">%s</span>'
            '<span class="ins">%s</span></div>%s</div>' % (title, ref, inner))


def main():
    s = open(PAGE, encoding="utf-8").read()
    if MARK in s:
        print("l15extras: already in place")
        return
    fixed = 0
    if "Vocabulary: word tables</span><span class=\"ins\">pp299-300" in s:
        s = s.replace('Vocabulary: word tables</span><span class="ins">pp299-300',
                      'Vocabulary: word tables</span><span class="ins">pp299-301', 1)
        fixed = 1
    block = (CSS
             + part("Extra \u00b7 Expressions and idioms", "Explanation Book \u00b7 p302",
                    table(["Expression", "Arabic"], IDIOMS, ar_cols=(1,)))
             + part("Extra \u00b7 Verb + preposition", "Explanation Book \u00b7 p302",
                    table(["Pattern", "Arabic"], PREP, ar_cols=(1,)))
             + part("Extra \u00b7 Do not mix: confusable words", "Explanation Book \u00b7 p302",
                    table(["Word", "Not the same as", "The difference"], CONFUSE)))
    block = '<div %s>%s</div>' % (MARK, block)
    anchor = '<div class="qgroup" data-l15quiz>'
    i = s.find(anchor)
    if i < 0:
        raise SystemExit("l15extras: the quiz block is not on l15/vocab.html")
    s = s[:i] + block + s[i:]
    open(PAGE, "w", encoding="utf-8").write(s)
    print("l15extras: l15/vocab.html -> idioms %d, verb+prep %d, confusable %d, citation fixed %d"
          % (len(IDIOMS), len(PREP), len(CONFUSE), fixed))


main()
