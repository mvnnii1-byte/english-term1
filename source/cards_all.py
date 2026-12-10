# -*- coding: utf-8 -*-
"""Every unit page links its own revision test and exam practice page."""
import html as H
import os

import revparse
import unitparse

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")
E = lambda s: H.escape(str(s), quote=False)


def card(unit, kind, count, href, note, sub, label=None):
    return ('<div class="kcard"><div class="kh"><div class="kt">Unit %d \u00b7 %s</div>'
            '<div class="kp">%d items</div></div>'
            '<div class="ke" dir="ltr">%s</div><div class="ka">%s</div>'
            '<a class="btn" href="%s">%s</a></div>\n'
            % (unit, kind, count, sub, note, href,
               label or ("Open the revision test" if "revision" in href else "Open exam practice")))


def add(unit):
    f = os.path.join(OUT, "unit%d.html" % unit)
    if not os.path.exists(f):
        return "no unit page"
    s = open(f, encoding="utf-8").read()
    want = []
    if 'href="revision/unit%d.html"' % unit not in s:
        n = len(revparse.unit_items(unit))
        want.append(card(unit, "Revision test", n, "revision/unit%d.html" % unit,
                         "Every answer is the one the book prints \u00b7 written answers keep your text",
                         "Revision Book \u00b7 key vocabulary, definitions, synonyms, antonyms, grammar, essay"))
    if 'href="exam/unit%d.html"' % unit not in s:
        n = len(unitparse.items(unit))
        want.append(card(unit, "Exam practice", n, "exam/unit%d.html" % unit,
                         "Every task with the book\u2019s model answer \u00b7 written answers keep your text",
                         "Exam Questions Book \u00b7 unit overview, lessons and tasks"))
    ap = os.path.join(OUT, "exam", "unit%d-assessments.html" % unit)
    if os.path.exists(ap) and 'href="exam/unit%d-assessments.html"' % unit not in s:
        import json
        d = json.load(open(os.path.join(HERE, "assess%d.json" % unit), encoding="utf-8"))
        n = sum(len(b["items"]) for b in d["blocks"])
        want.append(card(unit, "Assessments", n, "exam/unit%d-assessments.html" % unit,
                         "Class performance, home and weekly assessment \u00b7 the book\u2019s shaded answers",
                         "Exam Questions Book \u00b7 lesson by lesson, with the printed page of every block",
                         label="Open the assessments"))
    # keep the Assessments card count in step with the rebuilt pages
    import json as _j, re as _re
    for u2 in (unit,):
        ap = os.path.join(OUT, "exam", "unit%d-assessments.html" % u2)
        jf = os.path.join(HERE, "assess%d.json" % u2)
        if os.path.exists(ap) and os.path.exists(jf):
            n = sum(len(b["items"]) for b in _j.load(open(jf, encoding="utf-8"))["blocks"])
            href = 'exam/unit%d-assessments.html' % u2
            k = s.find(href)
            if k >= 0:
                a = s.rfind('<div class="kcard"', 0, k)
                seg = s[a:k]
                seg2 = _re.sub(r'(<div class="kp">)\d+( items</div>)', r'\g<1>%d\g<2>' % n, seg, count=1)
                s = s[:a] + seg2 + s[k:]
    if not want:
        if s != open(f, encoding="utf-8").read():
            open(f, "w", encoding="utf-8").write(s)
            return "count updated"
        return "already linked"
    i = s.find('<div class="kcard')
    if i < 0:
        return "no card list"
    s = s[:i] + "".join(want) + s[i:]
    open(f, "w", encoding="utf-8").write(s)
    return "linked %d" % len(want)


if __name__ == "__main__":
    for u in (1, 2, 3, 4, 5):
        print("unit%d cards: %s" % (u, add(u)))
