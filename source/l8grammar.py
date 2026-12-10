# -*- coding: utf-8 -*-
"""L8: the explanation for the three points its questions already test.
Explanation Book p185-186, "More Grammar for Unit 2": comparison with as ... as,
the future perfect (will have + V3), and used to / be used to / get used to.
The tables are the book's own; the Arabic line is ours and says so.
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

HEAD = ('<div class="bpart"><div class="block-h"><span class="ins">Explanation Book · p185</span>'
        '<span class="ins" dir="ltr">More Grammar for Unit 2 · Comparison, future perfect and used to</span></div>'
        '<p class="bp">The Unit 2 assessment also tests three small points that appear in blogs and reports about '
        'daily life. Learn them together with the main grammar of the unit.</p></div>')

C1 = bpart("p185", "1. Comparison with as ... as", tbl(
    ["Pattern", "Meaning", "Example"],
    [("as + adjective / adverb + as", "equal degree",
      "Paris is as busy as Alexandria. He runs as fast as his brother."),
     ("not as / not so ... as", "less than", "Cairo is not as quiet as my town."),
     ("almost / nearly / just as ... as", "nearly equal / exactly equal",
      "The people are almost as friendly as my old colleagues. The food is just as good as home."),
     ("the same ... as", "equal", "This meal is the same as the one I used to eat."),
     ("slightly / much / far + comparative", "small or large difference",
      "My flat is slightly smaller than my old one. Paris is far busier than my town."),
     ("comparative + than", "different degree", "Football is more popular than tennis."),
     ("the + superlative + in / of", "highest degree", "She is the most creative student in the class.")])
    + '<div class="gn"><span class="gl">Our Arabic · added by us</span><div class="gp ar" dir="rtl">'
      'القاعدة: بنستخدم as + adjective + as للتساوي، وبين الاتنين بنحط الصفة أو الظرف في صورته الأصلية '
      '(بدون -er)، وبنقول different from / than عند التفريق.</div></div>')

C2 = bpart("p185", "2. Future perfect: will have + V3", tbl(
    ["Form", "Use", "Example"],
    [("will have + V3", "an action that will be finished before a future moment",
      "By next week, I will have been in Paris for a month. Next year they will have built a new line."),
     ("will have been + V-ing", "a longer action, up to a future moment",
      "By June, she will have been studying for ten months."),
     ("time words", "by, by the time, by then, before, in two years",
      "By the time you arrive, I will have finished."),
     ("negative / question", "will not have + V3 / Will ... have + V3?",
      "They will not have finished by Friday. Will you have finished by six?")]))

C3 = bpart("p186", "3. used to, be used to, get used to", tbl(
    ["Form", "Meaning", "Example"],
    [("used to + V1", "a past habit or state that is finished", "I used to go to Alexandria a lot."),
     ("be used to + V-ing / noun", "familiar with something now", "I am used to the noise of the city."),
     ("get used to + V-ing / noun", "become familiar", "You will get used to living in a big city.")])
    + '<p class="bp">&#10007; He is used to go early. &nbsp;&#10003; He is used to going early.<br>'
      '&#10007; The film will finish before we arrive. (finished before) &nbsp;&#10003; The film will have '
      'finished before we arrive.<br>'
      '&#10007; Cairo is as bigger as Paris. &nbsp;&#10003; Cairo is as big as Paris.</p>')

p = os.path.join(OUT, "l8", "grammar.html")
s = open(p, encoding="utf-8").read()
if "More Grammar for Unit 2" not in s:
    i = s.find('<div class="nextbar">')
    s = s[:i] + HEAD + C1 + C2 + C3 + s[i:]
    open(p, "w", encoding="utf-8").write(s)
    print("l8grammar: added the p185-186 explanation (as...as, will have + V3, used to)")
else:
    print("l8grammar: already on the page")
