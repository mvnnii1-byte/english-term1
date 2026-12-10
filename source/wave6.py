# -*- coding: utf-8 -*-
"""Wave 6: three pages built from what the build already produced.
   summary.html   - the grammar rules of every lesson, titles and page numbers
                    exactly as the book prints them.
   plan.html      - a twenty-lesson weekly plan. Ours, labelled "Our plan".
   wordsheet.html - every word, printable, two columns on paper.
   Also links them (and the existing words.html) from the home page sidebar and
   a Tools block, because words.html was reachable only by its URL."""
import glob, html as H, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'out')
E = lambda s: H.escape(str(s), quote=False)
def strip(s):
    s = re.sub(r'<button[^>]*>.*?</button>', '', s or '', flags=re.S)
    s = re.sub(r'<[^>]+>', ' ', s)
    return re.sub(r'\s+', ' ', H.unescape(s)).strip()

TITLES = {}
try:
    import json
    _raw = json.load(open(os.path.join(HERE, 'lesson_titles.json'), encoding='utf-8'))
    _flat = []
    for _u in sorted(_raw, key=lambda x: int(x)):
        for _l, _t in _raw[_u]:
            _flat.append(_t)
    TITLES = {str(i + 1): t for i, t in enumerate(_flat)}
except Exception:
    TITLES = {}

SHELL = open(os.path.join(OUT, 'words.html'), encoding='utf-8').read()
HEAD = SHELL[:SHELL.find('<body')]
EXTRA = """
<style>
.sp{max-width:920px;margin:0 auto;padding:0 16px 90px}
.h1{font-size:26px;margin:18px 0 6px}
.sub{color:#9A9A9A;font-size:14px;margin:0 0 18px}
.lg2{font-size:11px;letter-spacing:.08em;text-transform:uppercase;color:#8A8A8A;margin:26px 0 8px}
.rt{width:100%;border-collapse:collapse;font-size:14px}
.rt th{text-align:left;font-weight:500;color:#8A8A8A;font-size:11px;letter-spacing:.06em;text-transform:uppercase;padding:8px 10px;border-bottom:1px solid #414141}
.rt td{padding:10px;border-bottom:1px solid #262626;vertical-align:top;line-height:1.45}
.rt td.p{white-space:nowrap;color:#9A9A9A;font-family:var(--mono);font-size:12px}
.rt a{text-decoration:underline;text-underline-offset:3px}
.our{font-size:11px;color:#8A8A8A;letter-spacing:.06em;text-transform:uppercase}
.lnk{display:flex;gap:8px;flex-wrap:wrap;margin:14px 0 0}
.lnk a{font-size:13px;border:1px solid #414141;border-radius:20px;padding:8px 14px}
.tblwrap{overflow-x:auto}
.ws h3{font-size:15px;margin:18px 0 6px;border-bottom:1px solid #262626;padding-bottom:4px}
.ws ul{margin:0;padding:0;list-style:none}
.ws li{font-size:13px;padding:3px 0;line-height:1.4;break-inside:avoid}
.ws li b{font-weight:600}
.ws li span{color:#9A9A9A}
@media(max-width:600px){
  .rt thead{display:none}
  .rt,.rt tbody,.rt tr,.rt td{display:block;width:100%}
  .rt tr{border:1px solid #2B2B2B;border-radius:10px;padding:10px 12px;margin:8px 0}
  .rt td{border:0;padding:2px 0;white-space:normal;word-break:normal;overflow-wrap:break-word}
  .rt td[data-l]:before{content:attr(data-l);display:block;font-size:10px;letter-spacing:.06em;
    text-transform:uppercase;color:#8A8A8A;margin-bottom:2px}
  .rt td.p{font-size:13px}
  /* a row of five lesson numbers must fit 360: 44x44 each, no clipped last number */
  .lnk a,.rt a{min-height:44px;min-width:44px;display:inline-flex;align-items:center;justify-content:center;padding:0 10px}
}
@media print{
  html,body{background:#fff!important;color:#000!important}
  .topbar,.lnk,.side,.noprint{display:none!important}
  .sp{max-width:none;padding:0}
  .h1{font-size:20px;margin:0 0 4px}
  .ws{columns:2;column-gap:22px}
  .ws h3{font-size:12px;margin:10px 0 3px;color:#000;border-color:#999}
  .ws li{font-size:10.5px;padding:1px 0;color:#000}
  .ws li span{color:#333}
  .ws h3{break-after:avoid}
}
</style>
"""

def page(title, body, back='index.html'):
    head = re.sub(r'<title>.*?</title>', '<title>%s &mdash; Sparkles English</title>' % E(title), HEAD, count=1)
    return (head + EXTRA + '<body>' +
            '<div class="topbar"><div class="tbin"><a class="tbtn" href="%s" aria-label="Back">&#8592;</a>'
            '<div class="ttl">%s<small>Sparkles English &middot; Term 1</small></div>'
            '</div></div>' % (back, E(title)) +
            body + '</body></html>')

LINKS = ('<div class="lnk"><a href="words.html">All words</a>'
         '<a href="wordsheet.html">Word sheet</a>'
         '<a href="summary.html">Grammar summary</a>'
         '<a href="plan.html">Weekly plan</a></div>')

# ---------------- summary.html
def grammar_rows():
    out = []
    for n in range(1, 21):
        p = os.path.join(OUT, 'l%d' % n, 'grammar.html')
        if not os.path.exists(p):
            continue
        s = open(p, encoding='utf-8').read()
        blocks = re.findall(r'<div class="block-h">(.*?)</div>', s, re.S)
        seen = set()
        for b in blocks:
            ins = re.findall(r'<span class="ins"[^>]*>(.*?)</span>', b, re.S)
            if not ins:
                continue
            lab = strip(ins[0])
            ttl = strip(ins[1]) if len(ins) > 1 else ''
            if not ttl:
                continue
            key = (lab, ttl)
            if key in seen:
                continue
            seen.add(key)
            out.append((n, ttl, lab))
    return out

rows = grammar_rows()
by_lesson = {}
for n, ttl, lab in rows:
    by_lesson.setdefault(n, []).append((ttl, lab))
body = ['<div class="sp"><h1 class="h1">Grammar summary</h1>'
        '<p class="sub">Every grammar rule in the twenty lessons, with the title and the page the book prints it on. '
        'The rules and the page numbers come from the Explanation Book; nothing here is rewritten.</p>']
for n in sorted(by_lesson):
    t = TITLES.get(str(n)) or TITLES.get(n) or ''
    body.append('<div class="lg2">Lesson %d%s</div><div class="tblwrap"><table class="rt">'
                '<thead><tr><th>Rule in the book</th><th>Book page</th><th></th></tr></thead><tbody>'
                % (n, (' &middot; ' + E(t)) if t else ''))
    for ttl, lab in by_lesson[n]:
        pg = re.sub(r'^Explanation Book\s*&middot;\s*', '', lab)
        pg = re.sub(r'^Explanation Book\s*·\s*', '', pg)
        body.append('<tr><td data-l="Rule">%s</td><td class="p" data-l="Book page">%s</td>'
                    '<td data-l="Open"><a href="l%d/grammar.html">Open</a></td></tr>'
                    % (E(ttl), E(pg), n))
    body.append('</tbody></table></div>')
body.append(LINKS + '</div>')
open(os.path.join(OUT, 'summary.html'), 'w', encoding='utf-8').write(
    page('Grammar summary', ''.join(body)))

# ---------------- plan.html
WEEKS = [
    (1, [1, 2, 3, 4, 5], 'Start the habit: one lesson a day. Read the text, listen once, then answer.'),
    (2, [6, 7, 8, 9, 10], 'Same rhythm. Add the word review after each lesson and the gap-fill on the reading.'),
    (3, [11, 12, 13, 14, 15], 'Slow down on grammar: read the rule, then do the exercises the same day.'),
    (4, [16, 17, 18, 19, 20], 'Finish the book, then take the revision test and go back over your mistakes.'),
]
pb = ['<div class="sp"><h1 class="h1">Weekly plan</h1>'
      '<p class="sub"><span class="our">Our plan</span> &middot; the book does not print a study plan. '
      'This one is ours: twenty lessons over four weeks, one lesson a day with two rest days.</p>',
      '<div class="tblwrap"><table class="rt"><thead><tr><th>Week</th><th>Lessons</th><th>What to do</th></tr></thead><tbody>']
for wk, ls, note in WEEKS:
    links = ' &middot; '.join('<a href="l%d/index.html">%d</a>' % (x, x) for x in ls)
    pb.append('<tr><td class="p" data-l="Week">Week %d</td><td class="p" data-l="Lessons">%s</td>'
              '<td data-l="What to do">%s</td></tr>' % (wk, links, E(note)))
pb.append('</tbody></table></div>'
          '<div class="lg2">Each lesson, in this order</div>'
          '<div class="tblwrap"><table class="rt"><thead><tr><th>Step</th><th>Where</th></tr></thead><tbody>'
          '<tr><td>Words first: read the list, hear each word</td><td><a href="words.html">All words</a></td></tr>'
          '<tr><td>Reading: read it, then tap a word you do not know</td><td>Lesson &middot; Reading</td></tr>'
          '<tr><td>Listening: hear it once without the text, then with it</td><td>Lesson &middot; Listening</td></tr>'
          '<tr><td>Grammar: read the rule, then the exercises</td><td><a href="summary.html">Grammar summary</a></td></tr>'
          '<tr><td>Skills: write the answer, then speak it</td><td>Lesson &middot; Skills</td></tr>'
          '</tbody></table></div>' + LINKS + '</div>')
open(os.path.join(OUT, 'plan.html'), 'w', encoding='utf-8').write(page('Weekly plan', ''.join(pb)))

# ---------------- wordsheet.html
cards = []
for n in range(1, 21):
    p = os.path.join(OUT, 'l%d' % n, 'vocab.html')
    if not os.path.exists(p):
        continue
    s = open(p, encoding='utf-8').read()
    ws = []
    for m in re.finditer(r'<div class="vw" data-w="([^"]*)">(.*?)(?=<div class="vw" data-w="|</div></div>\s*<div class="tbar"|\Z)', s, re.S):
        w = H.unescape(m.group(1)).strip()
        if not w:
            continue
        ch = m.group(2)
        ar = re.search(r'<span class="arv">(.*?)</span>', ch, re.S)
        dfn = re.search(r'<div class="dfn">(.*?)</div>', ch, re.S)
        ws.append((w, strip(ar.group(1)) if ar else '', strip(dfn.group(1)) if dfn else ''))
    if ws:
        cards.append((n, ws))

wb = ['<div class="sp"><h1 class="h1">Word sheet</h1>'
      '<p class="sub">Every word the book gives, lesson by lesson. Print this page (Ctrl+P or Share &gt; Print) '
      'and you get two columns on paper. Words and meanings are the book\'s own.</p>'
      '<div class="lnk noprint"><a href="words.html">Search the words instead</a><a href="javascript:window.print()">Print this page</a></div>'
      '<div class="ws">']
for n, ws in cards:
    t = TITLES.get(str(n)) or TITLES.get(n) or ''
    wb.append('<h3>Lesson %d%s &middot; %d words</h3><ul>' % (n, (' &middot; ' + E(t)) if t else '', len(ws)))
    for w, ar, dfn in ws:
        wb.append('<li><b>%s</b> <span>%s%s</span></li>' % (E(w), E(dfn), (' &middot; ' + E(ar)) if ar else ''))
    wb.append('</ul>')
wb.append('</div>' + LINKS + '</div>')
open(os.path.join(OUT, 'wordsheet.html'), 'w', encoding='utf-8').write(page('Word sheet', ''.join(wb)))

# ---------------- home page links
p = os.path.join(OUT, 'index.html')
s = open(p, encoding='utf-8').read()
if 'summary.html' not in s:
    tools = ('<div class="sec"><h2>Words and grammar</h2></div>'
             '<div class="grid">'
             '<div class="card"><div class="kh"><div class="kt">All words</div><div class="kp">search</div></div>'
             '<div class="ka">Every word in the twenty lessons, with the lesson it comes from</div>'
             '<a class="btn" href="words.html">Open the words</a></div>'
             '<div class="card"><div class="kh"><div class="kt">Word sheet</div><div class="kp">print</div></div>'
             '<div class="ka">The whole list on paper, two columns</div>'
             '<a class="btn" href="wordsheet.html">Open the sheet</a></div>'
             '<div class="card"><div class="kh"><div class="kt">Grammar summary</div><div class="kp">20 lessons</div></div>'
             '<div class="ka">Every rule with the page the book prints it on</div>'
             '<a class="btn" href="summary.html">Open the summary</a></div>'
             '<div class="card"><div class="kh"><div class="kt">Weekly plan</div><div class="kp">Our plan</div></div>'
             '<div class="ka">Twenty lessons over four weeks</div>'
             '<a class="btn" href="plan.html">Open the plan</a></div>'
             '<div class="card"><div class="kh"><div class="kt">Fix the sentence</div><div class="kp">book pairs</div></div>'
             '<div class="ka">The wrong sentence and the right one the book prints beside it</div>'
             '<a class="btn" href="fixit.html">Open the fixes</a></div>'
             '</div>')
    anchor = '<div class="sec"><h2>Your study</h2></div>'
    if anchor in s:
        s = s.replace(anchor, tools + anchor, 1)
    else:
        s = s.replace('</main>', tools + '</main>', 1)
    side_old = '<a href="quiz.html"><span>Quiz me</span></a>'
    if side_old in s:
        s = s.replace(side_old, side_old
                      + '<a href="words.html"><span>Words</span></a>'
                      + '<a href="summary.html"><span>Grammar</span></a>'
                      + '<a href="plan.html"><span>Plan</span></a>', 1)
    open(p, 'w', encoding='utf-8').write(s)
print('wave6 ok', len(rows), 'rules', len(cards), 'lessons of words')
