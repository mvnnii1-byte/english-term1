# -*- coding: utf-8 -*-
"""L19 section 7: the defining sentence, the book's Arabic note, and the eight
printed corrections from p379."""
import os

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
P = os.path.join(OUT, "l19", "grammar.html")

SENT = ("Sentence adverbs show the writer's attitude to the whole sentence. "
        "They usually start the sentence and are followed by a comma.")
AR = ("ظروف الجملة (Sentence adverbs) تعبّر عن رأي الكاتب في الجملة كلها وتأتي غالبًا في أولها يليها فاصلة، "
      "مثل: Fortunately, Clearly, Undoubtedly, Arguably.")
FIX = [("He is always late. He doesn't never come on time.", "He is never on time."),
       ("She speaks English good.", "She speaks English well."),
       ("He works hardly.", "He works hard."),
       ("I have eaten hard anything today.", "I have eaten hardly anything today."),
       ("He drives careful.", "He drives carefully."),
       ("The weather is very impossible.", "The weather is absolutely impossible."),
       ("I go always to school by bus.", "I always go to school by bus."),
       ("I have visited her late. (= recently)", "I have visited her lately.")]

s = open(P, encoding="utf-8").read()
if "fixrow" in s:
    print("grammarfix5: already in place")
else:
    i = s.find('7. Sentence adverbs')
    if i < 0:
        print("grammarfix5: section 7 heading not found")
    else:
        j = s.find('</div>', i) + 6          # end of the heading block
        add = ('<p class="bp">%s</p>' % SENT
               + '<p class="bp ar2" dir="rtl" style="text-align:right">%s</p>' % AR
               + "".join('<p class="fixrow"><s>%s</s> &nbsp;&#10003; %s</p>' % (a, b) for a, b in FIX))
        s = s[:j] + add + s[j:]
        if ".fixrow{" not in s:
            s = s.replace("</style>", ".fixrow{font-size:14px;line-height:1.6;direction:ltr;text-align:left;margin:6px 0}</style>", 1)
        open(P, "w", encoding="utf-8").write(s)
        print("grammarfix5: sentence, Arabic note and eight corrections added")
