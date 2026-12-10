# -*- coding: utf-8 -*-
"""Lesson 15 vocabulary quiz, labelled Extra.

The book prints no vocabulary exercise for this lesson (pp117-122 are a
listening lesson), so the questions are ours. Every word, definition,
synonym and antonym comes from the book's own word tables on pp299-301.
Two groups: word meaning (29 book words, the ten the Ministry exercises test
leading) and synonyms/antonyms straight off the p301 table.
"""
import os
import json

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")
PAGE = os.path.join(OUT, "l15", "vocab.html")
MARK = 'data-l15quiz'
NOTES = json.load(open(os.path.join(HERE, 'l15-extra-notes.json'), encoding='utf-8'))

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

# ---- group B: the full 22-row synonyms and antonyms table (p301) ---------
# (word, synonyms as printed, antonyms as printed; app prints a dash)
ROWS = [
    ("app", ["application", "software program"], []),
    ("concentration", ["focus", "attention"], ["distraction"]),
    ("notification", ["alert", "message"], ["silence", "lack of notification"]),
    ("scroll", ["browse", "move down a screen"], ["stop scrolling"]),
    ("attention", ["focus", "notice"], ["inattention", "neglect"]),
    ("average", ["typical", "normal", "ordinary"], ["exceptional", "unusual"]),
    ("collect", ["gather", "gain", "accumulate"], ["spread", "scatter"]),
    ("connected", ["linked", "joined", "in touch"], ["disconnected", "isolated"]),
    ("creative", ["imaginative", "original", "inventive"], ["unimaginative", "dull"]),
    ("ignore", ["disregard", "overlook", "neglect"], ["notice", "observe"]),
    ("infinite", ["endless", "limitless", "unlimited"], ["finite", "limited"]),
    ("memorable", ["unforgettable", "striking", "noteworthy"], ["forgettable", "ordinary"]),
    ("nearby", ["close", "at hand", "in the area"], ["far away", "distant"]),
    ("profit", ["gain", "benefit", "earn"], ["lose", "loss"]),
    ("react", ["respond", "answer", "reply"], ["ignore"]),
    ("receive", ["get", "obtain", "be given"], ["send", "give"]),
    ("reward", ["prize", "benefit", "payment"], ["punishment", "penalty"]),
    ("access", ["reach", "enter", "obtain"], ["block", "deny"]),
    ("control", ["manage", "direct", "command"], ["lose control"]),
    ("benefit", ["gain", "advantage", "profit"], ["harm", "drawback"]),
    ("significant", ["important", "major", "considerable"], ["insignificant", "minor"]),
    ("drawback", ["disadvantage", "weakness", "flaw"], ["advantage", "strength"]),
]

# a wrong option that is plainly not the answer: the row's own other column
# first, so the book supplies the distractors, then a neutral pad
PAD = ["browse", "typical", "gather", "dull", "message", "ordinary",
       "silence", "scatter", "nearby", "request", "notice", "quiet"]


def pick(correct, pool, same):
    out = []
    for t in pool:
        if t != correct and t not in same and t not in out:
            out.append(t)
        if len(out) == 3:
            break
    for t in PAD:
        if len(out) == 3:
            break
        if t != correct and t not in same and t not in out:
            out.append(t)
    return out


def group_b():
    """(kind, word, correct, distractors) for every printed row."""
    items = []
    for word, syn, ant in ROWS:
        items.append(("synonym", word, syn[0], pick(syn[0], ant + PAD, syn + ant)))
        if ant:
            items.append(("antonym", word, ant[0], pick(ant[0], syn + PAD, syn + ant)))
    return items


LETTERS = "abcd"


def esc(t):
    return (t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"))


def item(qid, no, stem, correct, distractors, page, note, label, arabic, why):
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
            '<p class="bp" dir="rtl" lang="ar">%s<br><small dir="ltr">Our Arabic</small></p>'
            '<div class="opts">%s</div>'
            '<div class="ans" data-panel="%s">'
            '<div class="bar" dir="ltr"><span><b>%s</b></span>'
            '<span class="verdict" data-verdict="%s"></span></div>'
            '<div class="rule1">Answer from the book\u2019s word table, <span dir="ltr">%s</span>.</div>'
            '<p class="bp"><small>Our note · Why</small><br>%s</p>'
            '<div class="more"><div class="ins">Extra \u00b7 not from the book</div>'
            '<div class="where">Our question \u00b7 %s \u00b7 %s</div></div>'
            '<button class="btn-step" data-more="%s">Steps</button>'
            '</div></article>'
            % (qid, esc(correct), al, qid, no, label, esc(stem), esc(arabic), o, qid,
               esc(correct), qid, page, esc(why), note, page, qid))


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
                        "Extra \u00b7 our question", *NOTES[n-1]))
    out.append('</div>')

    b = group_b()
    out.append('<div class="qgroup" %s><div class="qg-h">'
               '<span class="ins" dir="ltr">Extra \u00b7 synonyms and antonyms</span>'
               '<span class="ins ar2 num">%d questions</span></div>'
               '<p class="bp">The words, their synonyms and their antonyms come straight from the book\u2019s '
               'Synonyms and Antonyms table on p301, all 22 rows of it. Only the question form is ours. '
               'The book prints a dash for <i>app</i> instead of an antonym, so app has a synonym question only.</p>' % (MARK, len(b)))
    m = 0
    for kind, word, correct, dis in b:
        page = "p301"
        m += 1
        stem = ("Which word is a synonym of <b>%s</b>?" % esc(word) if kind == "synonym"
                else "Which word is an antonym of <b>%s</b>?" % esc(word))
        out.append(item("15.vq.%d" % (n + m), m, stem, correct, dis, page,
                        "the book\u2019s %s for %s" % (kind, word),
                        "Extra \u00b7 our question",
                        f'اختر الكلمة {"الأقرب إلى معنى" if kind=="synonym" else "المضادة لكلمة"} «{word}».',
                        f'The table puts “{correct}” in the {kind} column for “{word}”.'))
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
          % (len(A), len(group_b())))


main()
