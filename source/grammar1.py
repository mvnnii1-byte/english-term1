# -*- coding: utf-8 -*-
"""The grammar the book prints and the pages were missing.

L17 (printed p346): the book has five rules; the page carried three. Rules 4
(so / that is why / so that) and 5 (verbs of cause) are added here with the
book's own structure tables and examples.

L19: points 4-7 had their headings but no page reference, so they read as part
of rule 3. Each now carries the page it is printed on (p378, p379).

L16: the "1. Form" part carries the page of the block it belongs to (p319).
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")

def tbl(head, rows):
    th = "".join("<th>%s</th>" % h for h in head)
    tr = "".join("<tr>%s</tr>" % "".join('<td data-l="%s">%s</td>' % (head[i], c) for i, c in enumerate(r))
                 for r in rows)
    return ('<div class="gtblwrap" dir="ltr"><table class="gtbl"><thead><tr>%s</tr></thead>'
            '<tbody>%s</tbody></table></div>' % (th, tr))

def bpart(page, title, body):
    return ('<div class="bpart"><div class="block-h"><span class="ins">Explanation Book · %s</span>'
            '<span class="ins" dir="ltr">%s</span></div>%s</div>' % (page, title, body))

# ------------------------------------------------------------------ L17
R4 = bpart("p346", "4. so, that is why, so that", tbl(
    ["Structure", "Rule", "Example"],
    [("..., so + effect", "a comma before so; shows result",
      "Ice is melting fast, so sea levels are rising."),
     ("That's why + effect", "new sentence; shows result",
      "Rainfall patterns are changing. That's why crop production is falling."),
     ("so that + purpose", "shows purpose, not result",
      "We must act now so that future generations can inherit a safe planet.")]))

R5 = bpart("p346", "5. Verbs of cause: lead to, result in, cause, contribute to", tbl(
    ["Verb", "Rule", "Example"],
    [("lead(s) to / result(s) in", "+ noun phrase or gerund",
      "Rising temperature leads to melting ice. Ocean warming results in coral bleaching."),
     ("cause(s)", "+ noun phrase (no preposition)", "Extreme heat causes crop failure."),
     ("contribute(s) to", "helps to cause", "Cars contribute to pollution."),
     ("result from", "the effect result from the cause",
      "Coral bleaching results from ocean warming.")])
    + '<div class="gn"><span class="gl">Our Arabic · added by us</span><div class="gp ar" dir="rtl">'
      'القاعدة: بعد lead to / result in بنحط السبب الأول وبعده النتيجة، وبعدهم اسم أو V-ing. '
      'أما cause فبعدها اسم مباشرة من غير حرف جر. و result from بالعكس: النتيجة الأول وبعدها السبب.</div></div>')

p = os.path.join(OUT, "l17", "grammar.html")
s = open(p, encoding="utf-8").read()
if "4. so, that is why, so that" not in s:
    i = s.find('<div class="nextbar">')
    s = s[:i] + R4 + R5 + s[i:]
    open(p, "w", encoding="utf-8").write(s)
    print("grammar1: L17 rules 4 and 5 added from p346")

# ------------------------------------------------------------------ L19
p = os.path.join(OUT, "l19", "grammar.html")
s = open(p, encoding="utf-8").read()
n = 0
for title, page in (("4. How to form an adverb of manner", "p378"),
                    ("5. Clear up the confusion", "p378"),
                    ("6. Important notes on adverbs", "p378"),
                    ("7. Sentence adverbs (stance adverbials)", "p379")):
    old = '<div class="block-h"><span class="ins" dir="ltr">%s</span></div>' % title
    new = ('<div class="block-h"><span class="ins">Explanation Book · %s</span>'
           '<span class="ins" dir="ltr">%s</span></div>' % (page, title))
    if old in s:
        s = s.replace(old, new, 1)
        n += 1
open(p, "w", encoding="utf-8").write(s)
print("grammar1: L19 page references added on", n, "points")

# ------------------------------------------------------------------ L16
p = os.path.join(OUT, "l16", "grammar.html")
s = open(p, encoding="utf-8").read()
old = '<p class="bp">1. Form</p>'
new = '<p class="bp">1. Form <span class="ins">Explanation Book · p319</span></p>'
if old in s:
    s = s.replace(old, new, 1)
    open(p, "w", encoding="utf-8").write(s)
    print("grammar1: L16 form reference added")
