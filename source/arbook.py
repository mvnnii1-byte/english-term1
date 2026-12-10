# -*- coding: utf-8 -*-
"""Give every word card the Arabic the Explanation Book itself prints.

The book's word tables are Word / Arabic / Definition / Example / Followed by.
The Arabic column survives text extraction, so the translation is taken from the
book wherever the book has one, and labelled as the book's.
"""
import glob, json, os, re, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")
PDF = "/downloads/Sparkles_Explanation_Book_Term1-1e60837b.pdf"
AR = re.compile(r'[\u0600-\u06FF]')

def book_map():
    txt = subprocess.run(["pdftotext", "-layout", PDF, "-"], capture_output=True, text=True).stdout
    m = {}
    for line in txt.split("\n"):
        if not AR.search(line):
            continue
        i = AR.search(line).start()
        ctl = '[\u200e\u200f\u202a-\u202e\u2066-\u2069]'
        eng = re.sub(ctl, ' ', line[:i]).strip()
        ara = re.sub(ctl, '', line[i:]).strip()
        if not eng or len(eng) > 60:
            continue
        ara = re.sub(r'\s{2,}.*$', '', ara).strip()
        if not ara:
            continue
        key = re.sub(r'\s*\((?:n|v|adj|adv|phr v|phr|phr\. v\.)\)\s*$', '', eng).strip()
        key = re.sub(r'[()]\s*$', '', key).strip().lower()
        key = re.sub(r'[\s()]+', ' ', key).strip()
        if key and key not in m:
            m[key] = ara
    return m

M = book_map()
json.dump(M, open(os.path.join(HERE, "bookar.json"), "w"), ensure_ascii=False, indent=0, sort_keys=True)
print("arbook: %d Arabic meanings read from the book" % len(M))

n = 0
for page in sorted(glob.glob(os.path.join(OUT, "l*", "vocab.html"))):
    s = open(page, encoding="utf-8").read()
    parts = s.split('<div class="vw"')
    out = [parts[0]]
    for seg in parts[1:]:
        w = re.search(r'data-w="([^"]*)"', seg)
        w = (w.group(1) if w else "").strip().lower()
        if w in M and 'class="armean"' not in seg:
            seg = re.sub(r'<div class="arnone">.*?</div>', '', seg, flags=re.S)
            block = ('<div class="armean"><span class="arv">%s</span>'
                     '<span class="src">From the book</span></div>' % M[w])
            m = re.search(r'<div class="srcrow">.*?</div>', seg, re.S) or re.search(r'<div class="vtop">.*?</div>', seg, re.S)
            if m:
                seg = seg[:m.end()] + block + seg[m.end():]
            else:
                seg = block + seg
            n += 1
        out.append(seg)
    new = '<div class="vw"'.join(out)
    if new != s:
        open(page, "w", encoding="utf-8").write(new)
print("arbook: %d cards now carry the book's Arabic" % n)
