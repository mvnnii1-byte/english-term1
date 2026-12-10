# -*- coding: utf-8 -*-
"""Review 4: the presentation fixes, wired into the build.

- the section footer carries the grade (right / total · %) beside the bar
- a section whose questions are all answered says "Section done", not "Finish section"
- every section ends with a link to the next section, every lesson with the next lesson
- wrong-option text passes AA contrast, mobile type is readable, desktop lines are capped
- a section marked finished counts as answered on the lesson card, so the lesson page,
  the unit page and the section page agree
- "Start from the first unfinished section" follows the sections' own order, not key order
"""
import glob
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")
SECTIONS = [("skills", "Skills"), ("grammar", "Grammar"), ("vocab", "Vocabulary"),
            ("reading", "Reading"), ("listening", "Listening")]
LAST = len(SECTIONS)

CSS = """<style id="r4css">
.opt.wrong{color:#8A8A8A}
.sfin .gr{font-family:var(--mono);font-size:11px;letter-spacing:.04em;color:var(--muted);white-space:nowrap;margin-inline-end:2px}
.nextbar{max-width:min(96vw,1560px);margin:0 auto;padding:6px 16px 34px;display:flex;gap:10px;flex-wrap:wrap}
.nextbar .bigbtn{display:inline-block;text-decoration:none}
.lalt{font-family:var(--mono);font-size:11px;letter-spacing:.04em;color:var(--muted);margin-top:6px}
.sumres{border:1px solid var(--line2);padding:18px;margin:22px 0 6px;display:none}
.sumres.on{display:block}
.sumres .srt{font-family:var(--mono);font-size:12px;letter-spacing:.1em;text-transform:uppercase;color:var(--muted);margin-bottom:10px}
.sumres .score{font-size:30px;line-height:1.1;margin-bottom:4px}
.sumres .pc{font-size:15px;color:var(--muted);margin-bottom:16px}
.sumres table{width:100%;border-collapse:collapse;margin-bottom:16px}
.sumres td{font-size:13.5px;padding:6px 0;border-bottom:1px solid var(--line)}
.sumres td.n{font-family:var(--mono);text-align:right;white-space:nowrap;padding-inline-start:12px}
.sumres .acts{display:flex;gap:10px;flex-wrap:wrap;align-items:center}
.sumres .acts .btn,.sumres .acts .btn2{flex:0 0 auto;width:auto;display:inline-block}
.sfin{flex-wrap:wrap}
#sdconfirm{flex:1 0 100%;width:auto;max-width:none;margin:10px 0 0;box-sizing:border-box}
#sdconfirm .btn,#sdconfirm .btn2{white-space:nowrap}
@media (max-width:767px){
 .ins[dir="ltr"],.bh4,.klabel,.qg-h .ins{font-size:12px}
 .opt .ltr{font-size:13px}
 .tbl th,.gtbl th,table.mtbl th{font-size:12px}
 .fig figcaption,.figopen figcaption,.figb figcaption{font-size:12px}
}
@media (min-width:1200px){
 .passage p,.bp,.qg-intro,.stem,.stli .stx p{max-width:68ch}
}
</style>"""



# The site's titles came from the Explanation Book. The Questions Book, which the
# learner actually works from, prints two of them differently, so the page title is
# the Questions Book's and the other printed name stays visible under it.
TITLE_FIX = {
    "Shared Responsibility": ("Whose Responsibility Is It?", "Shared Responsibility"),
    "Living Under Pressure": ("Understanding Mental Health", "Living Under Pressure"),
}


def fix_titles(s):
    for old, (new, alt) in TITLE_FIX.items():
        s = re.sub(r'(?<!Government and )' + re.escape(old), new, s)
        s = s.replace('class="lalt">Explanation Book: %s<' % new,
                      'class="lalt">Explanation Book: %s<' % alt)
    return s


def add_alt_title(s, les, alt_name):
    if 'class="lalt"' in s:
        return s
    m = re.search(r'(<h1[^>]*>[^<]*</h1>)', s)
    if not m:
        return s
    return s[:m.end()] + '<div class="lalt">Explanation Book: %s</div>' % alt_name + s[m.end():]




def _app_ver():
    import hashlib
    h = hashlib.md5(open(os.path.join(HERE, "app.js"), "rb").read()).hexdigest()
    return h[:10]


APP_VER = _app_ver()


def bust_app_cache(s):
    """A changed app.js must not come back from the browser's cache."""
    if "app.js?v=" in s:
        return s
    return re.sub(r'(src="[^"]*app\.js)(")', lambda m: m.group(1) + "?v=" + APP_VER + m.group(2), s)


SUM_BOX = ('<div id="sumresult" class="sumres"></div>')


def add_sum_box(s):
    if 'id="sumresult"' in s:
        return s
    i = s.find('<div class="secfoot">')
    if i == -1:
        return s
    return s[:i] + SUM_BOX + s[i:]


GRADE_SPAN = '<span class="gr" data-gr></span>'


def sections_of(les_dir):
    return [(sid, nm) for sid, nm in SECTIONS if os.path.exists(os.path.join(les_dir, sid + ".html"))]


def next_link(les, sid, les_dir=None):
    order = [s for s, _ in SECTIONS]
    i = order.index(sid)
    # the next section this lesson actually has: a lesson may carry no grammar
    # or no listening page, and a link to a page that is not there is a dead end
    for sid2, nm2 in SECTIONS[i + 1:]:
        if les_dir is None or os.path.exists(os.path.join(les_dir, sid2 + ".html")):
            return '<a class="bigbtn" href="%s.html">Next section: %s →</a>' % (sid2, nm2)
    n = int(les[1:])
    if n < 20:
        return '<a class="bigbtn" href="../l%d/index.html">Next lesson →</a>' % (n + 1)
    return '<a class="bigbtn" href="../unit5.html">Back to the unit</a>'


def fix_section_page(path, les, sid):
    s = open(path, encoding="utf-8").read()
    # grade beside the bar, inside the section footer
    if 'data-gr' not in s:
        s = re.sub(r'(<div class="sfin"[^>]*>.*?)(<button class="sdone")',
                   lambda m: m.group(1) + GRADE_SPAN + m.group(2), s, count=1, flags=re.S)
    # the next section at the end of this one
    if 'class="nextbar"' not in s:
        s = s.replace('</div>\n</body>', '</div>\n<div class="nextbar">%s</div>\n</body>' % next_link(les, sid, os.path.dirname(path)))
        if 'class="nextbar"' not in s:      # the page may end differently
            s = s.replace('</body>', '<div class="nextbar">%s</div></body>' % next_link(les, sid, os.path.dirname(path)))
    return s


def fix_lesson_page(path, les):
    s = open(path, encoding="utf-8").read()
    # next lesson beside "Back to the unit" in the end-of-lesson banner
    if 'Next lesson' not in s and 'Back to the unit' in s:
        n = int(les[1:])
        nxt = ('<a class="btn" href="../l%d/index.html">Next lesson →</a>' % (n + 1)) if n < 20 else ''
        if nxt:
            s = s.replace('Back to the unit</a>', 'Back to the unit</a>' + nxt, 1)
    # first unfinished section follows the sections' own order
    old = ("for(var id in TOT){T2+=TOT[id];A2+=nAns(id);if(!first&&!isDone(id))first=id;}")
    new = ("for(var id in TOT){T2+=TOT[id];A2+=nAns(id);}"
           "var _ord=[];each('[data-sec]',function(el){_ord.push(el.getAttribute('data-sec'));});"
           "for(var _i=0;_i<_ord.length;_i++){if(!isDone(_ord[_i])){first=_ord[_i];break;}}")
    if old in s:
        s = s.replace(old, new)
    return s


def main():
    pages = glob.glob(OUT + "/**/*.html", recursive=True)
    n = 0
    for f in pages:
        s = open(f, encoding="utf-8").read()
        o = s
        if "</head>" in s and 'id="r4css"' not in s:
            s = s.replace("</head>", CSS + "</head>", 1)
        s = fix_titles(s)
        s = bust_app_cache(s)
        if os.path.basename(f) == "unit1-summative.html":
            s = add_sum_box(s)
        if 'class="sfin"' in s and 'data-gr' not in s:
            s = re.sub(r'(<div class="sfin"[^>]*>.*?)(<button class="sdone")',
                       lambda m: m.group(1) + GRADE_SPAN + m.group(2), s, count=1, flags=re.S)
        # a finished section counts as answered, so every page shows the same state
        s = s.replace("a+=nAns(id)", "a+=(isDone(id)?TOT[id]:nAns(id))")
        if s != o:
            open(f, "w", encoding="utf-8").write(s)
            n += 1
    for les_dir in sorted(glob.glob(OUT + "/l*")):
        if not os.path.isdir(les_dir):
            continue
        les = os.path.basename(les_dir)
        if not re.match(r"^l\d+$", les):
            continue
        for nm_old, (nm_new, nm_alt) in TITLE_FIX.items():
            lp = os.path.join(les_dir, "index.html")
            if os.path.exists(lp):
                t = fix_titles(open(lp, encoding="utf-8").read())
                t = add_alt_title(t, les, nm_alt)
                open(lp, "w", encoding="utf-8").write(t)
        idx = os.path.join(les_dir, "index.html")
        if os.path.exists(idx):
            s = fix_lesson_page(idx, les)
            open(idx, "w", encoding="utf-8").write(s)
        for sid, nm in sections_of(les_dir):
            p = os.path.join(les_dir, sid + ".html")
            s = fix_section_page(p, les, sid)
            open(p, "w", encoding="utf-8").write(s)
    print("r4: styled", n, "pages, next links and grades on the section pages")


if __name__ == "__main__":
    main()
