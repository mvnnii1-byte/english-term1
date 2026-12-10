# -*- coding: utf-8 -*-
"""A vocab card says "From the book" only when the book really prints that Arabic.

The list of words whose Arabic we wrote ourselves lives in arours.json, keyed by
lesson. Every card for one of those words gets "Our Arabic", and each vocabulary
table gets one line under it that explains the two marks.

The list is filled by reading the printed page for the word, never by matching
text: the PDF's Arabic layer comes out reordered, so a word can look absent when
the page prints it plainly.
"""
import glob
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")
DATA = os.path.join(HERE, "arours.json")
TEXT = os.path.join(HERE, "artext.json")  # cards whose Arabic the extractor truncated
NOTE = ('<div class="srcnote" style="font-size:11.5px;line-height:1.5;color:#8A8A8A;'
        'margin:8px 0 4px">From the book = the book prints this Arabic. '
        'Our Arabic = our own translation; the book prints none for that word.</div>')


def main():
    ours = json.load(open(DATA, encoding="utf-8"))
    texts = json.load(open(TEXT, encoding="utf-8")) if os.path.exists(TEXT) else {}
    flipped = 0
    retexted = 0
    noted = 0
    for les, words in ours.items():
        f = os.path.join(OUT, les, "vocab.html")
        if not os.path.exists(f):
            print("arours: missing page", f)
            continue
        s = open(f, encoding="utf-8").read()
        want = {w.strip().lower() for w in words}

        parts = s.split('<div class="vw" data-w="')
        for i in range(1, len(parts)):
            seg = parts[i]
            w = seg.split('"', 1)[0].strip().lower()
            if w in want and ">From the book<" in seg:
                parts[i] = seg.replace(">From the book<", ">Our Arabic<", 1)
                flipped += 1
            fixed = texts.get(les, {}).get(w)
            if fixed:
                seg = parts[i]
                m = re.search(r'<span class="arv">[^<]*</span>', seg)
                if m and fixed not in m.group(0):
                    parts[i] = seg[:m.start()] + '<span class="arv">%s</span>' % fixed + seg[m.end():]
                    retexted += 1
        s = '<div class="vw" data-w="'.join(parts)
        if 'class="srcnote"' not in s:
            # one legend line under the word list, before whatever block follows it
            vl = s.find('class="vlist"')
            anchors = [x for x in (s.find('<div class="qgroup"', vl), s.find('<div class="tb"', vl)) if x != -1]
            pos = min(anchors) if anchors else s.rfind('</body>')
            if pos == -1:
                pos = len(s)
            s = s[:pos] + NOTE + s[pos:]
            noted += 1
        open(f, "w", encoding="utf-8").write(s)
    print("arours: cards flipped to Our Arabic %d, Arabic restored from the printed cell %d, tables noted %d" % (flipped, retexted, noted))


if __name__ == "__main__":
    main()
