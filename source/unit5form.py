# -*- coding: utf-8 -*-
"""Unit 5: give the ministry exercises back their shape.

The content of these exercises is on the page already; what was lost is the form.

5.2.10  eight statements printed as one paragraph -> eight tickable statements
        with the book's answer behind the reveal.
5.3.17-20  T/F/NG with the correction task dropped -> a correction box under
        each one ("if it is false, correct it").
5.4.24  four reflection questions merged into one item -> four items.
5.4.21  a presentation task squashed onto a comprehension question -> the
        question stays, the presentation task becomes its own writing block.
"""
import os, re

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")
P = os.path.join(OUT, "exam", "unit5.html")

def art(s, qid):
    return re.search(r'<article[^>]*data-id="%s".*?</article>' % re.escape(qid), s, re.S)

def self_block():
    return ('<div class="self"><span class="ins">Rate yourself</span>'
            '<button class="btn-step" type="button" data-self="ok">I got it right</button>'
            '<button class="btn-step" type="button" data-self="no">I got it wrong</button></div>')

s = open(P, encoding="utf-8").read()

# ---- 5.2.10: eight statements, tick four
m = art(s, "5.2.10")
if m and 'Identify the FOUR true statements' not in m.group(0):
    stmts = ["Renewable energy is now cheaper than fossil fuels in many countries.",
             "All governments have committed to 100% renewable energy by 2050.",
             "Wind and solar together provide a significant share of global electricity.",
             "The transition will create no new jobs.",
             "Developing nations are leapfrogging fossil fuels.",
             "Battery technology remains a major obstacle.",
             "Green hydrogen is a promising solution for heavy industry.",
             "Public investment alone is enough."]
    opts = "".join('<p class="bp"><button class="btn-step" type="button">%d</button> %s</p>'
                   % (i, t) for i, t in enumerate(stmts, 1))
    new = ('<article class="q" data-id="5.2.10" id="q5.2.10"><div class="ins" dir="ltr">5.2.10</div>'
           '<p class="stem">Identify the FOUR true statements.</p><div class="picks">%s</div>'
           '<button class="btn-step rev" type="button">Show the book answer</button>'
           '<div class="ans" data-panel style="display:none"><div class="ins">From the book · Exam Questions '
           'Book answers</div><div class="bar" dir="ltr"><span>True: 1, 3, 5, 7.</span>'
           '<span class="verdict"></span></div>%s</div></article>' % (opts, self_block()))
    s = s[:m.start()] + new + s[m.end():]
    print("unit5form: 5.2.10 is now a four-of-eight selection")

# ---- 5.3.17-20: add the correction box
n = 0
for qid in ("5.3.17", "5.3.18", "5.3.19", "5.3.20"):
    m = art(s, qid)
    if not m:
        continue
    a = m.group(0)
    if "If it is false" in a:
        continue
    a2 = a.replace('<button class="btn-step rev"',
                   '<p class="stem">If it is false, correct it:</p>'
                   '<textarea class="wans" rows="2" placeholder="Write the correction here"></textarea>'
                   '<button class="btn-step rev"', 1)
    s = s[:m.start()] + a2 + s[m.end():]
    n += 1
print("unit5form: correction box added to", n, "T/F items")

# ---- 5.4.24: four reflection questions, four items
m = art(s, "5.4.24")
if m and '5.4.24d' not in s:
    qs = [("a", "What is the most important thing you learned about climate change in this unit?", ""),
          ("b", "Which skill was most challenging, and how will you improve?", ""),
          ("c", "Are individual or collective actions more effective? Use a cause-and-effect structure.", ""),
          ("d", "What action do you commit to? Use JRE.",
           "Model for 4: I will switch off unused lights. Reason: it saves energy. Evidence: burning fossil "
           "fuels for power releases carbon dioxide, so using less electricity reduces emissions.")]
    out = []
    for suffix, q, ans in qs:
        panel = ('<button class="btn-step rev" type="button">Show the book answer</button>'
                 '<div class="ans" data-panel style="display:none"><div class="ins">From the book · Exam '
                 'Questions Book answers</div><div class="bar" dir="ltr"><span>%s</span>'
                 '<span class="verdict"></span></div>%s</div>' % (ans, self_block())) if ans else ""
        out.append('<article class="q qopen" data-kind="open" data-id="5.4.24%s" id="q5.4.24%s">'
                   '<div class="ins" dir="ltr">5.4.24 · %s</div><p class="stem">%s</p>'
                   '<textarea class="wans" rows="4" placeholder="Write your answer here"></textarea>%s</article>'
                   % (suffix, suffix, suffix.upper(), q, panel))
    s = s[:m.start()] + "".join(out) + s[m.end():]
    print("unit5form: 5.4.24 split into four reflection questions")

# ---- 5.4.21: the question stays, the presentation task gets its own block
m = art(s, "5.4.21")
if m and "Presentation task: plan your Eco-Leaders Program</p>" in m.group(0):
    a = m.group(0)
    a = a.replace("What did Ms. Karim believe? Presentation task: plan your Eco-Leaders Program",
                  "What did Ms. Karim believe?")
    pres = ('<article class="q qopen" data-kind="open" data-id="5.4.21p" id="q5.4.21p">'
            '<div class="ins" dir="ltr">Presentation task</div>'
            '<p class="stem">Plan your Eco-Leaders Program: the environmental problem, your proposed action, '
            'who will take part, the evidence that it can work, and how you will measure success.</p>'
            '<p class="stem">Use this frame: problem · action · team · evidence · how you will measure it.</p>'
            '<textarea class="wans" rows="8" placeholder="Write your presentation plan here"></textarea></article>')
    s = s[:m.start()] + a + pres + s[m.end():]
    print("unit5form: 5.4.21 split into the question and a presentation task")

open(P, "w", encoding="utf-8").write(s)
