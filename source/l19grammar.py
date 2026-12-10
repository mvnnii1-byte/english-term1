# -*- coding: utf-8 -*-
"""l19: put the adverb explanation and its exercise on the grammar page.

The extraction dumped Explanation Book p.351-352 (tables 4-7 and the
"Complete or rewrite" exercise) into writing[0].text, so it rendered as a wall
of <p class="bp"> on l19/skills while l19/grammar stayed explanation-only.
This rebuilds the tables from l19_tables.py (verbatim book cells) on grammar,
adds the ten exercise items there, and drops the flattened run from skills.
"""
import html as H
import os
import re
import l19_tables as L

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
e = lambda s: H.escape(s, quote=False)


def article(n, stem, answer):
    qid = "l19-grammar-b1-%d" % n
    return ('<article class="q qopen" data-q="%s" data-kind="open">'
            '<div class="meta"><span class="ins" dir="ltr">Q%02d</span>'
            '<span class="ins">إجابة من كتاب الإجابات</span></div>'
            '<p class="stem">%s</p>'
            '<button class="btn-step rev" type="button">شوف إجابة الكتاب</button>'
            '<div class="ans" data-panel="%s"><div class="bar" dir="ltr"><span>correct <b>%s</b></span>'
            '<span class="verdict" data-verdict="%s"></span></div>'
            '<div class="self"><span class="ins">قيّم نفسك</span>'
            '<button class="btn-step" type="button" data-self="ok" data-for="%s">أجبتها صح</button>'
            '<button class="btn-step" type="button" data-self="no" data-for="%s">أجبتها غلط</button>'
            '</div></div></article>' % (qid, n, e(stem), qid, e(answer), qid, qid, qid))


WG = ("Writing Guide · Adverbials in argumentative writing", ["Type", "Examples", "Function", "Example in context"], [
    ("Degree", "significantly, greatly, largely, considerably, slightly",
     "shows how much or to what extent", "Egypt has significantly reduced its reliance on fossil fuels."),
    ("Frequency", "consistently, regularly, frequently, rarely", "shows how often something happens",
     "Egypt is increasingly investing in clean energy solutions. Projects regularly train young people."),
    ("Certainty / stance", "clearly, undoubtedly, arguably, currently, generally", "expresses the writer's attitude",
     "Clearly, individual action is not enough to solve the crisis."),
])


def _tbl_no_title(t):
    h = L.html_table(t)
    i = h.find('</div>')
    return h[i + 6:]


def writing_guide(s):
    """The writing-guide table was flattened into <p class="bp"> on skills too."""
    if 'id="l19-wg"' in s:
        return s
    m = re.search(r'<p class="bp">[^<]*Writing Guide[^<]*</p>', s)
    if not m:
        return s
    head = s.rfind('<div class="block-h">', 0, m.start())
    start = head if head >= 0 else m.start()
    end = s.find('<div class="block-h">', m.end())
    if end < 0:
        return s
    intro = ('<div id="l19-wg">'
             '<div class="block-h"><span class="ins" dir="ltr">Writing Guide</span></div>'
             '<p class="bp" style="font-family:var(--disp);font-size:13px">Adverbials in argumentative writing</p>'
             '<p class="bp">Use adverbials of degree and frequency to make your ideas about a topic more '
             'precise and persuasive.</p>'
             '<p class="bp">They tell the reader how strong or how regular something is.</p>'
             + _tbl_no_title(WG) + '</div>')
    return s[:start] + intro + s[end:]


def lbls(s):
    return re.sub(r'<div class="lbls">.*?</div>',
                  '<div class="lbls">Writing: an argumentative paragraph · Writing Guide · '
                  'Speaking model · JRE questions on the reading text</div>', s, count=1, flags=re.S)


def run():
    gp = os.path.join(OUT, "l19", "grammar.html")
    g = open(gp, encoding="utf-8").read()
    if 'id="l19-adv-tables"' in g:
        print("l19grammar: grammar tables already built")
    title, items, answers = L.EX
    block = ('<div id="l19-adv-tables">' + "".join(L.html_table(t) for t in L.TABLES)
             + '<div class="block-h"><span class="ins" dir="ltr">%s</span></div>' % e(title)
             + "".join(article(i + 1, s, answers[i]) for i, s in enumerate(items))
             + '</div>')
    anchor = -1 if 'id="l19-adv-tables"' in g else g.rfind("</table></div>")
    if anchor < 0 and 'id="l19-adv-tables"' not in g:
        print("l19grammar: no table anchor")
        return
    if 'id="l19-adv-tables"' not in g:
        anchor += len("</table></div>")
        g = g[:anchor] + block + g[anchor:]
        open(gp, "w", encoding="utf-8").write(g)

    sp = os.path.join(OUT, "l19", "skills.html")
    s = open(sp, encoding="utf-8").read()
    s = lbls(s)
    bps = list(re.finditer(r'<p class="bp"[^>]*>.*?</p>', s, re.S))
    stop = next((i for i, m in enumerate(bps) if "Writing Guide" in m.group(0)), None)
    if stop:
        s = s[:bps[0].start()] + s[bps[stop - 1].end():]
        s = writing_guide(s)
        open(sp, "w", encoding="utf-8").write(s)
        print("l19grammar: moved tables + 10 items to grammar, dropped", stop, "flat paragraphs from skills")
    else:
        print("l19grammar: tables added to grammar; writing-guide anchor not found, skills untouched")
    # the old one-off l19fix.py left its copies of the ten items on skills
    s2 = re.sub(r'<article class="q[^"]*" data-q="l19-skills-b1-\d+"[^>]*>.*?</article>', '', s, flags=re.S)
    if 'class="lbls"' not in s2:
        s2 = s2.replace('<div class="bpart">',
                        '<div class="lbls">Writing: an argumentative paragraph · Writing Guide · '
                        'Speaking model · JRE questions on the reading text</div></div><div class="bpart">', 1)
    if s2 != s:
        open(sp, "w", encoding="utf-8").write(s2)
        print("l19grammar: removed", s.count('data-q="l19-skills-b1-'), "duplicate items from skills")


if __name__ == "__main__":
    run()
