# -*- coding: utf-8 -*-
"""Build a lesson from the new per-lesson JSON (lessons 2-4) with the settled shell."""
import json, os, re, sys, html as H

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build3 as B3
B3.JS = B3.JS.replace("function paintQ(q){", "function paintQ(q){if(q.getAttribute('data-kind')==='open')return;")

E = lambda s: H.escape(str(s), quote=False)
OUT = os.path.join(HERE, "out")

SEC_AR = {
    "skills": ("سكيلز", "الكتابة والكلام زي كتاب الشرح · الأسئلة بعد كل جزء"),
    "grammar": ("جرامر", "من كتاب الشرح · وأسئلة كتاب الأسئلة بعد كل جزء"),
    "vocab": ("فوكاب", "كلمات الدرس من الكتاب والترجمة بتاعتنا"),
    "reading": ("ريدينج", "النص زي ما هو في كتاب الشرح · أسئلة عليه"),
    "listening": ("ليسننج", "النص المسموع · تسجيل كامل وأسئلته"),
}
ORDER = ["skills", "grammar", "vocab", "reading", "listening"]


def pageno(p):
    return f"ص{p}" if p else ""


def _dirline(sname, page=""):
    """A source line that keeps the English section name LTR inside the Arabic sentence."""
    return ('الإجابة من قسم <span dir="ltr">%s</span>%s'
            % (E(sname), (' · ' + E(page)) if page else ""))


def open_block(qid, stem, ans, where, meta):
    return f"""<article class="q qopen" data-q="{qid}" data-kind="open">
  <div class="meta"><span class="ins" dir="ltr">{E(meta)}</span><span class="ins">إجابة من كتاب الإجابات</span></div>
  <p class="stem">{E(stem)}</p>
  <button class="btn-step rev" type="button">شوف إجابة الكتاب</button>
  <div class="ans" data-panel="{qid}">
    <div class="bar" dir="ltr"><span>correct <b>{E(ans)}</b></span><span class="verdict" data-verdict="{qid}"></span></div>
    <div class="rule1">{where}</div>
    <div class="self"><span class="ins">قيّم نفسك</span>
      <button class="btn-step" type="button" data-self="ok" data-for="{qid}">أجبتها صح</button>
      <button class="btn-step" type="button" data-self="no" data-for="{qid}">أجبتها غلط</button></div>
  </div>
</article>"""


LABEL_OURS = ('<span class="ins ours">زيادة · خيارات من عندنا</span>')


def mcq_block(qid, stem, opts, al, ans_text, why, where, meta, ours=False):
    o = []
    for letter, text in opts:
        o.append(f'<button class="opt" data-l="{letter}" data-q="{qid}">'
                 f'<span class="ltr">{letter}</span><span>{E(text)}</span></button>')
    steps = (f'<div class="more"><div class="ins">من الكتاب</div>'
             f'<div class="where">{E(where)}</div></div>'
             f'<button class="btn-step" data-more="{qid}">خطوة</button>')
    return f"""<article class="q" data-q="{qid}" data-ans="{E(ans_text)}" data-al="{E(al)}">
  <div class="meta"><span class="ins" dir="ltr">{E(meta)}</span>{LABEL_OURS if ours else ''}</div>
  <p class="stem">{E(stem)}</p>
  <div class="opts">{''.join(o)}</div>
  <div class="ans" data-panel="{qid}">
    <div class="bar" dir="ltr"><span>correct <b>{E(ans_text)}</b></span><span class="verdict" data-verdict="{qid}"></span></div>
    <div class="rule1">{why}</div>
    {steps}
  </div>
</article>"""


def _fn_parse(txt):
    """Book footnote list flattened by extraction: number + term + Arabic gloss."""
    marks = [(m.start(), m.end(), int(m.group(1))) for m in
             re.finditer(r"(?:(?<=\s)|^)(\d{1,2})\s+(?=[A-Za-z])", txt)]
    if len(marks) < 4:
        return None, None
    head = txt[:marks[0][0]].rstrip()
    items = []
    for i, (s, e, num) in enumerate(marks):
        end = marks[i + 1][0] if i + 1 < len(marks) else len(txt)
        seg = txt[e:end]
        gl = re.findall(r"\u202b(.*?)\u202c", seg)
        term = re.sub(r"\u202b.*?\u202c", "", seg)
        term = re.sub(r"[\u202b\u202c]", "", term)
        term = re.sub(r"[\s/]+", " ", term).strip(" .;,/")
        items.append((num, term, gl[0].strip() if gl else ""))
    items.sort(key=lambda x: x[0])
    return head, items


def _fn_html(items):
    rows = "".join(
        f'<div class="fnr"><span class="fnn">{n}</span><span class="fnt">{E(w)}</span>'
        + (f'<span class="fng" dir="rtl">{E(g)}</span>' if g
           else '<span class="fng fnnone" dir="rtl">الكتاب مش كاتب ترجمة</span>')
        + '</div>' for n, w, g in items)
    return ('<div class="fnlist"><div class="fnh"><span>FOOTNOTES</span>'
            f'<span class="fnh-ar">هوامش النص · {len(items)}</span></div>{rows}</div>')


CAPS_RE = re.compile(r"^((?:[A-Z][A-Z0-9\u2019'\-&/]{1,})(?:\s+(?:[A-Z][A-Z0-9\u2019'\-&/]{1,})){0,5})\s+(?=[A-Z0-9\u201c\"(])")


def _para(txt):
    """A line that is all caps becomes a small label, the rest is body text."""
    txt = (txt or "").strip()
    if not txt:
        return []
    m = CAPS_RE.match(txt)
    if m and len(m.group(1)) >= 4 and len(txt) - m.end() > 3:
        return [f'<div class="klabel" dir="ltr">{E(m.group(1))}</div>',
                flow(txt[m.end():].strip())]
    return [flow(txt)]


ARRE2 = re.compile(r"[\u0600-\u06FF\u0750-\u077F\uFB50-\uFDFF\uFE70-\uFEFF]")


def _cls(ch):
    if ARRE2.match(ch):
        return "ar"
    if re.match(r"[A-Za-z0-9]", ch):
        return "lat"
    return "neu"


def mix_html(text):
    """Each Arabic run isolated in its own RTL element; English stays in LTR flow."""
    text = text or ""
    runs, cur, buf = [], None, ""
    for ch in text:
        c = _cls(ch)
        if cur is None:
            cur, buf = c, ch
        elif c == cur:
            buf += ch
        else:
            runs.append([cur, buf])
            cur, buf = c, ch
    if buf:
        runs.append([cur, buf])
    merged = []
    for r in runs:
        if r[0] == "neu" and merged:
            if r[1].strip() in ("(", "\u201c", "\u2018"):
                merged.append([None, r[1]])
            else:
                merged[-1][1] += r[1]
        else:
            merged.append(list(r))
    for i, r in enumerate(merged):
        if r[0] is None:
            r[0] = next((x[0] for x in merged[i + 1:] if x[0]), "lat")
    joined = []
    for r in merged:
        if joined and joined[-1][0] == r[0]:
            joined[-1][1] += r[1]
        else:
            joined.append(list(r))
    merged = joined
    out = []
    for r in merged:
        if r[0] == "ar":
            s = r[1]
            lead = s[:len(s) - len(s.lstrip())]
            trail = s[len(s.rstrip()):]
            core = s.strip()
            out.append(lead + (f'<span class="ar" dir="rtl">{E(core)}</span>' if core else "") + trail)
        else:
            out.append(E(r[1]))
    return "".join(out)


def flow(txt):
    txt = (txt or "").strip()
    if not txt:
        return ""
    if txt.count("\u2022") >= 2:
        items = [x.strip() for x in txt.split("\u2022") if x.strip()]
        def _li(i):
            ar = len(ARRE2.findall(i))
            lat = len(re.findall(r"[A-Za-z]", i))
            cls = ' class="arp"' if ar > lat else ""
            return f"<li{cls}>{mix_html(i)}</li>"
        return '<ul class="blist" dir="ltr">' + "".join(_li(i) for i in items) + "</ul>"
    ar = len(ARRE2.findall(txt))
    lat = len(re.findall(r"[A-Za-z]", txt))
    cls = "bp arp" if ar > lat * 1.5 else "bp"
    return f'<p class="{cls}">{mix_html(txt)}</p>'


ITEM_SPLIT = re.compile(r"(?<=\s)(?=\d{1,2}\s+[A-Za-z])")
ITEM_ONE = re.compile(r"^\s*(\d{1,2})\s+([A-Za-z].*)$", re.S)
AR_ANY = re.compile(r"[\u0600-\u06FF]")


def _numbered(p):
    """Whole paragraph is numbered items? -> [(num, body)] else None."""
    parts = [x for x in ITEM_SPLIT.split(p or "") if x.strip()]
    if not parts:
        return None
    items = []
    for part in parts:
        m = ITEM_ONE.match(part)
        if not m:
            return None
        items.append((int(m.group(1)), m.group(2).strip()))
    return items


def _mtbl(items):
    rows = []
    for num, body in sorted(items, key=lambda x: x[0]):
        m = AR_ANY.search(body)
        if m:
            word = body[:m.start()].strip(" \u202b\u202c/")
            gloss = body[m.start():].strip(" \u202b\u202c")
        else:
            word, gloss = body.strip(" \u202b\u202c/"), ""
        cell = mix_html(gloss) if gloss else ""
        rows.append('<tr><td class="mn">%d</td><td class="mw">%s</td>'
                    '<td class="mg" dir="rtl">%s</td></tr>' % (num, mix_html(word), cell))
    return ('<div class="mtblwrap" dir="ltr"><table class="mtbl"><thead><tr><th>#</th>'
            '<th>Word</th><th style="text-align:right">Meaning</th></tr></thead><tbody>'
            + "".join(rows) + "</tbody></table></div>")



SUP_RE = re.compile(r"(?<=[A-Za-z])(\d{1,2})(?=\s|$|[.,;:)])")
RTL_RUN = re.compile(r"[\u202b\u202c]")
AR_RUN = re.compile(r"[\u0600-\u06FF][\u0600-\u06FF\s\u060c\u061f.,:/()\-]*")


def _sup(txt):
    """Footnote numbers printed against the word become superscripts."""
    return SUP_RE.sub(r"<sup>\1</sup>", txt)


def esc_paras_read(text):
    """Reading passage: the whole text in book order. JRE questions get their own box,
    footnote glossary goes into a box after the text, nothing is mixed into the body."""
    txt = text or ""
    fnrows = [l for l in txt.split("\n") if l.strip().startswith("§FN§")]
    txt = "\n".join(l for l in txt.split("\n") if not l.strip().startswith("§FN§"))
    txt = RTL_RUN.sub(" ", txt)
    txt = AR_RUN.sub(" ", txt)
    txt = re.sub(r"[ \t]+", " ", txt)
    paras = [p.strip() for p in re.split(r"\n\s*\n", txt) if p.strip()]
    body, fns = [], []
    for row in fnrows:
        parts = row.strip()[4:].strip().split("|")
        if len(parts) == 3:
            fns.append((parts[0].strip(), parts[1].strip(), parts[2].strip()))
    for p in paras:
        p = re.sub(r"\s+", " ", p).strip()
        if p.startswith("§JRE§"):
            body.append('<div class="jrebox"><div class="jrel">JRE question</div><p class="bp">'
                        + _sup(E(p[5:].strip())) + '</p></div>')
            continue
        if re.fullmatch(r"\d{1,2}\s+[A-Za-z][A-Za-z'\- ]{0,40}", p):
            continue
        body.append('<p class="bp">' + _sup(E(p)) + '</p>')
    if fns:
        rows = "".join('<div class="fnr"><span class="fnn">%s</span><span class="fnt">%s</span>'
                       '<span class="fng" dir="rtl">%s</span></div>' % (E(a), E(b), E(c))
                       for a, b, c in fns)
        body.append('<div class="fnlist"><div class="fnh"><span>Footnotes</span>'
                    '<span class="fnh-ar">%d</span></div>%s</div>' % (len(fns), rows))
    return "".join(body)


def esc_paras(text):
    import re as _re
    def _clean(s): return _re.sub(r"(?<=[A-Za-z])\d+(?=\s|$|[.,;:)])", "", s or "")
    paras = [p.strip() for p in _re.split(r"\n\s*\n", text or "") if p.strip()]
    out, buf = [], []

    def flush():
        if not buf:
            return
        ar = sum(1 for _n, b in buf if AR_ANY.search(b))
        if len(buf) >= 3 and ar * 2 >= len(buf):
            out.append(_mtbl(buf))
        else:
            for n, b in buf:
                out.extend(_para(_clean("%d %s" % (n, b))))
        del buf[:]

    for p in paras:
        nums = _numbered(p)
        if nums is not None:
            buf.extend(nums)
            continue
        flush()
        head, items = _fn_parse(p)
        if items:
            if head:
                out.extend(_para(_clean(head)))
            out.append(_fn_html(items))
        else:
            out.extend(_para(_clean(p)))
    flush()
    return "".join(out)


LABEL_RE = re.compile(r"^\s*(\d{1,2})\.\s+([A-Z][^.]{2,60})$")


def render_table_text(text):
    """PDF two-column tables come out interleaved; pair each label with its sentence."""
    labels, body = [], []
    for line in (text or "").split("\n"):
        s = line.strip()
        if not s:
            continue
        m = LABEL_RE.match(s)
        if m and len(s) < 72 and not s.endswith("."):
            labels.append(s)
        else:
            body.append(s)
    para = " ".join(body)
    sents = [x.strip() for x in re.split(r"(?<=[.!?])\s+", para) if x.strip()]
    if len(labels) == len(sents) + 1:
        labels = labels[1:]
    if labels and len(sents) == len(labels):
        rows = "".join(f'<div class="step"><span class="sn">{E(l)}</span><span class="st">{E(s)}</span></div>'
                       for l, s in zip(labels, sents))
        return f'<div class="steps">{rows}</div>'
    out = "".join(f'<p class="bp">{E(s)}</p>' for s in sents) if sents else ""
    if labels:
        out += '<div class="lbls">' + E(" · ".join(labels)) + "</div>"
    return out


SKIP_Q = {"10.vocab.138", "10.vocab.156", "5.vocab.169", "6.vocab.180", "6.vocab.203",
          "7.vocab.180", "7.vocab.202", "9.vocab.147", "9.vocab.168"}


def build_lesson(n, data, audio=None, dur=None, vocab_head=None, unit=1, lno=None):
    lno = lno or n
    les = data["lesson"]
    title = les["title"]
    qs = data["questions"]
    cats = {}
    for q in qs:
        cats.setdefault(q["category"], []).append(q)
    secs = [s for s in ORDER if cats.get(s) or (s == "grammar" and data.get("grammar"))]
    B3.SECTIONS = [(s, SEC_AR[s][0], s.title(), SEC_AR[s][1]) for s in secs]
    TOT = {s: len(cats.get(s, [])) for s in secs}
    gblocks = len(data.get("grammar") or [])
    total = sum(TOT.values())
    words = len(data["vocab"])
    qsec = {q["id"]: q["category"] for q in qs}
    B3.TOT = TOT
    B3.DATA = {"qsec": qsec, "tot": TOT, "words": words, "total": total}

    ldir = os.path.join(OUT, "l%d" % n)
    os.makedirs(ldir, exist_ok=True)

    # ---------- questions grouped by book section name
    def qgroups(cat, prefix):
        out, i = [], 0
        bysec = {}
        for _idx, q in enumerate(cats.get(cat, []), 1):
            # questions whose printed answer is "nothing": removed on the owner's decision
            if "%d.%s.%d" % (n, cat, _idx) in SKIP_Q:
                continue
            q["_idx"] = _idx
            bysec.setdefault(q["section"], []).append(q)
        for sname, items in bysec.items():
            pblock = ""
            rows = []
            for q in items:
                i = q["_idx"]
                _sp = f'<span dir="ltr">{E(sname)}</span>'
                _pn = pageno(q.get("page"))
                where = f'{_sp} · {_pn}' if _pn else _sp
                opts = [(o["letter"], o["text"]) for o in (q.get("options") or [])]
                ans = (q.get("answer") or "").strip()
                if opts:
                    letters = [l for l, t in opts]
                    m = re.match(r"^([A-Za-z]{1,3})\.\s*(.*)$", ans)
                    if not (m and m.group(1) in letters):
                        m = None
                    al = m.group(1) if m else next(
                        (l for l, t in opts if t.strip().lower() == ans.lower()), "")
                    # a-d answers show the text alone; True/False/NG answers keep the letter,
                    # because there the letter is the answer
                    atext = (m.group(2).strip() if (m and m.group(1).islower()) else ans) if m else ans
                    rows.append(mcq_block(f"{n}.{cat}.{q['_idx']}", q["wording"], opts, al, atext,
                                          "الإجابة من قسم <span dir=\"ltr\">%s</span>." % E(sname), where, f"Q{i:02d}",
                                          ours=bool(q.get("ours"))))
                else:
                    rows.append(open_block(f"{n}.{cat}.{q['_idx']}", q["wording"], ans,
                                           f'<span dir="ltr">{E(sname)}</span> · {pageno(q.get("page"))}',
                                           f"Q{i:02d}"))
            out.append(f'<div class="qgroup"><div class="qg-h"><span class="ins" dir="ltr">{E(sname)}</span>'
                       f'<span class="ins ar2 num">{len(items)} سؤال</span></div>{pblock}{"".join(rows)}</div>')
        return "".join(out)

    # ---------- vocab cards
    vrows = []
    for c in data["vocab"]:
        w = (c.get("as_printed") or c["word"]).strip()
        base = re.sub(r"\s*\(.*?\)\s*$", "", w).strip()
        pos = (c.get("pos") or "").strip()
        ar = (c.get("arabic") or "").strip()
        coll = c.get("collocations") or ""
        if isinstance(coll, list):
            coll = " · ".join(x for x in coll if x)
        coll = coll.strip()
        dfn = (c.get("definition") or "").strip()
        vrows.append(f"""<div class="vw" data-w="{E(base.lower())}">
  <div class="vtop"><span class="w">{E(base)}</span>{f'<span class="pos">{E(pos)}</span>' if pos else ''}<span class="known">عرفتها</span></div>
  {f'<div class="armean"><span class="arv">{E(ar)}</span><span class="src">من الكتاب</span></div>' if ar else ''}
  {f'<div class="ex">{E(c["example"])}</div>' if (c.get("example") or "").strip() else ''}
  {f'<div class="coll">{E(coll)}</div>' if coll not in ("", "-", "–") else ''}
  {f'<div class="dfn">{E(dfn)}</div>' if dfn else ''}
</div>""")
    vpages = sorted({c.get("page") for c in data["vocab"] if c.get("page")})
    vpr = f"pp{vpages[0]}-{vpages[-1]}" if len(vpages) > 1 else (f"p{vpages[0]}" if vpages else "")
    if vocab_head is not None:
        vocab_html = vocab_head + qgroups("vocab", "V")
    else:
        vocab_html = ('<div class="bpart"><div class="block-h"><span class="ins" dir="ltr">Vocabulary: word tables</span>'
                      f'<span class="ins">كتاب الشرح · {vpr}</span></div>'
                      f'<div class="vlist">{"".join(vrows)}</div></div>' + qgroups("vocab", "V"))

    # ---------- grammar
    gnote = (f'<div class="ins ar2" style="margin:2px 0 10px">{gblocks} قاعدة في هذا الدرس</div>'
             if gblocks else "")
    grammar_html = gnote + grammar_body(data) + qgroups("grammar", "G")

    # ---------- reading
    rd = data["reading"]
    reading_html = (f'<div class="bpart"><div class="block-h"><span class="ins" dir="ltr">{E(rd.get("title",""))}</span>'
                    f'<span class="ins">كتاب الشرح · {pageno(rd.get("page"))}</span></div>'
                    f'<div class="passage" dir="ltr" style="text-align:left">{esc_paras_read(rd.get("text"))}</div></div>'
                    + qgroups("reading", "R"))

    # ---------- listening
    ls = data.get("listening") or {}
    au = (f'<audio preload="metadata" src="{audio}"></audio>' if audio else "")
    listening_html = (f'<div class="bpart"><div class="block-h"><span class="ins" dir="ltr">{E(ls.get("title",""))}</span>'
                      f'<span class="ins">كتاب الشرح · {pageno(ls.get("page"))}</span></div>'
                      '<div class="player"><button class="pbtn" type="button">▶ تشغيل التسجيل</button>'
                      '<span class="pspeeds"><button type="button" data-rate="0.75">0.75×</button>'
                      '<button type="button" data-rate="1" class="on">1×</button>'
                      '<button type="button" data-rate="1.25">1.25×</button></span>'
                      + ((('<span class="pnote">تسجيل كامل · %s</span>' % dur) if dur else '<span class="pnote">تسجيل كامل</span>') if audio else '<span class="pnote">التسجيل لسه</span>')
                      + au + '</div>'
                      f'<div class="passage" dir="ltr" style="text-align:left">{esc_paras(ls.get("script"))}</div></div>'
                      + qgroups("listening", "L"))

    # ---------- skills
    sk = []
    for part in data.get("writing") or []:
        sk.append(f'<div class="bpart"><div class="block-h"><span class="ins" dir="ltr">Writing</span>'
                  f'<span class="ins">كتاب الشرح · {pageno(part.get("page"))}</span></div>{render_table_text(part.get("text"))}</div>')
    sp = data.get("speaking") or {}
    if sp.get("text"):
        sk.append(f'<div class="bpart"><div class="block-h"><span class="ins" dir="ltr">Speaking model</span>'
                  f'<span class="ins">كتاب الشرح · {pageno(sp.get("page"))}</span></div>{render_table_text(sp.get("text"))}</div>')
    skills_html = "".join(sk) + qgroups("skills", "S")

    FR = {"skills": skills_html, "grammar": grammar_html, "vocab": vocab_html,
          "reading": reading_html, "listening": listening_html}

    # ---------- lesson page
    rows = []
    for i, s in enumerate(secs, 1):
        label = f"{TOT[s]} سؤال" if TOT[s] else f"{gblocks} قاعدة"
        rows.append(f'<div class="lrow" data-sec="{s}"><span class="n">{i:02d}</span>'
                    f'<div class="mid"><div class="t">{SEC_AR[s][0]}<small>{label}</small></div>'
                    f'<div class="brow"><span class="bar"><i></i></span><span class="p" data-p>0%</span></div></div>'
                    f'<a class="go" data-golabel href="{s}.html">ابدأ</a></div>')
    body = f"""{B3.topbar('./index.html', f'الوحدة {unit} · الدرس {lno}', './', None, 'sections')}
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
    html = B3.finish(f"الدرس {lno} — {title}", body)
    open(os.path.join(ldir, "index.html"), "w").write(html.replace("</body>", "<script>" + OPEN_JS + "</script></body>"))

    # ---------- section pages
    for i, s in enumerate(secs, 1):
        extra = ""
        if s == "vocab":
            extra = ('<div class="ins ar2" style="margin:2px 0 10px">دوس على الكلمة لما تحس إنك عرفتها، '
                     'هتتشال من كلمات المراجعة</div>')
        body = f"""{B3.topbar('./index.html', f'الوحدة {unit} · الدرس {lno}', './', s, 'sections')}
<div class="wrap">
 <div class="shead">
   <div class="lab">القسم <span class="num">{i}</span> من <span class="num">{len(secs)}</span></div>
   <h1>{SEC_AR[s][0]}</h1>
   <div class="ssub">{SEC_AR[s][1]}</div>
 </div>
 {extra}
 {FR[s]}
</div>
<div class="secfoot"><div class="sfin" data-sec="{s}">
 <span class="pct" data-p>0%</span>
 <span class="bar"><i></i></span>
 <button class="sdone" id="sdone" data-id="{s}">خلصت القسم</button>
</div></div>"""
        html = B3.finish(f"{SEC_AR[s][0]} — الدرس {lno}", body)
        open(os.path.join(ldir, s + ".html"), "w").write(html.replace("</body>", "<script>" + OPEN_JS + "</script></body>"))
    return TOT, total, secs


OPEN_JS = r"""
(function(){
var S=null;try{S=JSON.parse(localStorage.getItem('eng2.v2')||'{}');}catch(e){S={};}
S.q=S.q||{};S.v=S.v||{};
function save(){try{localStorage.setItem('eng2.v2',JSON.stringify(S));}catch(e){}}
Array.prototype.forEach.call(document.querySelectorAll('.qopen'),function(q){
  var id=q.getAttribute('data-q'), panel=q.querySelector('[data-panel]'), rev=q.querySelector('.rev');
  if(!rev||!panel)return;
  function show(){panel.style.display='block';q.classList.add('revealed');}
  if(S.q[id])show();
  rev.addEventListener('click',show);
  Array.prototype.forEach.call(q.querySelectorAll('[data-self]'),function(b){
    b.addEventListener('click',function(){
      S.q[id]={a:'self',ok:b.getAttribute('data-self')==='ok',t:Date.now()};save();
      var v=q.querySelector('[data-verdict]');
      if(v)v.textContent=b.getAttribute('data-self')==='ok'?'إجابتك صح':'إجابتك غلط';
      Array.prototype.forEach.call(q.querySelectorAll('[data-self]'),function(x){x.classList.remove('on');});
      b.classList.add('on');
    });
  });
});
})();
"""

H4_RE = re.compile(r"^([A-Z][^.]{2,44}?)\s{2,}(.+)$", re.S)


def render_blocks(blocks):
    """Grammar blocks in book order: text paragraphs and real tables."""
    out = []
    for b in blocks or []:
        if b.get("kind") == "table":
            hdrs = b.get("headers") or []
            rows = b.get("rows") or []
            th = "".join(f"<th>{E(h)}</th>" for h in hdrs)
            def _cell(i, c):
                lab = (hdrs[i] if i < len(hdrs) else "").strip().replace('"', "&quot;")
                return f'<td data-l="{lab}">{E(c)}</td>'
            trs = "".join("<tr>" + "".join(_cell(i, c) for i, c in enumerate(r)) + "</tr>" for r in rows)
            out.append(f'<div class="gtblwrap" dir="ltr"><table class="gtbl"><thead><tr>{th}</tr></thead>'
                       f'<tbody>{trs}</tbody></table></div>')
            continue
        txt = (b.get("text") or "").strip()
        if not txt:
            continue
        for para in re.split(r"\n\s*\n", txt):
            para = para.strip()
            if not para:
                continue
            m = H4_RE.match(para)
            if m and len(m.group(1)) < 45:
                out.append(f'<h4 class="bh4">{E(m.group(1))}</h4>')
                para = m.group(2).strip()
            out.append(flow(para))
    return "".join(out)


def grammar_body(data):
    parts = []
    for part in data["grammar"]:
        blocks = part.get("blocks") or []
        title = part.get("title") or ""
        if not blocks:
            parts.append(f'<div class="bpart"><div class="block-h">'
                         f'<span class="ins">كتاب الشرح · {pageno(part.get("page"))}</span>'
                         f'<span class="ins" dir="ltr">{E(title)}</span></div></div>')
            continue
        parts.append(f'<div class="bpart"><div class="block-h">'
                     f'<span class="ins">كتاب الشرح · {pageno(part.get("page"))}</span>'
                     f'<span class="ins" dir="ltr">{E(title)}</span></div>{render_blocks(blocks)}</div>')
    return "".join(parts)
