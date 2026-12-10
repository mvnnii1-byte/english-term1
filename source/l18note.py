# -*- coding: utf-8 -*-
"""l18/grammar: put the printed Arabic rule back.

The extraction kept the margin note at the top of book page 362 as a scrambled
run of Latin fragments glued to the end of the English paragraph ("he / s
(ought to, ... )Modals( : . do / does she / it") because the line mixes Arabic
and English. This drops that noise and writes the note the way the book prints
it, read off the rendered page.
"""
import os
import re

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
PAGE = os.path.join(OUT, "l18", "grammar.html")

NOISE = re.compile(r"\s*he / s \(ought to.*?she / it", re.S)

NOTE = ('<p class="bp arp"><span class="ar" dir="rtl">القاعدة: الأفعال الناقصة</span> '
        '{Modals} <span class="ar" dir="rtl">يليها المصدر بدون</span> to '
        '<span class="ar" dir="rtl">إلا</span> (ought to, have to, be able to, need to) '
        '<span class="ar" dir="rtl">ولا تضاف لها</span> s '
        '<span class="ar" dir="rtl">مع</span> he / she / it'
        '<span class="ar" dir="rtl">، وتكوّن السؤال والنفي بنفسها بدون</span> do / does.</p>')


def run():
    if not os.path.exists(PAGE):
        return 0
    s = open(PAGE, encoding="utf-8").read()
    if "الأفعال الناقصة" in s:
        return 0
    m = NOISE.search(s)
    if not m:
        print("l18note: scrambled run not found")
        return 0
    # the note belongs right after the paragraph the noise was glued to
    end = s.find("</p>", m.end())
    if end == -1:
        return 0
    s = s[:m.start()] + s[m.end():]
    end = s.find("</p>", m.start())
    s = s[:end + 4] + NOTE + s[end + 4:]
    open(PAGE, "w", encoding="utf-8").write(s)
    return 1


if __name__ == "__main__":
    print("l18note", run())
