# -*- coding: utf-8 -*-
"""Questions carry only the question, its options and the answer the page reveals.

Removes, inside every question card and nowhere else:
  - the Arabic translation of the question stem (labelled "Our Arabic")
  - the explanation line under it ("Our note · Why")
Keeps: the stem, the options, the answer panel, the verdict, the page citation,
and all the Arabic on the vocabulary pages, the word list and the word sheet.
"""
import re
from pathlib import Path

OUT = Path(__file__).resolve().parent / "out"

ART = re.compile(r'<article class="q[^"]*"[^>]*>.*?</article>', re.S)
AR_STEM = re.compile(r'<p class="bp"[^>]*dir="rtl"[^>]*>(?:(?!</p>).)*?<small[^>]*>Our Arabic</small></p>', re.S)
AR_STEM2 = re.compile(r'<p class="bp arp"[^>]*>(?:(?!</p>).)*?<small[^>]*>Our Arabic</small></p>', re.S)
WHY = re.compile(r'<p class="bp"[^>]*><small>Our note · Why</small><br>.*?</p>', re.S)
WHY2 = re.compile(r'<p class="bp"[^>]*><small>Why</small><br>.*?</p>', re.S)


def main():
    arts = ar = why = 0
    for p in sorted(OUT.rglob("*.html")):
        s = p.read_text(encoding="utf-8", errors="ignore")
        if '<article class="q' not in s:
            continue

        def fix(m):
            nonlocal ar, why
            a = m.group(0)
            before = a
            a, n1 = AR_STEM.subn("", a)
            a, n2 = AR_STEM2.subn("", a)
            # an Arabic note or gloss inside the card, outside the options:
            # protect the options first so nothing there is touched
            opts = []
            def keep(m):
                opts.append(m.group(0))
                return "\x00OPT%d\x00" % (len(opts) - 1)
            a = re.sub(r'<div class="opts">.*?</div>', keep, a, flags=re.S)
            a, n5 = re.subn(r'<p class="(?:bp|arp)"[^>]*dir="rtl"[^>]*>(?:(?!</p>).)*?</p>', "", a, flags=re.S)
            a = re.sub(r"\x00OPT(\d+)\x00", lambda m: opts[int(m.group(1))], a)
            a, n3 = WHY.subn("", a)
            a, n4 = WHY2.subn("", a)
            ar += n1 + n2 + n5
            why += n3 + n4
            return a

        new = ART.sub(fix, s)
        if new != s:
            p.write_text(new, encoding="utf-8")
            arts += len(ART.findall(s))
    print("strip-q-extras: %d Arabic stem translations and %d explanation lines removed across %d question cards" % (ar, why, arts))


if __name__ == "__main__":
    main()
