# -*- coding: utf-8 -*-
"""Feature: words from earlier lessons that come back in a later lesson.
   Nothing is invented: the word list and the meanings are the book's, and the
   block only lists a word when that word really appears in this lesson's
   reading text. The block itself is ours, so it is labelled Our addition."""
import html as H, json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'out')
E = lambda s: H.escape(str(s), quote=False)

def strip(s):
    s = re.sub(r'<button[^>]*>.*?</button>', '', s or '', flags=re.S)
    s = re.sub(r'<[^>]+>', ' ', s)
    return re.sub(r'\s+', ' ', H.unescape(s)).strip()

# the book's whole word list, already inlined by wordsearch.py
words_html = open(os.path.join(OUT, 'words.html'), encoding='utf-8').read()
m = re.search(r'<script id="wdata" type="application/json">(.*?)</script>', words_html, re.S)
DATA = json.loads(m.group(1)) if m else []

def forms(w):
    w = w.strip().lower()
    out = {w}
    if w.endswith('y'):
        out.add(w[:-1] + 'ies'); out.add(w[:-1] + 'ied')
    if w.endswith('e'):
        out.add(w + 'd'); out.add(w[:-1] + 'ing')
    out.add(w + 's'); out.add(w + 'ed'); out.add(w + 'ing')
    if w.endswith('s'):
        out.add(w[:-1])
    return out

CSS = ('<style>.rs{border:1px solid #2B2B2B;border-radius:14px;padding:14px 16px;margin:18px 0 8px}'
       '.rs .rl{font-size:10px;letter-spacing:.08em;text-transform:uppercase;color:#8A8A8A}'
       '.rs h5{font-size:15px;margin:6px 0 2px;font-weight:600;color:#EDEDED}'
       '.rs .rh{font-size:13px;color:#9A9A9A;margin:0 0 10px}'
       '.rs ul{margin:0;padding:0;list-style:none}'
       '.rs li{display:flex;gap:10px;justify-content:space-between;align-items:baseline;'
       'padding:8px 0;border-top:1px solid #1E1E1E;font-size:14px}'
       '.rs li:first-child{border-top:0}'
       '.rs .w2{color:#EDEDED}.rs .ar{color:#9A9A9A;direction:rtl;text-align:right;font-size:13px}'
       '.rs .fm{color:#6F6F6F;font-size:11px;margin-left:8px;font-family:var(--mono)}</style>')

total = 0
for n in range(2, 21):
    rp = os.path.join(OUT, 'l%d' % n, 'reading.html')
    if not os.path.exists(rp):
        continue
    s = open(rp, encoding='utf-8').read()
    if 'class="rs"' in s:
        continue
    # the lesson's own reading text
    text = ' '.join(strip(p) for p in re.findall(r'<p class="bp[^"]*"[^>]*>(.*?)</p>', s, re.S))
    low = ' ' + re.sub(r"[^a-z' -]", ' ', text.lower()) + ' '
    hits = []
    for rec in DATA:
        w = (rec.get('w') or '').strip()
        les = rec.get('ls') or []
        if not w or not les:
            continue
        if min(les) >= n:
            continue
        for f in forms(w):
            if ' %s ' % f in low:
                hits.append((min(les), w, rec.get('a') or '', rec.get('d') or ''))
                break
    if not hits:
        continue
    hits.sort(key=lambda x: (-x[0], x[1]))
    hits = hits[:8]
    def gloss(ar, d):
        ar = (ar or '').strip()
        if ar:
            return '<span class="ar">%s</span>' % E(ar)
        d = (d or '').strip()
        if not d:
            return ''
        if len(d) > 46:
            d = d[:46].rsplit(' ', 1)[0] + '\u2026'
        return '<span class="ar" style="direction:ltr;text-align:right;font-size:12px">%s</span>' % E(d)
    li = ''.join('<li><span class="w2">%s<span class="fm">L%d</span></span>%s</li>'
                 % (E(w), les, gloss(ar, d)) for les, w, ar, d in hits)
    block = ('<div class="rs"><div class="rl">Our addition</div>'
             '<h5>Words from earlier lessons that come back here</h5>'
             '<p class="rh">These are the book\'s own words, listed in an earlier lesson and printed again in this lesson\'s text.</p>'
             '<ul>%s</ul></div>' % li)
    # place it after the last reading paragraph
    last = None
    for mm in re.finditer(r'<p class="bp[^"]*"[^>]*>.*?</p>', s, re.S):
        last = mm
    if not last:
        continue
    s = s[:last.end()] + block + s[last.end():]
    if '<style>.rs{' not in s:
        s = s.replace('</head>', CSS + '</head>', 1)
    open(rp, 'w', encoding='utf-8').write(s)
    total += 1
print('resurface', total, 'lessons')
