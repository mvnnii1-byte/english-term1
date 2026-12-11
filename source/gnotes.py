# -*- coding: utf-8 -*-
"""Under each grammar rule: another example, and the difference from the rule
   above. Both come from the book's own words for that rule. The book's second
   example is shown verbatim; if the rule prints only one example, we say so and
   show ours labelled Our example. If the book never states a contrast with the
   earlier rule, the page says that instead of inventing one."""
import html as H, json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'out')
E = lambda s: H.escape(str(s), quote=False)

try:
    OURS = json.load(open(os.path.join(HERE, 'gnotes.json'), encoding='utf-8'))
except Exception:
    OURS = {}

CSS = ('<style>.gn{border-left:2px solid #414141;padding:2px 0 2px 14px;margin:10px 0 16px}'
       '.gn .gl{font-size:10px;letter-spacing:.08em;text-transform:uppercase;color:#8A8A8A;display:block;margin-bottom:4px}'
       '.gn .gx{font-size:14px;line-height:1.55;color:#EDEDED;margin-bottom:10px}'
       '.gn .gd{font-size:13px;line-height:1.55;color:#B4B4B4}'
       '.gn .gp{font-size:13px;color:#9A9A9A;line-height:1.5}</style>')

def keynorm(s):
    s = re.sub(r'^\s*\d+\s*[.)]\s*', '', str(s or ''))
    s = re.sub(r'[^a-z0-9 ]+', ' ', s.lower())
    return re.sub(r'\s+', ' ', s).strip()

def our_note(lesson, title):
    """Our own example for a rule, matched by its wording, not its number."""
    block = OURS.get(str(lesson)) or {}
    want = keynorm(title)
    for k, v in block.items():
        if keynorm(k) == want:
            return v or {}
    for k, v in block.items():
        kk = keynorm(k)
        if kk and (kk in want or want in kk):
            return v or {}
    return {}

def strip(s):
    s = re.sub(r'<button[^>]*>.*?</button>', '', s or '', flags=re.S)
    s = re.sub(r'<[^>]+>', ' ', s)
    return re.sub(r'\s+', ' ', H.unescape(s)).strip()

def sentences(txt):
    parts = re.split(r'(?<=[.!?])\s+', txt)
    return [p.strip() for p in parts if p.strip()]

CONTRAST = re.compile(r'\b(unlike|in contrast|by contrast|whereas|however|but |not the same|differs?|difference|instead of|on the other hand|compared with)\b', re.I)

def examples(chunk):
    """The book's own example sentences for one rule, in the order it prints them."""
    out = []
    # table cells the build marked as examples
    for m in re.finditer(r'<td[^>]*data-l="([^"]*)"[^>]*>(.*?)</td>', chunk, re.S):
        if re.search(r'example', m.group(1), re.I):
            t = strip(m.group(2))
            if t and len(t) > 8 and t not in out:
                out.append(t)
    # example lines the build prints as paragraphs
    for m in re.finditer(r'<p class="bp[^"]*"[^>]*>(.*?)</p>', chunk, re.S):
        t = strip(m.group(1))
        if not t:
            continue
        low = t.lower()
        if low.startswith('example') or low.startswith('e.g') or low.startswith('for example'):
            t = re.sub(r'^(examples?|e\.g\.?|for example)[:\s-]+', '', t, flags=re.I).strip()
            if len(t) > 8 and t not in out:
                out.append(t)
    return out

def contrast(chunk, title):
    """A sentence the book itself writes about how this rule differs from the one before."""
    for m in re.finditer(r'<p class="bp[^"]*"[^>]*>(.*?)</p>', chunk, re.S):
        t = strip(m.group(1))
        for sn in sentences(t):
            if CONTRAST.search(sn) and len(sn) > 25:
                return sn
    return ''

total = 0
for n in range(1, 21):
    p = os.path.join(OUT, 'l%d' % n, 'grammar.html')
    if not os.path.exists(p):
        continue
    s = open(p, encoding='utf-8').read()
    if 'class="gn"' in s:
        continue
    chunks = s.split('<div class="bpart">')
    out = [chunks[0]]
    for ch in chunks[1:]:
        m = re.search(r'<div class="block-h">(.*?)</div>', ch, re.S)
        title = ''
        if m:
            ins = re.findall(r'<span class="ins"[^>]*>(.*?)</span>', m.group(1), re.S)
            title = strip(ins[1]) if len(ins) > 1 else ''
        if not title or re.search(r'question|practice|worked example|^grammar focus', title, re.I):
            out.append(ch)
            continue
        exs = examples(ch)
        ours = our_note(n, title)
        bits = []
        if len(exs) >= 2:
            more = exs[1:3]
            bits.append('<span class="gl">Another example from the book</span>'
                        '<div class="gx">%s</div>' % '<br>'.join(E(x) for x in more))
        elif ours.get('ex'):
            bits.append('<span class="gl">Our example</span><div class="gx">%s</div>'
                        '<div class="gp">Our example, not printed in the book. The book\'s own examples for this rule are in the rule box above.</div>' % E(ours['ex']))
        else:
            bits.append('<span class="gl">Another example</span>'
                        '<div class="gp">The book\'s own examples for this rule are in the rule box above.</div>')
        ct = contrast(ch, title)
        if ct:
            bits.append('<span class="gl">From the book · the difference it states</span>'
                        '<div class="gd">%s</div>' % E(ct))
        else:
            bits.append('<span class="gl">The difference from the rule above</span>'
                        '<div class="gp">The book does not print a contrast with the rule above in this box.</div>')
        note = '<div class="gn">' + ''.join(bits) + '</div>'
        if m:
            ch = ch[:m.end()] + note + ch[m.end():]
            total += 1
        out.append(ch)
    s = '<div class="bpart">'.join(out)
    if '<style>.gn{' not in s:
        s = s.replace('</head>', CSS + '</head>', 1)
    open(p, 'w', encoding='utf-8').write(s)
print('gnotes', total, 'rules')
