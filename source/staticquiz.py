"""Activate vocabulary quizzes on list-first pages that have no lesson script."""
import re
from pathlib import Path

OUT = Path(__file__).resolve().parent / 'out'
SCRIPT = r'''<script id="staticquiz">(function(){
'use strict';
const key='eng2.v2', footer=document.querySelector('.sfin[data-sec]');
const cards=[...document.querySelectorAll('article[data-q]')], multi=cards.filter(a=>a.matches('article[data-al]')&&a.querySelector('.opt'));
const read=()=>{try{return JSON.parse(localStorage.getItem(key)||'{}')}catch(e){return {}}};
function paint(){
  const q=read().q||{}, done=cards.filter(a=>q[a.dataset.q]).length,
        correct=multi.filter(a=>q[a.dataset.q]&&q[a.dataset.q].ok).length;
  if(!footer)return;
  const msg=footer.querySelector('[data-gr]'), p=footer.querySelector('[data-p]'), bar=footer.querySelector('.bar i');
  const pct=Math.round(done*100/cards.length)||0;
  if(msg)msg.textContent=done+' / '+cards.length+' answered'+(multi.length?' · '+Math.round(correct*100/multi.length)+'% scored':'');
  if(p)p.textContent=pct+'%';
  if(bar)bar.style.width=pct+'%';
}
function show(card,answer){
  const panel=card.querySelector('[data-panel]'); if(panel)panel.style.display=answer?'block':'none';
  const right=card.dataset.al;
  card.querySelectorAll('.opt').forEach(b=>{
    b.disabled=!!answer;
    b.classList.toggle('correct',!!answer&&b.dataset.l===right);
    b.classList.toggle('wrong',!!answer&&b.dataset.l===answer.a&&!answer.ok);
  });
  const verdict=card.querySelector('.verdict');if(verdict)verdict.textContent=answer?(answer.ok?'Your answer is right':'Your answer is wrong'):'';
}
cards.filter(card=>card.dataset.kind==='open').forEach(card=>{
  const reveal=card.querySelector('.rev'),panel=card.querySelector('[data-panel]');
  if(reveal&&panel)reveal.addEventListener('click',()=>{panel.style.display='block';});
});
multi.forEach(card=>{
  const id=card.dataset.q; show(card,(read().q||{})[id]);
  card.addEventListener('click',e=>{
    const more=e.target.closest('button[data-more]');
    if(more){const panel=card.querySelector('[data-panel]');if(panel)panel.classList.toggle('open');return;}
    const b=e.target.closest('.opt');if(!b)return;
    const data=read();data.q=data.q||{}; if(data.q[id])return;
    data.q[id]={a:b.dataset.l,ok:b.dataset.l===card.dataset.al,t:Date.now()};
    localStorage.setItem(key,JSON.stringify(data));show(card,data.q[id]);paint();
  });
});
const finish=footer&&footer.querySelector('.sdone');if(finish)finish.textContent='Finish section';if(finish)finish.addEventListener('click',()=>{
  const data=read(),q=data.q||{}, left=cards.filter(a=>!q[a.dataset.q]).length;
  if(left&&!window.confirm(left+' of '+cards.length+' questions are still unanswered. Finish this section?'))return;
  const m=/\/l(\d+)\//.exec(location.pathname);if(m){data.sec=data.sec||{};data.sec['l'+m[1]+':'+footer.dataset.sec]={t:Date.now()};localStorage.setItem(key,JSON.stringify(data));}
  location.href='./index.html';
});
window.__paint=paint;window.addEventListener('storage',paint);paint();
})();</script>'''


def main():
    for p in sorted(OUT.glob('l[0-9]*/vocab.html')):
        s=p.read_text()
        if 'id="pdata"' in s or not re.search(r'<article\b[^>]*\bdata-al="',s) or 'id="staticquiz"' in s:continue
        p.write_text(s.replace('</body>',SCRIPT+'</body>',1))
        print('staticquiz: enabled choice answers and scoring on',p.parent.name)


if __name__=='__main__':main()
