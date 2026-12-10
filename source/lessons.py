# -*- coding: utf-8 -*-
"""Write the 20 lesson titles the menus need: {unit: [[n, title], ...]}."""
import glob
import json
import os

D = "/downloads/"
out = {}
for f in glob.glob(D + "unit*-lesson*-*.json"):
    b = os.path.basename(f)
    try:
        u = int(b.split("-")[0].replace("unit", ""))
        n = int(b.split("-")[1].replace("lesson", ""))
        t = json.load(open(f, encoding="utf-8"))["lesson"]["title"]
    except Exception:
        continue
    out.setdefault(u, {})[n] = t
res = {u: [[n, out[u][n]] for n in sorted(out[u])] for u in sorted(out)}
here = os.path.dirname(os.path.abspath(__file__))
json.dump(res, open(os.path.join(here, "lesson_titles.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
print("lessons: %d units, %d lessons" % (len(res), sum(len(v) for v in res.values())))
