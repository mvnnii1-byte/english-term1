# -*- coding: utf-8 -*-
"""Unit-level Story section: one page per chapter of The Lost World.

Order follows the book: characters, timeline, words from the chapter, the
chapter text, the Think in English block, then the chapter's questions with
their answers behind the same reveal the section pages use.
"""
import json, os, re, sys, html as H

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build3 as B3
import build4 as B4
import build5 as B5

E = lambda s: H.escape(str(s), quote=False)
EQ = lambda s: H.escape(str(s), quote=True)   # attribute values: a printed quotation mark must not cut the attribute short
OUT = os.path.join(HERE, "out")

CH = {1: "/downloads/story-chapter1-908e8475.json",
      2: "/downloads/story-chapter2-4d4b3e9c.json",
      3: "/downloads/story-chapter3-c844e546.json",
      4: "/downloads/story-chapter4-bf1c17bb.json",
      5: "/downloads/story-chapter5-a90f89b1.json",
      6: "/downloads/story-chapter6-cd587285.json",
      7: "/downloads/story-chapter7-b38f2464.json",
      8: "/downloads/story-chapter8-e3d7f43d.json",
      9: "/downloads/story-chapter9-d5099421.json",
      10: "/downloads/story-chapter10-06b7e228.json"}
CH1 = CH[1]
WORDFILES = {1: "/downloads/story-chapter1-words-d778c7d4.json",
             2: "/downloads/story-chapter2-words-08b073e0.json",
             3: "/downloads/story-chapter3-words-9548dedb.json",
             4: "/downloads/story-chapter4-words-d13386e9.json",
             5: "/downloads/story-chapter5-words-e73d29f6.json",
             6: "/downloads/story-chapter6-words-b732049a.json",
             7: "/downloads/story-chapter7-words-e209a7d9.json",
             8: "/downloads/story-chapter8-words-23930aa7.json",
             9: "/downloads/story-chapter9-words-1c5ecf38.json",
             10: "/downloads/story-chapter10-words-951d3bc0.json"}
# the story book's own engravings: opening image, inline image and the paragraph it illustrates
BOOKFIGS = {
    1: dict(open="sb_ch1_a.jpg", inline="sb_ch1_b.jpg",
            after="The next evening I went straight to my editor",
            cap_open="كتاب القصة · ص2 · Malone and Gladys in her drawing room",
            cap_inline="كتاب القصة · ص3 · Challenger's crowded study"),
    2: dict(open="sb_ch2_a.jpg", inline="sb_ch2_b.jpg", after_kw="map",
            cap_open="كتاب القصة · ص10 · Malone thrown out of Challenger's house",
            cap_inline="كتاب القصة · ص11 · Challenger shows Malone the map of the plateau"),
    3: dict(open="sb_ch3_a.jpg", inline="sb_ch3_b.jpg", after_kw="deck",
            cap_open="كتاب القصة · ص18 · The lecture hall: Challenger and Professor Summerlee",
            cap_inline="كتاب القصة · ص19 · The expedition on the deck of the ship"),
    4: dict(open="sb_ch4_a.jpg", inline="sb_ch4_b.jpg", after_kw="cliff",
            cap_open="كتاب القصة · ص26 · The Esmeralda on the Amazon",
            cap_inline="كتاب القصة · ص27 · The expedition at the edge of the plateau"),
    6: dict(open="sb_ch6_a.jpg", inline="sb_ch6_b.jpg", after='Challenger, Summerlee, and Lord John had',
            cap_open="كتاب القصة · ص42 · Malone watches a stegosaurus by the lake at night",
            cap_inline="كتاب القصة · ص43 · The explorers flee a dinosaur through the jungle at night"),
    7: dict(open="sb_ch7_a.jpg", inline="sb_ch7_b.jpg", after='The rescued prisoners called themselves ',
            cap_open="كتاب القصة · ص50 · Ape-men guard the captured Challenger and Summerlee",
            cap_inline="كتاب القصة · ص51 · Lord John and Malone aim their rifles at the ape-man chief"),
    8: dict(open="sb_ch8_a.jpg", inline="sb_ch8_b.jpg", after='They moved with frightening speed.',
            cap_open="كتاب القصة · ص58 · The battle: the explorers fire on the ape-men beside the Accala warriors",
            cap_inline="كتاب القصة · ص59 · A long-necked creature rises from the lake"),
    9: dict(open="sb_ch9_a.jpg", inline="sb_ch9_b.jpg", after='“The moon!” Lord John cried.',
            cap_open="كتاب القصة · ص66 · Challenger tests the balloon rope in the open air",
            cap_inline="كتاب القصة · ص67 · The explorers climb down from the cave mouth on a rope"),
    10: dict(open="sb_ch10_a.jpg", inline="sb_ch10_b.jpg", after='“Perhaps I learned that I wanted a quiet',
            cap_open="كتاب القصة · ص74 · The pterodactyl escapes the crate in the lecture hall",
            cap_inline="كتاب القصة · ص75 · Malone on the Thames embankment, home at last"),
    5: dict(open="sb_ch5_a.jpg", inline="sb_ch5_b.jpg", after_kw="pterodactyl",
            cap_open="كتاب القصة · ص34 · Watching the dinosaurs from the bushes",
            cap_inline="كتاب القصة · ص35 · Pterodactyls attack the expedition"),
}
FIRST_DIR = {1: 1, 2: 5, 3: 9, 4: 13, 5: 17}
FILES = [CH[n] for n in sorted(CH)]


def load(path):
    d = json.load(open(path))
    d["_path"] = path
    return d


def _clean(t):
    # the extractor moves the shadda in "علّل"; restore the printed word
    t = (t or "").replace("ع ّل", "علّل")
    # the printed page carries a "NOTES" marker and its page number; drop both
    t = re.sub(r"\s*N\s?O\s?T\s?E\s?S\b\s*\d*", "", t)
    return re.sub(r"\s{2,}", " ", t).strip()


def _ans(q):
    """The book answer, without the printed NOTES marker, page number or re-stated question."""
    a = _clean(q.get("answer") or "")
    qq = _clean(q.get("text") or "")
    n, m = 0, min(len(a), len(qq))
    while n < m and a[n].lower() == qq[n].lower():
        n += 1
    if n >= 40:                      # the answer opens by repeating the question
        a = a[n:]
        a = re.sub(r"^[\s.,:;]+", "", a)
    a = re.sub(r"^\d{1,3}\s+", "", a)              # page number glued to the front
    a = re.sub(r"\s+\d{1,3}$", "", a)              # page number glued to the end
    a = re.sub(r"^(Justify|Explain|Support your answer|Give evidence)\s*[:.]\s*", "", a, flags=re.I)
    a = re.sub(r"^\d{1,3}\s+", "", a)
    return a.strip()


def words_html(d):
    """Word block: the book's definition as printed, plus our Arabic, example and family."""
    f = WORDFILES.get(d["chapter"])
    if not f or not os.path.exists(f):
        return None
    w = json.load(open(f))["words"]
    rows = []
    for word, v in w.items():
        der = [x for x in (v.get("derivatives") or []) if x]
        ar = (v.get("arabic") or "").strip()
        derh = ('<div class="wder"><span class="wl">عائلة الكلمة</span> %s</div>'
                % E(" · ".join(der))) if der else ""
        rows.append('<div class="stli"><div class="stx">'
                    f'<b>{E(word)}<span class="war">{E(ar)}</span></b>'
                    f'<p>{E(v.get("definition") or "")}</p>'
                    f'{f"<p class=wex>{E(v.get(chr(101) + chr(120) + chr(97) + chr(109) + chr(112) + chr(108) + chr(101)) or chr(39)+chr(39))}</p>" if False else ""}'
                    f'{("<p class=wex>" + E(v.get("example")) + "</p>") if v.get("example") else ""}'
                    f'{derh}</div></div>')
    note = ('<div class="ins" style="margin-bottom:10px">'
            'الزيادة · العربي والمثال وعائلة الكلمة من عندنا · التعريف زي ما هو في الكتاب</div>')
    return note + "".join(rows)


def blk(en, src, body):
    return ('<div class="bpart"><div class="block-h">'
            f'<span class="ins">{E(src)}</span>'
            f'<span class="ins" dir="ltr">{E(en)}</span></div>{body}</div>')


def _rows(items, numbered=True, bold=False):
    out = []
    for i, it in enumerate(items, 1):
        n = f'<span class="n">{i:02d}</span>' if numbered else ""
        if bold:
            if isinstance(it, str):
                inner = f'<b>{E(it)}</b>'
            else:
                inner = f'<b>{E(it.get("name"))}</b><p>{E(it.get("description") or "")}</p>'
        else:
            inner = f'<p>{E(it["text"])}</p>'
        out.append(f'<div class="stli">{n}<div class="stx">{inner}</div></div>')
    return "".join(out)


def _think(items):
    out = []
    for i, t in enumerate(items, 1):
        t = _clean(t)
        if ": " in t:
            anch, rest = t.split(": ", 1)
            inner = f'<span class="anch" dir="ltr">{E(anch)}</span><p>{E(rest)}</p>'
        else:
            inner = f'<p>{E(t)}</p>'
        out.append(f'<div class="stli"><span class="n">{i:02d}</span>'
                   f'<div class="stx">{inner}</div></div>')
    return "".join(out)


def _opts(q):
    out = []
    for o in q.get("options") or []:
        m = re.match(r"^\s*([a-dA-D])[\.\)]\s*(.*)$", o)
        letter, text = (m.group(1).lower(), m.group(2)) if m else ("", o)
        out.append((letter, text))
    return out


def _q_open(q, meta):
    qid = q["id"]
    return f"""<article class="q qopen" data-q="{E(qid)}" data-kind="open">
  <div class="meta"><span class="ins" dir="ltr">{E(meta)}</span><span class="ins">إجابة من كتاب الإجابات</span></div>
  <p class="stem">{E(_clean(q["text"]))}</p>
  <button class="btn-step rev" type="button">شوف إجابة الكتاب</button>
  <div class="ans" data-panel="{E(qid)}">
    <div class="bar" dir="ltr"><span>correct <b>{E(_ans(q))}</b></span><span class="verdict" data-verdict="{E(qid)}"></span></div>
    <div class="self"><span class="ins">قيّم نفسك</span>
      <button class="btn-step" type="button" data-self="ok" data-for="{E(qid)}">أجبتها صح</button>
      <button class="btn-step" type="button" data-self="no" data-for="{E(qid)}">أجبتها غلط</button></div>
  </div>
</article>"""


def _q_mcq(q, meta):
    qid = q["id"]
    al = (q.get("answer_letter") or "").strip().lower()
    opts = "".join(f'<button class="opt" data-l="{E(l)}" data-q="{E(qid)}">'
                   f'<span class="ltr">{E(l)}</span><span>{E(t)}</span></button>' for l, t in _opts(q))
    return f"""<article class="q" data-q="{EQ(qid)}" data-ans="{EQ(_ans(q))}" data-al="{EQ(al)}">
  <div class="meta"><span class="ins" dir="ltr">{E(meta)}</span></div>
  <p class="stem">{E(_clean(q["text"]))}</p>
  <div class="opts">{opts}</div>
  <div class="ans" data-panel="{E(qid)}">
    <div class="bar" dir="ltr"><span>correct <b>{E(_ans(q))}</b></span><span class="verdict" data-verdict="{E(qid)}"></span></div>
  </div>
</article>"""


def questions_html(d):
    order, groups = [], {}
    for q in d["questions"]:
        s = q["section"]
        if s not in groups:
            groups[s] = []
            order.append(s)
        groups[s].append(q)
    parts = []
    for s in order:
        qs = groups[s]
        blocks = []
        for i, q in enumerate(qs, 1):
            meta = "Q%02d" % i
            blocks.append(_q_mcq(q, meta) if (q.get("options") or []) else _q_open(q, meta))
        parts.append('<div class="qgroup"><div class="qg-h">'
                     f'<span class="ins" dir="ltr">{E(_clean(s))}</span>'
                     f'<span class="ins ar2 num">{len(qs)} سؤال</span></div>'
                     + "".join(blocks) + "</div>")
    return "".join(parts)


def chapter_body(d):
    n = d["chapter"]
    src = "كتاب القصة · الفصل %d" % n
    parts = []
    if d.get("characters"):
        parts.append(blk("Characters", src, _rows(d["characters"], bold=True)))
    if d.get("timeline"):
        parts.append(blk("Timeline", src, _rows(d["timeline"])))
    wh = words_html(d)
    if wh:
        parts.append(blk("Words from the Chapter", src, wh))
    elif d.get("words"):
        cards = "".join(B5.card({"word": w["word"], "definition": w.get("definition") or ""},
                                show_noar=False) for w in d["words"])
        parts.append(blk("Words from the Chapter", src, f'<div class="vlist">{cards}</div>'))
    if d.get("paragraphs"):
        bf = BOOKFIGS.get(n) or {}
        done = [False]
        ps = ""
        for p in d["paragraphs"]:
            if not p.strip():
                continue
            ps += f"<p>{E(p.strip())}</p>"
            hit = (bf.get("after") and bf["after"] in p) or \
                  (bf.get("after_kw") and bf["after_kw"] in p.lower() and not done[0])
            if hit:
                done[0] = True
            if bf.get("inline") and hit:
                ps += ('<figure class="fig figb"><img src="../img/%s" alt="" loading="lazy">'
                       '<figcaption>%s</figcaption></figure>' % (bf["inline"], E(bf.get("cap_inline") or "")))
        if bf.get("inline") and not done[0]:
            ps += ('<figure class="fig figb"><img src="../img/%s" alt="" loading="lazy">'
                   '<figcaption>%s</figcaption></figure>' % (bf["inline"], E(bf.get("cap_inline") or "")))
        parts.append(blk("The Chapter", src,
                         f'<div class="passage" dir="ltr" style="text-align:left">{ps}</div>'))
    if d.get("think_in_english"):
        parts.append(blk("Think in English", src, _think(d["think_in_english"])))
    parts.append(questions_html(d))
    return "".join(parts)


def chapter_html(d):
    n = d["chapter"]
    sec = "story%d" % n
    nq = len(d["questions"])
    bf = BOOKFIGS.get(n) or {}
    openfig = ('<figure class="fig figopen"><img src="../img/%s" alt="" loading="lazy">'
               '<figcaption>%s</figcaption></figure>'
               % (bf["open"], E(bf.get("cap_open") or ""))) if bf.get("open") else ""
    u = d.get("unit")
    if u and u > 5:
        u = None
    if u:
        B3.use_unit(u)
    bar = f'الوحدة {u} · القصة' if u else 'القصة'
    lab = f'الوحدة {u} · القصة · الفصل <span class="num">{n}</span>' if u else f'القصة · الفصل <span class="num">{n}</span>'
    body = f"""{B3.topbar('index.html', bar, '../', None, 'lessons')}
<div class="wrap">
 <div class="shead">
   <div class="lab">{lab}</div>
   <h1>القصة</h1>
   <div class="ssub">The Lost World · <span dir="ltr">{E(d["title"])}</span> · <span class="num">{nq}</span> سؤال · حلّيت <span class="num" data-ch-done="{n}">0</span></div>
 </div>
 {openfig}
 {chapter_body(d)}
</div>
<div class="secfoot"><div class="sfin" data-sec="{sec}">
 <span class="pct" data-p>0%</span>
 <span class="bar"><i></i></span>
 <button class="sdone" id="sdone" data-id="{sec}">خلصت الفصل</button>
</div></div>"""
    qsec = {q["id"]: sec for q in d["questions"]}
    data = {"qsec": qsec, "tot": {sec: nq}, "words": len(d.get("words") or []), "total": nq}
    keep = B3.DATA
    B3.DATA = data
    try:
        html = B3.finish("القصة · الفصل %d — The Lost World" % n, body)
    finally:
        B3.DATA = keep
    return html.replace("</body>", "<script>" + B4.OPEN_JS + "</script></body>")


# --------------------------------------------------------------- page pieces
def vocab_block(d):
    """The chapter's words as their own labelled group at the end of the vocabulary page."""
    body = words_html(d)
    if body is None:
        cards = "".join(B5.card({"word": w["word"], "definition": w.get("definition") or ""},
                                show_noar=False) for w in d["words"])
        body = f'<div class="vlist">{cards}</div>'
    return ('<div class="tb" id="tsx"><div class="block-h">'
            f'<span class="ins">كتاب القصة · الفصل {d["chapter"]}</span>'
            '<span class="ins" dir="ltr">Words from the Chapter</span></div>'
            f'{body}</div>')


def vocab_chip(d):
    return ('<a href="#tsx" class="wide">كلمات الشابتر · الفصل %d'
            '<span class="n">%d</span></a>' % (d["chapter"], len(d["words"])))


def patch_vocab(h, d):
    if 'id="tsx"' in h:
        return h
    i = h.find('<div class="tbar" dir="ltr">')
    if i >= 0:
        j = h.find("</div>", i)
        h = h[:j] + vocab_chip(d) + h[j:]
    k = h.find('<div class="qgroup"')
    if k < 0:
        return h
    return h[:k] + vocab_block(d) + h[k:]


def unit_card(d):
    return ('<div class="kcard storycard"><div class="kh"><div class="kt">الوحدة %d · القصة</div>'
            '<div class="kp">%d سؤال</div></div>'
            '<div class="ke" dir="ltr">The Lost World · Chapter %d — %s</div>'
            '<div class="ka">شخصيات · تايم لاين · كلمات · نص الفصل · أسئلة</div>'
            '<a class="btn" href="story/ch%d.html">افتح الفصل</a></div>'
            % (d["unit"], len(d["questions"]), d["chapter"], E(d["title"]), d["chapter"]))


def patch_unit(h, d):
    """The chapter is a whole section of the book: it goes first, above the lessons."""
    if 'storycard' in h:
        return h
    i = h.find('<div class="kcard">')
    if i < 0:
        return h
    return h[:i] + unit_card(d) + h[i:]


TITLES = {1: "A Dream of Adventure", 2: "Professor Challenger's Secret", 3: "The Expedition Is Chosen",
          4: "Into the Unknown", 5: "Trapped in the Lost World", 6: "Malone's Night Adventure",
          7: "Prisoners of the Ape-Men", 8: "The Battle for the Plateau", 9: "The Hidden Way Home",
          10: "Proof Before the World"}


def _meta(d):
    """Only the parts this chapter really has."""
    parts = []
    if d.get("characters"):
        parts.append("شخصيات")
    else:
        parts.append("شخصيات (مفيش جديد)")
    if d.get("timeline"):
        parts.append("تايم لاين")
    if d.get("words"):
        parts.append("كلمات")
    if d.get("paragraphs"):
        parts.append("نص الفصل")
    parts.append("أسئلة")
    return " · ".join(parts)


def _card(n, d, quiet=False):
    style = ' style="border:0;background:transparent;padding:0 2px 6px"' if quiet else ''
    btn = (' style="background:transparent;border:1px solid var(--line2);color:var(--ink);font-weight:500"'
           if quiet else '')
    return ('<div class="kcard"%s><div class="kh"><div class="kt">الفصل <span class="num">%d</span></div>'
            '<div class="kp"><span class="num" data-ch-done="%d">0</span> / %d سؤال</div></div>'
            '<div class="ke" dir="ltr">The Lost World · Chapter %d — %s</div>'
            '<div class="ka">%s</div>'
            '<a class="btn" href="ch%d.html"%s>افتح الفصل</a></div>'
            % (style, n, n, len(d["questions"]), n, E(d["title"]), _meta(d), n, btn))


def index_html(live):
    """Five chapters are the term's course, one per unit; the other five are extras."""
    term = [n for n in range(1, 6) if live.get(n)]
    extra = [n for n in range(6, 11) if live.get(n)]
    tq = sum(len(live[n]["questions"]) for n in term)
    body = ('<div class="wrap dwrap"><div class="dhead"><h1>القصة</h1>'
            '<div class="dsub">The Lost World · <span class="num">%d</span> فصول · '
            '<span class="num">%d</span> سؤال · حلّيت <span class="num" data-story-all>0</span> من '
            '<span class="num" data-story-all-total>%d</span></div></div>'
            '<div class="lab" style="margin:22px 0 10px">فصول الترم ده · خمس فصول · فصل لكل وحدة · '
            '<span class="num" data-story-done>0</span> من <span class="num">%d</span> سؤال</div>'
            % (len(term), tq, tq + sum(len(live[n]["questions"]) for n in extra), tq))
    body += '<div class="chgrid">' + "".join(_card(n, live[n]) for n in term) + '</div>'
    if extra:
        eq = sum(len(live[n]["questions"]) for n in extra)
        body += ('<div style="border-top:1px solid var(--line);margin:34px 0 0"></div>'
                 '<div class="lab" style="margin:24px 0 6px">فصول إضافية</div>'
                 '<div class="dnote">مش في منهج الترم الأول — من نفس الكتاب، للمراجعة أو لو حبيت تقراها. '
                 '<span class="num">%d</span> سؤال.</div>' % eq)
        body += '<div class="chgrid">' + "".join(_card(n, live[n], quiet=True) for n in extra) + '</div>'
    body += '</div>'
    keep = B3.DATA
    B3.DATA = {"qsec": {}, "tot": {}, "words": 0, "total": 0}
    try:
        html = B3.finish("القصة — The Lost World", body)
    finally:
        B3.DATA = keep
    return html


def run(out):
    chs = [load(f) for f in FILES]
    os.makedirs(os.path.join(out, "story"), exist_ok=True)
    n = 0
    for d in chs:
        open(os.path.join(out, "story", "ch%d.html" % d["chapter"]), "w",
             encoding="utf-8").write(chapter_html(d))
        n += 1
    open(os.path.join(out, "story", "index.html"), "w", encoding="utf-8").write(
        index_html({d["chapter"]: d for d in chs}))
    for d in chs:
        u = d["unit"]
        if u and u > 5:
            continue
        vp = os.path.join(out, "l%d" % FIRST_DIR.get(u, 1), "vocab.html")
        if os.path.exists(vp):
            h = open(vp, encoding="utf-8").read()
            open(vp, "w", encoding="utf-8").write(patch_vocab(h, d))
        up = os.path.join(out, "unit%d.html" % u)
        if os.path.exists(up):
            h = open(up, encoding="utf-8").read()
            open(up, "w", encoding="utf-8").write(patch_unit(h, d))
    return n


if __name__ == "__main__":
    print("story", run(OUT))
