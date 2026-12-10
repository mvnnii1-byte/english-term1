# -*- coding: utf-8 -*-
"""Multi-page build: dashboard, lesson page, five section pages. Monochrome."""
import json, os, re, sys, html as H

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.dirname(HERE))
from css3 import CSS
import build2 as B

E = lambda s: H.escape(str(s), quote=False)
OUT = os.path.join(HERE, "out")
L1 = os.path.join(OUT, "l1")

page_html, cards, bank, TOTAL, FR = B.build()

SECTIONS = [
    ("skills", "سكيلز", "Writing & speaking", "الكتابة والكلام زي كتاب الشرح · الأسئلة بعد كل جزء"),
    ("grammar", "جرامر", "Grammar", "من كتاب الشرح · وأسئلة كتاب الأسئلة بعد كل جزء"),
    ("vocab", "فوكاب", "Vocabulary", "كلمات الدرس من الكتاب والترجمة بتاعتنا"),
    ("reading", "ريدينج", "Reading", "النص زي ما هو في كتاب الشرح · أسئلة عليه"),
    ("listening", "ليسننج", "Listening", "النص المسموع · تسجيل كامل وأسئلته"),
]
SN = {sid: nm for sid, nm, en, d in SECTIONS}
UNIT = 1
LESSON_DIRS = [1, 2, 3, 4]

QSEC = {}
for sid, *_ in SECTIONS:
    for q in set(re.findall(r'data-q="([^"]+)"', FR[sid])):
        QSEC[q] = sid
TOT = {sid: sum(1 for v in QSEC.values() if v == sid) for sid, *_ in SECTIONS}
assert sum(TOT.values()) == TOTAL, (TOT, TOTAL)
DATA = {"qsec": QSEC, "tot": TOT, "words": len(cards), "total": TOTAL}

JS = r"""
(function(){
var KEY='eng2.v2';
var S=(function(){
  var s=null;
  try{s=JSON.parse(localStorage.getItem(KEY)||'null');}catch(e){}
  s=s||{};s.q=s.q||{};s.v=s.v||{};s.sec=s.sec||{};
  return s;
})();
function save(){try{localStorage.setItem(KEY,JSON.stringify(S));}catch(e){}}
var D=JSON.parse(document.getElementById('pdata').textContent);
var QSEC=D.qsec,TOT=D.tot,WRITTEN=D.written||{};
function isScored(id){return S.q[id]&&!S.q[id].open&&!WRITTEN[id]&&typeof S.q[id].ok==='boolean';}
function nAns(id){var n=0;for(var q in QSEC){if(QSEC[q]===id&&S.q[q])n++;}return n;}
function pct(id){return TOT[id]?Math.round(nAns(id)*100/TOT[id]):0;}
function isDone(id){return pct(id)===100;}
function nRight(){var n=0;for(var q in S.q){if(isScored(q)&&S.q[q].ok)n++;}return n;}
function nScored(){var n=0;for(var q in S.q){if(isScored(q))n++;}return n;}
function nAll(){return Object.keys(S.q).length;}
function nRec(){var n=0;for(var w in S.v){if(S.v[w]==='recalled')n++;}return n;}
function each(sel,fn){Array.prototype.forEach.call(document.querySelectorAll(sel),fn);}
window.__paint=function(){try{
  var fresh=JSON.parse(localStorage.getItem(KEY)||'{}'); S.q=fresh.q||{}; paint();
}catch(e){}};

function paint(){
  each('[data-sec]',function(el){
    var id=el.getAttribute('data-sec'), p=pct(id), d=isDone(id);
    var b=el.querySelector('.bar i'); if(b)b.style.width=p+'%';
    var v=el.querySelector('[data-p]'); if(v)v.textContent=p+'%';
    var c=el.querySelector('[data-ck]'); if(c)c.textContent=d?'✓':'';
    if(d)el.classList.add('done');
    var g=el.querySelector('.go'); if(g&&g.hasAttribute('data-golabel'))g.textContent=d?'راجع':(p?'كمّل':'ابدأ');
  });
  var T=0,A=0; for(var k in TOT){T+=TOT[k];A+=nAns(k);}
  each('[data-unitp]',function(e){e.textContent=(T?Math.round(A*100/T):0)+'%';});
  var acc=nScored()?Math.round(nRight()*100/nScored())+'%':'—';
  each('[data-acc]',function(e){e.textContent=acc;e.classList.toggle('zero',acc==='—');});
  each('[data-anscount]',function(e){e.textContent=nAll();});
  each('[data-review]',function(e){e.innerHTML='<span class="num">'+(D.words-nRec())+'</span> من <span class="num">'+D.words+'</span>';});
  each('[data-lesson]',function(card){
    var t=0,a=0,all=true;
    for(var id in TOT){t+=TOT[id];a+=nAns(id);if(!isDone(id))all=false;}
    var p=t?Math.round(a*100/t):0;
    var b=card.querySelector('.kbar i'); if(b)b.style.width=p+'%';
    each('[data-lp]',function(e){e.textContent=p+'%';});
    var lb=card.querySelector('[data-lbtn]');
    if(lb)lb.textContent=all?'راجع الدرس':(p?'كمّل الدرس':'ابدأ الدرس');
    card.classList.toggle('done',all);
  });
}

var mb=document.getElementById('morebtn'), mn=document.getElementById('menu');
if(mb&&mn){
  mb.addEventListener('click',function(){mn.classList.add('open');});
  var mx=document.getElementById('menux'); if(mx)mx.addEventListener('click',function(){mn.classList.remove('open');});
  mn.addEventListener('click',function(e){if(e.target===mn)mn.classList.remove('open');});
  document.addEventListener('keydown',function(e){if((e.key==='Escape'||e.keyCode===27)&&mn.classList.contains('open')){mn.classList.remove('open');if(mb)mb.focus();}});
}

var sd=document.getElementById('sdone');
if(sd){
  var sid=sd.getAttribute('data-id');
  if(isDone(sid)){sd.classList.add('off');sd.textContent='القسم خلصان';}
  else{sd.addEventListener('click',function(){
    var left=(TOT[sid]||0)-nAns(sid), tot=TOT[sid]||0;
    if(!left){S.sec[sid]={t:Date.now()};save();location.href='./index.html';return;}
    var c=document.getElementById('sdconfirm');
    if(c){c.parentNode.removeChild(c);return;}
    var box=document.createElement('div');
    box.id='sdconfirm';
    box.setAttribute('style','margin-top:10px;border:1px solid var(--line2);padding:12px;text-align:center');
    var wleft=(left===tot)?('All '+tot+' questions are still unanswered. Finish this section?'):(left+' of '+tot+' questions are still unanswered. Finish this section?');
    box.innerHTML='<div style="font-size:14px;margin-bottom:8px">'+wleft+'</div>'+
      '<div style="display:flex;gap:8px;justify-content:center"><button type="button" class="btn" id="sdyes">Finish this section</button>'+
      '<button type="button" class="btn2" id="sdno">Back</button></div>';
    sd.parentNode.insertBefore(box,sd.nextSibling);
    document.getElementById('sdyes').addEventListener('click',function(){S.sec[sid]={t:Date.now()};save();location.href='./index.html';});
    document.getElementById('sdno').addEventListener('click',function(){box.parentNode.removeChild(box);});
  });}
}

each('.vw',function(r){
  var w=r.getAttribute('data-w'), wd=r.querySelector('.w');
  if(S.v[w]==='recalled')r.classList.add('rec');
  (wd||r).addEventListener('click',function(){
    if(S.v[w]==='recalled'){S.v[w]='';r.classList.remove('rec');}
    else{S.v[w]='recalled';r.classList.add('rec');}
    save();paint();
  });
});

(function(){
  var p=document.querySelector('.player'); if(!p)return;
  var btn=p.querySelector('.pbtn'), rates=p.querySelectorAll('[data-rate]'), au=p.querySelector('audio');
  if(!au)return;
  function lab(){btn.textContent=au.paused?'▶ تشغيل التسجيل':'■ وقف';}
  btn.addEventListener('click',function(){if(au.paused){au.play();}else{au.pause();au.currentTime=0;}});
  au.addEventListener('play',lab);au.addEventListener('pause',lab);au.addEventListener('ended',lab);
  Array.prototype.forEach.call(rates,function(r){
    r.addEventListener('click',function(){
      Array.prototype.forEach.call(rates,function(x){x.classList.remove('on');});
      r.classList.add('on'); au.playbackRate=parseFloat(r.dataset.rate);
    });
  });
})();

function paintQ(q){
  var id=q.getAttribute('data-q'), st=S.q[id], ans=q.getAttribute('data-al');
  var panel=q.querySelector('[data-panel]');
  if(!st){
    panel.style.display='none';
    each('.opt',function(){});
    Array.prototype.forEach.call(q.querySelectorAll('.opt'),function(b){b.classList.remove('chosen','correct','wrong');b.disabled=false;});
    return;
  }
  panel.style.display='block';
  Array.prototype.forEach.call(q.querySelectorAll('.opt'),function(b){
    b.disabled=true; b.classList.remove('chosen','correct','wrong');
    if(b.getAttribute('data-l')===ans)b.classList.add('correct');
    else if(b.getAttribute('data-l')===st.a)b.classList.add('wrong');
    if(b.getAttribute('data-l')===st.a&&st.a!==ans)b.classList.add('chosen');
  });
  var v=q.querySelector('[data-verdict]');
  if(v)v.textContent=st.a===ans?'إجابتك صح':'إجابتك غلط';
  var more=q.querySelector('[data-more]');
  if(more)more.onclick=function(){panel.classList.toggle('open');};
}
each('.q',function(q){
  paintQ(q);
  Array.prototype.forEach.call(q.querySelectorAll('.opt'),function(b){
    b.addEventListener('click',function(){
      if(S.q[q.getAttribute('data-q')])return;
      S.q[q.getAttribute('data-q')]={a:b.getAttribute('data-l'),ok:b.getAttribute('data-l')===q.getAttribute('data-al'),t:Date.now()};
      save();paintQ(q);paint();
    });
  });
});

var fin=document.getElementById('finish');
if(fin){
  var all=true; for(var id in TOT){if(!isDone(id))all=false;}
  if(all){
    var NS=0,R=0,A=0;
    for(var id2 in TOT){NS++;for(var q2 in QSEC){if(QSEC[q2]===id2&&isScored(q2)){A++;if(S.q[q2].ok)R++;}}}
    fin.innerHTML='<div class="donebar"><div class="dl">All 5 sections finished</div>'+
      '<div class="ds">'+NS+(NS===1?' section done':' sections done')+' · lesson accuracy <span class="num">'+(A?Math.round(R*100/A)+'%':'—')+'</span></div>'+
      '<a class="btn" href="../unit1.html">رجوع للوحدة</a></div>';
  }
}
var nb=document.getElementById('nextbtn');
if(nb){
  var T2=0,A2=0,first=null;
  for(var id in TOT){T2+=TOT[id];A2+=nAns(id);if(!first&&!isDone(id))first=id;}
  if(first){nb.setAttribute('href',first+'.html');nb.textContent='ابدأ من أول قسم ناقص';}
  else{nb.setAttribute('href','skills.html');nb.textContent='راجع الدرس من الأول';}
  each('[data-rem]',function(e){e.textContent=(T2-A2);});
  var rl=document.querySelector('.lrem');
  if(rl){
    var ad=true;for(var id3 in TOT){if(!isDone(id3))ad=false;}
    if(ad&&(T2-A2)>0)rl.textContent=((A2===0)?('All '+T2+' questions are unanswered in this lesson'):((T2-A2)+' of '+T2+' questions unanswered in this lesson'));
  }
}
paint();
})();
"""

HEAD = """<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;500;600;700&family=IBM+Plex+Sans+Arabic:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500;700&display=swap" rel="stylesheet">
<style>{css}</style></head><body>
"""


def data_tag():
    return '<script id="pdata" type="application/json">%s</script>' % json.dumps(DATA, ensure_ascii=False)


def finish(title, body):
    return HEAD.format(title=E(title), css=CSS) + body + data_tag() + "<script>" + JS + "</script></body></html>"


def topbar(back, sub, root="./", cur=None, menu="sections"):
    rows = []
    if menu == "sections":
        for i, (sid, nm, en, d) in enumerate(SECTIONS, 1):
            cls = "mrow cur" if sid == cur else "mrow"
            rows.append(f'<a class="{cls}" data-sec="{sid}" href="{sid}.html">'
                        f'<span class="idx">{i:02d}</span><span class="nm">{nm}<span class="ck" data-ck></span></span>'
                        f'<span class="bar"><i></i></span><span class="pv" data-p>0%</span></a>')
        title = "أقسام الدرس"
        foot = f'<div class="mfoot"><a href="{root}index.html">صفحة الدرس</a><a href="{root}../unit{UNIT}.html">الوحدة {UNIT}</a></div>'
    else:
        for i, (nm, en, live) in enumerate(LESSONS, 1):
            if live:
                dn = LESSON_DIRS[i - 1] if i - 1 < len(LESSON_DIRS) else i
                rows.append(f'<a class="mrow" href="{root}l{dn}/"><span class="idx">{i:02d}</span>'
                            f'<span class="nm">{nm}</span><span class="pv">{E(en)}</span></a>')
            else:
                rows.append(f'<a class="mrow" href="#" onclick="return false"><span class="idx">{i:02d}</span>'
                            f'<span class="nm">{nm}</span><span class="pv ar">قريبًا</span></a>')
        title = "دروس الوحدة"
        foot = f'<div class="mfoot"><a href="{root}index.html">اللوحة</a><a href="{root}unit{UNIT}.html">صفحة الوحدة</a></div>'
    sheet = ('<div class="menu" id="menu"><div class="sheet">'
             f'<div class="sh-h"><h3>{title}</h3><button class="x" id="menux" aria-label="إغلاق">✕</button></div>'
             + "".join(rows) + foot +
             '</div></div>')
    return ('<div class="topbar"><div class="tbin">'
            f'<a class="tbtn" href="{back}" aria-label="رجوع">→</a>'
            f'<div class="ttl">{E(sub)}<small>Sparkles English · Term 1</small></div>'
            '<button class="tbtn" id="morebtn" aria-label="القائمة">⋯</button>'
            '</div></div>' + sheet)


LESSONS = [("الدرس 1", "Social Media and Self-Image", True),
           ("الدرس 2", "Exploring Modern Lifestyles", True),
           ("الدرس 3", "Shared Responsibility", True),
           ("الدرس 4", "Living Under Pressure", True)]

_TITLES = os.path.join(os.path.dirname(os.path.abspath(__file__)), "lesson_titles.json")
try:
    UNIT_LESSONS = json.load(open(_TITLES, encoding="utf-8"))
except Exception:
    UNIT_LESSONS = {}


def use_unit(u):
    """Point the lesson menu at this unit's own four lessons (all of them live)."""
    global UNIT, LESSONS, LESSON_DIRS
    UNIT = u
    rows = UNIT_LESSONS.get(str(u)) or []
    if not rows:
        return
    LESSONS = [("الدرس %d" % n, t, True) for n, t in rows]
    LESSON_DIRS = [(u - 1) * 4 + n for n, _ in rows]


# ------------------------------------------------------------------ dashboard
def build_dashboard():
    body = f"""<div class="wrap dwrap">
 <div class="lab">Sparkles · English · Term 1</div>
 <div class="dhead"><h1>إنجليزي · ترم 1</h1>
 <div class="dsub">الوحدة الأولى جاهزة · <span class="num">{TOTAL}</span> سؤال</div></div>
 <div class="acc"><div class="accnum" data-unitp>0%</div>
 <div class="acclab">تقدم الوحدة<br><span class="num" data-anscount>0</span> من <span class="num">{TOTAL}</span> سؤال محلول</div>
 <div class="acc2"><b data-acc>—</b>دقة الإجابات</div></div>
 <div class="kcard" data-lesson="1">
   <div class="kh"><div class="kt">الوحدة 1 · الرفاهية والإعلام</div><div class="kp" data-lp>0%</div></div>
   <div class="ke">Wellbeing and Media</div>
   <div class="kbar"><span class="bar"><i></i></span></div>
   <div class="kmeta"><div><span class="k">دروس</span><span class="v">4</span></div>
     <div><span class="k">دقة الإجابات</span><span class="v" data-acc>—</span></div></div>
   <a class="btn" href="unit1.html">افتح الوحدة</a>
 </div>
 <div class="kcard off"><div class="kh"><div class="kt">باقي وحدات الترم</div><div class="kp">قريبًا</div></div>
   <div class="ka">هتنزل هنا لما تخلص</div></div>
 <div class="dnote">الوحدة الأولى فيها 4 دروس، الدرس الأول جاهز بالكامل. باقي الوحدات هتنزل بعدين.<br>كل الأرقام محفوظة على جهازك بس.</div>
</div>"""
    return finish("لوحة التقدم — إنجليزي ترم 1", body)


# ----------------------------------------------------------------- unit page
def build_unit():
    srows = []
    for i, (sid, nm, en, d) in enumerate(SECTIONS, 1):
        srows.append(f'<div class="srow" data-sec="{sid}"><span class="n">{i:02d}</span>'
                     f'<span class="t">{nm}<span class="ck" data-ck></span></span><span class="bar"><i></i></span>'
                     f'<span class="p" data-p>0%</span></div>')
    card1 = ('<div class="kcard" data-lesson="1">'
             '<div class="kh"><div class="kt">الوحدة 1 · الدرس 1</div><div class="kp" data-lp>0%</div></div>'
             '<div class="ke">Social Media and Self-Image</div>'
             '<div class="kbar"><span class="bar"><i></i></span></div>'
             + "".join(srows) +
             '<div class="kmeta"><div><span class="k">كلمات للمراجعة</span><span class="v" data-review>—</span></div>'
             '<div><span class="k">دقة الإجابات</span><span class="v" data-acc>—</span></div></div>'
             '<a class="btn" data-lbtn href="l1/">ابدأ الدرس</a></div>')
    offs = "".join(f'<div class="kcard off"><div class="kh"><div class="kt">الوحدة 1 · الدرس {n}</div>'
                   f'<div class="kp">قريبًا</div></div><div class="ke">{E(t)}</div></div>'
                   for n, t in [("2", "Exploring Modern Lifestyles"), ("3", "Shared Responsibility"),
                                ("4", "Living Under Pressure")])
    body = f"""{topbar('index.html', 'الوحدة 1 · الرفاهية والإعلام', './', None, 'lessons')}
<div class="wrap dwrap">
 <div class="dhead"><h1>الوحدة 1 · الرفاهية والإعلام</h1>
 <div class="dsub">4 دروس · الدرس الأول فيه <span class="num">{TOTAL}</span> سؤال في 5 أقسام</div></div>
 {card1}
 {offs}
</div>"""
    return finish("الوحدة 1 — الرفاهية والإعلام", body)


# --------------------------------------------------------------- lesson page
def build_lesson():
    rows = []
    for i, (sid, nm, en, d) in enumerate(SECTIONS, 1):
        rows.append(f'<div class="lrow" data-sec="{sid}"><span class="n">{i:02d}</span>'
                    f'<div class="mid"><div class="t">{nm}<small>{TOT[sid]} سؤال</small></div>'
                    f'<div class="brow"><span class="bar"><i></i></span><span class="p" data-p>0%</span></div></div>'
                    f'<a class="go" data-golabel href="{sid}.html">ابدأ</a></div>')
    body = f"""{topbar('../unit1.html', 'الوحدة 1 · الدرس 1', '../', None, 'sections')}
<div class="wrap narrow">
 <div class="lhead">
   <div class="lab"><span class="num">5</span> أقسام · <span class="num">{TOTAL}</span> سؤال</div>
   <h1 class="lh">Social Media and Self-Image</h1>
   <div class="la">وسائل التواصل والصورة الذاتية</div>
 </div>
 {''.join(rows)}
 <div class="lfoot"><a class="bigbtn" id="nextbtn" href="skills.html">ابدأ من أول قسم ناقص</a>
  <div class="lrem" id="remline">فاضل <span class="num" data-rem>{TOTAL}</span> سؤال في الدرس</div></div>
 <div id="finish"></div>
</div>"""
    return finish("الدرس 1 — Social Media and Self-Image", body)


# -------------------------------------------------------------- section page
def build_section(sid, nm, en, desc, idx):
    extra = ""
    if sid == "vocab":
        extra = ('<div class="ins ar2" style="margin:2px 0 10px">دوس على الكلمة لما تحس إنك عرفتها، '
                 'هتتشال من كلمات المراجعة</div>')
    body = f"""{topbar('./index.html', 'الوحدة 1 · الدرس 1', './', sid, 'sections')}
<div class="wrap">
 <div class="shead">
   <div class="lab">الوحدة 1 · الدرس 1 · القسم <span class="num">{idx}</span> من <span class="num">{len(SECTIONS)}</span></div>
   <h1>{nm}</h1>
   <div class="ssub">{desc}</div>
 </div>
 {extra}
 {FR[sid]}
</div>
<div class="secfoot"><div class="sfin" data-sec="{sid}">
 <span class="pct" data-p>0%</span>
 <span class="bar"><i></i></span>
 <button class="sdone" id="sdone" data-id="{sid}">خلصت القسم</button>
</div></div>"""
    return finish(f"{nm} — الدرس 1", body)


REDIRECT = """<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>الدرس 1 — Social Media and Self-Image</title>
<meta http-equiv="refresh" content="0;url=l1/">
<link rel="canonical" href="l1/">
<script>location.replace('l1/'+location.hash);</script>
<style>body{background:#0B0B0B;color:#8C8C8C;font-family:system-ui;margin:0;padding:40px;text-align:center}</style>
</head><body>بيتحول لصفحة الدرس… <a href="l1/" style="color:#ECECEC">افتح الدرس</a></body></html>"""


if __name__ == "__main__":
    os.makedirs(L1, exist_ok=True)
    open(os.path.join(OUT, "index.html"), "w").write(build_dashboard())
    open(os.path.join(OUT, "unit1.html"), "w").write(build_unit())
    open(os.path.join(OUT, "lesson1.html"), "w").write(REDIRECT)
    open(os.path.join(L1, "index.html"), "w").write(build_lesson())
    for i, (sid, nm, en, desc) in enumerate(SECTIONS, 1):
        open(os.path.join(L1, sid + ".html"), "w").write(build_section(sid, nm, en, desc, i))
    print("TOT", TOT, "sum", sum(TOT.values()), "words", len(cards))
    for f in ["index.html", "unit1.html", "lesson1.html"] + ["l1/" + x for x in ["index.html", "skills.html", "grammar.html", "vocab.html", "reading.html", "listening.html"]]:
        print(f, os.path.getsize(os.path.join(OUT, f)))
