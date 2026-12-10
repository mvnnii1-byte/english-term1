# -*- coding: utf-8 -*-
"""Assessment blocks from the Exam Questions Book, unit by unit.

Every task is printed as it appears in the book; the answer shown is the one the
book shades in its own answer section. Multiple-choice tasks keep the book's own
options, so they stay choices; written tasks keep a saved answer box.
"""
import html as H
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")
E = lambda s: H.escape(str(s), quote=False)


def base_id(unit, bi, it):
    if it.get("grp", 1) > 1:
        return "A%d-%d-%d.%s" % (unit, bi, it["grp"], it["n"])
    return "A%d-%d-%s" % (unit, bi, it["n"])


def card(unit, bi, it, page, iid=None):
    if iid is None:
        iid = base_id(unit, bi, it)
    stem = '<p class="stem">%s</p>' % E(it["stem"])
    if it.get("opts"):
        two = len(it["opts"]) <= 2
        opts = "".join('<button class="opt" data-l="%s">%s<span>%s</span></button>'
                       % (l, "" if two else '<span class="ltr">%s</span>' % l, E(re.sub(r"^[A-D]\.\s*", "", t))) for l, t in it["opts"])
        body = ('<div class="opts">%s</div><div class="ans" data-panel style="display:none">'
                '<div class="ins">From the book \u00b7 Answers \u00b7 Assessments Unit %d</div>'
                '<div class="bar" dir="ltr"><span><b>%s</b></span><span class="verdict"></span></div></div>'
                % (opts, unit, E(it["ans"])))
        cls = "q"
    elif not it.get("ans"):
        body = '<textarea class="wans" rows="4" placeholder="Write your answer here"></textarea>'
        cls = "q qopen"
    else:
        body = ('<textarea class="wans" rows="4" placeholder="Write your answer here"></textarea>'
                '<button class="btn-step rev" type="button">Show the book answer</button>'
                '<div class="ans" data-panel style="display:none">'
                '<div class="ins">From the book \u00b7 Answers \u00b7 Assessments Unit %d</div>'
                '<div class="bar" dir="ltr"><span>%s</span><span class="verdict"></span></div>'
                '<div class="self"><span class="ins">Rate yourself</span>'
                '<button class="btn-step" type="button" data-self="ok">I got it right</button>'
                '<button class="btn-step" type="button" data-self="no">I got it wrong</button></div></div>'
                % (unit, E(it["ans"])))
        cls = "q qopen"
    kind = ' data-kind="open"' if not it.get("opts") else ""
    if it.get("al"):
        kind += ' data-al="%s"' % E(it["al"])
    lab = E(it["n"]) + (' \u00b7 p%d' % it["page"] if it.get("page") else "")
    return ('<article class="%s"%s data-id="%s" id="q%s"><div class="ins" dir="ltr">%s</div>%s%s</article>'
            % (cls, kind, E(iid), E(iid), lab, stem, body))


def build(unit, data):
    import revbuild as R
    head, body = R.shell("Unit %d assessments \u00b7 Sparkles English" % unit,
                         "Unit %d \u00b7 Assessments" % unit, "Assessments",
                         "From the Exam Questions Book \u00b7 class performance, home and weekly assessment", unit)
    parts = [body,
             '<style>.wans{width:100%;box-sizing:border-box;min-height:96px;background:#0F0F0F;color:#EDEDED;'
             'border:1px solid #414141;padding:10px 12px;font:inherit;font-size:15px;line-height:1.55;'
             'resize:vertical;margin:10px 0}</style>',
             '<div class="ins ar2" style="margin:2px 0 10px">%d tasks in this unit</div>\n'
             % sum(len(b["items"]) for b in data["blocks"])]
    n = 0
    for bi, b in enumerate(data["blocks"]):
        parts.append('<div class="bpart"><div class="block-h"><span class="ins">Exam Questions Book \u00b7 p%d</span>'
                     '<span class="ins" dir="ltr">%s</span></div></div>'
                     % (b.get("page", 33), E((b["lesson"] + " \u00b7 ") if b.get("lesson") else "") + E(b["block"])))
        if b.get("passage"):
            parts.append('<p class="bp">%s</p>' % E(b["passage"]))
        seen = {}
        for it in b["items"]:
            base = base_id(unit, bi, it)
            seen[base] = seen.get(base, 0) + 1
            iid = base if seen[base] == 1 else "%s-%d" % (base, seen[base])
            parts.append(card(unit, bi, it, b.get("page", 33), iid))
            n += 1
    parts.append('<div class="sfin"><span class="gr" id="revgr"></span>'
                 '<button class="sdone" id="revdone" type="button">Finish section</button>'
                 '<div id="revfin2"><a class="btn" href="../unit%d.html">Back to unit %d</a>'
                 '<a class="btn" href="unit%d.html">Exam practice</a></div></div>' % (unit, unit, unit))
    parts.append('</div>\n<script>%s</script>\n</body></html>' % R.JS)
    os.makedirs(os.path.join(OUT, "exam"), exist_ok=True)
    p = os.path.join(OUT, "exam", "unit%d-assessments.html" % unit)
    open(p, "w", encoding="utf-8").write(head + '<div id="rev">' + "\n".join(parts))
    return n


if __name__ == "__main__":
    d = json.load(open(os.path.join(HERE, "assess1.json"), encoding="utf-8"))
    print("assessments unit 1: %d items on the page" % build(1, d))
