# -*- coding: utf-8 -*-
"""l19/grammar: the adverb tables from the Explanation Book, verbatim.

Source: Sparkles Explanation Book Term 1, PDF p.353-354 (printed 351-352),
read from the rendered page and from `pdftotext -layout` (columns intact).
Nothing here is authored: every cell is the book's own text.
"""
T4 = ("4. How to form an adverb of manner", ["Rule", "Adjective", "Adverb"], [
    ("adjective + -ly", "impressive, weak, significant, quiet", "impressively, weakly, significantly, quietly"),
    ("-ful + -ly (-fully)", "hopeful, beautiful, careful", "hopefully, beautifully, carefully"),
    ("-le after a consonant: drop e + -y", "terrible, sensible, possible", "terribly, sensibly, possibly"),
    ("-y: change y to i + -ly", "happy, crazy, easy", "happily, crazily, easily"),
    ("-ic: add -ally", "automatic, basic", "automatically, basically"),
    ("-ly adjectives: use in a ... way", "friendly, cowardly, lovely", "in a friendly way, in a cowardly way"),
    ("Irregular: same form", "fast, hard, late, early", "He runs fast. She works hard. They arrived late."),
    ("Irregular: good becomes well", "good (adj) / well (adv)", "She is a good speaker. She speaks well."),
])
T5 = ("5. Clear up the confusion", ["Pair", "Rule", "Examples"], [
    ("hard (adj / adv) / hardly",
     "hard (adj) = difficult, firm; hard (adv) = with effort. hardly (adv) = almost not (negative meaning, no not)",
     "The exam was hard. My father has worked hard. I have eaten hardly anything. She hardly ever goes out. (= almost never)"),
    ("late / lately",
     "late (adj / adv) = not on time; in the late forties = near the end. lately (adv) = recently",
     "I am late for school. I have visited my aunt lately. (= recently)"),
    ("later / latter",
     "later = after some time (adv) or a later meeting (adj); the latter = the second of two things",
     "I will call you later. I have two daughters: Rodayna and Sama. The latter is younger."),
    ("most / most of / mostly",
     "most + plural noun = more than half; most of + the / my / these; the most + adj; mostly = mainly",
     "Most students like Mr Nasser. Most of my friends go to the same school. Amira is the most intelligent. We mostly play football."),
    ("good / well",
     "good = adjective before a noun; well = adverb of manner, and adjective for health",
     "Mr Taha is a good man. She did well in the exam. How are you? Very well, thanks."),
    ("comparison", "more / less + adverb + than",
     "Sama writes more carefully than Ahmed. I drive less quickly than Moataz."),
    ("adjective to adverb of probability", "usually, probably, possibly, definitely",
     "It is possible that he will visit us. = He will possibly visit us."),
])
T6 = ("6. Important notes on adverbs", ["Note", "Rule", "Example"], [
    ("adjective + noun = verb + adverb", "the two forms mean the same",
     "She is a good speaker. = She speaks well. Amir is a quick runner. = Amir runs quickly."),
    ("verb + adverb = be good at + V-ing", "another way to say the same thing",
     "She speaks English well. = She is good at speaking English."),
    ("how + adjective / how + adverb", "ask with how good for a noun and how well for a verb",
     "How good is his behaviour? How well does he behave?"),
])
T7 = ("7. Sentence adverbs (stance adverbials)", ["Use", "Adverbs", "Example"], [
    ("Luck", "fortunately / luckily; unfortunately / unluckily", "Luckily, I found my lost keys."),
    ("Surprise", "strangely, interestingly, surprisingly", "Strangely, he agreed to help."),
    ("Certainty", "clearly, undoubtedly, arguably", "Undoubtedly, individual action matters."),
    ("Time / general", "currently, generally", "Generally, young people are more aware of the climate."),
])
TABLES = [T4, T5, T6, T7]
EX = ("Complete or rewrite", [
    "1. He ........ (never / hardly) eats junk food. Choose the adverb of frequency.",
    "2. She sings ........ (beautiful). Give the adverb.",
    "3. The exam was very ........ (hard / hardly).",
    "4. I have ........ (late / lately) been to the club.",
    "5. The film was ........ (very / absolutely) wonderful.",
    "6. Rewrite: She is a good speaker. (use an adverb)",
    "7. Rewrite: He is good at swimming. (use an adverb)",
    "8. Put in order: goes / she / school / always / to",
    "9. Egypt has ........ reduced its reliance on fossil fuels. (significantly / hardly)",
    "10. ...... , I found my keys. (Luckily / Lately)",
], ["1 never", "2 beautifully", "3 hard", "4 lately", "5 absolutely", "6 She speaks well.",
    "7 He swims well.", "8 She always goes to school.", "9 significantly", "10 Luckily"])


def html_table(t):
    """The same markup the other grammar tables use: <table class="gtbl">."""
    import html as H
    title, head, rows = t
    e = lambda s: H.escape(s, quote=False)
    out = ['<div class="block-h"><span class="ins" dir="ltr">%s</span></div>' % e(title),
           '<div class="tblwrap"><table class="gtbl"><thead><tr>']
    out += ['<th>%s</th>' % e(h) for h in head]
    out.append('</tr></thead><tbody>')
    for r in rows:
        out.append('<tr>' + ''.join('<td data-l="%s">%s</td>' % (e(head[i]), e(c)) for i, c in enumerate(r)) + '</tr>')
    out.append('</tbody></table></div>')
    return ''.join(out)
