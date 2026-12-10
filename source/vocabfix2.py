# -*- coding: utf-8 -*-
"""Four repairs on the built pages, from the independent review.
   1. the source tag was emitted as "Our Arabic<" plus a second source label
   2. the same word could appear twice on one vocabulary page
   3. a card with no Arabic gets the Arabic the book prints, taken from the same
      word's card in another lesson; nothing is translated by us
   4. ten grammar blocks carried the wrong printed page number"""
import glob, html as H, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'out')
E = lambda s: H.escape(str(s), quote=False)

CARD = re.compile(r'<div class="vw" data-w="([^"]*)">(.*?)(?=<div class="vw" data-w="|</div></div>\s*<div class="tbar"|</div></div>\s*<div class="block-h"|\Z)', re.S)

# ---------- 1. the broken source tag
def fix_src(inner):
    inner = re.sub(r'<span class="src">Our Arabic<</span>\s*<span class="src">([^<]*)</span>',
                   r'<span class="src">\1</span>', inner)
    inner = inner.replace('<span class="src">Our Arabic<</span>', '<span class="src">Our Arabic</span>')
    inner = re.sub(r'<span class="src">Our Arabic</span>\s*<span class="src">', '<span class="src">', inner)
    return inner

# ---------- collect the Arabic the book prints, from every card that has it
BOOK_AR = {}
for n in range(1, 21):
    p = os.path.join(OUT, 'l%d' % n, 'vocab.html')
    if not os.path.exists(p):
        continue
    s = open(p, encoding='utf-8').read()
    for m in CARD.finditer(s):
        w = H.unescape(m.group(1)).strip().lower()
        ch = m.group(2)
        ar = re.search(r'<span class="arv">(.*?)</span>', ch, re.S)
        src = re.search(r'<span class="src">(.*?)</span>', ch, re.S)
        if not w or not ar:
            continue
        if src and 'From the book' in src.group(1) and ar.group(1).strip():
            BOOK_AR.setdefault(w, ar.group(1).strip())

filled = merged = 0
for n in range(1, 21):
    p = os.path.join(OUT, 'l%d' % n, 'vocab.html')
    if not os.path.exists(p):
        continue
    s = open(p, encoding='utf-8').read()
    # the page tail (next link, scripts) must survive: the card pattern can
    # swallow it when the last card repeats an earlier word
    cut = s.rfind('<div class="nextbar">')
    if cut == -1:
        cut = s.rfind('</body>')
    tail = s[cut:] if cut != -1 else ''
    s = s[:cut] if cut != -1 else s
    cards = list(CARD.finditer(s))
    if not cards:
        continue
    # per word: keep the best card, fold the others into it
    best = {}
    order = []
    for m in cards:
        w = H.unescape(m.group(1)).strip().lower()
        ch = fix_src(m.group(2))
        if w not in best:
            best[w] = {'w': m.group(1), 'ch': ch, 'has_ar': bool(re.search(r'<span class="arv">\s*\S', ch)),
                       'book': 'From the book' in ch}
            order.append(w)
            continue
        cur = best[w]
        ar = re.search(r'<span class="arv">(.*?)</span>', ch, re.S)
        cur_ar = re.search(r'<span class="arv">(.*?)</span>', cur['ch'], re.S)
        if ar and ar.group(1).strip() and not (cur_ar and cur_ar.group(1).strip()):
            cur['ch'] = re.sub(r'(<span class="arv">).*?(</span>)',
                               lambda mm: mm.group(1) + ar.group(1) + mm.group(2), cur['ch'], count=1, flags=re.S)
            if not cur['has_ar']:
                filled += 1
            cur['has_ar'] = True
        if 'From the book' in ch and not cur['book']:
            cur['ch'] = re.sub(r'<span class="src">.*?</span>', '<span class="src">From the book</span>', cur['ch'], count=1)
            cur['book'] = True
        merged += 1
    # rebuild the page with one card per word
    out = []
    pos = 0
    for m in cards:
        out.append(s[pos:m.start()])
        w = H.unescape(m.group(1)).strip().lower()
        if best.get(w) and best[w]['w'] == m.group(1) and best[w].get('_done') is not True:
            rec = best[w]
            rec['_done'] = True
            ch = rec['ch']
            # 3. a card with no Arabic: take the Arabic the book prints elsewhere
            if not re.search(r'<span class="arv">\s*\S', ch) and w in BOOK_AR:
                ch = re.sub(r'(<div class="armean">)', r'\1<span class="arv">' + BOOK_AR[w].replace('\\', '\\\\') + '</span>', ch, count=1)
                if 'class="armean"' not in ch:
                    ch = ch.replace('<div class="ex">', '<div class="armean"><span class="arv">' + BOOK_AR[w] + '</span></div><div class="ex">', 1)
                ch = re.sub(r'<span class="src">.*?</span>', '<span class="src">From the book</span>', ch, count=1)
                filled += 1
            out.append('<div class="vw" data-w="%s">%s' % (m.group(1), ch))
        pos = m.end()
    out.append(s[pos:])
    new = ''.join(out) + tail
    open(p, 'w', encoding='utf-8').write(new)

# ---------- 4. the wrong printed page numbers
FIX = {
    'l6': [('139', '140'), ('140', '141'), ('141', '142')],
    'l11': [('233', '234')],
    'l18': [('361', '362'), ('362', '363')],
}
for lesson, pairs in FIX.items():
    p = os.path.join(OUT, lesson, 'grammar.html')
    if not os.path.exists(p):
        continue
    s = open(p, encoding='utf-8').read()
    def sub(m):
        num = m.group(1)
        for a, b in pairs:
            if num == a:
                return 'p' + b
        return m.group(0)
    s = re.sub(r'p(1[34][0-9]|23[0-9]|36[0-9])(?=[^0-9])', sub, s)
    open(p, 'w', encoding='utf-8').write(s)

# l1: the verb patterns block is printed on p140, not p25
p = os.path.join(OUT, 'l1', 'grammar.html')
if os.path.exists(p):
    s = open(p, encoding='utf-8').read()
    def fix_l1(m):
        block = m.group(0)
        if re.search(r'verb pattern', block, re.I):
            block = re.sub(r'(Explanation Book\s*&middot;\s*|Explanation Book\s*·\s*)p25\b', r'\1p140', block)
            block = re.sub(r'>p25<', '>p140<', block)
        return block
    s = re.sub(r'<div class="block-h">.*?</div>', fix_l1, s, flags=re.S)
    open(p, 'w', encoding='utf-8').write(s)

print('vocabfix2: merged', merged, 'extra cards; filled', filled, 'Arabic')
