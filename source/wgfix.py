# -*- coding: utf-8 -*-
"""Writing-guide tables that the extraction flattened into <p class="bp"> runs.

Each entry is copied verbatim from the Explanation Book page named in `src`
(read with pdftotext -layout, columns intact, and checked against the rendered
page). The build replaces the flattened run with a real table and leaves the
rest of the block (the model paragraph) untouched.
"""
import html as H
import os
import re

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
e = lambda s: H.escape(s, quote=False)
HEAD = ["Part", "Function", "Example"]

WG = {
    "l16/skills": {
        "src": "Explanation Book p.301",
        "subtitle": "An explanatory paragraph about spending",
        "intro": ["In the exams you often have to explain why people behave in a certain way, using a text.",
                  "An explanatory paragraph has a topic sentence, an explanation with a reason, "
                  "evidence from the text and a closing sentence."],
        "rows": [
            ("1. Topic sentence", "States the main idea.",
             "Sale events push shoppers to spend more than they plan."),
            ("2. Reason", "Explains why, using because, since or as.",
             "This happens because companies create urgency."),
            ("3. Evidence", "Brings proof from the text: According to the text, / The writer states that ...",
             'According to the text, phrases like "Only 3 left in stock!" make people feel they must decide immediately.'),
            ("4. Result", "Says what follows: As a result, / Consequently, ...",
             "As a result, shoppers spend more money overall."),
            ("5. Closing", "Gives a final thought or advice.",
             "Therefore, shoppers should plan purchases in advance."),
        ],
    },
}


def table(rows):
    out = ['<div class="tblwrap"><table class="gtbl"><thead><tr>']
    out += ['<th>%s</th>' % e(h) for h in HEAD]
    out.append('</tr></thead><tbody>')
    for r in rows:
        out.append('<tr>' + ''.join('<td data-l="%s">%s</td>' % (e(HEAD[i]), e(c)) for i, c in enumerate(r)) + '</tr>')
    out.append('</tbody></table></div>')
    return ''.join(out)


def fix(page, d):
    fp = os.path.join(OUT, page + ".html")
    if not os.path.exists(fp):
        return 0
    s = open(fp, encoding="utf-8").read()
    if 'id="wg-%s"' % page.replace("/", "-") in s:
        return 0
    m = re.search(r'<p class="bp">[^<]*Writing Guide ·', s)
    if not m:
        return 0
    # the flattened run ends where the model paragraph or the next block starts
    tail = re.search(r'<p class="bp">\s*Model paragraph|<div class="block-h">', s[m.end():])
    end = m.end() + tail.start() if tail else len(s)
    block = ('<div id="wg-%s">' % page.replace("/", "-")
             + '<div class="block-h"><span class="ins" dir="ltr">Writing Guide</span></div>'
             + '<p class="bp" style="font-family:var(--disp);font-size:13px">%s</p>' % e(d["subtitle"])
             + "".join('<p class="bp">%s</p>' % e(p) for p in d["intro"])
             + table(d["rows"]) + '</div>')
    s = s[:m.start()] + block + s[end:]
    open(fp, "w", encoding="utf-8").write(s)
    return 1


def run():
    n = sum(fix(p, d) for p, d in WG.items())
    print("wgfix: %d writing-guide tables rebuilt" % n)


if __name__ == "__main__":
    run()
