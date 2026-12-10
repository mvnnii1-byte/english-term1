# -*- coding: utf-8 -*-
"""The book's own Arabic note on L17 rule 3, and L19 section 7's table, note and
the eight printed corrections from p379."""
import os, re

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")

AR17 = ("انتبه: كلمات As a result / Therefore / Consequently تأتي في بداية جملة جديدة وبعدها فاصلة. "
        "لا نستخدمها لربط جملتين بفاصلة فقط.")
AR19 = ("ظروف الجملة (Sentence adverbs) تعبّر عن رأي الكاتب في الجملة كلها وتأتي غالبًا في أولها يليها فاصلة، "
        "مثل: Fortunately, Clearly, Undoubtedly, Arguably.")
ROWS = [["Luck", "fortunately / luckily; unfortunately / unluckily", "Luckily, I found my lost keys."],
        ["Surprise", "strangely, interestingly, surprisingly", "Strangely, he agreed to help us."],
        ["Certainty", "clearly, undoubtedly, arguably", "Undoubtedly, individual action matters."],
        ["Time / general", "currently, generally", "Generally, young people are more aware of the climate."]]
FIX = [("He is always late. He doesn't never come on time.", "He is never on time."),
       ("She speaks English good.", "She speaks English well."),
       ("He works hardly.", "He works hard."),
       ("I have eaten hard anything today.", "I have eaten hardly anything today."),
       ("He drives careful.", "He drives carefully."),
       ("The weather is very impossible.", "The weather is absolutely impossible."),
       ("I go always to school by bus.", "I always go to school by bus."),
       ("I have visited her late. (= recently)", "I have visited her lately.")]

# --- L17: the English stand-in becomes the book's Arabic ---------------------
p = os.path.join(OUT, "l17", "grammar.html")
s = open(p, encoding="utf-8").read()
eng = ("<p class=\"bp\">Note: As a result / Therefore / Consequently start a new sentence and are followed by a comma. "
       "They do not join two sentences with a comma alone.</p>")
ar = '<p class="bp ar2" dir="rtl" style="text-align:right">%s</p>' % AR17
if ar in s:
    print("grammarfix4: L17 note already the book's Arabic")
elif eng in s:
    s = s.replace(eng, ar, 1)
    open(p, "w", encoding="utf-8").write(s)
    print("grammarfix4: L17 note replaced with the book's Arabic")
else:
    print("grammarfix4: L17 note anchor not found")

# --- L19: section 7 table, Arabic note, eight corrections --------------------
p = os.path.join(OUT, "l19", "grammar.html")
s = open(p, encoding="utf-8").read()
if "g19" in s:
    print("grammarfix4: L19 additions already there")
else:
    anchor = "They usually start the sentence and are followed by a comma."
    i = s.find(anchor)
    if i < 0:
        print("grammarfix4: L19 section 7 sentence not found")
    else:
        end = s.find("</p>", i) + 4
        css = (".g19{width:100%;border-collapse:collapse;margin:10px 0 12px;font-size:13px;direction:ltr;text-align:left}"
               ".g19 th,.g19 td{border:1px solid #2A2A2A;padding:7px 9px;vertical-align:top}"
               ".g19 th{background:#141414;font-weight:600}"
               ".fixrow{font-size:14px;line-height:1.6;direction:ltr;text-align:left;margin:6px 0}")
        tbl = ('<table class="g19"><thead><tr><th>Use</th><th>Adverbs</th><th>Example</th></tr></thead><tbody>'
               + "".join("<tr><td>%s</td><td>%s</td><td>%s</td></tr>" % tuple(r) for r in ROWS)
               + '</tbody></table>'
               + '<p class="bp ar2" dir="rtl" style="text-align:right">%s</p>' % AR19
               + "".join('<p class="fixrow"><s>%s</s> &nbsp;&#10003; %s</p>' % (a, b) for a, b in FIX))
        s = s[:end] + tbl + s[end:]
        if ".g19{" not in s:
            s = s.replace("</style>", css + "</style>", 1)
        open(p, "w", encoding="utf-8").write(s)
        print("grammarfix4: L19 section 7 table, Arabic note and eight corrections added")
