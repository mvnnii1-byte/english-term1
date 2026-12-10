# -*- coding: utf-8 -*-
"""L2's review of participial phrases and relative clauses (Explanation Book p57,
and the ministry book's Grammar Focus on p24-25): the book's own definitions and
examples, then the book's two context tasks as open questions."""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")

BLOCK = ('<div class="bpart"><div class="block-h"><span class="ins">Explanation Book · p57</span>'
         '<span class="ins" dir="ltr">Grammar Focus: Participial Phrases and Relative Clauses</span></div>'
         '<p class="bp"><b>Participial phrase:</b> begins with a verb in its -ing or -ed form and adds detail to the '
         'main clause. It lets you pack more information into one sentence without losing clarity. '
         '<i>Exercising regularly, people reduce the risk of serious diseases.</i> '
         '<i>Motivated by their health goals, many individuals choose to adopt a more active lifestyle.</i> '
         'Use: present evidence efficiently while keeping your claim in the main clause.</p>'
         '<p class="bp"><b>Relative clause:</b> uses who, which or that to give more information about a noun. '
         'It lets you define, clarify, or add evidence. '
         '<i>Adolescents who sleep fewer than seven hours are significantly more likely to report anxiety.</i> '
         'Use: introduce and cite evidence, define key terms, or add nuance.</p>'
         '<p class="bp"><i>People who eat healthy food stay fit and active.</i> (relative clause) '
         '<i>People eating healthy food stay fit and active.</i> (participial phrase)</p>'
         '<div class="qgroup"><div class="qg-h"><span class="ins" dir="ltr">Grammar in Context</span>'
         '<span class="ins ar2 num">2 questions</span></div>'
         '<article class="q qopen" data-kind="open" data-id="L2R-1" id="qL2R-1">'
         '<div class="ins" dir="ltr">A</div>'
         '<p class="stem">Find THREE examples of participial phrases or relative clauses in the reading text. '
         'Underline and annotate them in the text.</p>'
         '<textarea class="wans" rows="4" placeholder="Write your answer here"></textarea>'
         '<button class="btn-step rev" type="button">Show the book answer</button>'
         '<div class="ans" data-panel style="display:none"><div class="ins">From the book · Grammar in Context</div>'
         '<div class="bar" dir="ltr"><span>The book asks you to find them in the reading text yourself; it prints no '
         'list of three.</span><span class="verdict"></span></div></div></article>'
         '<article class="q qopen" data-kind="open" data-id="L2R-2" id="qL2R-2">'
         '<div class="ins" dir="ltr">B</div>'
         '<p class="stem">Combine the sentences using a participial phrase: '
         '"Teenagers follow healthy habits. As a result, they improve their well-being."</p>'
         '<textarea class="wans" rows="4" placeholder="Write your answer here"></textarea>'
         '<button class="btn-step rev" type="button">Show our answer</button>'
         '<div class="ans" data-panel style="display:none"><div class="ins">Our answer · written by us</div>'
         '<div class="bar" dir="ltr"><span>Following healthy habits, teenagers improve their well-being.</span>'
         '<span class="verdict"></span></div></div></article></div></div>')

p = os.path.join(OUT, "l2", "grammar.html")
s = open(p, encoding="utf-8").read()
if "Participial Phrases and Relative Clauses" not in s:
    i = s.find('<div class="nextbar">')
    if i < 0:
        i = s.find('<div class="sfin">')
    s = s[:i] + BLOCK + s[i:]
    open(p, "w", encoding="utf-8").write(s)
    print("l2review: added the p57 review with its two context questions")
else:
    print("l2review: already on the page")
