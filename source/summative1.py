# -*- coding: utf-8 -*-
"""Unit 1 · Unit summative: the eight sections printed at the end of unit 1.

Questions come from the Questions Book (section 1.5.1 - 1.5.8), answers from the
Guide Answer Book, both extracted by id. Wording is the book's own; the only
addition is the answer bar, which says where the answer comes from.
"""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build3 as B3, build4 as B4
from html import escape as E

OUT = os.path.join(HERE, "out")
DATA = os.path.join(HERE, "summative1.json")



def _split_opts(opts):
    """The Questions Book prints four options on one line; the extractor kept them
    in one string. Split on the printed b./c./d. marks so every option is its own
    button."""
    if not opts:
        return opts
    joined = opts[0][1].strip() + " " + " ".join("%s. %s" % (l, t.strip()) for l, t in opts[1:])
    marks = [(m.start(), m.group(1)) for m in re.finditer(r'(?<![A-Za-z0-9])([b-d])\.\s', joined)]
    if not marks:
        return opts
    out = [(opts[0][0], joined[:marks[0][0]].strip())]
    for i, (pos, lab) in enumerate(marks):
        end = marks[i + 1][0] if i + 1 < len(marks) else len(joined)
        out.append((lab, joined[pos + 2:end].strip()))
    if len(out) != 4:
        return opts
    return out

def build():
    d = json.load(open(DATA, encoding="utf-8"))
    secs, items = d["sections"], d["items"]
    by = {}
    for q in items:
        by.setdefault(q["section"], []).append(q)
    parts, n = [], 0
    for s in secs:
        rows = []
        for q in by.get(s["id"], []):
            n += 1
            where = E("%s · Questions Book" % s["title"])
            if q["options"]:
                cor = re.sub(r"\s*SPARKLES.*$", "", str(q["answer"])).strip()
                cor = re.sub(r"\s+\d{1,3}$", "", cor).strip() if cor else cor
                m = re.match(r"^([a-d])\.\s*(.*)$", cor)
                al, atext = (m.group(1), m.group(2)) if m else ("", cor)
                rows.append(B4.mcq_block(q["id"], q["stem"], [(o[0], o[1]) for o in _split_opts(q["options"])],
                                         al, atext, "Answer from the Guide Answer Book.", where, "Q%02d" % n))
            else:
                _ans = re.sub(r"\s*SPARKLES.*$", "", str(q["answer"])).strip()
                _ans = re.sub(r"\s+\d{1,3}$", "", _ans).strip()
                rows.append(B4.open_block(q["id"], q["stem"], _ans, where, "Q%02d" % n))
        parts.append('<div class="qgroup"><div class="qg-h"><span class="ins" dir="ltr">%s</span>'
                     '<span class="ins ar2 num">%s</span></div>'
                     '<div class="qg-intro" dir="ltr">%s</div>%s</div>'
                     % (E(re.sub(r"\s*\([^)]*[\u0600-\u06FF][^)]*\)", "", s["title"])), ("%d question" if len(by.get(s["id"], []))==1 else "%d questions") % len(by.get(s["id"], [])), E(s["intro"]), "".join(rows)))
    B3.use_unit(1)
    body = f"""{B3.topbar('unit1.html', 'Unit 1 · Summative Test', './', None, 'lessons')}
<div class="wrap">
 <div class="shead">
   <div class="lab">Unit <span class="num">1</span> · Questions Book</div>
   <h1>Unit 1 Summative Test</h1>
   <div class="ssub">Printed at the end of the unit · <span class="num">{len(secs)}</span> sections · <span class="num">{len(items)}</span> questions</div>
 </div>
 {"".join(parts)}
</div>
<div class="secfoot"><div class="sfin" data-sec="sum1">
 <span class="pct" data-p>0%</span>
 <span class="bar"><i></i></span>
 <button class="sdone" id="sdone" data-id="sum1">Finish section</button>
</div></div>"""
    keep = B3.DATA
    B3.DATA = {"qsec": {q["id"]: "sum1" for q in items}, "tot": {"sum1": len(items)},
               "words": 0, "total": len(items)}
    try:
        html = B3.finish("Unit 1 Summative Test", body)
    finally:
        B3.DATA = keep
    html = html.replace("</body>", "<script>" + B4.OPEN_JS + "</script></body>")
    open(os.path.join(OUT, "unit1-summative.html"), "w", encoding="utf-8").write(html)

    up = os.path.join(OUT, "unit1.html")
    h = open(up, encoding="utf-8").read()
    if "unit1-summative.html" not in h:
        card = ('<div class="kcard"><div class="kh"><div class="kt">Unit 1 · Summative Test</div>'
                '<div class="kp"><span class="num" data-ug-done="1">0</span> / %d questions</div></div>'
                '<div class="ke" dir="ltr">Unit summative · printed at the end of the unit</div>'
                '<div class="ka">%d sections · Mixed questions, word forms, synonyms, reading, writing</div>'
                '<a class="btn" href="unit1-summative.html">Open the test</a></div>'
                % (len(items), len(secs)))
        i = h.find('<div class="kcard">')
        h = h[:i] + card + h[i:]
        open(up, "w", encoding="utf-8").write(h)
    return len(items)


if __name__ == "__main__":
    print("unit1 summative", build(), "questions")
