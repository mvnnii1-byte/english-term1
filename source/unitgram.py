# -*- coding: utf-8 -*-
"""Unit grammar exercises: the block printed at the end of each unit."""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build3 as B3, build4 as B4, qfix
from html import escape as E

OUT = os.path.join(HERE, "out")
D = "/downloads/"
FILES = {2: ("u2-grammar-df81a9aa.json", "u2-grammar-options-0a8cdf3f.json"),
         3: ("u3-grammar-9975d0ee.json", "u3-grammar-options-a61783aa.json"),
         4: ("u4-grammar-7e97bc12.json", "u4-grammar-options-2a26c199.json"),
         5: ("u5-grammar-a992703d.json", "u5-grammar-options-2bf45d80.json")}
DIRS = {2: [5, 6, 7, 8], 3: [9, 10, 11, 12], 4: [13, 14, 15, 16], 5: [17, 18, 19, 20]}
LES = {2: ["unit2-lesson1-cc8f22e9.json", "unit2-lesson2-0cec6865.json", "unit2-lesson3-aadf5603.json", "unit2-lesson4-82d44ff9.json"],
       3: ["unit3-lesson1-d0304186.json", "unit3-lesson2-0b2888dc.json", "unit3-lesson3-6dcdb07b.json", "unit3-lesson4-7d038405.json"],
       4: ["unit4-lesson1-cfbbe7fa.json", "unit4-lesson2-a03558a9.json", "unit4-lesson3-8c9b2d55.json", "unit4-lesson4-1d44dfeb.json"],
       5: ["unit5-lesson1-b3b8ed9d.json", "unit5-lesson2-e9f594b3.json", "unit5-lesson3-c622cae3.json", "unit5-lesson4-e66b47e7.json"]}


def build(u):
    gf, of = FILES[u]
    data = json.load(open(D + gf))
    data, nmerge = qfix.merge_into(data, (D + of) if of else None)
    qs = data["questions"]
    secs = data["sections"]
    by = {}
    for q in qs:
        by.setdefault(q.get("section_number"), []).append(q)
    parts, n = [], 0
    for s in secs:
        items = by.get(s["number"], [])
        if not items:
            continue
        rows = []
        for q in items:
            n += 1
            qid = q["id"]
            where = ('%s · ص%s' % (E(s["title"]), E(str(q["page"])))
                     if q.get("page") else E(s["title"]))
            opts = q.get("options") or []
            if isinstance(opts, str):
                opts = json.loads(opts or "[]")
            if opts:
                cor = q.get("answer", "")
                al = ""
                atext = cor
                m = re.match(r"^([a-d])\.\s*(.*)$", cor)
                if m:
                    al, atext = m.group(1), m.group(2)
                else:
                    for o in opts:
                        if o["text"].strip().lower() == cor.strip().lower():
                            al = o["letter"]
                rows.append(B4.mcq_block(qid, q["text"], [(o["letter"], o["text"]) for o in opts],
                                         al, atext, "الإجابة من كتاب الإجابات.", where, "Q%02d" % n,
                                         ours=True))
            else:
                rows.append(B4.open_block(qid, q["text"], q.get("answer", ""), where, "Q%02d" % n))
        parts.append('<div class="qgroup"><div class="qg-h"><span class="ins" dir="ltr">%s</span>'
                     '<span class="ins ar2 num">%d سؤال</span></div>'
                     '<div class="ins" dir="ltr" style="margin:2px 0 8px">%s</div>%s</div>'
                     % (E(s["title"]), len(items), E(s.get("instruction") or ""), "".join(rows)))
    B3.use_unit(u)
    body = f"""{B3.topbar('index.html', f'الوحدة {u} · تمارين جرامر', './', None, 'lessons')}
<div class="wrap">
 <div class="shead">
   <div class="lab">الوحدة <span class="num">{u}</span> · كتاب الأسئلة</div>
   <h1>تمارين جرامر الوحدة</h1>
   <div class="ssub">مطبوعة في آخر الوحدة · <span class="num">{len(secs)}</span> أقسام · <span class="num">{len(qs)}</span> سؤال</div>
 </div>
 {"".join(parts)}
</div>
<div class="secfoot"><div class="sfin" data-sec="ug{u}">
 <span class="pct" data-p>0%</span>
 <span class="bar"><i></i></span>
 <button class="sdone" id="sdone" data-id="ug{u}">خلصت القسم</button>
</div></div>"""
    keep = B3.DATA

    B3.DATA = {"qsec": {q["id"]: "ug%d" % u for q in qs}, "tot": {"ug%d" % u: len(qs)},
               "words": 0, "total": len(qs)}
    try:
        html = B3.finish("تمارين جرامر الوحدة %d" % u, body)
    finally:
        B3.DATA = keep
    html = html.replace("</body>", "<script>" + B4.OPEN_JS + "</script></body>")
    open(os.path.join(OUT, "unit%d-grammar.html" % u), "w", encoding="utf-8").write(html)
    # card on the unit page
    up = os.path.join(OUT, "unit%d.html" % u)
    h = open(up, encoding="utf-8").read()
    if "unit%d-grammar.html" % u not in h:
        card = ('<div class="kcard"><div class="kh"><div class="kt">الوحدة %d · تمارين جرامر</div>'
                '<div class="kp"><span class="num" data-ug-done="%d">0</span> / %d سؤال</div></div>'
                '<div class="ke" dir="ltr">Grammar practice · printed at the end of the unit</div>'
                '<div class="ka">%d أقسام · Practice و Error Correction</div>'
                '<a class="btn" href="unit%d-grammar.html">افتح التمارين</a></div>'
                % (u, u, len(qs), len(secs), u))
        i = h.find('<div class="kcard">')
        h = h[:i] + card + h[i:]
        open(up, "w", encoding="utf-8").write(h)
    return len(qs), nmerge


if __name__ == "__main__":
    for u in [2, 3, 4, 5]:
        print("unit%d grammar" % u, build(u))
