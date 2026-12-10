# -*- coding: utf-8 -*-
"""Label the 67 site-authored practice sentences as ours.

These sentences are our own practice lines, not printed in either book, so each
one says so on the page: "Extra · our practice sentence". Nothing else about the
item changes.  The list comes from the audit (ministry-audit-862f199f.md §6).
"""
import os, re

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")
LBL = "Extra · our practice sentence"
CSS = ".exl{display:block;font-size:11px;color:#8A8A8A;margin-top:3px;direction:ltr;text-align:left}"

ITEMS = {
 "exam/unit2-assessments.html": ["withdraw: _______"],
 "exam/unit2.html": ["withdraw → ………………"],
 "exam/unit3-assessments.html": ["dynasty: _______"],
 "exam/unit3.html": ["encoded → ………………"],
 "exam/unit5-assessments.html": ["trustworthy documented information: _______"],
 "l11/vocab.html": ["............. engagement drives spreading.", "............. statements spread slower."],
 "l12/vocab.html": ["A rare ..............", "............. channels carry news.", "Archaeologists ............. the site."],
 "l13/vocab.html": ["Rice needs ..............", "Rotting food produces ..............", "Waste fell .............."],
 "l14/vocab.html": ["Some adverts ............. feelings.", "Emotional ............. sells brands.", "............. customers return."],
 "l16/vocab.html": ["Timers encourage ..............", "A ............. lasts hours."],
 "l17/vocab.html": ["Ocean ............. harms shellfish.", "Warming threatens ..............", "............. helps farmers cope.",
                    "Drought hurts ..............", "............. cities face flooding.", "Cars ............. to pollution.",
                    "Drought lowers ..............", "............. storms hurt farmers.", "The ............. warms Earth.",
                    "The ............. is shrinking.", "Solar ............. warms Earth.", "............. drought hurts farmers.",
                    "Farmers ............. with drought.", "Forests ............. wildlife.", "............. water kills coral."],
 "l18/vocab.html": ["Experts ............. each option.", "Cut your carbon ..............", "Iceland uses ..............",
                    "............. demand is rising.", "The dam produces ..............", "Grids need new ..............",
                    "............. energy lasts.", "............. progress lowers cost."],
 "l19/vocab.html": ["............. reduces smog.", "Bamboo is ..............", "The ............. plants trees."],
 "l20/vocab.html": ["Her ............. impressed everyone."],
 "l5/vocab.html": ["Games can improve ..............", "Comparison lowers ..............", "............. socializing helps mood.",
                   "Games can teach .............."],
 "l6/vocab.html": ["Creativity lowers the ..............", "The ............. applauded.", "The ............. is beautiful."],
 "l7/vocab.html": ["Runners need great ..............", "He ............. loves football.", "Gyms are ............. popular.",
                   "Sport helps weight ..............", "Doctors ............. regular exercise.", "............. training builds bones.",
                   "Many students ............. training.", "Football is .............."],
 "l8/vocab.html": ["Success comes from .............."],
 "l9/grammar.html": ["She waited ........ sunset."],
 "revision/unit4.html": ["Manage your ............. wisely.", "A ............. slogan sells."],
 "revision/unit5.html": ["Forests ............. wildlife.", "Cut your carbon .............."],
 "unit3-grammar.html": ["She waited ........ sunset."],
}

def pat(t):
    p = re.escape(t)
    p = re.sub(r'(?:\\\.|…){3,}', r'[.…·]{3,}', p)
    p = re.sub(r'\\_+', r'_+', p)
    return re.compile(p)

total = 0
for rel, texts in ITEMS.items():
    p = os.path.join(OUT, rel)
    if not os.path.exists(p):
        print("drilllabel: missing file", rel); continue
    s = open(p, encoding="utf-8").read()
    ins = []          # (index, text)
    pos = 0
    for t in texts:
        m = pat(t).search(s, pos)
        if not m:
            print("drilllabel: NOT FOUND", rel, "|", t); continue
        pos = m.end()
        exstart = s.rfind('<div class="ex">', 0, m.start())
        artstart = s.rfind('<article', 0, m.start())
        if exstart > artstart:
            end = s.find('</div>', m.end())
            if LBL in s[exstart:end]:
                continue
            ins.append((end, '<span class="exl">%s</span>' % LBL))
        else:
            stem = s.rfind('<p class="stem"', artstart, m.start())
            if stem < 0:
                print("drilllabel: no stem", rel, "|", t); continue
            meta = s.find('<div class="meta">', artstart, stem)
            if meta >= 0:
                close = s.find('</div>', meta)
                if LBL in s[meta:close]:
                    continue
                ins.append((close, '<span class="ins">%s</span>' % LBL))
            else:
                ins.append((stem, '<div class="meta"><span class="ins">%s</span></div>' % LBL))
    for idx, txt in sorted(ins, reverse=True):
        s = s[:idx] + txt + s[idx:]
    if ins:
        total += len(ins)
        if '.exl{' not in s:
            s = re.sub(r'(\.ex\{[^}]*\})', r'\1' + CSS, s, count=1)
        open(p, "w", encoding="utf-8").write(s)
print("drilllabel: %d labels added" % total)
