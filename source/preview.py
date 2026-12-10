"""Dashboard-style home preview at out/preview/index.html. Read-only on eng2.v2.
The live home page is not touched."""
import json, os, re
import home as H

OUT = os.path.join(os.getcwd(), 'out')
titles = json.load(open('lesson_titles.json', encoding='utf-8'))
LT = {}
for u, rows in titles.items():
    for n, t in rows:
        LT[(int(u) - 1) * 4 + n] = t
UN = {u: H.UNITS[u][1] for u in H.UNITS}

CSS = r"""
:root{--bg:#0B0B0B;--panel:#141414;--card:#0F0F0F;--line:#2B2B2B;--line2:#414141;--ink:#EDEDED;--muted:#9A9A9A;
--ar:'IBM Plex Sans Arabic',system-ui,sans-serif;--disp:'Space Grotesk','IBM Plex Sans Arabic',system-ui,sans-serif;--mono:'JetBrains Mono',ui-monospace,monospace;--side:224px}
*{box-sizing:border-box}html,body{margin:0;background:var(--bg);color:var(--ink);font-family:var(--disp);-webkit-font-smoothing:antialiased}
a{color:inherit;text-decoration:none}
.num{font-family:var(--mono);font-variant-numeric:tabular-nums;direction:ltr;unicode-bidi:isolate}
.en{font-family:var(--disp);direction:ltr;unicode-bidi:isolate}
.side{display:none}
.main{padding:18px 16px 84px;max-width:1560px;margin:0 auto}
.hello h1{font-size:24px;margin:0 0 4px;font-weight:600}.hello p{margin:0;color:var(--muted);font-size:13px}
.sec{margin:22px 0 10px;display:flex;justify-content:space-between;align-items:baseline}
.sec h2{font-size:15px;margin:0;font-weight:600}.sec a{font-size:12px;color:var(--muted)}
.card{border:1px solid var(--line);background:var(--card);padding:14px}
.ucards{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px}
.uc .t{display:flex;justify-content:space-between;align-items:baseline;font-size:13px;font-weight:600}
.uc .t .s{font-size:11px;color:var(--muted);font-weight:400}
.uc .e{font-family:var(--disp);direction:ltr;text-align:left;font-size:12.5px;color:var(--muted);margin:4px 0 12px;min-height:2.6em;line-height:1.3}
.uc .r{display:flex;justify-content:space-between;font-size:11.5px;color:var(--muted);margin-bottom:6px}
.bar{height:5px;border:1px solid var(--line2);position:relative}.bar i{position:absolute;inset-block:0;inset-inline-start:0;background:var(--ink);width:0}
.grid{display:grid;gap:12px;grid-template-columns:minmax(0,1fr)}
.chart{display:flex;align-items:flex-end;gap:10px;height:150px;padding-top:8px;border-bottom:1px solid var(--line);margin-top:14px}
.chart .c{flex:1;display:flex;flex-direction:column;justify-content:flex-end;align-items:center;height:100%;min-width:0}
.chart .c b{width:min(26px,70%);background:var(--ink);display:block;min-height:2px}
.chart .c.z b{background:var(--line2)}
.chart .c .v{font-size:10px;color:var(--muted);margin-bottom:4px}
.days{display:flex;gap:10px;margin-top:6px}.days span{flex:1;text-align:center;font-size:10.5px;color:var(--muted);font-family:var(--mono)}
.big{font-size:12.5px;color:var(--muted);margin:2px 0 0}
.row{display:flex;align-items:center;gap:12px;padding:12px 0;border-bottom:1px solid var(--line)}
.row:last-child{border-bottom:0;padding-bottom:0}
.row .ic{width:36px;height:36px;border:1px solid var(--line2);display:grid;place-items:center;font-family:var(--mono);font-size:12px;flex:none}
.row .tx{flex:1;min-width:0;text-align:left}.row .tx b{display:block;font-size:13.5px;font-weight:600;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.row .tx small{display:block;font-size:11.5px;color:var(--muted);margin-top:2px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.row .go{font-family:var(--mono);color:var(--muted);flex:none}
.chip{font-family:var(--disp);letter-spacing:0;font-size:11px;padding:3px 9px;border:1px solid var(--ink);flex:none;white-space:nowrap}
.chip.done{background:var(--ink);color:#0B0B0B}.chip.soon{border-style:dashed;border-color:var(--line2);color:var(--muted)}
.cal .m{display:flex;justify-content:space-between;align-items:center;font-size:13px;font-weight:600;margin-bottom:10px}
.cal .g{direction:ltr;display:grid;grid-template-columns:repeat(7,1fr);gap:4px;text-align:center}
.cal .g span{font-family:var(--mono);font-size:11px;height:28px;display:grid;place-items:center;color:var(--muted)}
.cal .g span.h{font-size:10px}
.cal .g span.on{background:var(--ink);color:#0B0B0B;font-weight:700}
.cal .g span.td{border:1px solid var(--ink);color:var(--ink)}
.cal .st{display:flex;justify-content:space-between;margin-top:12px;font-size:12.5px;color:var(--muted)}
.bnav{position:fixed;inset-inline:0;bottom:0;display:grid;grid-template-columns:repeat(5,1fr);background:var(--bg);border-top:1px solid var(--line);z-index:30}
.bnav a{padding:11px 2px 12px;text-align:center;font-size:11.5px;color:var(--muted)}.bnav a.on{color:var(--ink);box-shadow:inset 0 2px 0 var(--ink)}
.note{margin-top:20px;font-size:11.5px;color:var(--muted)}
@media (min-width:640px){.ucards{grid-template-columns:repeat(3,minmax(0,1fr))}}
@media (min-width:1024px){
 body{padding-inline-start:var(--side)}
 .side{display:flex;flex-direction:column;position:fixed;inset-block:0;inset-inline-start:0;width:var(--side);border-inline-end:1px solid var(--line);background:var(--panel);padding:20px 14px;z-index:30}
 .side .lg{font-family:var(--disp);font-weight:700;font-size:18px;margin:0 6px 22px;direction:ltr;text-align:left}
 .side a{display:flex;justify-content:space-between;align-items:center;padding:11px 12px;font-size:14px;color:var(--muted);border:1px solid transparent}
 .side a.on{background:var(--ink);color:#0B0B0B;font-weight:600}.side a:hover:not(.on){border-color:var(--line2);color:var(--ink)}
 .side .sp{flex:1}.side .sub{font-size:11px;color:var(--muted);margin:14px 12px 6px}
 .side .app{border:1px solid var(--line2);padding:12px;font-size:12px;color:var(--muted)}
 .bnav{display:none}#tasks{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));column-gap:36px}#tasks .row:nth-last-child(2){border-bottom:0}.main{padding:26px 28px 40px}
 .ucards{grid-template-columns:repeat(6,minmax(0,1fr))}
 .grid{grid-template-columns:minmax(0,1.15fr) minmax(0,1fr) minmax(0,.85fr);align-items:stretch}
 .hello h1{font-size:30px}
}
@media (min-width:1440px){.main{padding:30px 40px 48px}.row .tx b{font-size:15px}.row .tx small{font-size:12.5px}.hello h1{font-size:34px}.uc .t{font-size:14.5px}}
"""

JS = r"""
(function(){
var UN=%UN%,LT=%LT%;
function ld(){try{return JSON.parse(localStorage.getItem('eng2.v2')||'{}')}catch(e){return{}}}
var S=ld();S.q=S.q||{};S.days=S.days||{};S.redo=S.redo||{};
function iso(d){return d.getFullYear()+'-'+('0'+(d.getMonth()+1)).slice(-2)+'-'+('0'+d.getDate()).slice(-2)}
var now=new Date(),TODAY=iso(now);
function $(s){return document.querySelector(s)}
function nm(n){return '<span class="num">'+n+'</span>'}
function ul(u,l){return 'Unit '+u+' \u00b7 Lesson '+(((l-1)%4)+1)}
fetch('qbank.json').then(function(r){return r.json()}).then(function(b){
 var qs=b.qs,byId={},tot={},done={},lt={},ld2={};
 var st={tot:0,done:0};
 qs.forEach(function(q){byId[q.id]=q;
  /* the unit grammar exercises belong to their unit: they count in its total and its progress */
  var k=q.c?'S':q.u;tot[k]=(tot[k]||0)+1;if(S.q[q.id])done[k]=(done[k]||0)+1;
  if(q.l){lt[q.l]=(lt[q.l]||0)+1;if(S.q[q.id])ld2[q.l]=(ld2[q.l]||0)+1}});
 function state(d,t){return d>=t&&t?'done':(d>0?'prog':'soon')}
 var lab={done:'Done',prog:'In progress',soon:'Upcoming'};
 /* unit cards */
 var h='';
 for(var u=1;u<=5;u++){var t=tot[u]||0,d=Math.min(done[u]||0,t),p=t?Math.round(d*100/t):0;
  h+='<a class="card uc" href="unit'+u+'.html"><div class="t"><span class="en">Unit '+u+'</span><span class="s">'+nm(p+'%')+'</span></div>'+
   '<div class="e">'+UN[u]+'</div><div class="r"><span>'+nm(d+' / '+t)+'</span><span>questions</span></div><div class="bar"><i style="width:'+p+'%"></i></div></a>';}
 var tt=tot.S||0,dd=Math.min(done.S||0,tt),pp=tt?Math.round(dd*100/tt):0;
 h+='<a class="card uc" href="story/index.html"><div class="t"><span>Story</span><span class="s">'+nm(pp+'%')+'</span></div><div class="e">The Lost World</div><div class="r"><span>'+nm(dd+' / '+tt)+'</span><span>questions</span></div><div class="bar"><i style="width:'+pp+'%"></i></div></a>';
 $('#ucards').innerHTML=h;
 /* activity: last 7 days */
 var arr=[],mx=0,sum=0,dn=['Su','Mo','Tu','We','Th','Fr','Sa'];
 for(var i=6;i>=0;i--){var dt=new Date(now.getFullYear(),now.getMonth(),now.getDate()-i);var v=S.days[iso(dt)]||0;arr.push([dn[dt.getDay()],v]);mx=Math.max(mx,v);sum+=v}
 $('#chart').innerHTML=arr.map(function(a){var hh=mx?Math.round(a[1]*100/mx):0;return '<div class="c'+(a[1]?'':' z')+'"><span class="v num">'+(a[1]||'')+'</span><b style="height:'+(a[1]?Math.max(hh,4):0)+'%"></b></div>'}).join('');
 $('#days').innerHTML=arr.map(function(a){return '<span>'+a[0]+'</span>'}).join('');
 $('#wk').innerHTML=sum?('You answered '+nm(sum)+(sum===1?' question':' questions')+' in the last 7 days'):'You have not answered anything in the last 7 days';
 /* schedule */
 var sug=null;for(var l=1;l<=20;l++){if(lt[l]&&(ld2[l]||0)<lt[l]){sug=l;break}}if(!sug)sug=1;
 var rows='<a class="row" href="l'+sug+'/index.html"><span class="ic">L'+sug+'</span><span class="tx"><b class="en">'+(LT[sug]||'')+'</b><small>Today\u2019s lesson \u00b7 '+ul(Math.ceil(sug/4),sug)+'</small></span><span class="go">›</span></a>';
 rows+='<a class="row" href="l'+sug+'/vocab.html"><span class="ic">Aa</span><span class="tx"><b>Words to review</b><small>Vocabulary \u00b7 '+ul(Math.ceil(sug/4),sug)+'</small></span><span class="go">›</span></a>';
 if(S.last&&S.last.p){rows+='<a class="row" href="'+S.last.p+'"><span class="ic">↺</span><span class="tx"><b>Continue where you stopped</b><small class="en">'+(S.last.title||S.last.p)+'</small></span><span class="go">›</span></a>';}
 rows+='<a class="row" href="today.html"><span class="ic">?</span><span class="tx"><b>Question of the day</b><small>One question that changes every day</small></span><span class="go">›</span></a>';
 $('#sched').innerHTML=rows;
 /* calendar */
 var y=now.getFullYear(),m=now.getMonth(),first=new Date(y,m,1).getDay(),nd=new Date(y,m+1,0).getDate();
 var g=['S','M','T','W','T','F','S'].map(function(x){return '<span class="h">'+x+'</span>'}).join('');
 for(var i=0;i<first;i++)g+='<span></span>';
 var cnt=0;for(var d=1;d<=nd;d++){var k=y+'-'+('0'+(m+1)).slice(-2)+'-'+('0'+d).slice(-2);var on=S.days[k]>0;if(on)cnt++;
  g+='<span class="'+(on?'on':(k===TODAY?'td':''))+'">'+d+'</span>'}
 $('#cal').innerHTML=g;
 $('#calm').textContent=now.toLocaleDateString('en-US',{month:'long',year:'numeric'});
 var str=0,dx=new Date();if(!S.days[iso(dx)])dx.setDate(dx.getDate()-1);while(S.days[iso(dx)]){str++;dx.setDate(dx.getDate()-1)}
 $('#calst').innerHTML='<span>Streak: '+(str?nm(str)+(str===1?' day':' days'):'Not started yet')+'</span><span>Study days this month: '+nm(cnt)+'</span>';
 /* tasks */
 var wrong=0,due=0;for(var id in S.q){if(byId[id]&&!(S.q[id].ok===1||S.q[id].ok===true))wrong++}
 for(var id in S.redo){if(byId[id]&&S.redo[id].due<=TODAY)due++}
 var tk='<a class="row" href="mistakes.html"><span class="ic">!</span><span class="tx"><b>Mistakes</b><small>'+(wrong?wrong+(wrong===1?' question you got wrong':' questions you got wrong'):'No mistakes yet')+'</small></span><span class="chip '+(wrong?'':'soon')+'">'+(wrong?'In progress':'Upcoming')+'</span></a>';
 tk+='<a class="row" href="mistakes.html"><span class="ic">R</span><span class="tx"><b>Redo</b><small>'+(due?due+(due===1?' question due today':' questions due today'):'No questions due')+'</small></span><span class="chip '+(due?'':'soon')+'">'+(due?'In progress':'Upcoming')+'</span></a>';
 for(var u=1;u<=5;u++){var s=state(done[u]||0,tot[u]||0);tk+='<a class="row" href="unit'+u+'.html"><span class="ic">U'+u+'</span><span class="tx"><b class="en">'+UN[u]+'</b><small>'+nm(Math.min(done[u]||0,tot[u]||0)+' / '+(tot[u]||0))+' questions</small></span><span class="chip '+s+'">'+lab[s]+'</span></a>';}
 var s2=state(done.S||0,tot.S||0);tk+='<a class="row" href="story/index.html"><span class="ic">S</span><span class="tx"><b>Story</b><small>The Lost World</small></span><span class="chip '+s2+'">'+lab[s2]+'</span></a>';
 $('#tasks').innerHTML=tk;
 $('#hs').textContent=str?('Streak: '+str+(str===1?' day':' days')):'Start with today\u2019s question';
});
})();
"""

NAV = [('Home', 'index.html', True), ('Today', 'today.html', False), ('Mistakes', 'mistakes.html', False),
       ('Quiz me', 'quiz.html', False), ('Story', 'story/index.html', False)]


def page():
    side = ''.join('<a href="%s"%s><span>%s</span></a>' % (h, ' class="on"' if on else '', t) for t, h, on in NAV)
    units = ''.join('<a href="unit%d.html"><span class="en">Unit %d</span></a>' % (u, u) for u in sorted(UN))
    bn = ''.join('<a href="%s"%s>%s</a>' % (h, ' class="on"' if on else '', t) for t, h, on in NAV)
    js = JS.replace('%UN%', json.dumps(UN, ensure_ascii=False)).replace('%LT%', json.dumps(LT, ensure_ascii=False))
    return f"""<!doctype html><html lang="en" dir="ltr"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>Home — Sparkles English</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;500;600;700&family=IBM+Plex+Sans+Arabic:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500;700&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body>
<aside class="side"><div class="lg">Sparkles English</div>{side}<div class="sub">Units</div>{units}<div class="sp"></div><div class="app">Sparkles English · Term 1</div></aside>
<main class="main">
<div class="hello"><h1>Welcome back</h1><p id="hs">Sparkles · English · Term 1</p></div>
<div class="sec"><h2>Units and story</h2></div>
<div class="ucards" id="ucards"></div>
<div class="sec"><h2>Your study</h2></div>
<div class="grid">
 <div class="card"><div class="sec" style="margin:0"><h2>This week</h2></div><div class="big" id="wk"></div><div class="chart" id="chart"></div><div class="days" id="days"></div></div>
 <div class="card"><div class="sec" style="margin:0 0 4px"><h2>Today\u2019s plan</h2></div><div id="sched"></div></div>
 <div class="card cal"><div class="m"><span>Streak calendar</span><span class="en" id="calm"></span></div><div class="g" id="cal"></div><div class="st" id="calst"></div></div>
</div>
<div class="sec"><h2>Tasks</h2></div>
<div class="card" id="tasks"></div>
<div class="note">All numbers come from your answers saved on this device.</div>
</main>
<nav class="bnav">{bn}</nav>
<script>{js}</script></body></html>"""


def run():
    import shutil; shutil.rmtree(os.path.join(OUT, 'preview'), ignore_errors=True)
    open(os.path.join(OUT, 'index.html'), 'w', encoding='utf-8').write(page())
    print('preview written')


if __name__ == '__main__':
    run()
