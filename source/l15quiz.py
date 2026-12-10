# -*- coding: utf-8 -*-
"""Lesson 15 vocabulary quiz, labelled Extra.

The book prints no vocabulary exercise for this lesson (pp117-122 are a
listening lesson), so the questions are ours. Every word, definition,
synonym and antonym comes from the book's own word tables on pp299-301.
Two groups: word meaning (29 book words, the ten the Ministry exercises test
leading) and synonyms/antonyms straight off the p301 table.
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")
PAGE = os.path.join(OUT, "l15", "vocab.html")
MARK = 'data-l15quiz'

# ---- group A: the book's own definitions, core ten first ------------------
# (stem, correct option, [distractors], page, note)
A = [
    ("Many teenagers spend hours ____ through the feed.", "scrolling",
     ["collecting", "reacting", "ignoring"], "p299", "the book's example sentence"),
    ("The feed never ends. What does infinite mean in \u201cinfinite scroll\u201d?", "without end",
     ["nearby", "typical", "connected"], "p299", "the book's definition of infinite"),
    ("____ keeps people watching: the next video starts by itself.", "Autoplay",
     ["Notification", "Average", "Designer"], "p299", "the book's example sentence"),
    ("A ____ can break your focus, even if you do not open it.", "notification",
     ["strength", "feature", "minor"], "p299", "the book's example sentence"),
    ("Notifications damage ____.", "concentration",
     ["behavior", "screen time", "strength"], "p299", "the book's example sentence"),
    ("Apps compete for our ____.", "attention",
     ["autoplay", "minors", "research"], "p299", "the book's example sentence"),
    ("A regular way of using technology is a ____.", "digital habit",
     ["screen time", "mental energy", "autoplay"], "p300", "the book's definition of digital habit"),
    ("Apps collect data about ____.", "behavior",
     ["average", "minors", "strength"], "p299", "the book's example sentence"),
    ("Apps ____ data about users.", "collect",
     ["ignore", "react", "receive"], "p300", "the book's example sentence"),
    ("The ____ teenager uses a phone daily.", "average",
     ["creative", "nearby", "memorable"], "p299", "the book's example sentence"),
    ("a program for a phone or computer", "app / application",
     ["designer", "feature", "brain"], "p299", "the book's definition of app"),
    ("the organ in your head used for thinking", "brain",
     ["mental energy", "behavior", "strength"], "p299", "the book's definition of brain"),
    ("linked with others or the internet", "connected",
     ["creative", "nearby", "average"], "p300", "the book's definition of connected"),
    ("in a way that makes people believe", "convincingly",
     ["creative", "connected", "nearby"], "p300", "the book's definition of convincingly"),
    ("using imagination", "creative",
     ["memorable", "average", "connected"], "p300", "the book's definition of creative"),
    ("a person who plans how something looks and works", "designer",
     ["minor", "brain", "strength"], "p300", "the book's definition of designer"),
    ("an important part of something", "feature",
     ["minor", "behavior", "screen time"], "p300", "the book's definition of feature"),
    ("to pay no attention to", "ignore",
     ["react", "collect", "receive"], "p300", "the book's definition of ignore"),
    ("a feeling of wanting to know more", "interest",
     ["responsibility", "research", "strength"], "p300", "the book's definition of interest"),
    ("easy to remember", "memorable",
     ["creative", "infinite", "average"], "p300", "the book's definition of memorable"),
    ("the brain's power to think", "mental energy",
     ["screen time", "behavior", "strength", ], "p300", "the book's definition of mental energy"),
    ("people under the legal age", "minors",
     ["designers", "brains", "features"], "p300", "the book's definition of minors"),
    ("study to find facts", "research",
     ["responsibility", "screen time", "flaw"], "p301", "the book's definition of research"),
    ("a duty", "responsibility",
     ["strength", "drawback", "interest"], "p301", "the book's definition of responsibility"),
    ("time spent on a screen", "screen time",
     ["digital habit", "autoplay", "mental energy"], "p301", "the book's definition of screen time"),
    ("large or important", "significant",
     ["nearby", "creative", "connected"], "p301", "the book's definition of significant"),
    ("a disadvantage", "drawback",
     ["strength", "feature", "minor"], "p301", "the book's definition of drawback"),
    ("a fault", "flaw",
     ["feature", "strength", "average"], "p301", "the book's definition of flaw"),
    ("a good quality", "strength",
     ["drawback", "flaw", "behavior"], "p301", "the book's definition of strength"),
]

# ---- group B: the p301 synonyms and antonyms table ------------------------
# (kind, word, correct, [distractors], page)
B = [
    ("synonym", "app", "software program", ["distraction", "gather", "dull"], "p301"),
    ("antonym", None, None, None, None),  # the book prints no antonym for app
    ("synonym", "concentration", "focus", ["spread", "disregard", "unusual"], "p301"),
    ("antonym", "concentration", "distraction", ["focus", "notice", "gather"], "p301"),
    ("synonym", "notification", "alert", ["neglect", "ordinary", "inventive"], "p301"),
    ("antonym", "notification", "silence", ["alert", "message", "dull"], "p301"),
    ("synonym", "scroll", "browse", ["scatter", "linked", "silence"], "p301"),
    ("antonym", "scroll", "stop scrolling", ["browse", "linked", "scatter"], "p301"),
    ("synonym", "attention", "notice", ["gather", "dull", "exceptional"], "p301"),
    ("antonym", "attention", "inattention", ["focus", "notice", "ordinary"], "p301"),
    ("synonym", "average", "typical", ["isolated", "inventive", "message"], "p301"),
    ("antonym", "average", "exceptional", ["typical", "normal", "dull"], "p301"),
    ("synonym", "collect", "gather", ["isolated", "dull", "ordinary"], "p301"),
    ("antonym", "collect", "scatter", ["gather", "accumulate", "message"], "p301"),
    ("synonym", "connected", "linked", ["scatter", "dull", "unusual"], "p301"),
    ("antonym", "connected", "disconnected", ["linked", "joined", "dull"], "p301"),
    ("synonym", "creative", "imaginative", ["message", "linked", "typical"], "p301"),
    ("antonym", "creative", "unimaginative", ["inventive", "original", "message"], "p301"),
    ("synonym", "ignore", "disregard", ["focus", "gather", "ordinary"], "p301"),
    ("antonym", "ignore", "notice", ["disregard", "overlook", "gather"], "p301"),
]

LETTERS = "abcd"


def esc(t):
    return (t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"))


def item(qid, no, stem, correct, distractors, page, note, label):
    # rotate the correct answer through the positions so it is not always first
    pos = (no - 1) % 4
    opts = list(distractors)
    opts.insert(pos, correct)
    al = LETTERS[pos]
    o = "".join('<button class="opt" data-l="%s" data-q="%s"><span class="ltr">%s</span>'
                '<span>%s</span></button>' % (LETTERS[i], qid, LETTERS[i], esc(t))
                for i, t in enumerate(opts))
    return ('<article class="q" data-q="%s" data-ans="%s" data-al="%s" id="q%s">'
            '<div class="meta"><span class="ins" dir="ltr">Q%02d</span>'
            '<span class="ins">%s</span></div>'
            '<p class="stem">%s</p>'
            '<div class="opts">%s</div>'
            '<div class="ans" data-panel="%s">'
            '<div class="bar" dir="ltr"><span><b>%s</b></span>'
            '<span class="verdict" data-verdict="%s"></span></div>'
            '<div class="rule1">Answer from the book\u2019s word table, <span dir="ltr">%s</span>.</div>'
            '<div class="more"><div class="ins">Extra \u00b7 not from the book</div>'
            '<div class="where">Our question \u00b7 %s \u00b7 %s</div></div>'
            '<button class="btn-step" data-more="%s">Steps</button>'
            '</div></article>'
            % (qid, esc(correct), al, qid, no, label, esc(stem), o, qid,
               esc(correct), qid, page, note, page, qid))


def build():
    n = 0
    out = []
    out.append('<div class="qgroup" %s><div class="qg-h">'
               '<span class="ins" dir="ltr">Extra \u00b7 word meaning from the book\u2019s word tables</span>'
               '<span class="ins ar2 num">%d questions</span></div>'
               '<p class="bp">The book prints no vocabulary exercise for this lesson, so the questions are ours. '
               'Every definition below is the book\u2019s own wording from the word tables on pp299-301, '
               'and the ten words the Ministry exercises test come first.</p>' % (MARK, len(A)))
    for stem, correct, dis, page, note in A:
        n += 1
        out.append(item("15.vq.%d" % n, n, stem, correct, dis, page, note,
                        "Extra \u00b7 our question"))
    out.append('</div>')

    b = [r for r in B if r[1]]
    out.append('<div class="qgroup" %s><div class="qg-h">'
               '<span class="ins" dir="ltr">Extra \u00b7 synonyms and antonyms</span>'
               '<span class="ins ar2 num">%d questions</span></div>'
               '<p class="bp">The words, their synonyms and their antonyms come straight from the book\u2019s '
               'Synonyms and Antonyms table on p301. Only the question form is ours. '
               'The book prints no antonym for <i>app</i>, so it has a synonym question only.</p>' % (MARK, len(b)))
    m = 0
    for kind, word, correct, dis, page in b:
        m += 1
        stem = ("Which word is a synonym of <b>%s</b>?" % esc(word) if kind == "synonym"
                else "Which word is an antonym of <b>%s</b>?" % esc(word))
        out.append(item("15.vq.%d" % (n + m), m, stem, correct, dis, page,
                        "the book\u2019s %s for %s" % (kind, word),
                        "Extra \u00b7 our question"))
    out.append('</div>')
    return "".join(out)


def main():
    s = open(PAGE, encoding="utf-8").read()
    if MARK in s:
        print("l15quiz: already in place")
        return
    i = s.find('<div class="nextbar">')
    if i < 0:
        raise SystemExit("l15quiz: no nextbar anchor in l15/vocab.html")
    block = build()
    s = s[:i] + block + s[i:]
    open(PAGE, "w", encoding="utf-8").write(s)
    print("l15quiz: l15/vocab.html -> %d word questions, %d synonym/antonym questions"
          % (len(A), len([r for r in B if r[1]])))


main()
