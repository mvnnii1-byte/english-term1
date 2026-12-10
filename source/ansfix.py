# -*- coding: utf-8 -*-
"""Answers in the exam pages that came out as a punctuation mark.
   A model answer is only restored when the book's own answer text can be found
   from the question itself; otherwise the panel says the book prints no model
   answer for that task instead of showing a stray quote or bracket."""
import glob, html as H, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'out')
BOOKS = [os.path.join(HERE, '..', '..', 'Sparkles_Exam_Questions_Book_Term1-ee353640.pdf'),
         '/downloads/Sparkles_Exam_Questions_Book_Term1-ee353640.pdf']

def book_text():
    for p in BOOKS:
        if os.path.exists(p):
            return subprocess.run(['pdftotext', '-layout', p, '-'], capture_output=True, text=True).stdout
    return ''

TXT = book_text()
ID = re.compile(r'\b(M\.\d+\.\d+|A\d+-\d+-\d+(?:-\d+)?|\d+\.\d+\.\d+(?:\.\d+)?)\s+')
ANS = {}
for m in ID.finditer(TXT):
    i = m.group(1)
    nxt = ID.search(TXT, m.end())
    body = TXT[m.end(): nxt.start() if nxt else m.end() + 900]
    body = re.sub(r'\s+', ' ', body).strip()
    if len(body) < 3:
        continue
    looks_question = body[:1].isupper() and ('?' in body[:120] or re.match(r'(Evaluate|Analyze|Explain|Write|Find|Read|Complete|Answer|Match|Choose|Fill|Put|Correct|Listen|State)\b', body))
    if looks_question:
        continue
    if len(body) > 700:
        body = body[:700].rsplit(' ', 1)[0] + '\u2026'
    ANS.setdefault(i, body)

CARD = re.compile(r'(<article class="q[^"]*" data-kind="[^"]*" data-id="([^"]+)".*?<div class="ans" data-panel[^>]*>.*?<div class="bar"[^>]*>)(.*?)(</div>)', re.S)
fixed = honest = 0
for f in sorted(glob.glob(os.path.join(OUT, 'exam', '*.html'))):
    s = open(f, encoding='utf-8').read()
    out = []
    pos = 0
    for m in CARD.finditer(s):
        bar = m.group(3)
        txt = H.unescape(re.sub(r'<[^>]+>', '', bar)).strip()
        if len(txt) >= 3 and re.search(r'[A-Za-z\u0600-\u06FF]', txt):
            continue
        ans = ANS.get(m.group(2), '')
        out.append(s[pos:m.start()])
        if ans:
            newbar = '<span>%s</span><span class="verdict"></span>' % H.escape(ans, quote=False)
            fixed += 1
        else:
            newbar = '<span>No model answer is printed for this task</span><span class="verdict"></span>'
            honest += 1
        out.append(m.group(1) + newbar + m.group(4))
        pos = m.end()
    out.append(s[pos:])
    new = ''.join(out)
    if new != s:
        open(f, 'w', encoding='utf-8').write(new)
print('ansfix: restored', fixed, 'answers; marked', honest, 'as not printed')
