/* Sparkles English — progress layer: today, continue, streak, mistakes, redo, quiz, question of the day */
(function(){
'use strict';
var KEY='eng2.v2';
function load(){try{return JSON.parse(localStorage.getItem(KEY)||'{}')}catch(e){return {}}}
var S=load();
S.q=S.q||{};S.v=S.v||{};S.days=S.days||{};S.redo=S.redo||{};
var _set=Storage.prototype.setItem,busy=false;
function save(){var c=load();var dd=c.days||{};for(var dk in S.days)dd[dk]=Math.max(dd[dk]||0,S.days[dk]);c.days=dd;c.redo=S.redo;if(S.last)c.last=S.last;busy=true;try{_set.call(localStorage,KEY,JSON.stringify(c))}catch(e){}busy=false}
/* English counted nouns */
var NOUN={q:['question','questions'],d:['day','days'],p:['page','pages'],w:['word','words']};
function cnt(n,k){var t=NOUN[k];return n+' '+(n===1?t[0]:t[1]);}
function nh(n,k){var t=NOUN[k];return '<span class="num">'+n+'</span> '+(n===1?t[0]:t[1]);}
function iso(d){return d.getFullYear()+'-'+('0'+(d.getMonth()+1)).slice(-2)+'-'+('0'+d.getDate()).slice(-2)}
function parseIso(s){var p=s.split('-');return new Date(+p[0],+p[1]-1,+p[2])}
function addDays(s,n){var d=parseIso(s);d.setDate(d.getDate()+n);return iso(d)}
var TODAY=iso(new Date());
var sc=document.currentScript||document.querySelector('script[src$="app.js"]');
/* eng2.v2 merge: every inline script on a page writes the whole key from its own
   snapshot, so the last writer used to wipe the others' answers. One writer now
   merges into what is already stored (read-modify-write). */
var mergeEng=null;
(function(){
  var K='eng2.v2', rawSet=localStorage.setItem;
  function m(a,b){
    var o={},k,i;
    for(k in a) o[k]=a[k];
    for(k in b){
      if(k==='q'||k==='redo'||k==='v'){
        o[k]=o[k]||{};
        for(i in b[k]){var x=o[k][i],y=b[k][i];
          if(x===undefined){o[k][i]=y;continue;}
          var tx=(x&&x.t)||0, ty=(y&&y.t)||0;
          if(ty>=tx) o[k][i]=y;
        }
      } else if(k==='days'){
        o[k]=o[k]||{};
        for(i in b[k]) o[k][i]=Math.max(o[k][i]||0,b[k][i]);
      } else if(k==='last'){
        var la=o[k]||{}, lb=b[k]||{};
        o[k]=((lb.t||0)>=(la.t||0))?lb:la;
      } else o[k]=b[k];
    }
    return o;
  }
  mergeEng=function(v){
    try{
      var cur=JSON.parse(rawGet()||'{}'), inc=JSON.parse(v);
      var mg=m(cur,inc), iq=inc.q||{};
      /* ids already counted for the day live in their own key, so a repeated write never counts twice */
      var SK='eng2.seen', seen;
      try{seen=JSON.parse(localStorage.getItem(SK)||'null')}catch(e){seen=null}
      if(!seen){seen={};for(var cid in (cur.q||{}))seen[cid]=1;}
      mg.days=mg.days||{};mg.redo=mg.redo||{};
      var added=false;
      for(var nid in iq){
        if(seen[nid])continue;
        seen[nid]=1;added=true;
        var td=iso(new Date());
        mg.days[td]=(mg.days[td]||0)+1;
        if(iq[nid]&&iq[nid].ok)mg.redo[nid]={st:3,done:1,due:'9999-12-31'};
        else mg.redo[nid]={st:0,due:addDays(td,1)};
      }
      _set.call(localStorage,SK,JSON.stringify(seen));
      return JSON.stringify(mg);
    }catch(e){return v}
  };
  function rawGet(){return localStorage.getItem(K);}
})();
var BASE=sc?sc.src.replace(/app\.js.*$/,''):'';
function qt(h){var open=true;return String(h).split(/(<[^>]+>)/).map(function(x,i){if(i%2)return x;return x.replace(/&quot;|"/g,function(){var r=open?'\u201c':'\u201d';open=!open;return r})}).join('')}
function cut(t,n){t=String(t).replace(/\s+/g,' ').trim();if(t.length<=n)return t;var c=t.slice(0,n),i=c.lastIndexOf(' ');return (i>n*0.6?c.slice(0,i):c).replace(/[\s,;:.\-]+$/,'')+'\u2026'}
function optText(q,a){var o=(q.o||[]);for(var i=0;i<o.length;i++){if(o[i][0]===a)return o[i][1]}return a}
function esc(s){return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;')}
function fill(sel,v){Array.prototype.forEach.call(document.querySelectorAll(sel),function(e){e.textContent=v})}

/* --- catch every answer the page scripts write (same storage key) --- */
Storage.prototype.setItem=function(k,v){
  if(k===KEY&&!busy&&mergeEng)v=mergeEng(v);
  return _set.call(this,k,v);
};
function mark(id,st,nosave){
  S.days[TODAY]=(S.days[TODAY]||0)+1;
  if(st&&st.ok){S.redo[id]={st:3,done:1,due:'9999-12-31'};}
  else{S.redo[id]={st:0,due:addDays(TODAY,1)};}
  if(!nosave)save();
}
/* quiz / question-of-the-day: record the answer in the same store, one writer.
   A question counts for the day once, ever (eng2.seen holds the ids already
   counted), so re-answering a reloaded card never adds a second count. */
var SEEN='eng2.seen';
function countSeen(id){
  var seen;
  try{seen=JSON.parse(localStorage.getItem(SEEN)||'null')}catch(e){seen=null}
  if(!seen){seen={};for(var cid in S.q)seen[cid]=1;}
  if(seen[id])return false;
  seen[id]=1;
  try{_set.call(localStorage,SEEN,JSON.stringify(seen))}catch(e){}
  return true;
}
function recQ(a,ok){
  var id=a&&a.getAttribute?a.getAttribute('data-id'):null;
  if(!id)return;
  var b=a.querySelector('.opt.wrong')||a.querySelector('.opt.correct');
  var c=load();c.q=c.q||{};
  var first=!c.q[id]&&countSeen(id);
  c.q[id]={ok:ok?1:0,t:Date.now(),a:b?b.getAttribute('data-l'):''};
  c.redo=c.redo||{};
  if(ok)c.redo[id]={st:3,done:1,due:'9999-12-31'};else c.redo[id]={st:0,due:addDays(TODAY,1)};
  c.days=c.days||S.days||{};
  if(first)c.days[TODAY]=(c.days[TODAY]||0)+1;
  S.days=c.days;
  busy=true;try{_set.call(localStorage,KEY,JSON.stringify(c))}catch(e){}busy=false;
  S.q[id]=c.q[id];S.redo=c.redo;
}
function streak(){
  var n=0,d=new Date();
  if(!S.days[iso(d)])d.setDate(d.getDate()-1);
  while(S.days[iso(d)]){n++;d.setDate(d.getDate()-1)}
  return n;
}

/* --- a link that names one question scrolls to it and marks it --- */
(function(){
  var m=/^#q(.+)$/.exec(location.hash||'');
  if(!m)return;
  var el=document.getElementById('q'+m[1]);
  if(!el)return;
  el.classList.add('qhl');
  setTimeout(function(){try{el.scrollIntoView({block:'center'})}catch(e){try{el.scrollIntoView()}catch(e2){}}},150);
})();

/* --- remember the last content page opened (lesson pages, story chapters and
   the unit grammar exercises), with a title that names the lesson --- */
var SECN={vocab:'Vocabulary',grammar:'Grammar',reading:'Reading',skills:'Skills',listening:'Listening'};
(function(){
  var pth=location.pathname,last=null;
  var mm=/\/l(\d+)\/(\w+)\.html$/.exec(pth);
  if(mm&&SECN[mm[2]])last={p:pth.replace(/^.*\/(l\d+\/)/,'$1'),l:+mm[1],s:mm[2],title:'Lesson '+mm[1]+' \u00b7 '+SECN[mm[2]]};
  var ms=/\/story\/ch(\d+)\.html$/.exec(pth);
  if(ms)last={p:pth.replace(/^.*\/(story\/)/,'$1'),c:+ms[1],title:'Story chapter '+ms[1]};
  var mu=/\/unit(\d+)-grammar\.html$/.exec(pth);
  if(mu)last={p:pth.replace(/^.*\/(unit\d+-grammar\.html)$/,'$1'),u:+mu[1],title:'Unit '+mu[1]+' \u00b7 Grammar practice'};
  if(last){last.t=Date.now();S.last=last;save();}
})();

var bankP=null,HEADS=[];
function bank(cb){
  if(bankP){cb(bankP);return;}
  fetch(BASE+'qbank.json').then(function(r){return r.json()}).then(function(b){bankP=b;HEADS=b.heads||[];cb(b)})
    .catch(function(){cb({qs:[],words:{}})});
}
var SECEN={'سكيلز':'Skills','جرامر':'Grammar','فوكاب':'Vocabulary','ريدينج':'Reading','ليسننج':'Listening','القصة':'Story'};
function lab(q){
  if(q.s==='القصة')return 'Story \u00b7 Chapter '+q.c;
  if(q.ug)return 'Unit '+q.u+' \u00b7 Grammar practice';
  return 'Unit '+q.u+' \u00b7 Lesson '+(((q.l-1)%4)+1)+' \u00b7 '+(SECEN[q.s]||q.s);
}
window.ENG={lab:lab,S:S,save:save,bank:bank,streak:streak,today:TODAY,addDays:addDays,fill:fill,iso:iso};

function blankNo(q){var m=/Blank\s*\((\d+)\)/.exec(String(q.stem).replace(/<[^>]+>/g,''));return m?m[1]:null}
function ctxSent(q){
  var n=blankNo(q);if(!n||!q.ctx)return null;
  var src=q.ctx.replace(/\((\d+)\)\s*(?:\.{3,}|_+)/g,'($1) \u0001');
  var ss=src.split(/(?<=[.!?])\s+/),k='('+n+')';
  for(var i=0;i<ss.length;i++){if(ss[i].indexOf(k)>-1)return ss[i].replace(/\u0001/g,'.............');}
  return null;
}
function blankLine(q){
  var n=blankNo(q),sen=ctxSent(q);if(!sen)return null;
  var t=sen.replace(/\((\d+)\)\s*(?:\.{3,}|_+)/g,function(x,d){return d===n?'('+d+') \u2026\u2026':'\u2026\u2026'});
  return cut('Blank ('+n+'): '+t,150);
}
function mark(sen,n){
  return esc(sen).replace(/\((\d+)\)\s*(?:\.{3,}|_+)/g,function(x,d){return d===n?'<b>('+d+') ______</b>':'('+d+') ______'})
    .replace(/\((\d+)\)/g,function(x,d){return d===n?'<b>('+d+')</b>':'('+d+')'});
}
function ctxBox(q){
  var n=blankNo(q),sen=ctxSent(q);if(!sen)return '';
  return '<div class="ctxbox"><div class="cx1">'+qt(mark(sen,n))+'</div>'+
    '<details class="cx2"><summary>Full passage</summary><div>'+qt(mark(q.ctx,n))+'</div></details></div>';
}
/* two questions on one page can share a stem and differ only by their group
   heading (Synonyms / Antonyms). The bank flags those, so the card shows the
   heading the book prints above the question. */
function qblk(q){
  return (q.amb&&q.h!=null&&HEADS[q.h])?'<div class="ins" dir="ltr">'+esc(HEADS[q.h])+'</div>':'';
}
function ocard(q){
  return '<article class="q qopen" data-id="'+esc(q.id)+'" data-kind="open">'+qblk(q)+'<p class="stem">'+qt(q.stem)+'</p>'+
    '<button class="btn-step rev" type="button">Show the book answer</button>'+
    '<div class="ans" data-panel style="display:none"><div class="bar" dir="ltr"><span>'+esc(q.ans)+'</span><span class="verdict"></span></div>'+
    '<div class="self"><span class="ins">Rate yourself</span><button class="btn-step" type="button" data-self="ok">I got it right</button>'+
    '<button class="btn-step" type="button" data-self="no">I got it wrong</button></div></div></article>';
}
function qcard(q,opts){
  if(q.k==='open')return ocard(q);
  opts=opts||{};
  var o=(q.o||[]).map(function(p){
    return '<button class="opt" data-l="'+p[0]+'"><span class="ltr">'+p[0]+'</span><span>'+qt(esc(p[1]))+'</span></button>';
  }).join('');
  return '<article class="q" data-al="'+q.al+'" data-id="'+esc(q.id)+'">'+qblk(q)+ctxBox(q)+'<p class="stem">'+qt(q.stem)+'</p>'+
    '<div class="opts">'+o+'</div>'+
    '<div class="ans" data-panel style="display:none"><div class="bar" dir="ltr"><span><b>'+esc(q.ans)+'</b></span>'+
    '<span class="verdict"></span></div></div></article>';
}
function wireOpen(box,cb){
  Array.prototype.forEach.call(box.querySelectorAll('article.qopen'),function(a){
    var rev=a.querySelector('.rev'),pn=a.querySelector('[data-panel]'),done=false;
    rev.addEventListener('click',function(){pn.style.display='block';});
    Array.prototype.forEach.call(a.querySelectorAll('[data-self]'),function(b){
      b.addEventListener('click',function(){
        if(done)return;done=true;
        var ok=b.getAttribute('data-self')==='ok';
        var v=a.querySelector('.verdict');if(v)v.textContent=ok?'Your answer is right':'Your answer is wrong';
        Array.prototype.forEach.call(a.querySelectorAll('[data-self]'),function(x){x.disabled=true;x.classList.toggle('on',x===b)});
        if(cb)cb(a,ok);
        try{if(window.__paint)window.__paint()}catch(e){}
      });
    });
  });
}
function wire(box,cb){
  wireOpen(box,cb);
  Array.prototype.forEach.call(box.querySelectorAll('article.q'),function(a){
    var al=a.getAttribute('data-al'),done=false;
    Array.prototype.forEach.call(a.querySelectorAll('.opt'),function(b){
      b.addEventListener('click',function(){
        if(done)return;done=true;
        var l=b.getAttribute('data-l'),ok=l===al;
        a.querySelector('[data-panel]').style.display='block';
        Array.prototype.forEach.call(a.querySelectorAll('.opt'),function(x){
          x.disabled=true;
          if(x.getAttribute('data-l')===al)x.classList.add('correct');
          else if(x===b)x.classList.add('wrong');
        });
        var v=a.querySelector('.verdict');if(v)v.textContent=ok?'Your answer is right':'Your answer is wrong';
        if(cb)cb(a,ok);
        try{if(window.__paint)window.__paint()}catch(e){}
      });
    });
  });
}


/* a card whose question is already answered comes back answered, not blank:
   mergeEng counts a question once (its own seen list), so a reloaded page that
   let the same question be answered again used to add a second day count */
function restore(box){
  var n=0,ok=0;
  Array.prototype.forEach.call(box.querySelectorAll('article.q[data-id]'),function(a){
    var id=a.getAttribute('data-id'),st=S.q[id];if(!st)return;
    n++;if(st.ok)ok++;
    var pn=a.querySelector('[data-panel]');if(pn)pn.style.display='block';
    var v=a.querySelector('.verdict');if(v)v.textContent=st.ok?'Your answer is right':'Your answer is wrong';
    var al=a.getAttribute('data-al');
    if(a.getAttribute('data-kind')==='open'||!al){
      Array.prototype.forEach.call(a.querySelectorAll('[data-self]'),function(x){
        x.disabled=true;x.classList.toggle('on',(x.getAttribute('data-self')==='ok')===!!st.ok);});
      return;
    }
    Array.prototype.forEach.call(a.querySelectorAll('.opt'),function(x){
      x.disabled=true;
      if(x.getAttribute('data-l')===al)x.classList.add('correct');
      else if(st.a&&x.getAttribute('data-l')===st.a)x.classList.add('wrong');
    });
  });
  return {n:n,ok:ok};
}

/* --- tap to hear: fixed audio files, one voice --- */
(function(){
  var st=document.createElement('style');
  st.textContent='.spk{font:inherit;font-size:10px;line-height:1;width:26px;height:26px;margin-inline-start:8px;vertical-align:middle;background:transparent;color:#EDEDED;border:1px solid #414141;border-radius:50%;cursor:pointer;padding:0}.spk.on{background:#EDEDED;color:#0A0A0A}.spk:active{background:#EDEDED;color:#0A0A0A}'+
    '.sn{cursor:pointer;text-decoration:underline dotted #414141;text-underline-offset:3px}'+
    '.sn.on{background:#EDEDED;color:#0A0A0A;text-decoration:none}';
  document.head.appendChild(st);
  var cur=null,btn=null;
  document.addEventListener('click',function(e){
    var b=e.target.closest&&e.target.closest('.spk[data-au],.sn[data-au]');if(!b)return;
    e.stopPropagation();
    if(cur){cur.pause();if(btn)btn.classList.remove('on');var same=btn===b;cur=null;btn=null;if(same)return;}
    var a=new Audio(BASE+'audio/'+b.getAttribute('data-au')+'.mp3');cur=a;btn=b;b.classList.add('on');
    function end(){b.classList.remove('on');if(cur===a){cur=null;btn=null;}}
    a.addEventListener('ended',end);a.addEventListener('error',end);
    a.play().catch(end);
  },true);
})();
var page=document.body.getAttribute('data-page')||'';
fill('[data-streak]',streak());

/* ---------------------------------------------------------------- home */
if(page==='home'){
  bank(function(b){
    var byId={},tot={},words=0;
    b.qs.forEach(function(q){byId[q.id]=q;if(q.u&&q.s!=='\u0627\u0644\u0642\u0635\u0629')tot[q.u]=(tot[q.u]||0)+1});
    for(var l in (b.words||{}))words+=(b.words[l]||[]).length;
    var cnt={},answered=0;
    for(var id in S.q){var q=byId[id];if(!q)continue;if(q.u&&q.s!=='\u0627\u0644\u0642\u0635\u0629')cnt[q.u]=(cnt[q.u]||0)+1;answered++;}
    Array.prototype.forEach.call(document.querySelectorAll('[data-unit]'),function(row){
      var u=+row.getAttribute('data-unit'),t=tot[u]||0,d=Math.min(cnt[u]||0,t),p=t?Math.round(d*100/t):0;
      var bar=row.querySelector('.bar i');if(bar)bar.style.width=p+'%';
      var pe=row.querySelector('[data-p]');if(pe)pe.textContent=p+'%';
      var dn=row.querySelector('[data-done]');if(dn)dn.textContent=d;
      var st=row.querySelector('[data-st]');if(st)st.textContent=p>=100?'Done':(p>0?'In progress':'Upcoming');
    });
    fill('[data-acc]',answered);fill('[data-of]',b.qs.length);
    var rec=0;for(var w in S.v){if(S.v[w]==='recalled')rec++;}
    fill('[data-words-left]',words-rec);fill('[data-words-all]',words);
  });
}

/* --------------------------------------------------------------- today */
if(page==='today'){
  bank(function(b){
    var byId={},byL={};
    b.qs.forEach(function(q){byId[q.id]=q;if(q.l)(byL[q.l]=byL[q.l]||[]).push(q)});
    var ans={};for(var id in S.q){var q=byId[id];if(q&&q.l)ans[q.l]=(ans[q.l]||0)+1;}
    var ls=Object.keys(byL).map(Number).sort(function(x,y){return x-y});
    var sug=null;
    for(var i=0;i<ls.length;i++){var l=ls[i];if((ans[l]||0)<byL[l].length){sug=l;break;}}
    if(!sug)sug=ls[0];
    var u=Math.ceil(sug/4),lft=(byL[sug]||[]).length-(ans[sug]||0);
    var el=document.getElementById('lesson');
    if(el){
      el.innerHTML='<div class="kh"><div class="kt">Today\u2019s lesson</div><div class="kp">Unit '+u+'</div></div>'+
        '<div class="ke">Unit '+u+' \u00b7 Lesson '+(((sug-1)%4)+1)+'</div><div class="ka">'+nh(lft,'q')+' left in this lesson</div>'+
        '<a class="btn" href="l'+sug+'/index.html">Open lesson</a>';
    }
    var wl=(b.words||{})[sug]||[],left=wl.filter(function(w){return S.v[w]!=='recalled'});
    var wEl=document.getElementById('words');
    if(wEl){
      wEl.innerHTML='<div class="kh"><div class="kt">Words to review</div><div class="kp"><span class="num">'+left.length+'</span> of <span class="num">'+wl.length+'</span></div></div>'+
        '<div class="ka">'+((left.slice(0,6).join(' · '))||'All the lesson words are reviewed')+'</div>'+
        '<a class="btn" href="l'+sug+'/vocab.html">Review the words</a>';
    }
    var last=document.getElementById('last');
    if(last){
      if(S.last&&S.last.p){
        var t=(S.last.title||'Last page'),d=new Date(S.last.t||0);
        last.innerHTML='<div class="kh"><div class="kt">Continue where you stopped</div><div class="kp">'+d.toLocaleDateString('en-US',{month:'short',day:'numeric'})+'</div></div>'+
          '<div class="ke" dir="ltr">'+esc(t)+'</div><a class="btn" href="'+S.last.p+'">Back to the same page</a>';
      }else{
        last.innerHTML='<div class="kh"><div class="kt">Continue where you stopped</div></div><div class="ka">You have not opened any page yet</div>';
      }
    }
    var h=0;for(var k=0;k<TODAY.length;k++)h=(h*31+TODAY.charCodeAt(k))>>>0;
    var mc=b.qs.filter(function(x){return x.k!=='open'&&x.s!=='القصة'});var q=mc.length?mc[h%mc.length]:null;
    var box=document.getElementById('qotd');
    if(box&&q){
      box.innerHTML='<div class="kh"><div class="kt">Question of the day</div><div class="kp">'+lab(q)+'</div></div>'+
        '<div id="qotdbox">'+qcard(q)+'</div>'+
        '<a class="btn ghost" href="'+q.p+'">Open the question in the lesson</a>';
      wire(box,function(a,ok){recQ(a,ok);});
      restore(box);
    }
    var st=document.getElementById('streakcard');
    if(st)st.innerHTML='<div class="kh"><div class="kt">Study streak</div><div class="kp">'+(streak()?nh(streak(),'d'):'Not started yet')+'</div></div>'+
      '<div class="ka">'+(S.days[TODAY]?'You answered '+cnt(S.days[TODAY],'q')+' today \u00b7 come back tomorrow to keep the streak going':(streak()?'You have not answered today \u00b7 answer a question to keep the streak alive':'Your first question today starts the streak'))+'</div>';
  });
}

/* ------------------------------------------------------------ mistakes */
if(page==='mistakes'){
  bank(function(b){
    var byId={};b.qs.forEach(function(q){byId[q.id]=q});
    var rows=[],due=[];
    for(var id in S.q){
      var q=byId[id];if(!q)continue;
      if(!S.q[id].ok)rows.push({q:q,a:S.q[id].a});
    }
    for(var rid in S.redo){
      var r=S.redo[rid],rq=byId[rid];
      if(rq&&!r.done&&r.due<=TODAY)due.push(rq);
    }
    rows.sort(function(x,y){return (x.q.u||9)-(y.q.u||9)||(x.q.l||99)-(y.q.l||99)});
    var list=document.getElementById('list');
    if(list){
      if(!rows.length){list.innerHTML='<div class="kcard"><div class="ka">No mistakes saved yet.</div></div>';}
      else{
        list.innerHTML=rows.map(function(r,ri){
          var lb=lab(r.q);
          return '<a class="lrow" href="'+r.q.p+'#q'+r.q.id+'"><span class="n">'+(ri+1)+'</span><div class="mid">'+
            '<div class="t">'+qt(esc(blankLine(r.q)||cut(r.q.stem.replace(/<[^>]+>/g,'').replace(/&nbsp;/g,' '),90)))+'<small>'+((r.q.amb&&r.q.h!=null&&HEADS[r.q.h])?esc(HEADS[r.q.h])+' \u00b7 ':'')+lb+'</small></div>'+
            '<div class="brow"><span class="ins">'+(r.a==='self'?'You rated it wrong \u00b7 book answer: ':'Your answer: '+qt(esc(optText(r.q,r.a)))+' \u00b7 Correct: ')+qt(esc(r.q.ans))+'</span></div></div>'+
            '<span class="go">Open</span></a>';
        }).join('');
      }
    }
    var rb=document.getElementById('redo');
    if(rb){
      if(!due.length){rb.innerHTML='<div class="kcard"><div class="ka">No questions are due for review today.</div></div>';}
      else{
        rb.innerHTML='<div class="kcard"><div class="kh"><div class="kt">Review what is due</div>'+
          '<div class="kp">'+nh(due.length,'q')+'</div></div>'+
          '<div class="ka">Get it right three times and the question leaves the list.</div></div>'+
          due.slice(0,10).map(qcard).join('');
        /* the redo card starts open: a stored answer from before is not this attempt */
        wire(rb,function(a,ok){
          var id=a.getAttribute('data-id'),r=S.redo[id];
          if(!r)return;
          if(ok){
            r.st=(r.st||0)+1;
            if(r.st>=3){S.redo[id]={st:3,done:1,due:'9999-12-31'};}else{r.due=addDays(TODAY,r.st===1?3:7);}
            /* answered right: the question stops being a mistake everywhere (list, home count, lesson page) */
            var co=a.querySelector('.opt.correct');
            S.q[id]={a:(co?co.getAttribute('data-l'):'')||a.getAttribute('data-al')||'',ok:1,t:Date.now()};
          }
          else{r.st=0;r.due=addDays(TODAY,1);}
          /* save() only carries days/redo, so write the answer itself too */
          if(ok){
            var c2=load();c2.q=c2.q||{};c2.q[id]=S.q[id];c2.redo=S.redo;
            try{localStorage.setItem(KEY,JSON.stringify(c2))}catch(e){}
          } else { save(); }
          if(ok){
            var lrs=document.querySelectorAll('#list .lrow');
            for(var li=0;li<lrs.length;li++){
              if((lrs[li].getAttribute('href')||'').indexOf('#q'+id)>-1){lrs[li].parentNode.removeChild(lrs[li]);break;}
            }
          }
          var t=document.getElementById('redomsg');
          if(t){
            var gone=ok&&S.redo[id]&&S.redo[id].done;
            t.textContent=gone?'Done \u00b7 leaves the list':(ok?'Done \u00b7 postponed to next time':'Needs review again tomorrow');
          }
        });
      }
    }
  });
}

/* ---------------------------------------------------------------- quiz */
if(page==='quiz'){
  bank(function(b){
    var all=b.qs.filter(function(x){return x.k!=='open'&&x.s!=='القصة'});
    var fresh=all.filter(function(x){return !S.q[x.id]});
    var review=fresh.length===0;
    var pool=review?all:fresh;
    var want=Math.min(10,pool.length);
    var pick=[],used={};
    while(pick.length<want&&pool.length&&Object.keys(used).length<pool.length){
      var i=Math.floor(Math.random()*pool.length);
      if(used[i])continue;used[i]=1;pick.push(pool[i]);
    }
    var box=document.getElementById('quiz');
    if(!box)return;
    var sub=document.querySelector('.dhead .dsub');
    if(sub){
      if(review)sub.textContent='Review quiz \u00b7 questions you have answered before';
      else if(pick.length<10)sub.textContent=pick.length+' questions available \u00b7 only unanswered questions count';
      else sub.textContent='10 questions you have not answered yet. Only those count toward your score.';
    }
    var right=0,answeredN=0;
    box.innerHTML=pick.map(qcard).join('');
    var r0=review?{n:0,ok:0}:restore(box);right=r0.ok;answeredN=r0.n;
    function scoreline(){
      var sc=document.getElementById('score');
      if(sc)sc.innerHTML='<span class="num">'+right+'</span> right out of <span class="num">'+answeredN+'</span>'+
        (answeredN===pick.length?' \u00b7 Score <span class="num">'+Math.round(right*100/pick.length)+'%</span>':'');
      if(answeredN===pick.length){
        var fin=document.getElementById('finishbox');
        if(fin)fin.innerHTML='<div class="kcard"><div class="kh"><div class="kt">Quiz finished</div>'+
          '<div class="kp"><span class="num">'+Math.round(right*100/pick.length)+'%</span></div></div>'+
          '<div class="ka">'+right+' right out of '+pick.length+'</div>'+
          '<a class="btn" href="quiz.html">Take another quiz</a></div>';
      }
    }
    scoreline();
    wire(box,function(a,ok){
      recQ(a,ok);
      answeredN++;if(ok)right++;
      scoreline();
    });
  });
}
})();

/* story progress: per chapter, per group, and the overall count, on the
   chapter pages, the story index and the home card */
(function(){
  if(!document.querySelector('[data-story-done],[data-story-all],[data-ch-done]'))return;
  window.ENG.bank(function(b){
    var q={};try{q=(JSON.parse(localStorage.getItem('eng2.v2')||'{}').q)||{}}catch(e){}
    var t=0,ta=0,x=0,xa=0,ch={};
    (b.qs||[]).forEach(function(i){
      if(i.s!=='\u0627\u0644\u0642\u0635\u0629')return;
      if(i.term){t++;if(q[i.id])ta++;}else{x++;if(q[i.id])xa++;}
      if(i.c){ch[i.c]=ch[i.c]||[0,0];ch[i.c][1]++;if(q[i.id])ch[i.c][0]++;}
    });
    var n;
    if(n=document.querySelector('[data-story-done]'))n.textContent=ta;
    if(n=document.querySelector('[data-story-term]'))n.textContent=t;
    if(n=document.querySelector('[data-story-extra]'))n.textContent=xa;
    if(n=document.querySelector('[data-story-extra-total]'))n.textContent=x;
    if(n=document.querySelector('[data-story-all]'))n.textContent=ta+xa;
    if(n=document.querySelector('[data-story-all-total]'))n.textContent=t+x;
    Array.prototype.forEach.call(document.querySelectorAll('[data-ch-done]'),function(e){
      var c=+e.getAttribute('data-ch-done');
      if(ch[c])e.textContent=ch[c][0];
    });
  });
})();

/* the unit grammar exercises: their own progress, on the unit page card */
(function(){
  var els=document.querySelectorAll('[data-ug-done]');
  if(!els.length)return;
  window.ENG.bank(function(b){
    var q={};try{q=(JSON.parse(localStorage.getItem('eng2.v2')||'{}').q)||{}}catch(e){}
    var n={};
    (b.qs||[]).forEach(function(i){if(i.ug&&q[i.id])n[i.u]=(n[i.u]||0)+1;});
    Array.prototype.forEach.call(els,function(e){
      e.textContent=n[+e.getAttribute('data-ug-done')]||0;
    });
  });
})();

/* review 4: the section grade (right / total · %) and the section-done label, kept live */
(function(){
  var KEY='eng2.v2';
  function load(){try{return JSON.parse(localStorage.getItem(KEY)||'{}')}catch(e){return {}}}
  var pd=document.getElementById('pdata'), D=null;
  if(pd){try{D=JSON.parse(pd.textContent)}catch(e){}}
  if(!D||!D.qsec)return;
  var fin=document.querySelector('.sfin[data-sec]'); if(!fin)return;
  var sid=fin.getAttribute('data-sec'), tot=(D.tot&&D.tot[sid])||0;
  function paint(){
    var S=load(), q=S.q||{}, right=0, ans=0, scored=0, k, written=D.written||{};
    for(k in D.qsec){
      if(D.qsec[k]!==sid) continue;
      if(q[k])ans++;
      if(written[k]||(q[k]&&q[k].open))continue;
      scored++;
      if(q[k]&&q[k].ok)right++;
    }
    var p=scored?Math.round(right*100/scored):0;
    var g=fin.querySelector('[data-gr]');
    if(g) g.textContent=ans+' / '+tot+' answered'+(scored?' \u00b7 '+p+'% scored':'');
    var b=fin.querySelector('.sdone');
    if(b&&tot&&ans>=tot){ b.textContent='Section done'; b.classList.add('off'); }
  }
  try{var prior=window.__paint;window.__paint=function(){if(prior)prior();paint();};}catch(e){}

  paint();
  document.addEventListener('click',function(){setTimeout(paint,60);},true);
  window.addEventListener('storage',paint);
  window.addEventListener('focus',paint);
})();

/* review 4: the summative result screen - score, percentage, per-section breakdown,
   and a way back to the questions that went wrong */
(function(){
  var box=document.getElementById('sumresult'); if(!box)return;
  var KEY='eng2.v2';
  function load(){try{return JSON.parse(localStorage.getItem(KEY)||'{}')}catch(e){return {}}}
  function text(el){return (el?el.textContent:'').replace(/\s+/g,' ').trim();}
  /* a written answer (Essay / JRE / drawing) is not a choice the learner can get wrong,
     so it is left out of the score: the percentage is over the questions that are marked */
  function rows(){
    var S=load(), q=S.q||{}, out=[], tot=0, right=0, openAll=0, firstWrong=null;
    Array.prototype.forEach.call(document.querySelectorAll('.qgroup'),function(g){
      if(g.parentNode&&g.parentNode.closest&&g.parentNode.closest('.qgroup'))return;
      var hd=g.querySelector('.qg-h');
      var t=text((hd&&hd.querySelector('.ins[dir="ltr"]'))||hd), ids=[], a=0, r=0, op=0;
      Array.prototype.forEach.call(g.querySelectorAll('article[data-q]'),function(qq){
        var id=qq.getAttribute('data-q'); ids.push(id);
        if(qq.getAttribute('data-kind')==='open'||!qq.querySelector('.opt')){op++;return;}
        if(q[id]){a++; if(q[id].ok)r++; else if(!firstWrong)firstWrong=id;}
      });
      if(!ids.length)return;
      out.push({t:t,n:ids.length-op,open:op,a:a,r:r});
      tot+=ids.length-op; right+=r; openAll+=op;
    });
    return {secs:out,tot:tot,right:right,open:openAll,wrong:tot-right,firstWrong:firstWrong};
  }
  function render(force){
    var d=rows(), answered=0;
    d.secs.forEach(function(s){answered+=s.a;});
    if(!force && answered<d.tot){box.classList.remove('on');return;}
    var pct=d.tot?Math.round(d.right*100/d.tot):0;
    var h='<div class="srt">Your result</div>';
    h+='<div class="score"><span class="num">'+d.right+'</span> / '+d.tot+'</div>';
    h+='<div class="pc">'+pct+'% correct \u00b7 '+d.wrong+' wrong'+
      (d.open?' \u00b7 '+d.open+' written answers not scored':'')+'</div><table><tbody>';
    d.secs.forEach(function(s){
      var p=s.n?Math.round(s.r*100/s.n):0;
      var cell=s.n?(s.r+' / '+s.n+' \u00b7 '+p+'%'+(s.open?' \u00b7 '+s.open+' open':''))
                    :('all written \u00b7 '+s.open+' open');
      h+='<tr><td>'+s.t+'</td><td class="n">'+cell+'</td></tr>';
    });
    h+='</tbody></table><div class="acts">';
    if(d.firstWrong) h+='<a class="btn" href="#q'+d.firstWrong+'">Review my mistakes</a>';
    h+='<button class="btn2" type="button" id="sumagain">Show the result again</button></div>';
    box.innerHTML=h; box.classList.add('on');
    var again=document.getElementById('sumagain');
    if(again)again.addEventListener('click',function(){render(true);box.scrollIntoView({block:'start'});});
  }
  var bar=document.createElement('div');
  bar.className='nextbar';
  bar.innerHTML='<button class="bigbtn" type="button" id="sumshow">Show my result</button>';
  box.parentNode.insertBefore(bar,box);
  document.getElementById('sumshow').addEventListener('click',function(){render(true);box.scrollIntoView({block:'start'});});
  document.addEventListener('click',function(){setTimeout(function(){render(box.classList.contains('on'));},80);},true);
  window.addEventListener('storage',function(){render(false);});
  render(false);
})();

/* review 4 (ز): "Start over" in the ... menu, and the mistakes made today on the Mistakes page */
(function(){
  var KEY='eng2.v2';
  function iso(d){return d.getFullYear()+'-'+('0'+(d.getMonth()+1)).slice(-2)+'-'+('0'+d.getDate()).slice(-2)}
  function load(){try{return JSON.parse(localStorage.getItem(KEY)||'{}')}catch(e){return {}}}
  function cut(t,n){t=String(t||'').replace(/\s+/g,' ').trim();return t.length>n?t.slice(0,n).replace(/[\s,;:.\-]+$/,'')+'\u2026':t}
  var BASE=(function(){var e=document.currentScript||document.querySelector('script[src*="app.js"]');return e?e.src.replace(/app\.js.*$/,''):'';})();

  function mkRow(){
    var row=document.createElement('div');
    row.className='mfoot';
    row.innerHTML='<button type="button" class="startover">Start over</button>';
    return row;
  }
  var sheet=document.querySelector('#menu .sheet');
  if(!sheet){
    var host=document.querySelector('.wrap')||document.body;
    var solo=mkRow();
    solo.setAttribute('style','margin:26px 0 34px;text-align:center');
    host.appendChild(solo);
    sheet=solo;
  }
  if(sheet){
    var row=sheet.classList.contains('mfoot')?sheet:mkRow();
    if(!row.parentNode)sheet.appendChild(row);
    var st=document.createElement('style');
    st.textContent='.startover{font:inherit;font-size:13px;background:transparent;border:0;color:#8A8A8A;padding:6px 0;cursor:pointer;text-decoration:underline;text-underline-offset:3px}'+
      '#soask{margin:10px 0 0;padding:12px;border:1px solid #414141;font-size:13px;line-height:1.5}'+
      '#soask .sorow{display:flex;gap:8px;margin-top:10px;flex-wrap:wrap}';
    document.head.appendChild(st);
    row.querySelector('.startover').addEventListener('click',function(){
      if(document.getElementById('soask'))return;
      var ask=document.createElement('div');
      ask.id='soask';
      ask.innerHTML='<div>Start over deletes every answer and all your progress on this device. It cannot be undone.</div>'+
        '<div class="sorow"><button type="button" class="btn" id="soyes">Delete my progress</button>'+
        '<button type="button" class="btn2" id="sono">Cancel</button></div>';
      row.parentNode.insertBefore(ask,row.nextSibling);
      document.getElementById('sono').addEventListener('click',function(){ask.parentNode.removeChild(ask);});
      document.getElementById('soyes').addEventListener('click',function(){
        var kill=[],i,k;
        for(i=0;i<localStorage.length;i++){k=localStorage.key(i);if(k&&k.indexOf('eng2.')===0)kill.push(k);}
        for(i=0;i<kill.length;i++){try{localStorage.removeItem(kill[i])}catch(e){}}
        location.href=BASE+'index.html';
      });
    });
  }

  var list=document.getElementById('list');
  if(!list||(document.body.getAttribute('data-page')||'')!=='mistakes')return;
  var today=iso(new Date());
  var box=document.createElement('div');
  box.id='todaym';
  list.parentNode.insertBefore(box,list);
  function draw(){
    var S=load(), q=S.q||{}, ids=[], id;
    for(id in q){ if(q[id].ok===false && !q[id].open && iso(new Date(q[id].t||0))===today) ids.push(id); }
    if(!ids.length){ box.innerHTML=''; return; }
    ids.sort(function(a,b){return (q[b].t||0)-(q[a].t||0)});
    window.ENG.bank(function(b){
      var by={}; (b.qs||[]).forEach(function(x){by[x.id]=x});
      var rows=ids.map(function(id,i){
        var x=by[id]||{};
        return '<a class="lrow" href="'+(x.p||'#')+'#q'+id+'"><span class="n">'+(i+1)+'</span><div class="mid">'+
          '<div class="t">'+(x.p?window.ENG.lab(x):'Question')+'<small>'+cut((x.stem||'').replace(/<[^>]+>/g,''),90)+'</small></div></div>'+
          '<span class="go">Review</span></a>';
      }).join('');
      box.innerHTML='<div class="kcard"><div class="kh"><div class="kt">Mistakes from today</div>'+
        '<div class="kp"><span class="num">'+ids.length+'</span></div></div>'+
        '<div class="ka">Everything you answered wrong today. Open one to try it again.</div>'+rows+'</div>';
    });
  }
  draw();
  document.addEventListener('click',function(){setTimeout(draw,150);},true);
})();

/* touch targets: the word-audio buttons are 44px on phones */
(function(){
  var st=document.createElement('style');
  st.textContent='@media(max-width:600px){.spk,.hit .spk{width:44px;height:44px;font-size:14px;margin-inline-start:6px;vertical-align:middle}}';
  document.head.appendChild(st);
})();
