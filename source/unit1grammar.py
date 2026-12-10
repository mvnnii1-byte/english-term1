# -*- coding: utf-8 -*-
"""Unit 1 grammar practice page: the unit's own grammar exercises in one place.

Same shape and role as unit2-grammar.html: the practice groups collected from
Lesson 1 (relative clauses) and Lesson 2 (participial phrases, including the p57
review).  Nothing is rewritten; the groups are moved in as they are.
"""
import os, re

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")
SKEL = os.path.join(OUT, "unit2-grammar.html")
SRC = [("l1/grammar.html", "Lesson 1 · Relative clauses"),
       ("l2/grammar.html", "Lesson 2 · Participial phrases and the p57 review")]
TITLES = [("01", "./l1/", "Social Media and Self-Image"),
          ("02", "./l2/", "Exploring Modern Lifestyles"),
          ("03", "./l3/", "Shared Responsibility"),
          ("04", "./l4/", "Living Under Pressure")]

def div_end(s, start):
    """Index just past the </div> that closes the div opening at start."""
    i, depth = start, 0
    while i < len(s):
        m = re.compile(r'<div\b|</div>').search(s, i)
        if not m:
            return len(s)
        if m.group(0) == '</div>':
            depth -= 1
            if depth == 0:
                return m.end()
        else:
            depth += 1
        i = m.end()
    return len(s)

def groups(path):
    s = open(path, encoding="utf-8").read()
    out, i = [], 0
    while True:
        k = s.find('<div class="qgroup">', i)
        if k < 0:
            break
        e = div_end(s, k)
        out.append(s[k:e])
        i = e
    return out

content = ""
for rel, _ in SRC:
    for g in groups(os.path.join(OUT, rel)):
        content += g + "\n"
secs = content.count('<div class="qgroup">')
qs = content.count("<article")

s = open(SKEL, encoding="utf-8").read()
s = s.replace("Unit 2 · Grammar practice", "Unit 1 · Grammar practice")
s = s.replace("<title>Unit 2 grammar practice</title>", "<title>Unit 1 grammar practice</title>")
s = s.replace('<div class="lab">Unit <span class="num">2</span>', '<div class="lab">Unit <span class="num">1</span>')
s = s.replace('./unit2.html', './unit1.html')
rows = "".join('<a class="mrow" href="%s"><span class="idx">%s</span><span class="nm">Lesson %d</span>'
               '<span class="pv">%s</span></a>' % (h, idx, n + 1, t)
               for n, (idx, h, t) in enumerate(TITLES))
s = re.sub(r'(<div class="sheet">.*?</div>)(<div class="mfoot">)', lambda m: m.group(1) + rows + m.group(2), s, count=1, flags=re.S)
s = re.sub(r'<div class="ssub">.*?</div>', '<div class="ssub">Collected from Lesson 1 and Lesson 2 · '
           '<span class="num">%d</span> sections · <span class="num">%d</span> questions</div>' % (secs, qs), s, count=1, flags=re.S)
# replace the old content with the assembled groups
a = s.find('<div class="qgroup">')
b = s.find('<script', a)
if a < 0 or b < 0:
    print("unit1grammar: could not locate the content region"); raise SystemExit
s = s[:a] + content + s[b:]
open(os.path.join(OUT, "unit1-grammar.html"), "w", encoding="utf-8").write(s)
print("unit1grammar: %d sections, %d questions" % (secs, qs))

# link it from the unit page, next to the assessments card
p = os.path.join(OUT, "unit1.html")
u = open(p, encoding="utf-8").read()
if "unit1-grammar.html" in u:
    print("unit1grammar: unit1.html already links it")
else:
    k = u.find("Unit 1 · Assessments")
    start = u.rfind('<div class="kcard">', 0, k)
    end = div_end(u, start)
    card = ('<div class="kcard"><div class="kh"><div class="kt">Unit 1 · Grammar practice</div>'
            '<div class="kp"><span class="num" data-ug-done="1">0</span> / %d questions</div></div>'
            '<div class="ke" dir="ltr">Grammar practice · the unit\u2019s own exercises</div>'
            '<div class="ka">%d sections · Relative clauses and participial phrases</div>'
            '<a class="btn" href="unit1-grammar.html">Open the exercises</a></div>' % (qs, secs))
    u = u[:end] + card + u[end:]
    open(p, "w", encoding="utf-8").write(u)
    print("unit1grammar: card added to unit1.html")
