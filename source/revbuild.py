# -*- coding: utf-8 -*-
"""Unit pages from the Revision Book and the Exam Questions Book.

Revision test, unit 1: every printed item R1.x with the answer the book prints in
its own answer section. Written-answer items (Essay / JRE) keep a saved answer
box and reveal the book's model answer after the learner writes.
"""
import html as H
import json
import os
import re

import revparse

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")
REV = "/tmp/rev.txt"
E = lambda s: H.escape(str(s), quote=False)


def book_pages(path):
    return open(path, encoding="utf-8", errors="ignore").read().split("\f")


def parse_revision(unit):
    """Items and answers straight from the printed columns (see revparse)."""
    items = revparse.unit_items(unit)
    ans = {}
    for n, text in revparse.unit_answers(unit).items():
        m = re.match(r"([a-d])\.\s*(.*)$", text)
        if m:
            ans[n] = {"l": m.group(1), "t": m.group(2).strip()}
        else:
            ans[n] = {"l": "", "t": text}
    return items, ans


def shell(title, crumb, h1, sub, unit=None):
    """The site's own page frame, taken from a built lesson page."""
    src = open(os.path.join(OUT, "l1", "skills.html"), encoding="utf-8").read()
    head = src[:src.find('<div class="wrap')]
    head = re.sub(r"<title>.*?</title>", "<title>%s</title>" % E(title), head, flags=re.S)
    if unit:
        head = head.replace('href="./index.html" aria-label="Back"',
                            'href="../unit%d.html" aria-label="Back"' % unit, 1)
    head = re.sub(r'<div class="ttl">.*?</div>', '<div class="ttl">%s<small>Sparkles English · Term 1</small></div>' % E(crumb), head, count=1, flags=re.S)
    head = re.sub(r'<div class="menu" id="menu">.*?<div class="mfoot"><a href="\.\./today\.html">', '<div class="menu" id="menu"><div class="sheet"><div class="sh-h"><h3>%s</h3><button class="x" id="menux" aria-label="Close">✕</button></div><div class="mfoot"><a href="../today.html">' % E(crumb), head, count=1, flags=re.S)
    body = ('<div class="wrap">\n <div class="shead">\n   <div class="lab">%s</div>\n   <h1>%s</h1>\n   <div class="ssub">%s</div>\n </div>\n'
            % (E(crumb), E(h1), E(sub)))
    return head, body


def mcq(it, a, unit=1):
    opts = "".join('<button class="opt" data-l="%s"><span class="ltr">%s</span><span>%s</span></button>'
                   % (a1, a1, E(t)) for a1, t in it["opts"])
    ans = a["t"] if a else "No answer is printed in the book"
    return ('<article class="q" data-al="%s" data-id="R%d.%d" id="qR%d.%d">'
            '<p class="stem">%s</p><div class="opts">%s</div>'
            '<div class="ans" data-panel style="display:none"><div class="bar" dir="ltr">'
            '<span><b>%s%s</b></span><span class="verdict"></span></div></div></article>'
            % ((a or {}).get("l", ""), unit, it["n"], unit, it["n"], E(it["stem"]), opts,
               (a["l"] + ". ") if a and a.get("l") else "", E(ans)))


def openq(it, a, unit=1):
    ans = a["t"] if a else "No answer is printed in the book"
    return ('<article class="q qopen" data-kind="open" data-id="R%d.%d" id="qR%d.%d">'
            '<p class="stem">%s</p>'
            '<textarea class="wans" rows="5" placeholder="Write your answer here"></textarea>'
            '<button class="btn-step rev" type="button">Show the book answer</button>'
            '<div class="ans" data-panel style="display:none"><div class="ins">From the book · Revision Answers</div>'
            '<div class="bar" dir="ltr"><span>%s</span><span class="verdict"></span></div>'
            '<div class="self"><span class="ins">Rate yourself</span>'
            '<button class="btn-step" type="button" data-self="ok">I got it right</button>'
            '<button class="btn-step" type="button" data-self="no">I got it wrong</button></div></div></article>'
            % (unit, it["n"], unit, it["n"], E(it["stem"]), E(ans)))


JS = r"""
(function(){
var KEY='eng2.v2';
function load(){try{return JSON.parse(localStorage.getItem(KEY)||'{}')}catch(e){return {}}}
function save(o){try{localStorage.setItem(KEY,JSON.stringify(o))}catch(e){}}
function put(id,v){var c=load();c.q=c.q||{};c.q[id]=v;save(c);}
var box=document.getElementById('rev');
var ids=[].slice.call(box.querySelectorAll('article[data-id]'));
function paint(){
  var c=load().q||{},right=0,mcq=0,mcqDone=0,open=0,openDone=0;
  ids.forEach(function(a){
    var id=a.getAttribute('data-id'),st=c[id]||{};
    if(a.getAttribute('data-kind')==='open'){open++;if(st.ok===0||st.ok===1||(st.w&&st.w.trim()))openDone++;return}
    mcq++;if(st.ok===0||st.ok===1){mcqDone++;if(st.ok)right++;}
  });
  var g=document.getElementById('revgr');
  if(g){
    var parts=[];
    if(mcq)parts.push(right+' / '+mcq+' \u00b7 '+(mcqDone?Math.round(right*100/mcq):0)+'%');
    if(open)parts.push(openDone+' / '+open+' answered');
    g.textContent=parts.join(' \u00b7 ');
  }
  var sd=document.getElementById('revdone'),rated=0;
  ids.forEach(function(a){
    if(a.getAttribute('data-kind')!=='open')return;
    var st=c[a.getAttribute('data-id')]||{};
    if(st.ok===0||st.ok===1)rated++;
  });
  if(sd&&!sd.getAttribute('data-finished'))
    sd.textContent=(mcqDone===mcq&&rated===open)?'Section done':'Finish section';
}
function restore(){
  var c=load().q||{};
  ids.forEach(function(a){
    var id=a.getAttribute('data-id'),st=c[id];if(!st)return;
    var pn=a.querySelector('[data-panel]');if(pn)pn.style.display='block';
    var v=a.querySelector('.verdict');if(v)v.textContent=st.ok?'Your answer is right':'Your answer is wrong';
    if(a.getAttribute('data-kind')==='open'){
      var ta=a.querySelector('.wans');if(ta&&st.w)ta.value=st.w;
      [].forEach.call(a.querySelectorAll('[data-self]'),function(b){
        b.disabled=true;b.classList.toggle('on',(b.getAttribute('data-self')==='ok')===!!st.ok);});
      return;
    }
    var al=a.getAttribute('data-al');
    [].forEach.call(a.querySelectorAll('.opt'),function(b){
      b.disabled=true;
      if(b.getAttribute('data-l')===al)b.classList.add('correct');
      else if(st.a&&b.getAttribute('data-l')===st.a)b.classList.add('wrong');
    });
  });
}
var fin=document.getElementById('revdone');
if(fin)fin.addEventListener('click',function(){
  if(fin.getAttribute('data-finished'))return;
  fin.setAttribute('data-finished','1');
  fin.textContent='Section finished';
  var n=document.getElementById('revfin');
  if(n)n.style.display='block';
});
document.addEventListener('input',function(ev){
  var ta=ev.target;
  if(!ta||!ta.classList||!ta.classList.contains('wans'))return;
  var art=ta.closest?ta.closest('article[data-id]'):null;
  if(!art)return;
  var id=art.getAttribute('data-id');
  var c=load();c.q=c.q||{};
  var st=c.q[id]||{};st.w=ta.value;st.t=st.t||Date.now();c.q[id]=st;
  save(c);paint();
});
ids.forEach(function(a){
  var id=a.getAttribute('data-id'),done=false;
  if(a.getAttribute('data-kind')==='open'){
    var ta=a.querySelector('.wans');
    if(ta)ta.addEventListener('input',function(){
      var c=load();c.q=c.q||{};
      var st=c.q[id]||{};st.w=ta.value;st.t=st.t||Date.now();
      save(c);paint();
    });
    a.querySelector('.rev').addEventListener('click',function(){
      a.querySelector('[data-panel]').style.display='block';});
    [].forEach.call(a.querySelectorAll('[data-self]'),function(b){
      b.addEventListener('click',function(){
        if(done)return;done=true;
        var ok=b.getAttribute('data-self')==='ok';
        var v=a.querySelector('.verdict');if(v)v.textContent=ok?'Your answer is right':'Your answer is wrong';
        [].forEach.call(a.querySelectorAll('[data-self]'),function(x){x.disabled=true;x.classList.toggle('on',x===b)});
        var c=load();c.q=c.q||{};var st=c.q[id]||{};
        st.ok=ok?1:0;st.t=Date.now();c.q[id]=st;save(c);paint();
      });
    });
    return;
  }
  [].forEach.call(a.querySelectorAll('.opt'),function(b){
    b.addEventListener('click',function(){
      if(done)return;done=true;
      var l=b.getAttribute('data-l'),al=a.getAttribute('data-al'),ok=l===al;
      a.querySelector('[data-panel]').style.display='block';
      [].forEach.call(a.querySelectorAll('.opt'),function(x){
        x.disabled=true;
        if(x.getAttribute('data-l')===al)x.classList.add('correct');
        else if(x===b)x.classList.add('wrong');
      });
      var v=a.querySelector('.verdict');if(v)v.textContent=ok?'Your answer is right':'Your answer is wrong';
      put(id,{ok:ok?1:0,t:Date.now(),a:l});paint();
    });
  });
});
restore();paint();
})();
"""


STYLE = ('<style>'
         '.wans{width:100%;box-sizing:border-box;min-height:110px;background:#0F0F0F;color:#EDEDED;'
         'border:1px solid #414141;padding:10px 12px;font:inherit;font-size:15px;line-height:1.55;'
         'resize:vertical;margin:10px 0}'
         '.vtab{margin:6px 0 18px}'
         '.vtab table{width:100%;border-collapse:collapse;font-size:15px;line-height:1.5}'
         '.vtab td{border-top:1px solid #2A2A2A;padding:8px 10px;vertical-align:top}'
         '.vtab td.vt{font-weight:600;width:44%}'
         '#revfin{display:none;margin:14px 0 0}'
         '</style>')


def vocab_table(unit):
    """The book's own KEY VOCABULARY REVISION table, printed on pages 1 to 8."""
    rows = "".join('<tr><td class="vt">%s</td><td>%s</td></tr>' % (E(t), E(d))
                   for t, d in revparse.unit_vocab(unit))
    page = {1: 1, 2: 9, 3: 19, 4: 29, 5: 37}.get(unit, 1)
    return ('<div class="bpart"><div class="block-h"><span class="ins">Revision Book \u00b7 p%d</span>'
            '<span class="ins" dir="ltr">KEY VOCABULARY REVISION</span></div></div>\n'
            '<div class="vtab"><table>%s</table></div>\n' % (page, rows))


def build_revision(unit):
    items, ans = parse_revision(unit)
    head, body = shell("Unit %d revision test \u00b7 Sparkles English" % unit,
                       "Unit %d \u00b7 Revision" % unit, "Revision test",
                       "From the Revision Book \u00b7 every answer is the one the book prints", unit)
    pages = {}
    for it in items:
        pages[it["sec"]] = min(pages.get(it["sec"], 99), it.get("page", 1))
    parts = [body, STYLE,
             '<div class="ins ar2" style="margin:2px 0 10px">%d questions in this test</div>\n' % len(items),
             vocab_table(unit)]
    sec = None
    for it in items:
        if it["sec"] != sec:
            sec = it["sec"]
            if sec:
                parts.append('<div class="bpart"><div class="block-h"><span class="ins">Revision Book \u00b7 p%d</span>'
                             '<span class="ins" dir="ltr">%s</span></div></div>\n' % (pages.get(sec, 1), E(sec)))
        a = ans.get(it["n"])
        parts.append((openq if not it["opts"] else mcq)(it, a, unit))
    parts.append('<div class="sfin"><span class="gr" id="revgr"></span>'
                 '<button class="sdone" id="revdone" type="button">Finish section</button>'
                 '<div id="revfin"><div class="ins">Your answers are saved on this device \u00b7 the book\u2019s '
                 'answers are shown after you answer</div>'
                 '<a class="btn" href="../unit%d.html">Back to unit %d</a></div></div>' % (unit, unit))
    parts.append('</div>\n<script>%s</script>\n</body></html>' % JS)
    page = head + '<div id="rev">' + "\n".join(parts)
    os.makedirs(os.path.join(OUT, "revision"), exist_ok=True)
    open(os.path.join(OUT, "revision", "unit%d.html" % unit), "w", encoding="utf-8").write(page)
    return len(items), sum(1 for i in items if not i["opts"]), sum(1 for i in items if ans.get(i["n"]))


REV_CARD = ('<div class="sec"><h2>Unit 1 \u00b7 Revision and exam practice</h2></div>\n'
            '<div class="card"><div class="kh"><div class="kt">Revision test \u00b7 Unit 1</div>'
            '<div class="kp">65 questions</div></div>'
            '<div class="ka">From the Revision Book \u00b7 every answer is the one the book prints</div>'
            '<a class="btn" href="revision/unit1.html">Open the revision test</a></div>')


def add_cards():
    """Unit 1 is reachable from home in two steps and from the unit page in one."""
    f = os.path.join(OUT, "index.html")
    s = open(f, encoding="utf-8").read()
    if 'href="revision/unit1.html"' not in s:
        anchor = '<div class="ucards" id="ucards"></div>'
        assert anchor in s
        s = s.replace(anchor, anchor + "\n" + REV_CARD, 1)
        open(f, "w", encoding="utf-8").write(s)
    f = os.path.join(OUT, "unit1.html")
    s = open(f, encoding="utf-8").read()
    if 'href="revision/unit1.html"' not in s:
        card = ('<div class="kcard"><div class="kh"><div class="kt">Unit 1 \u00b7 Revision test</div>'
                '<div class="kp">65 questions</div></div>'
                '<div class="ke" dir="ltr">Revision Book \u00b7 Definitions, Words in Context, Synonyms, Antonyms, Essay</div>'
                '<div class="ka">Every answer is the one the book prints \u00b7 written answers keep your text</div>'
                '<a class="btn" href="revision/unit1.html">Open the revision test</a></div>\n')
        i = s.find('<div class="kcard">\n<div class="kh">\n<div class="kt">Unit 1 \u00b7 Summative Test')
        if i < 0:
            i = s.find('Summative Test')
            i = s.rfind('<div class="kcard">', 0, i)
        assert i > 0, "summative card not found"
        s = s[:i] + card + s[i:]
        open(f, "w", encoding="utf-8").write(s)
    return True

if __name__ == "__main__":
    for _u in (1, 2, 3, 4, 5):
        print("revision unit%d: %d items, %d written-answer, %d with a printed answer"
              % ((_u,) + build_revision(_u)))
    print("revision unit1 cards:", add_cards())
