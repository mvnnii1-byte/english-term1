# -*- coding: utf-8 -*-
"""Front page: one dashboard for the five units, same shell as the unit pages."""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build3 as B3
import html as H

E = lambda s: H.escape(str(s), quote=False)
OUT = os.path.join(HERE, "out")
D = "/downloads/"
UNITS = {1: ("", "Living Well in a Complex World", ["unit1-lesson1-0549b998.json", "unit1-lesson2-ca9f982c.json",
                                                        "unit1-lesson3-3f2cee0a.json", "unit1-lesson4-65d868e8.json"]),
         2: ("", "Experiences: Leisure Time", ["unit2-lesson1-cc8f22e9.json", "unit2-lesson2-0cec6865.json",
                                               "unit2-lesson3-aadf5603.json", "unit2-lesson4-82d44ff9.json"]),
         3: ("", "Echoes of the Past", ["unit3-lesson1-d0304186.json", "unit3-lesson2-0b2888dc.json",
                                        "unit3-lesson3-6dcdb07b.json", "unit3-lesson4-7d038405.json"]),
         4: ("", "Consumption and Choice", ["unit4-lesson1-cfbbe7fa.json", "unit4-lesson2-a03558a9.json",
                                            "unit4-lesson3-8c9b2d55.json", "unit4-lesson4-1d44dfeb.json"]),
         5: ("", "Sharing the Planet", ["unit5-lesson1-b3b8ed9d.json", "unit5-lesson2-e9f594b3.json",
                                         "unit5-lesson3-c622cae3.json", "unit5-lesson4-e66b47e7.json"])}
UG = {2: "u2-grammar-df81a9aa.json", 3: "u3-grammar-9975d0ee.json",
      4: "u4-grammar-7e97bc12.json", 5: "u5-grammar-a992703d.json"}
STORY = {1: "story-chapter1-908e8475.json", 2: "story-chapter2-4d4b3e9c.json", 3: "story-chapter3-c844e546.json",
         4: "story-chapter4-bf1c17bb.json", 5: "story-chapter5-a90f89b1.json"}

JS = r"""
(function(){
var KEY='eng2.v2';
var D=JSON.parse(document.getElementById('hdata').textContent);
var S=null;try{S=JSON.parse(localStorage.getItem(KEY)||'{}');}catch(e){S={};}
var q=S.q||{};
var done={},all=0;
for(var k in q){
  var m=/^(\d+)\./.exec(k); if(!m)continue;
  var u=Math.floor((parseInt(m[1],10)-1)/4)+1;
  done[u]=(done[u]||0)+1; all++;
}
var TOT=0;
Array.prototype.forEach.call(document.querySelectorAll('[data-unit]'),function(row){
  var u=parseInt(row.getAttribute('data-unit'),10);
  var total=parseInt(row.getAttribute('data-total'),10);
  var d=Math.min(done[u]||0,total);
  var pct=total?Math.round(d*100/total):0;
  TOT+=total;
  var bar=row.querySelector('.bar i'); if(bar)bar.style.width=pct+'%';
  var p=row.querySelector('[data-p]'); if(p)p.textContent=pct+'%';
  var st=row.querySelector('[data-st]');
  if(st)st.textContent=pct>=100?'خلصتها':(pct>0?'شغالة':'لسه ما بدأتش');
  var n=row.querySelector('[data-done]'); if(n)n.textContent=d;
});
var allDone=0;for(var k2 in q)allDone++;
var big=document.querySelector('[data-acc]'); if(big)big.textContent=allDone;
var biglab=document.querySelector('[data-of]'); if(biglab)biglab.textContent=TOT;
})();
"""


def run():
    cards, q_all = [], 0
    for u in sorted(UNITS):
        ar, en, files = UNITS[u]
        qs = sum(len(json.load(open(D + f))["questions"]) for f in files)
        if u in UG:
            qs += len(json.load(open(D + UG[u]))["questions"])   # the unit grammar exercises are part of the unit
        st = json.load(open(D + STORY[u]))
        q_all += qs
        cards.append(
            f'<div class="kcard" data-unit="{u}" data-total="{qs}">'
            f'<div class="kh"><div class="kt" dir="ltr">Unit {u}</div>'
            f'<div class="kp"><span class="num" data-done>0</span> / {qs} سؤال</div></div>'
            f'<div class="ke" dir="ltr">{E(en)}</div>'
            f'<div class="ka">أربعة دروس</div>'
            f'<div class="srow"><span class="t">التقدم</span><span class="bar"><i></i></span>'
            f'<span class="p" data-p>0%</span><span class="ins" data-st>لسه ما بدأتش</span></div>'
            f'<a class="btn" href="unit{u}.html">افتح الوحدة</a></div>')
    body = f"""<div class="wrap dwrap">
 <div class="dhead"><h1>الوحدات الخمس</h1>
 <div class="dsub">خمس وحدات · <span class="num">{q_all}</span> سؤال · خمسة فصول في منهج الترم · <span class="num" data-story-term>165</span> سؤال</div>
 <div class="dnote">+ خمسة فصول إضافية في نفس الكتاب</div></div>
 <div class="kcard ktot"><div class="kh"><div class="kt">إجمالي اللي حلّيته</div>
 <div class="kp"><span class="num" data-acc>0</span> من <span class="num" data-of>0</span></div></div></div>
 {"".join(cards)}
 <div class="kcard"><div class="kh"><div class="kt">القصة</div><div class="kp"><span class="num" data-story-done>0</span> / <span class="num" data-story-term>165</span> سؤال</div></div><div class="ke" dir="ltr">The Lost World</div><div class="ka">خمسة فصول في منهج الترم · وفي خمسة فصول إضافية <span style="white-space:nowrap">حلّيت <span class="num" data-story-extra>0</span> من <span class="num" data-story-extra-total>163</span></span></div><a class="btn" href="story/index.html">افتح القصة</a></div>
</div>"""
    keep = B3.DATA
    B3.DATA = {"qsec": {}, "tot": {}, "words": 0, "total": q_all}
    try:
        html = B3.finish("الوحدات — Sparkles English Term 1", body)
    finally:
        B3.DATA = keep
    html = html.replace("</body>", '<script type="application/json" id="hdata">{}</script>' + "</body>")
    open(os.path.join(OUT, "index.html"), "w", encoding="utf-8").write(html)
    return q_all


if __name__ == "__main__":
    print("home", run())
