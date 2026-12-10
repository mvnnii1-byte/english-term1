# -*- coding: utf-8 -*-
"""Feature 25: correct the wrong sentence, and feature 22: five common mistakes.
   Every pair is the book's own: the ✗ sentence it prints and the ✓ sentence it
   prints beside it, with the page. Nothing is authored here; the only thing we
   add is the box to write in and the reveal button."""
import html as H, json, os, re, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'out')
E = lambda s: H.escape(str(s), quote=False)

txt = subprocess.run(['pdftotext', '-layout', os.path.join(HERE, 'expl402.pdf'), '-'],
                     capture_output=True, text=True).stdout
pages = txt.split('\f')

BAD = re.compile(r'^(do not mix|goes with|word family|form|meaning|use|example)$', re.I)
def ok(w, r):
    if len(w.split()) < 3 or len(r.split()) < 3:
        return False
    both = w + ' ' + r
    if re.search(r'do not mix|word family|goes with', both, re.I):
        return False
    if re.search(r'\s{3,}', w) or re.search(r'\s{3,}', r):
        return False
    if len(w.split()) > 40 or len(r.split()) > 40:
        return False
    if BAD.match(w.strip()) or BAD.match(r.strip()):
        return False
    if len(w) > 260 or len(r) > 320:
        return False
    return True

pairs = []
seen = set()
for i, pg in enumerate(pages, 1):
    lines = pg.split('\n')
    for li, line in enumerate(lines):
        if '✗' not in line or '✓' not in line:
            continue
        seg = [p.strip() for p in re.split(r'✗|✓', line)[1:]]
        for j in range(0, len(seg) - 1, 2):
            w, r = seg[j], seg[j + 1]
            w = re.sub(r'^[\s.,;:]+', '', w).strip()
            # the book wraps long sentences: carry the next line over when the
            # right sentence is still open (an unclosed bracket or no full stop)
            k = li + 1
            guard = 0
            while k < len(lines) and guard < 3:
                nxt = lines[k].strip()
                if not nxt or '✗' in nxt or '✓' in nxt:
                    break
                need = (r.count('(') > r.count(')')) or (not re.search(r'[.!?)\]]\s*$', r))
                if not need:
                    break
                r = (r + ' ' + nxt).strip()
                k += 1
                guard += 1
            if not ok(w, r):
                continue
            key = (w.lower(), r.lower())
            if key in seen:
                continue
            seen.add(key)
            pairs.append({'p': i - 1, 'w': w, 'r': r})

# five common mistakes: one from five different units, spread over the book
def pick_five(ps):
    out = []
    used = []
    for step in (0, 0.2, 0.4, 0.6, 0.8):
        target = int(len(ps) * step)
        for k in range(len(ps)):
            idx = (target + k) % len(ps)
            p = ps[idx]
            if any(abs(p['p'] - u) < 25 for u in used):
                continue
            out.append(p)
            used.append(p['p'])
            break
    return out

five = pick_five(pairs)

CSS = ('<style>.fx{max-width:920px;margin:0 auto;padding:0 16px 90px}'
       '.fx h1{font-size:26px;margin:18px 0 6px}.fx .sub{color:#9A9A9A;font-size:14px;margin:0 0 18px}'
       '.fx .lg2{font-size:11px;letter-spacing:.08em;text-transform:uppercase;color:#8A8A8A;margin:26px 0 8px}'
       '.it2{border:1px solid #2B2B2B;border-radius:12px;padding:14px;margin:10px 0}'
       '.it2 .w3{font-size:15px;color:#EDEDED;line-height:1.55}'
       '.it2 .w3 .mk{color:#8A8A8A;margin-right:6px}'
       '.it2 .pg{font-size:11px;color:#6F6F6F;font-family:var(--mono);margin-top:6px}'
       '.it2 input{font:inherit;font-size:15px;width:100%;box-sizing:border-box;background:#151515;color:#EDEDED;'
       'border:1px solid #414141;border-radius:10px;padding:11px 13px;margin-top:10px}'
       '.it2 .row{display:flex;gap:8px;flex-wrap:wrap;margin-top:10px}'
       '.it2 button{font:inherit;font-size:13px;background:transparent;color:#EDEDED;border:1px solid #414141;'
       'border-radius:20px;padding:8px 14px;white-space:nowrap}'
       '.it2 .ans2{display:none;margin-top:10px;font-size:15px;line-height:1.55;color:#EDEDED}'
       '.it2 .ans2.on{display:block}'
       '.it2 .ans2 .mk{color:#8A8A8A;margin-right:6px}'
       '.lnk{display:flex;gap:8px;flex-wrap:wrap;margin:14px 0 0}'
       '.lnk a{font-size:13px;border:1px solid #414141;border-radius:20px;padding:8px 14px}'
       '</style>')

SHELL = open(os.path.join(OUT, 'words.html'), encoding='utf-8').read()
HEAD = re.sub(r'<title>.*?</title>', '<title>Fix the sentence &mdash; Sparkles English</title>',
              SHELL[:SHELL.find('<body')], count=1)

def item(i, rec, show_wrong_label=True):
    return ('<div class="it2"><div class="w3"><span class="mk">&#10007;</span>%s</div>'
            '<div class="pg">Explanation Book &middot; p%d</div>'
            '<input type="text" placeholder="Write the correct sentence">'
            '<div class="row"><button type="button" class="sh">Show the book\'s sentence</button></div>'
            '<div class="ans2"><span class="mk">&#10003;</span> %s</div></div>'
            % (E(rec['w']), rec['p'], E(rec['r'])))

body = ['<div class="topbar"><div class="tbin"><a class="tbtn" href="index.html" aria-label="Back">&#8592;</a>'
        '<div class="ttl">Fix the sentence<small>Sparkles English &middot; Term 1</small></div></div></div>',
        '<div class="fx"><h1>Fix the sentence</h1>',
        '<p class="sub">Every line below is a pair the book prints: the wrong sentence with &#10007; and the right one with '
        '&#10003; beside it. Write your correction first, then open the book\'s own sentence and compare. Nothing here is rewritten.</p>',
        '<div class="lg2">Five common mistakes</div>']
for rec in five:
    body.append(item(0, rec))
body.append('<div class="lg2">Every pair the book prints &middot; %d</div>' % len(pairs))
for rec in pairs:
    body.append(item(0, rec))
body.append('<div class="lnk"><a href="index.html">Home</a><a href="mistakes.html">My mistakes</a>'
            '<a href="summary.html">Grammar summary</a><a href="plan.html">Weekly plan</a></div></div>')

JS = ('<script>(function(){var b=document.querySelectorAll(".it2 .sh");'
      'for(var i=0;i<b.length;i++){(function(x){x.addEventListener("click",function(){'
      'var a=x.closest(".it2").querySelector(".ans2");'
      'a.classList.toggle("on");'
      'x.textContent=a.classList.contains("on")?"Hide the book\\u2019s sentence":"Show the book\\u2019s sentence";'
      '});})(b[i]);}})();</script>')
html = HEAD + CSS + '<body>' + ''.join(body) + JS + '</body></html>'
open(os.path.join(OUT, 'fixit.html'), 'w', encoding='utf-8').write(html)
print('fixit', len(pairs), 'pairs;', len(five), 'in the five')
