# -*- coding: utf-8 -*-
"""Arabic we wrote ourselves says so.

Two places show Arabic that no book prints: the footnote lists on the reading
pages (the book's footnotes are English; the Arabic next to each one is ours) and
the one-line meaning under an answer. Both now carry a small "Our Arabic" tag, so
a student is never told the book said something it did not.
"""
import glob
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")
TAG = ('<span style="font-family:var(--mono);font-size:9px;letter-spacing:.08em;'
       'text-transform:uppercase;color:#6E6E6E;margin-inline-start:8px">Our Arabic</span>')


def main():
    fn = mn = 0
    for f in sorted(glob.glob(OUT + "/*/*.html")):
        s = open(f, encoding="utf-8").read()
        if "Our Arabic" in s:
            continue
        s2 = s
        s2, a = re.subn(r'(<div class="fnh"><span>Footnotes</span><span class="fnh-ar">\d+</span>)',
                        lambda m: m.group(1) + TAG, s2)
        s2, b = re.subn(r'(<div class="meaning">[^<]*</div>)',
                        lambda m: m.group(1)[:-6] + TAG + "</div>", s2)
        if s2 != s:
            open(f, "w", encoding="utf-8").write(s2)
            fn += a
            mn += b
    print("arlabel4: footnote lists tagged %d, meaning lines tagged %d" % (fn, mn))


if __name__ == "__main__":
    main()
