# -*- coding: utf-8 -*-
"""l13/grammar: put the two fronting tables back into tables.

The page already carries the table shells (`gtbl` with an empty tbody) and the
rows were dumped as one run-on paragraph after each shell. The rows below are
the book's own rows, copied from the Explanation Book pages 268-269, in the
book's order; nothing is reworded.
"""
import html
import os
import re

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
PAGE = "l13/grammar"

TABLE_A = [
    ("1. Place phrase", "To stress where something happens.",
     "In Egypt, food waste is a serious problem."),
    ("2. Time phrase", "To stress when something happens.",
     "During Ramadan, we buy more food than we need."),
    ("3. Cause phrase", "To put the reason before the result. Use because of / due to / as a result of "
     "+ noun or V-ing; because / as / since + full clause.",
     "Because of poor storage, bread goes bad quickly."),
    ("4. Result phrase", "To stress the result.",
     "As a result of the bad weather, the flight was delayed."),
    ("5. Contrast phrase", "To show contrast from the start. Unlike + noun phrase.",
     "Unlike some dry countries, Egypt grows many crops."),
    ("6. Concession phrase / clause", "To show an unexpected contrast. Despite / in spite of + noun or "
     "V-ing; although / even though + full clause.",
     "Despite clear labels, some people misunderstand food dates."),
    ("7. Object fronting", "To stress the object. It sounds dramatic, so use it carefully.",
     "This problem, we cannot ignore."),
    ("8. Prepositional phrase", "To give background first.",
     "According to the report, food waste can be reduced."),
    ("9. Participial phrase (V-ing / V3)", "Shorter and more formal. The subject of the participle "
     "must be the same as the subject of the main clause.",
     "Stored incorrectly, fresh food goes bad quickly."),
    ("10. Infinitive phrase of purpose", "To state the purpose first. Very useful in recommendations.",
     "To reduce food waste, families should plan meals carefully."),
    ("11. What-clause", "To stress the important thing. What + subject + verb + be + emphasised part.",
     "What many families need is better planning."),
    ("12. It-cleft", "To stress a person, thing, time, place or reason. It + be + emphasised part + "
     "that / who. Use who for people.",
     "It is poor storage that causes food waste."),
]

TABLE_B = [
    ("1. Negative adverbials (never, rarely, seldom, little, nowhere, at no time)",
     "Strong formal emphasis. If there is no auxiliary, use do / does / did.",
     "Never have I seen so much food wasted. Rarely do shops give food away."),
    ("2. Only expressions (only after, only when, only by, only then)",
     "Something happens only after a condition, time or method. Inversion comes in the main clause.",
     "Only after reading the label did she understand the date. Only careful planning can reduce "
     "waste. (no inversion when Only + subject)"),
    ("3. Not only ... but also", "Strongly joins two ideas. Inversion after Not only.",
     "Not only does food waste cost money, but it also harms the environment."),
    ("4. No sooner ... than / Hardly (Scarcely) ... when (before)",
     "One action happened right after another. Use past perfect after the fronted phrase.",
     "No sooner had she opened the package than she noticed the smell. Hardly had she opened it "
     "when ..."),
    ("5. So / Such fronting", "Stress degree. So + adjective + be + subject + that. Such + be + noun "
     "phrase + that.",
     "So serious is the problem that action is needed. Such was the waste that shops acted."),
    ("6. Complement fronting", "Stress an adjective or noun phrase describing the subject. "
     "Complement + verb + subject.",
     "Most important of all is education."),
    ("7. Locative inversion", "Literary or descriptive. Place phrase + verb + noun subject. With a "
     "pronoun subject there is no inversion.",
     "On the table lay a loaf of bread. Here comes the bus. (but: Here he comes.)"),
]


def _rows(rows):
    return "".join(
        '<tr><td data-l="Type">%s</td><td data-l="Function">%s</td><td data-l="Example">%s</td></tr>'
        % (html.escape(a, quote=False), html.escape(b, quote=False), html.escape(c, quote=False))
        for a, b, c in rows)


def run():
    fp = os.path.join(OUT, PAGE + ".html")
    h = open(fp, encoding="utf-8").read()
    filled = 0

    pat = re.compile(r'<div class="gtblwrap" dir="ltr"><table class="gtbl">.*?</table></div>', re.S)
    out, last, filled = [], 0, 0
    for m in pat.finditer(h):
        before = h[max(0, m.start() - 400):m.start()]
        if "B. Fronting with inversion" in before:
            rows = TABLE_B
        elif "A. Normal fronting" in before:
            rows = TABLE_A
        else:
            continue
        if "<tbody></tbody>" not in m.group(0):
            continue
        out.append(h[last:m.start()])
        out.append(m.group(0).replace("<tbody></tbody>", "<tbody>%s</tbody>" % _rows(rows)))
        last = m.end()
        filled += 1
    out.append(h[last:])
    h = "".join(out)

    def drop(m):
        t = m.group(1)
        if "Negative adverbials (never" in t or "Place phrase" in t:
            return ""
        return m.group(0)

    h = re.sub(r'<p class="bp">(.*?)</p>', drop, h, flags=re.S)
    open(fp, "w", encoding="utf-8").write(h)
    print("l13table: filled %d tables" % filled)


if __name__ == "__main__":
    run()
