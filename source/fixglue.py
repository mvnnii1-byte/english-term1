# -*- coding: utf-8 -*-
"""Repair the rows where a page's column gap was a single space, so the
antonyms came out glued to the synonyms. The antonym column's x position is
measured on the same page from the rows that did split, then the glued line is
cut there."""
import json, re, statistics, subprocess

PDF = "/downloads/Sparkles_Explanation_Book_Term1-1e60837b.pdf"
T = json.load(open("/downloads/english/page/wftables.json"))
SYN_PAGE = {n: T[str(n)]["syn_page"] for n in range(1, 21)}

def segs(line):
    return [(m.start(), m.group().strip()) for m in re.finditer(r'\S(?:.*?\S)?(?=\s{2,}|$)', line)]

fixed = 0
for n in range(1, 21):
    rows = T[str(n)]["syn"]
    broken = [r for r in rows if not r[2].strip()]
    if not broken:
        continue
    text = subprocess.run(["pdftotext", "-layout", "-f", str(SYN_PAGE[n] + 2), "-l", str(SYN_PAGE[n] + 3),
                           PDF, "-"], capture_output=True, text=True).stdout
    lines = [l for l in text.split("\n") if l.strip()]
    good = [s for l in lines for s in [segs(l)] if len(s) == 3 and s[0][0] < 6]
    if not good:
        continue
    ax = statistics.median([s[2][0] for s in good])
    for r in broken:
        for l in lines:
            if l.lstrip().startswith(r[0] + " ") or l.lstrip().startswith(r[0] + "\t"):
                cut = int(ax) - 3
                syn = l[len(r[0]):cut].strip()
                ant = l[cut:].strip()
                if syn and ant and len(syn) > len(ant) * 0.4:
                    r[1], r[2] = syn, ant
                    fixed += 1
                break
json.dump(T, open("/downloads/english/page/wftables.json", "w"), ensure_ascii=False, indent=1)
left = [(n, r) for n in range(1, 21) for r in T[str(n)]["syn"] if not r[2].strip()]
print("fixglue: repaired", fixed, "rows; still empty:", len(left))
for x in left[:6]:
    print("  ", x)
