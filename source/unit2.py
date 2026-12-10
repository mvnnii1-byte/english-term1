# -*- coding: utf-8 -*-
"""Unit 2: four lessons, same shell as unit 1, built from the unit 2 JSONs."""
import json, os, re, sys, html as H

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build3 as B3
import build4 as B4
import build5 as B5

E = lambda s: H.escape(str(s), quote=False)
OUT = os.path.join(HERE, "out")
U = 2
ORDER = B4.ORDER
SEC_AR = B4.SEC_AR
pageno = B4.pageno

FILES = {1: "/downloads/unit2-lesson1-cc8f22e9.json",
         2: "/downloads/unit2-lesson2-0cec6865.json",
         3: "/downloads/unit2-lesson3-aadf5603.json",
         4: "/downloads/unit2-lesson4-82d44ff9.json"}


def topbar(back, sub, cur=None, menu="sections"):
    """Same topbar as the rest of the site, pointed at unit 2."""
    rows = []
    if menu == "sections":
        for i, (sid, nm, en, d) in enumerate(B3.SECTIONS, 1):
            cls = "mrow cur" if sid == cur else "mrow"
            rows.append(f'<a class="{cls}" data-sec="{sid}" href="{sid}.html">'
                        f'<span class="idx">{i:02d}</span><span class="nm">{nm}<span class="ck" data-ck></span></span>'
                        f'<span class="bar"><i></i></span><span class="pv" data-p>0%</span></a>')
        title = "أقسام الدرس"
        foot = f'<div class="mfoot"><a href="index.html">صفحة الدرس</a><a href="../unit2.html">الوحدة 2</a></div>'
    else:
        for i, (nm, en, live) in enumerate(LESSONS, 1):
            rows.append(f'<a class="mrow" href="../l{i}/"><span class="idx">{i:02d}</span>'
                        f'<span class="nm">{nm}</span><span class="pv">{E(en)}</span></a>')
        title = "دروس الوحدة"
        foot = '<div class="mfoot"><a href="../index.html">اللوحة</a><a href="../unit2.html">صفحة الوحدة</a></div>'
    sheet = ('<div class="menu" id="menu"><div class="sheet">'
             f'<div class="sh-h"><h3>{title}</h3><button class="x" id="menux" aria-label="إغلاق">✕</button></div>'
             + "".join(rows) + foot + '</div></div>')
    return ('<div class="topbar"><div class="tbin">'
            f'<a class="tbtn" href="{back}" aria-label="رجوع">→</a>'
            f'<div class="ttl">{E(sub)}<small>Sparkles English · Term 1</small></div>'
            '<button class="tbtn" id="morebtn" aria-label="القائمة">⋯</button>'
            '</div></div>' + sheet)


LESSONS = []


def qgroups(cats, cat, prefix):
    out, i = [], 0
    bysec = {}
    for q in cats.get(cat, []):
        bysec.setdefault(q["section"], []).append(q)
    for sname, items in bysec.items():
        rows = []
        for q in items:
            i += 1
            _pn = pageno(q.get('page'))
            where = f"{sname} · {_pn}" if _pn else sname
            opts = [(o["letter"], o["text"]) for o in (q.get("options") or [])]
            ans = (q.get("answer") or "").strip()
            qid = q["id"]
            if opts:
                letters = [l for l, t in opts]
                m = re.match(r"^([a-d])\.\s*(.*)$", ans)
                al = m.group(1) if m else next(
                    (l for l, t in opts if t.strip().lower() == ans.lower()), "")
                atext = m.group(2).strip() if m else ans
                rows.append(B4.mcq_block(qid, q["wording"], opts, al, atext,
                                         f"الإجابة من قسم {sname}.", where, f"Q{i:02d}"))
            else:
                rows.append(B4.open_block(qid, q["wording"], ans, where, f"Q{i:02d}"))
        out.append(f'<div class="qgroup"><div class="qg-h"><span class="ins" dir="ltr">{E(sname)}</span>'
                   f'<span class="ins ar2 num">{len(items)} سؤال</span></div>{"".join(rows)}</div>')
    return "".join(out)


def build_lesson(n, path):
    data = json.load(open(path))
    title = data["lesson"]["title"]
    qs = data["questions"]
    cats = {}
    for q in qs:
        cats.setdefault(q["category"], []).append(q)
    has = {
        "skills": bool(data.get("writing") or (data.get("speaking") or {}).get("text") or cats.get("skills")),
        "grammar": bool(data.get("grammar") or cats.get("grammar")),
        "vocab": bool(data.get("vocab") or cats.get("vocab")),
        "reading": bool((data.get("reading") or {}).get("text") or cats.get("reading")),
        "listening": bool((data.get("listening") or {}).get("script") or cats.get("listening")),
    }
    secs = [s for s in ORDER if has[s]]
    TOT = {s: len(cats.get(s, [])) for s in secs}
    graded = [s for s in secs if TOT[s]]
    total = sum(TOT.values())
    qsec = {q["id"]: q["category"] for q in qs}
    B3.SECTIONS = [(s, SEC_AR[s][0], s.title(), SEC_AR[s][1]) for s in secs]
    B3.TOT = {s: TOT[s] for s in graded}
    B3.DATA = {"qsec": qsec, "tot": B3.TOT, "words": len(data["vocab"]), "total": total}

    ldir = os.path.join(OUT, "u%d" % U, "l%d" % n)
    os.makedirs(ldir, exist_ok=True)
    sub = f"الوحدة {U} · الدرس {n}"

    # ---- section bodies
    FR = {}
    # skills
    sk = []
    for part in data.get("writing") or []:
        sk.append(f'<div class="bpart"><div class="block-h"><span class="ins" dir="ltr">Writing</span>'
                  f'<span class="ins">كتاب الشرح · {pageno(part.get("page"))}</span></div>'
                  f'{B4.render_table_text(part.get("text"))}</div>')
    sp = data.get("speaking") or {}
    if sp.get("text"):
        sk.append(f'<div class="bpart"><div class="block-h"><span class="ins" dir="ltr">Speaking model</span>'
                  f'<span class="ins">كتاب الشرح · {pageno(sp.get("page"))}</span></div>'
                  f'{B4.render_table_text(sp.get("text"))}</div>')
    FR["skills"] = "".join(sk) + qgroups(cats, "skills", "S")
    # grammar
    FR["grammar"] = B4.grammar_body(data) + qgroups(cats, "grammar", "G")
    # vocab: the chipbed tables from the corrected JSON, then its questions
    FR["vocab"] = B5.build_vocab(path, qgroups(cats, "vocab", "V"))
    # reading
    rd = data.get("reading") or {}
    FR["reading"] = (f'<div class="bpart"><div class="block-h"><span class="ins" dir="ltr">{E(rd.get("title",""))}</span>'
                     f'<span class="ins">كتاب الشرح · {pageno(rd.get("page"))}</span></div>'
                     f'<div class="passage" dir="ltr" style="text-align:left">{B4.esc_paras(rd.get("text"))}</div></div>'
                     + qgroups(cats, "reading", "R"))
    # listening
    ls = data.get("listening") or {}
    au = ('<audio preload="metadata" src="l%d_listening.mp3"></audio>' % n) if ls.get("script") else ""
    FR["listening"] = (f'<div class="bpart"><div class="block-h"><span class="ins" dir="ltr">{E(ls.get("title",""))}</span>'
                       f'<span class="ins">كتاب الشرح · {pageno(ls.get("page"))}</span></div>'
                       '<div class="player"><button class="pbtn" type="button">▶ تشغيل التسجيل</button>'
                       '<span class="pspeeds"><button type="button" data-rate="0.75">0.75×</button>'
                       '<button type="button" data-rate="1" class="on">1×</button>'
                       '<button type="button" data-rate="1.25">1.25×</button></span>'
                       + ('<span class="pnote">تسجيل كامل</span>' if au else '<span class="pnote">التسجيل لسه</span>')
                       + au + '</div>'
                       f'<div class="passage" dir="ltr" style="text-align:left">{B4.esc_paras(ls.get("script"))}</div></div>'
                       + qgroups(cats, "listening", "L"))

    # ---- lesson page
    rows = []
    for i, s in enumerate(secs, 1):
        if TOT[s]:
            rows.append(f'<div class="lrow" data-sec="{s}"><span class="n">{i:02d}</span>'
                        f'<div class="mid"><div class="t">{SEC_AR[s][0]}<small>{TOT[s]} سؤال</small></div>'
                        f'<div class="brow"><span class="bar"><i></i></span><span class="p" data-p>0%</span></div></div>'
                        f'<a class="go" data-golabel href="{s}.html">ابدأ</a></div>')
        else:
            rows.append(f'<div class="lrow"><span class="n">{i:02d}</span>'
                        f'<div class="mid"><div class="t">{SEC_AR[s][0]}<small>قراءة بس</small></div></div>'
                        f'<a class="go" data-golabel href="{s}.html">افتح</a></div>')
    body = f"""{topbar('../unit2.html', sub, None, 'sections')}
<div class="wrap narrow">
 <div class="lhead">
   <div class="lab"><span class="num">{len(secs)}</span> أقسام · <span class="num">{total}</span> سؤال</div>
   <h1 class="lh">{E(title)}</h1>
   {('<div class="la">'+E(data['lesson'].get('arabic') or '')+'</div>') if data['lesson'].get('arabic') else ''}
 </div>
 {''.join(rows)}
 <div class="lfoot"><a class="bigbtn" id="nextbtn" href="{secs[0]}.html">ابدأ من أول قسم ناقص</a>
  <div class="lrem">فاضل <span class="num" data-rem>{total}</span> سؤال في الدرس</div></div>
 <div id="finish"></div>
</div>"""
    html = B3.finish(f"الدرس {n} — {title}", body)
    open(os.path.join(ldir, "index.html"), "w", encoding="utf-8").write(
        html.replace("</body>", "<script>" + B4.OPEN_JS + "</script></body>"))

    # ---- section pages
    for i, s in enumerate(secs, 1):
        extra = ""
        if s == "vocab":
            extra = ('<div class="ins ar2" style="margin:2px 0 10px">دوس على الكلمة لما تحس إنك عرفتها، '
                     'هتتشال من كلمات المراجعة</div>')
        foot = ""
        if TOT[s]:
            foot = (f'<div class="secfoot"><div class="sfin" data-sec="{s}">'
                    '<span class="pct" data-p>0%</span><span class="bar"><i></i></span>'
                    f'<button class="sdone" id="sdone" data-id="{s}">خلصت القسم</button></div></div>')
        body = f"""{topbar('./index.html', sub, s, 'sections')}
<div class="wrap">
 <div class="shead">
   <div class="lab">الوحدة <span class="num">{U}</span> · الدرس <span class="num">{n}</span> · القسم <span class="num">{i}</span> من <span class="num">{len(secs)}</span></div>
   <h1>{SEC_AR[s][0]}</h1>
   <div class="ssub">{SEC_AR[s][1]}</div>
 </div>
 {extra}
 {FR[s]}
</div>
{foot}"""
        html = B3.finish(f"{SEC_AR[s][0]} — الدرس {n}", body)
        open(os.path.join(ldir, s + ".html"), "w", encoding="utf-8").write(
            html.replace("</body>", "<script>" + B4.OPEN_JS + "</script></body>"))
    return TOT, total, secs


def build_unit_page(lessons):
    rows = []
    for n, (title, tot, secs) in sorted(lessons.items()):
        srows = "".join(
            f'<div class="srow" data-sec="{s}"><span class="n">{i:02d}</span>'
            f'<span class="t">{SEC_AR[s][0]}</span><span class="bar"><i></i></span>'
            f'<span class="p" data-p>0%</span></div>'
            for i, s in enumerate(secs, 1))
        rows.append('<a class="kcard" href="u%d/l%d/">' % (U, n) +
                    f'<div class="kh"><div class="kt">الوحدة {U} · الدرس {n}</div>'
                    f'<div class="kp">{tot} سؤال</div></div>'
                    f'<div class="ke" dir="ltr">{E(title)}</div>'
                    f'{srows}</a>')
    body = f"""{topbar('index.html', f'الوحدة {U}', None, 'lessons')}
<div class="wrap dwrap u">
 <div class="dhead"><h1>الوحدة {U}</h1>
 <div class="dsub">{len(lessons)} دروس · <span class="num">{sum(t for _, t, _ in lessons.values())}</span> سؤال</div></div>
 {''.join(rows)}
</div>"""
    return B3.finish(f"الوحدة {U}", body)


def unit_page(U, lessons, href_fmt, tb, qmap, tot, unit_ar="", dirs=None, unit_en=""):
    """Unit page: every built lesson as a real link card with its section rows."""
    rows = []
    for n, (title, total, secs) in sorted(lessons.items()):
        dn = (dirs or {}).get(n, n)
        srows = "".join(
            f'<div class="srow" data-sec="l{dn}:{s}"><span class="n">{i:02d}</span>'
            f'<span class="t">{SEC_AR[s][0]}</span><span class="bar"><i></i></span>'
            f'<span class="p" data-p>0%</span></div>' for i, s in enumerate(secs, 1))
        rows.append(f'<div class="kcard"><div class="kh"><div class="kt">الوحدة {U} · الدرس {n}</div>'
                    f'<div class="kp">{total} سؤال</div></div>'
                    f'<div class="ke" dir="ltr">{E(title)}</div>{srows}'
                    f'<a class="btn" href="{href_fmt % dn}">ابدأ الدرس</a></div>')
    body = f"""{tb}
<div class="wrap dwrap u">
 <div class="dhead"><h1 dir="ltr" style="text-align:right">Unit {U}{(" · " + unit_en) if unit_en else ""}</h1>
 
 <div class="dsub">{len(lessons)} دروس · <span class="num">{sum(t for _, t, _ in lessons.values())}</span> سؤال</div></div>
 {"".join(rows)}
</div>"""
    keep = B3.DATA
    B3.DATA = {"qsec": qmap, "tot": tot, "words": 0, "total": sum(tot.values())}
    try:
        return B3.finish(("Unit %d — %s" % (U, unit_en)) if unit_en else ("Unit %d" % U), body)
    finally:
        B3.DATA = keep


def run(out):
    lessons = {}
    for n, path in FILES.items():
        TOT, total, secs = build_lesson(n, path)
        lessons[n] = (json.load(open(path))["lesson"]["title"], total, secs)
    open(os.path.join(out, "unit2.html"), "w", encoding="utf-8").write(build_unit_page(lessons))
    # dashboard: the placeholder card becomes the real unit 2 card
    ip = os.path.join(out, "index.html")
    h = open(ip, encoding="utf-8").read()
    if 'href="unit2.html"' not in h:
        card = ('<div class="kcard"><div class="kh"><div class="kt">الوحدة 2</div>'
                '<div class="kp">4 دروس</div></div>'
                '<div class="ka">دروس الوحدة 2 جاهزة</div>'
                '<a class="btn" href="unit2.html">افتح الوحدة</a></div>')
        i = h.find('<div class="kcard off">')
        if i >= 0:
            j = h.find("</div></div>", i)
            k = h.find("</div>", j + 12)
            h = h[:i] + card + h[k + 6:]
            open(ip, "w", encoding="utf-8").write(h)
    return len(lessons)


if __name__ == "__main__":
    print("unit2 lessons", run(OUT))
