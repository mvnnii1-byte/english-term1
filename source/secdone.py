# -*- coding: utf-8 -*-
"""Finish section: a section the learner marks finished counts as done (check mark, Done, full bar).
Answer counters and percentages still come from real answers only."""
import glob, os
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
A = "function isDone(id){return pct(id)===100;}"
B = "function isDone(id){return pct(id)===100||!!(S.sec&&S.sec[id]);}"
C1 = "var b=el.querySelector('.bar i'); if(b)b.style.width=p+'%';"
D1 = "var b=el.querySelector('.bar i'); if(b)b.style.width=(d?100:p)+'%';"
C2 = "var v=el.querySelector('[data-p]'); if(v)v.textContent=p+'%';"
D2 = "var v=el.querySelector('[data-p]'); if(v)v.textContent=(d&&p<100)?'Done':p+'%';"
n = 0
for f in glob.glob(OUT + "/**/*.html", recursive=True):
    s = open(f, encoding="utf-8").read()
    if A not in s:
        continue
    for a, b in ((A, B), (C1, D1), (C2, D2)):
        assert a in s or a is not A, (f, a)
        s = s.replace(a, b)
    open(f, "w", encoding="utf-8").write(s); n += 1
print("secdone: patched", n, "pages")
