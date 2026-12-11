# -*- coding: utf-8 -*-
"""Lesson 7 listening: the book's own script, printed once as a reading text.

The Exam Questions Book prints "Moving More: Why Sport Matters for Young People"
on printed page 68 as the lesson's reading text, and sets the lesson's listening
questions (2.3.4 onwards) on it. The site had no listening page for lesson 7 at
all. This page carries the printed text, the recording made from it, and the
book's own listening questions with the answers its answer block prints.
"""
import re
from html import escape
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "out"
L9 = OUT / "l9" / "listening.html"
PAGE = OUT / "l7" / "listening.html"

TITLE = "Moving More: Why Sport Matters for Young People"
CITE = "Exam Questions Book · p68"

PASSAGE = [
    "The World Health Organization recommends that young people aged 5-17 should get at least sixty minutes of medium to hard physical activity every day. Yet across the world, and increasingly in Egypt, many teenagers fall far short of this target. A 2024 survey conducted by the Egyptian Ministry of Youth and Sports found that fewer than one in three secondary school students met the recommended weekly activity levels. The rise of inactive lifestyles, driven by screen time and intense academic pressure, has created what some experts call a \"movement crisis\" among the young.",
    "The benefits of regular sport extend well beyond physical fitness. Heart health, stronger bones, and healthy weight management are the most obvious advantages, but the psychological and social gains may be even more significant. Psychologists have found that young people who participate in team sports show higher levels of self-esteem, better emotional regulation, and greater social competence than their non-sporting peers. Sport teaches young people how to lose gracefully, how to support teammates in difficult moments, and how to persevere through difficulty: all life skills of immeasurable value that transfer directly into academic and professional contexts.",
    "Access to sport is not the same for everyone. Some young people have easy access to sports facilities, safe places, and support from their families or schools. However, others may not have these opportunities because of cost, location, or lack of resources. This makes it harder for them to take part in physical activity. It is important to find ways to give all young people a fair chance to enjoy sport.",
    "The evidence on what makes young people stay active throughout their lives is remarkably consistent: enjoyment is the strongest predictor of long-term participation. When young people are forced into competitive sport they dislike, or when failure is treated harshly, they disengage. Young people who find sports they genuinely love, whether competitive or enjoyable, individual or team-based, are far more likely to remain active into adulthood. The challenge for educators and families is therefore to expand the range of sporting options available, so that every student can find their own movement and carry it with them through life.",
]

AR = {
    "Moving More: Why Sport Matters for Young People": "الحركة أكثر: لماذا الرياضة مهمة للشباب",
}

# id, stem, options, answer, why (our note)
MCQ = [
    ("2.3.4", "According to the recording, what has caused the movement crisis among young people?",
     [("a", "Lack of sports facilities in schools"), ("b", "Screen time and academic pressure"),
      ("c", "Parents not encouraging sport"), ("d", "The cost of sports equipment")], "b",
     "The passage names screen time and intense academic pressure as what drives inactive lifestyles."),
    ("2.3.5", "What psychological benefits of team sports does the speaker mention?",
     [("a", "Better grades and exam results"),
      ("b", "Higher self-esteem, emotional regulation and social competence"),
      ("c", "Enhanced long-term memory capacity and sharp focus"), ("d", "Increased competitiveness")], "b",
     "The passage lists self-esteem, emotional regulation and social competence together."),
    ("2.3.6", "What life skills does sport teach, according to the recording?",
     [("a", "How to win at all costs"), ("b", "How to handle loss, support teammates and persevere"),
      ("c", "How to avoid failure"), ("d", "How to compete alone")], "b",
     "The passage names losing gracefully, supporting teammates and persevering."),
    ("2.3.7", "Why do some young people have no access to sport?",
     [("a", "They are not interested"), ("b", "A lack of free time due to conflicting personal commitments"),
      ("c", "Because of cost, location or lack of resources"), ("d", "Their parents do not allow it")], "c",
     "The passage gives cost, location and lack of resources as the barriers."),
    ("2.3.8", "What is the most important factor for staying active according to the recording?",
     [("a", "Having expensive equipment"), ("b", "Being forced to compete"),
      ("c", "Finding personal enjoyment"), ("d", "Having a personal trainer")], "c",
     "The passage calls enjoyment the strongest predictor of long-term participation."),
]

TF = [
    ("2.3.14", "The WHO recommends at least 60 minutes of physical activity per day for young people aged 5 to 17.", "True",
     "The passage says sixty minutes of activity every day for 5 to 17 year olds."),
    ("2.3.15", "The 2024 Egyptian survey found that most secondary students met the activity targets.", "False",
     "Fewer than one in three met them, so most did not."),
    ("2.3.16", "Team sports help young people develop self-esteem and emotional regulation.", "True",
     "The passage states it directly."),
    ("2.3.17", "All young people have equal access to sports facilities.", "False",
     "The passage says access depends on cost, location and resources."),
]

OPEN = [
    ("2.3.9", "To what extent are the mental and social benefits of sport more important than the physical ones? Explain your view.",
     "Claim: they are equally important, but mental and social benefits last longer. Reason: team sport builds self-esteem and emotional regulation. Evidence: the recording says team sports improve self-esteem, emotional regulation and social competence."),
    ("2.3.10", "How far can sport help young people succeed in academic and professional life? Give reasons.",
     "Claim: to a large extent. Reason: it teaches perseverance and teamwork, which also help in study and work."),
]


def head():
    s = L9.read_text(encoding="utf-8")
    i = s.find("</head>")
    h = s[:i + len("</head>")]
    h = h.replace("<title>Listening — Lesson 1</title>", "<title>Listening — Lesson 7</title>")
    return h


def card_mcq(qid, stem, opts, ans, why):
    letters = "".join('<button class="opt" data-l="%s" data-q="%s"><span class="ltr">%s</span><span>%s</span></button>'
                      % (l, qid, l, escape(t)) for l, t in opts)
    text_ans = dict(opts)[ans]
    return ('<article class="q" data-q="%s" data-ans="%s" data-al="%s" id="q%s">\n'
            '  <div class="meta"><span class="ins" dir="ltr">%s</span></div>\n'
            '  <p class="stem">%s</p>\n  <div class="opts">%s</div>\n'
            '  <div class="ans" data-panel="%s">\n'
            '    <div class="bar" dir="ltr"><span><b>%s</b></span><span class="verdict" data-verdict="%s"></span></div>\n'
            '    <p class="bp" dir="ltr"><small>Our note · Why</small><br>%s</p>'
            '<div class="more"><div class="ins">From the book</div><div class="where">Exam Questions Book · p69</div></div>\n'
            '  </div>\n</article>\n') % (qid, escape(text_ans), ans, qid, qid, escape(stem), letters,
                                        qid, escape(text_ans), qid, escape(why))


def card_tf(qid, stem, ans, why):
    opts = [("a", "True"), ("b", "False"), ("c", "Not Given")]
    letters = "".join('<button class="opt" data-l="%s" data-q="%s"><span class="ltr">%s</span><span>%s</span></button>'
                      % (l, qid, l, t) for l, t in opts)
    return ('<article class="q" data-q="%s" data-ans="%s" data-al="a" id="q%s">\n'
            '  <div class="meta"><span class="ins" dir="ltr">%s</span></div>\n'
            '  <p class="stem">%s</p>\n  <div class="opts">%s</div>\n'
            '  <div class="ans" data-panel="%s">\n'
            '    <div class="bar" dir="ltr"><span><b>%s</b></span><span class="verdict" data-verdict="%s"></span></div>\n'
            '    <p class="bp" dir="ltr"><small>Our note · Why</small><br>%s</p>'
            '<div class="more"><div class="ins">From the book</div><div class="where">Exam Questions Book · p69</div></div>\n'
            '  </div>\n</article>\n') % (qid, escape(ans), qid, qid, escape(stem), letters,
                                        qid, escape(ans), qid, escape(why))


def card_open(qid, stem, model):
    return ('<article class="q" data-q="%s" data-open="1" id="q%s">\n'
            '  <div class="meta"><span class="ins" dir="ltr">%s</span><span class="ins">Open answer · from the book</span></div>\n'
            '  <p class="stem">%s</p>\n'
            '  <div class="ans" data-panel="%s">\n'
            '    <p class="bp" dir="ltr"><small>Our note · Why</small><br>Open question, so nothing is scored here. '
            "The book's own model answer: %s</p>"
            '<div class="more"><div class="ins">From the book</div><div class="where">Exam Questions Book · p69</div></div>\n'
            '  </div>\n</article>\n') % (qid, qid, qid, escape(stem), qid, escape(model))


def main():
    if PAGE.exists() and 'data-q="2.3.4"' in PAGE.read_text(encoding="utf-8"):
        print("l7-listening: already present")
        return
    body = [head(), '<body>\n<div class="wrap">\n<div class="shead">\n'
            '<div class="lab">Section <span class="num">5</span> of <span class="num">5</span></div>\n'
            '<h1>Listening</h1>\n<div class="ssub">Listening text · full recording and its questions</div>\n</div>\n',
            '<div class="bpart"><div class="block-h"><span class="ins" dir="ltr">Listening text: %s</span>'
            '<span class="ins">%s</span></div>' % (escape(TITLE), escape(CITE)),
            '<div class="player"><button class="pbtn" type="button">▶ Play the recording</button>'
            '<span class="pspeeds"><button type="button" data-rate="0.75">0.75×</button>'
            '<button type="button" data-rate="1" class="on">1×</button>'
            '<button type="button" data-rate="1.25">1.25×</button></span>'
            '<span class="pnote">Full recording</span><audio preload="metadata" src="l7_listening.mp3"></audio></div>',
            '<p class="bp" dir="ltr"><small>From the book</small><br>The book prints this text once, as the '
            "lesson's reading passage, and sets the listening questions on it. The recording reads that passage "
            'aloud; the book prints no separate listening version.</p>',
            '<div class="passage" dir="ltr" style="text-align:left">',
            "".join('<p class="bp">%s</p>' % escape(p) for p in PASSAGE),
            '</div></div>\n']
    for qid, stem, opts, ans, why in MCQ:
        body.append(card_mcq(qid, stem, opts, ans, why))
    for qid, stem, ans, why in TF:
        body.append(card_tf(qid, stem, ans, why))
    for qid, stem, model in OPEN:
        body.append(card_open(qid, stem, model))
    body.append('</div>\n</body></html>\n')
    PAGE.write_text("".join(body), encoding="utf-8")
    print("l7-listening: page written with the printed text and %d questions" % (len(MCQ) + len(TF) + len(OPEN)))


if __name__ == "__main__":
    main()
