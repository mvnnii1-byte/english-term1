# -*- coding: utf-8 -*-
"""Third-review repairs on the Unit 5 assessments page and the story chapters.

1. The Final Review's translation items 2 and 3 were sitting above the
   "p250 Final Review - Units 1-5" heading, inside the p249 block. They move
   under that heading, after item 1, so the page reads 1, 2, 3 as the book does.
2. The review quiz printed on p259 (items 1-4, then "Find a word", then
   "Read and answer") was labelled p244 and its item 3 was missing: the reading
   task had been dropped into item 3's slot and given item 3's answer. Item 3
   is restored from the book, the reading task gets its own place at the end of
   the set with its own answer, and the whole set carries its real page.
3. The story chapters' multiple-choice questions are ours, not the book's.
   Every one now says so.
"""
import os, re, glob

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")

# ---------------------------------------------------------------- exam page
p = os.path.join(OUT, "exam", "unit5-assessments.html")
s = open(p, encoding="utf-8").read()

def art(qid):
    m = re.search(r'<article[^>]*id="q%s".*?</article>' % re.escape(qid), s, re.S)
    return m

# 1. the two translation items under the Final Review heading
if s.find('id="qA5-15-1"') < s.find('id="qA5-14-2-4"'):
    print("finalfix: translation order already right")
else:
    moved = []
    for qid in ("A5-14-2-4", "A5-14-3"):
        m = art(qid)
        if not m:
            print("finalfix: missing", qid); continue
        moved.append((qid, m.group(0)))
        s = s[:m.start()] + s[m.end():]
    k = s.find('id="qA5-15-1-2"')
    j = s.find("</article>", k) + len("</article>")
    s = s[:j] + "".join(a for _, a in moved) + s[j:]
    print("finalfix: translation items", [q for q, _ in moved], "moved under the Final Review heading")

# 2. the p259 review quiz
if 'p259' not in s:
    hdr = re.search(r'<div class="bpart"><div class="block-h"><span class="ins">Exam Questions Book · p244</span>'
                    r'<span class="ins" dir="ltr">Lesson 4: Individual and Collective Actions · Class Performance</span>'
                    r'</div></div>', s)
    qids = ["A5-7-1", "A5-7-2", "A5-7-3", "A5-7-4",
            "A5-7-1-2", "A5-7-2-2", "A5-7-3-2", "A5-7-4-2"]
    pieces = {}
    for qid in qids:
        m = art(qid)
        pieces[qid] = m.group(0) if m else ""
        if m:
            s = s[:m.start()] + s[m.end():]
    if hdr:
        s = s[:hdr.start()] + s[hdr.end():]
    reading = pieces["A5-7-3"].replace('<div class="ins" dir="ltr">3</div>',
                                       '<div class="ins" dir="ltr">Read and answer</div>', 1)
    mcq3 = ('<article class="q" data-al="c" data-id="A5-7-3-mcq" id="qA5-7-3-mcq">'
            '<div class="ins" dir="ltr">3</div>'
            '<p class="stem">Which detail best shows that a project is affordable?</p>'
            '<div class="opts">'
            '<button class="opt" data-l="a"><span class="ltr">a</span><span>It is discussed at a conference.</span></button>'
            '<button class="opt" data-l="b"><span class="ltr">b</span><span>It uses solar energy.</span></button>'
            '<button class="opt" data-l="c"><span class="ltr">c</span><span>Its materials cost less than 3000 Egyptian '
            'pounds, which is within the project\u2019s stated budget.</span></button>'
            '<button class="opt" data-l="d"><span class="ltr">d</span><span>It has a memorable name.</span></button></div>'
            '<div class="ans" data-panel style="display:none"><div class="ins">From the book · Answers · Assessments '
            'Unit 5</div><div class="bar" dir="ltr"><span><b>c. Its materials cost less than 3000 Egyptian pounds, '
            'which is within the project\u2019s stated budget.</b></span><span class="verdict"></span></div></div></article>')
    head = ('<div class="bpart"><div class="block-h"><span class="ins">Exam Questions Book · p259</span>'
            '<span class="ins" dir="ltr">Unit 5 review · Lesson 4 content</span></div></div>')
    chunk = (head + pieces["A5-7-1"] + pieces["A5-7-2"] + mcq3 + pieces["A5-7-4"]
             + pieces["A5-7-1-2"] + pieces["A5-7-2-2"] + pieces["A5-7-3-2"] + pieces["A5-7-4-2"] + reading)
    i = s.find('<div class="sfin">')
    if i > 0:
        s = s[:i] + chunk + s[i:]
        print("finalfix: p259 review set rebuilt (item 3 restored, reading task given its own place) and moved to the end")
    else:
        print("finalfix: sfin anchor missing")
open(p, "w", encoding="utf-8").write(s)

# ------------------------------------------------------------ story chapters
n = 0
for f in sorted(glob.glob(os.path.join(OUT, "story", "ch*.html"))):
    t = open(f, encoding="utf-8").read()
    if "Extra · our question" in t:
        continue
    before = t
    t = t.replace('<article class="q" data-q=', '<article class="q" data-ourq="1" data-q=')
    def tag(m):
        art_html = m.group(0)
        if 'data-ourq="1"' not in art_html:
            return art_html
        return art_html.replace('<div class="meta"><span class="ins" dir="ltr">',
                                '<div class="meta"><span class="ins" dir="ltr">', 1).replace(
                                "</div>", '<span class="ins">Extra · our question</span></div>', 1)
    t = re.sub(r'<article class="q" data-ourq="1".*?</article>', tag, t, flags=re.S)
    t = t.replace('data-ourq="1" ', '')
    note = ('<div class="qg-intro">Extra · the multiple-choice questions in this chapter are ours, '
            'written from the chapter text. The book prints no comprehension questions for this chapter.</div>')
    if "Extra · the multiple-choice questions" not in t:
        t = re.sub(r'(<div class="qgroup"><div class="qg-h">.*?</div>)',
                   lambda m: m.group(1) + (note if '<article class="q"' in t else ''), t, count=1, flags=re.S)
    if t != before:
        open(f, "w", encoding="utf-8").write(t)
        n += 1
print("finalfix: our-question label added on", n, "story chapters")
