# -*- coding: utf-8 -*-
"""Read the two tables every lesson of the Explanation Book prints:
"5. Synonyms and antonyms" (Word | Synonyms | Antonyms) and
"7. Word families" (Base word | Noun | Adjective | Adverb).
Printed page = pdf page - 2. A row starts at the left margin; every other line
continues the row above in the column its x position belongs to.
"""
import json, re, subprocess

PDF = "/downloads/Sparkles_Explanation_Book_Term1-1e60837b.pdf"
SYN = {1: 14, 2: 44, 3: 72, 4: 91, 5: 120, 6: 136, 7: 154, 8: 170, 9: 196, 10: 214,
       11: 230, 12: 246, 13: 265, 14: 283, 15: 301, 16: 317, 17: 342, 18: 359, 19: 374, 20: 389}
WF = {1: 18, 2: 47, 3: 75, 4: 95, 5: 121, 6: 138, 7: 156, 8: 172, 9: 198, 10: 216,
      11: 233, 12: 248, 13: 267, 14: 285, 15: 303, 16: 318, 17: 344, 18: 361, 19: 376, 20: 391}
END = re.compile(r'(S PA R K L E S|^\s*\d\.\s+[A-Z]|Quick check|JRE QUESTION|^[A-Z]\.\s)')

def page(p):
    r = subprocess.run(["pdftotext", "-layout", "-f", str(p), "-l", str(p), PDF, "-"],
                       capture_output=True, text=True)
    return r.stdout

def segs(line):
    return [(m.start(), m.group().strip()) for m in re.finditer(r'\S(?:.*?\S)?(?=\s{2,}|$)', line)]

def parse(printed, title, names):
    rows, thresh, seen_title = [], None, False
    for p in (printed + 2, printed + 3):
        text = page(p)
        if not text:
            continue
        lines = text.split("\n")
        start = 0
        for i, l in enumerate(lines):
            if title.lower() in l.lower():
                seen_title, start = True, i + 1
                hdr = segs(l)
                if len(hdr) >= len(names):
                    thresh = [x for x, _ in hdr]
                break
        if not seen_title:
            continue
        for l in lines[start:]:
            if END.search(l):
                if 'S PA R K L E S' in l:
                    break            # the page footer: the table may go on overleaf
                return rows
            if not l.strip():
                continue
            ss = segs(l)
            if not ss:
                continue
            if thresh is None:
                if len(ss) >= len(names) and ss[0][0] < 6:
                    thresh = [x for x, _ in ss]
                else:
                    continue
            if ss[0][0] < 6:
                if ss[0][1] in names:        # the column header row
                    continue
                cells = [""] * len(names)
                for x, t in ss:
                    k = max([j for j in range(len(names)) if x >= thresh[j] - 6] or [0])
                    cells[k] = (cells[k] + " " + t).strip()
                if rows and rows[-1] == cells:
                    continue
                rows.append(cells)
            elif rows:
                for x, t in ss:
                    k = max([j for j in range(len(names)) if x >= thresh[j] - 6] or [0])
                    rows[-1][k] = (rows[-1][k] + " " + t).strip()
    return rows

data = {}
for n in range(1, 21):
    syn = parse(SYN[n], "Synonyms and antonyms", ["Word", "Synonyms", "Antonyms"])
    wf = parse(WF[n], "Word families", ["Base word", "Noun", "Adjective", "Adverb"])
    data[n] = {"syn_page": SYN[n], "wf_page": WF[n], "syn": syn, "wf": wf}
    print("L%-2d syn %-2d wf %-2d" % (n, len(syn), len(wf)))
json.dump(data, open("/tmp/wftables.json", "w"), ensure_ascii=False, indent=1)
