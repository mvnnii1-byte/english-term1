# -*- coding: utf-8 -*-
"""Feature 14: one search box over every word in the twenty lessons.

Reads the vocabulary pages the build already produced (out/lN/vocab.html),
takes the words exactly as the book prints them, and writes out/words.html
with the whole list inlined so the page works with no network round trip.
Nothing on the existing pages is touched."""
import glob, json, os, re, sys, html as H

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from css3 import CSS

OUT = os.path.join(HERE, 'out')
E = lambda s: H.escape(str(s), quote=False)


def strip(s):
    s = re.sub(r'<button[^>]*>.*?</button>', '', s or '', flags=re.S)
    s = re.sub(r'<[^>]+>', '', s)
    return re.sub(r'\s+', ' ', H.unescape(s)).strip()


CARD = re.compile(r'<div class="vw" data-w="([^"]*)">(.*?)(?=<div class="vw" data-w="|<div class="block-h"|<div class="tb"|</div></div>\s*<div class="tbar"|\Z)', re.S)


def lesson_words(n):
    p = os.path.join(OUT, 'l%d' % n, 'vocab.html')
    if not os.path.exists(p):
        return []
    s = open(p, encoding='utf-8').read()
    out = []
    for m in CARD.finditer(s):
        w = H.unescape(m.group(1)).strip()
        ch = m.group(2)
        if not w:
            continue
        pos = re.search(r'<span class="pos">(.*?)</span>', ch, re.S)
        ar = re.search(r'<span class="arv">(.*?)</span>', ch, re.S)
        dfn = re.search(r'<div class="dfn">(.*?)</div>', ch, re.S)
        ex = re.search(r'<div class="ex">(.*?)</div>', ch, re.S)
        au = re.search(r'<button class="spk"[^>]*data-au="([0-9a-f]+)"', ch)
        out.append({
            'w': w,
            'p': strip(pos.group(1)) if pos else '',
            'a': strip(ar.group(1)) if ar else '',
            'd': strip(dfn.group(1)) if dfn else '',
            'e': strip(ex.group(1)) if ex else '',
            'u': au.group(1) if au else '',
            'l': n,
        })
    return out


words = []
for n in range(1, 21):
    words += lesson_words(n)

bykey, uniq = {}, []
for w in words:
    k = (w['w'].lower(), w['p'], w['a'])
    if k in bykey:
        if w['l'] not in bykey[k]['ls']:
            bykey[k]['ls'].append(w['l'])
        continue
    w['ls'] = [w['l']]
    bykey[k] = w
    uniq.append(w)
words = uniq
for w in words:
    w['ls'] = sorted(w['ls'])

DATA = json.dumps(words, ensure_ascii=False, separators=(',', ':'))

EXTRA = """
.srch{position:sticky;top:0;z-index:6;background:var(--bg);padding:10px 0 8px;border-bottom:1px solid var(--line)}
.srch input{width:100%;background:var(--panel);border:1px solid var(--line2);color:var(--ink);
 font-family:var(--disp);font-size:16px;padding:12px 14px;border-radius:8px}
.srch input:focus{outline:none;border-color:var(--ink)}
.srch .meta{font-family:var(--mono);font-size:11px;letter-spacing:.08em;text-transform:uppercase;color:var(--muted);margin-top:8px}
.hit{border-bottom:1px solid var(--line);padding:12px 0}
.hit .h1{display:flex;align-items:center;gap:8px;flex-wrap:wrap}
.hit .w{font-size:17px;font-weight:600}
.hit .pos{font-family:var(--mono);font-size:11px;color:var(--muted)}
.hit .ar{font-family:var(--ar);font-size:15px;margin-top:4px;direction:rtl;text-align:right}
.hit .d{font-size:14px;color:#D6D6D6;margin-top:4px}
.hit .e{font-size:13.5px;color:var(--muted);margin-top:4px;font-style:italic}
.hit .lnk{margin-top:6px;font-family:var(--mono);font-size:11px;color:var(--muted);text-decoration:underline dotted}
.hit .spk{font:inherit;font-size:10px;line-height:1;width:26px;height:26px;background:transparent;color:var(--ink);border:1px solid var(--line2);border-radius:50%;cursor:pointer;padding:0}
.hit .spk.on{background:var(--ink);color:#0B0B0B}
.none{color:var(--muted);font-size:14px;padding:20px 0}
"""

PAGE = """<!doctype html><html lang="en" dir="ltr"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>All words — Sparkles English</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;500;600;700&family=IBM+Plex+Sans+Arabic:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500;700&display=swap" rel="stylesheet">
<style>__CSS____EXTRA__</style>
</head><body>
<div class="topbar"><div class="tbin"><a class="tbtn" href="index.html" aria-label="Back">&#8592;</a><div class="ttl">All words<small>Sparkles English &middot; Term 1</small></div><a class="tbtn" href="today.html" aria-label="Today">&#9679;</a></div></div>
<div class="wrap">
 <div class="shead"><div class="lab">Vocabulary &middot; the twenty lessons</div><h1>Search every word</h1>
 <div class="ssub">Every word the book gives, with the lesson it comes from</div></div>
 <div class="srch"><input id="q" type="search" placeholder="Type a word, a meaning, or Arabic&hellip;" autocomplete="off" autocapitalize="off" spellcheck="false"><div class="meta" id="meta"></div></div>
 <div id="res"></div>
</div>
<script id="wdata" type="application/json">__DATA__</script>
<script>
(function(){
 var W=JSON.parse(document.getElementById('wdata').textContent);
 var inp=document.getElementById('q'),res=document.getElementById('res'),meta=document.getElementById('meta');
 var cur=null,btn=null;
 function esc(s){return s.replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
 function play(h,b){ if(cur){cur.pause();if(btn)btn.classList.remove('on');var same=btn===b;cur=null;btn=null;if(same)return;}
  var a=new Audio('audio/'+h+'.mp3');cur=a;btn=b;b.classList.add('on');
  function end(){b.classList.remove('on');if(cur===a){cur=null;btn=null}}
  a.addEventListener('ended',end);a.addEventListener('error',end);a.play().catch(end);}
 function row(w){
  var h='<div class="hit"><div class="h1"><span class="w">'+esc(w.w)+'</span>';
  if(w.p)h+='<span class="pos">'+esc(w.p)+'</span>';
  if(w.u)h+='<button class="spk" data-au="'+w.u+'" aria-label="Hear the word">&#9654;</button>';
  h+='</div>';
  if(w.a)h+='<div class="ar">'+esc(w.a)+'</div>';
  if(w.d)h+='<div class="d">'+esc(w.d)+'</div>';
  if(w.e)h+='<div class="e">'+esc(w.e)+'</div>';
  var ls=w.ls||[w.l];
  h+='<a class="lnk" href="l'+ls[0]+'/vocab.html">'+(ls.length>1?'Lessons '+ls.join(', '):'Lesson '+ls[0])+' vocabulary &#8594;</a></div>';
  return h;
 }
 function run(){
  var q=inp.value.trim().toLowerCase(), out=[], i, w, hay;
  if(!q){ for(i=0;i<W.length&&out.length<40;i++)out.push(W[i]); meta.textContent=W.length+' words \\u00b7 showing the first '+out.length; }
  else{
   for(i=0;i<W.length;i++){ w=W[i]; hay=(w.w+' '+w.d+' '+w.a+' '+w.e).toLowerCase();
    if(hay.indexOf(q)>=0)out.push(w); }
   meta.textContent=out.length+' of '+W.length+' words';
  }
  var html='';
  for(i=0;i<out.length&&i<120;i++)html+=row(out[i]);
  if(!html)html='<div class="none">No word matches that.</div>';
  res.innerHTML=html;
 }
 res.addEventListener('click',function(e){
  var b=e.target.closest&&e.target.closest('.spk[data-au]'); if(!b)return;
  e.preventDefault(); play(b.getAttribute('data-au'),b);
 });
 inp.addEventListener('input',run); run();
})();
</script>
<script src="/english-term1/v3/ui.js"></script>
</body></html>
"""

html_out = (PAGE.replace('__CSS__', CSS).replace('__EXTRA__', EXTRA).replace('__DATA__', DATA))
open(os.path.join(OUT, 'words.html'), 'w', encoding='utf-8').write(html_out)
print('wordsearch: %d words -> out/words.html (%d KB)' % (len(words), len(html_out) // 1024))
