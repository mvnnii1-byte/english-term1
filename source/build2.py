# -*- coding: utf-8 -*-
"""Build the lesson-1 page and the dashboard in the settled monochrome direction."""
import json, os, re, sys, html as H

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "page"))
import newdata as N
from css import CSS
from content.l1_ipa import IPA, AR_FIX

E = lambda s: H.escape(str(s), quote=False)

ARRE = re.compile(r'[\u0600-\u06FF]')


def is_debris(t):
    t = (t or "").strip()
    if not t or len(t) <= 3:
        return True
    if not re.search(r'[A-Za-z\u0600-\u06FF]', t):
        return True
    if re.match(r'^N\s*O\s*T\s*E\s*S$', t, re.I):
        return True
    if re.match(r'^[\u2039\u203A]\d{1,2}[\u2039\u203A]\s*\S+\s*$', t):
        return True
    if len(t) < 60 and (re.match(r'^[.)\u00BB\u00AB]\s*', t) or t.endswith("))") or re.search(r'\s\.\s', t)):
        return True
    if ARRE.search(t) and not re.search(r'[A-Za-z]', t) and len(t) < 45 and not re.search(r'[.:!?\u061F]$', t):
        return True
    return False


SENT_END = re.compile(r'[.!?\u061F:"\u201d\u2019)\]]$')


def clean_blocks(blocks, skip_jre=False, stop_at_table=False):
    """Join paragraphs the PDF split mid-sentence; drop extraction debris."""
    out = []
    for blk in blocks:
        k = blk.get("k")
        if k == "table":
            if stop_at_table:
                break
            out.append({"k": "table", "rows": blk.get("rows"), "page": blk.get("page")})
            continue
        if k != "p":
            continue
        t = (blk.get("t") or "").strip()
        if not t:
            continue
        if re.match(r'^N\s*O\s*T\s*E\s*S$', t, re.I):
            continue
        if re.match(r'^[\u2039\u203A]\d{1,2}[\u2039\u203A]\s*\S+\s*$', t):
            continue
        if skip_jre and t.upper().startswith("JRE QUESTION"):
            continue
        if is_debris(t):
            continue
        t = re.sub(r'\s{2,}', ' ', t).strip()
        if (out and out[-1]["k"] == "p" and not SENT_END.search(out[-1]["t"])
                and not re.match(r'^[•✓✗]', out[-1]["t"]) and not re.match(r'^[•✓✗]', t)):
            out[-1]["t"] = out[-1]["t"] + " " + t
        else:
            out.append({"k": "p", "t": t, "page": blk.get("page")})
    return out


def render_table(rows):
    if not rows:
        return ""
    head, body = rows[0], rows[1:]
    hdr = (all(len((c or "").split()) <= 3 for c in head) and any((c or "").strip() for c in head)
           and not re.match(r'^\d{1,2}\s+[A-Za-z]', (head[0] or "").strip()))
    ar_head = sum(1 for c in head if ARRE.search(c or "")) > len(head) / 2
    out = [f'<div class="tblwrap"><table class="tbl" dir="{"rtl" if ar_head else "ltr"}">']
    if hdr:
        out.append("<thead><tr>" + "".join(f"<th>{E(c)}</th>" for c in head) + "</tr></thead>")
    out.append("<tbody>")
    rows_to_render = list(body) if hdr else list(rows)
    merged = []
    for r in rows_to_render:
        if merged:
            prev = merged[-1]
            a = (prev[0] or "").strip()
            nxt = (r[0] or "").strip()
            if (len(prev) == len(r) and len(prev) > 1 and len(a) > 15 and nxt[:1].islower()
                    and not re.search(r'[.!?:;\u061F\u061B]$', a)):
                merged[-1] = [(prev[i] or "") + " " + (r[i] or "") for i in range(len(r))]
                continue
        merged.append(list(r))
    for r in merged:
        cells = []
        for i, c in enumerate(r):
            lab = (head[i] or "").strip() if hdr and i < len(head) else ""
            lab = lab.replace('"', "&quot;")
            cells.append(f'<td data-l="{lab}">{E(c)}</td>')
        out.append("<tr>" + "".join(cells) + "</tr>")
    out.append("</tbody></table></div>")
    return "".join(out)


def render_block(b):
    if b["k"] == "table":
        return render_table(b["rows"])
    t = b.get("t") or ""
    if b["k"] == "h4":
        return f'<h4 class="bh4">{E(t)}</h4>'
    cls = "bp"
    if t.startswith("•"):
        cls += " bul"
    if re.match(r'^(Key idea|JRE QUESTION|THINK IN ENGLISH|ACADEMIC DEFINITION|REMEMBER|Method:)', t):
        cls += " callout"
    if t.startswith("✗"):
        cls += " xbad"
    elif t.startswith("✓"):
        cls += " xgood"
    tt = t[1:].strip() if t[:1] in "•✗✓" else t
    h = E(tt)
    h = re.sub(r'\u2039(\d{1,2})\u203A', r'<sup>\1</sup>', h)
    return f'<p class="{cls}">{h}</p>'


def book_part(sec, label=None):
    pgs = sorted({b.get("page") for b in sec["blocks"] if b.get("page")})
    pr = ""
    if pgs:
        pr = f"p{pgs[0]}" if len(pgs) == 1 else f"pp{pgs[0]}-{pgs[-1]}"
    title = re.sub(r'^\d+\.\s*', '', sec["title"]).strip()
    out = [f'<div class="bpart"><div class="block-h"><span class="ins" dir="ltr">{E(label or title)}</span>'
           f'<span class="ins">كتاب الشرح · {pr}</span></div>']
    for b in sec["blocks"]:
        if b["k"] != "table" and is_debris(b.get("t")):
            continue
        out.append(render_block(b))
    out.append("</div>")
    return "".join(out)




def ar(txt):
    return f'<div class="ar">{E(txt)}</div>'


def en(txt):
    return f'<div style="direction:ltr;text-align:left">{E(txt)}</div>'


def q_block(qid, stem, opts, ans, why, where, rule, meta, num=None, ans_text="", meaning=""):
    """One question that opens in place."""
    letters = [l for l, t in opts]
    atxt = str(ans).strip()
    al = ans if ans in letters else next((l for l, t in opts if str(t).strip() == atxt), "")
    o = []
    for letter, text in opts:
        o.append(f'<button class="opt" data-l="{letter}" data-q="{qid}">'
                 f'<span class="ltr">{letter}</span><span>{E(text)}</span></button>')
    steps = ""
    if where:
        steps = (f'<div class="more"><div class="ins">من الكتاب</div>'
                 f'<div class="where">{E(where)}</div></div>'
                 f'<button class="btn-step" data-more="{qid}">خطوة</button>')
    return f"""<article class="q" data-q="{qid}" data-ans="{E(ans)}" data-al="{E(al)}">
  <div class="meta"><span class="ins" dir="ltr">{E(meta)}</span></div>
  <p class="stem">{E(stem)}</p>
  <div class="opts">{''.join(o)}</div>
  <div class="ans" data-panel="{qid}">
    <div class="bar" dir="ltr"><span>correct <b>{E(ans_text or ans)}</b></span><span class="verdict" data-verdict="{qid}"></span></div>
    {f'<div class="meaning">{E(meaning)}</div>' if meaning else ''}
    <div class="rule1">{E(rule)}</div>
    <div class="why" dir="ltr">{E(why)}</div>
    {steps}
  </div>
</article>"""


def build():
    unit, L, auth = N.load()
    cards, syn, fam, pat, use, pair = N.vocab_json(auth)
    for c in cards:
        if c["w"] in AR_FIX:
            c["ar"] = AR_FIX[c["w"]]
        base = re.sub(r"\s*\(.*?\)\s*$", "", c["w"]).strip()
        c["ipa"] = IPA.get(base, "")
        c["pos"] = (re.search(r"\(([^)]*)\)\s*$", c["w"]).group(1) if re.search(r"\(([^)]*)\)\s*$", c["w"]) else "")
        c["disp"] = base

    bank = [q for q in unit["bank"] if q["les"] == 1]
    QS = []   # (qid, stem, opts, ans, why, where, rule, meta)

    # ---- book sections from the Explanation Book
    SEC = L["sections"]
    def find(sub):
        for s in SEC:
            if sub in s["title"]:
                return s
        raise SystemExit("missing book section: " + sub)
    s_listen = find("Listening text")
    s_speak = find("Speaking model")
    s_words = find("Vocabulary: word tables")
    s_syn = find("Synonyms and antonyms")
    s_coll = find("Vocabulary study")
    s_fam = find("Word families")
    s_vp = find("Verb patterns")
    g1 = find("Relative Clauses")
    g2 = find("More about relative clauses")
    g3 = find("Tricky points")
    s_lang = find("Language in context")
    s_jre = find("JRE worked model")
    s_frames = find("Speaking and reflection")

    vmap = {re.sub(r"\s*\(.*?\)\s*$", "", c["w"]).strip().lower(): c["ar"] for c in cards}
    groups = {}
    for q in bank:
        groups.setdefault(q["sec_title"], []).append(q)

    # the one-line reason under a question is UI text, so it is English; the
    # Arabic stays where it belongs, in the word's own gloss (the meaning line)
    WHY_EN = {
        "intensifier": "a word that makes the quality stronger, like \u201cextremely\u201d",
        "bias": "a leaning for or against something that stops you being fair",
        "comparison": "putting two things side by side to see how they differ",
        "social": "connected with people and how they live together",
        "biased": "unfair because of a leaning for or against something",
        "influencer": "a person whose posts change what others buy or think",
        "dissatisfaction": "the feeling of not being pleased with something",
        "image-based": "built on pictures rather than on words",
        "filtered": "changed before it is shown",
        "mechanism": "the way something works",
        "objective": "based on facts, not on feelings",
        "rhetorical question": "a question asked for effect, not for an answer",
    }

    def qgroup(titles, prefix):
        out = []
        n = 0
        disp = lambda s: s.replace("ع ّل", "علّل")
        for t in ([titles] if isinstance(titles, str) else titles):
            qs = groups.get(t, [])
            if not qs:
                continue
            rows = []
            for i, q in enumerate(qs, 1):
                n += 1
                ans = q["ans"]
                v = vmap.get(ans.lower().strip())
                key = ans.lower().strip()
                if v and key in WHY_EN:
                    why_ar = f'"{ans}" means {WHY_EN[key]}.' 
                elif v:
                    why_ar = f'"{ans}" is the word this blank needs.' 
                else:
                    why_ar = f"Answer from section {disp(t)}."
                rows.append(q_block(f'{prefix}.{n}', q["stem"], q["opts"], ans, why_ar,
                                    (f'{disp(t)} · ص{q["page"]}' if q.get("page") else disp(t)), "", f'Q{n:02d}', n,
                                    ans_text=dict(q["opts"]).get(ans, ""),
                                    meaning=(f"«{ans}» = {v}" if v else "")))
            out.append(f'<div class="qgroup"><div class="qg-h"><span class="ins" dir="ltr">{E(disp(t))}</span>'
                       f'<span class="ins ar2 num">{len(qs)} سؤال</span></div>{"".join(rows)}</div>')
        return "".join(out)

    skills_html = (book_part(s_lang) + qgroup("Writing: Neutral, Biased and Hedging Language", "W")
                   + book_part(s_jre) + qgroup(["JRE Essay Questions: Social Media and Self-Image",
                                                "Read, then Answer (مقالي)"], "J")
                   + book_part(s_speak) + book_part(s_frames))

    grammar_html = (book_part(g1) + qgroup(["who, whom and whose (people)", "which and that (things)",
                                            "Getting Started", "Special Cases"], "G1")
                    + book_part(g2) + qgroup(["when, where and why", "Prepositions with Relative Pronouns",
                                              "Only One Sentence Is Correct",
                                              "Only One Sentence Is Correct (Practice)"], "G2")
                    + book_part(g3) + qgroup(["Tricky Points: when, where, which and that",
                                              "Check Your Understanding", "Error Correction (Spot the Mistake)",
                                              "Sentence Rewriting"], "G3")
                    + qgroup(["Text A: Relative clauses", "Text B: Relative clauses",
                              "Text C: Relative clauses and reduced clauses"], "G4")
                    + book_part(s_vp))

    vrows = []
    for c in cards:
        src = "ترجمتنا" if c["src"] == "ours" else "من الكتاب"
        coll = (c.get("coll") or "").strip()
        pills = f'<div class="coll">{E(coll)}</div>' if coll not in ("", "-", "–") else ""
        vrows.append(f"""<div class="vw" data-w="{E(c['w'].lower())}">
  <div class="vtop"><span class="w">{E(c['disp'])}</span>{f'<span class="pos">{E(c["pos"])}</span>' if c["pos"] else ''}<span class="known">عرفتها</span></div>
  {f'<div class="ipa">{E(c["ipa"])}</div>' if c["ipa"] else ''}
  <div class="armean"><span class="arv">{E(c['ar'])}</span><span class="src">{src}</span></div>
  {f'<div class="ex">{E(c["ex"])}</div>' if c["ex"] else ''}
  {pills}
</div>""")

    vocab_html = ('<div class="bpart"><div class="block-h"><span class="ins" dir="ltr">Vocabulary: word tables</span>'
                  '<span class="ins">كتاب الشرح · pp8-15</span></div>'
                  f'<div class="vlist">{"".join(vrows)}</div>'
                  '<div class="ins ar2" style="margin-top:10px">النطق (IPA) زيادة من عندنا، مش في الكتاب</div></div>'
                  + qgroup(["Key and Important Vocabulary in Context", "Definitions"], "V1")
                  + book_part(s_syn) + qgroup(["Synonyms", "Antonyms"], "V2")
                  + book_part(s_coll) + qgroup("Collocations, Expressions, Idioms and Prepositions", "V3")
                  + book_part(s_fam) + qgroup("Word Family", "V4"))

    reading_html = (book_part(dict(s_listen, blocks=clean_blocks(s_listen["blocks"])))
                    + qgroup(["True or False, and Justify (ع ّل)",
                                                  "Antonyms: find in the text"], "R"))

    script_paras = []
    for blk in clean_blocks(s_listen["blocks"], skip_jre=True, stop_at_table=True):
        if blk["k"] != "p":
            continue
        t = re.sub(r'[\u2039\u203A]\d{1,2}[\u2039\u203A]', '', blk["t"])
        t = re.sub(r'\s{2,}', ' ', t).strip()
        if t:
            script_paras.append(t)
    ls_script = " ".join(script_paras)
    open(os.path.join(HERE, "l1_listening.txt"), "w").write("\n\n".join(script_paras) + "\n")
    ls_text = "".join(f"<p>{E(p)}</p>" for p in script_paras)
    listening_html = ('<div class="player">'
                      '<button class="pbtn" type="button">▶ تشغيل التسجيل</button>'
                      '<span class="pspeeds"><button type="button" data-rate="0.75">0.75×</button>'
                      '<button type="button" data-rate="1" class="on">1×</button>'
                      '<button type="button" data-rate="1.25">1.25×</button></span>'
                      '<span class="pnote">تسجيل كامل · 1:30</span>'
                      '<audio preload="metadata" src="l1_listening.mp3"></audio></div>'
                      f'<div class="passage" dir="ltr" style="text-align:left">{ls_text}</div>'
                      + qgroup("Listening and Reading: Social Media and Self-Image", "L"))

    total_q = len(bank)

    body = f"""<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>الوحدة 1 · الدرس 1 — {E(L['title'])}</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500;700&family=IBM+Plex+Sans+Arabic:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body>
<header><div class="wrap">
 <div class="hbar">
   <div><div class="htitle">الوحدة 1 · الدرس 1<span class="en" dir="ltr">{E(L['title'])}</span></div>
   <div class="hsub">{E(L['title_ar'])} · Sparkles English · Term 1</div></div>
   <div class="hmeta"><span class="num" data-count>0</span> / <span class="num">{total_q}</span> سؤال</div>
 </div>
 <div class="prog"><i data-prog style="width:0"></i></div>
</div></header>

<div class="wrap"><div class="spine">

<section class="step" id="s1"><div class="snum">01</div>
 <h2>سكيلز · كتابة وكلام</h2><div class="ins ar2">من كتاب الشرح زي ما هو · الأسئلة بعد كل جزء</div>
 {skills_html}
</section>

<section class="step" id="s2"><div class="snum">02</div>
 <h2>الجرامر</h2><div class="ins ar2">شرح كتاب الشرح زي ما هو · أسئلة كتاب الأسئلة بعد كل جزء</div>
 {grammar_html}
</section>

<section class="step" id="s3"><div class="snum">03</div>
 <h2>الفوكاب</h2><div class="ins ar2">{len(cards)} كلمة · من الكتاب والترجمة بتاعتنا</div>
 {vocab_html}
</section>

<section class="step" id="s4"><div class="snum">04</div>
 <h2>الريدينج</h2><div class="ins ar2">النص زي ما هو في كتاب الشرح · أسئلة عليه</div>
 {reading_html}
</section>

<section class="step" id="s5"><div class="snum">05</div>
 <h2>الليسننج</h2><div class="ins ar2">أسئلة الكتاب على النص المسموع</div>
 {listening_html}
</section>

</div></div>
<div class="foot"><div class="fbar"><i data-prog2></i></div><div class="frow">
 <div class="fstat"><span class="k">تقدم الوحدة</span><span class="v" data-pct>0%</span></div>
 <div class="fstat"><span class="k">كلمات للمراجعة</span><span class="v" data-words>0</span></div>
 <div class="fstat"><span class="k">دقة الإجابات</span><span class="v acc" data-acc>—</span></div>
</div></div>
<script>
const KEY='eng2.v1';
let S=JSON.parse(localStorage.getItem(KEY)||'{{}}');
S.q=S.q||{{}}; S.v=S.v||{{}};
function save(){{localStorage.setItem(KEY,JSON.stringify(S));}}
function counts(){{
  const tot=document.querySelectorAll('.q').length;
  let done=0,right=0;
  (function(){{
  var p=document.querySelector('.player'); if(!p) return;
  var btn=p.querySelector('.pbtn'), rates=p.querySelectorAll('[data-rate]'), au=p.querySelector('audio');
  if(!au) return;
  function lab(){{ btn.textContent = au.paused ? '▶ تشغيل التسجيل' : '■ وقف'; }}
  btn.addEventListener('click',function(){{
    if(au.paused){{ au.play(); }} else {{ au.pause(); au.currentTime=0; }}
  }});
  au.addEventListener('play',lab); au.addEventListener('pause',lab); au.addEventListener('ended',lab);
  rates.forEach(function(r){{ r.addEventListener('click',function(){{
    rates.forEach(function(x){{x.classList.remove('on');}}); r.classList.add('on');
    au.playbackRate=parseFloat(r.dataset.rate);
  }}); }});
}})();
document.querySelectorAll('.q').forEach(q=>{{const s=S.q[q.dataset.q];if(s){{done++;if(s.ok)right++;}}}});
  const pct=Math.round(done/tot*100);
  document.querySelector('[data-count]').textContent=done;
  document.querySelector('[data-pct]').textContent=pct+'%';
  const p2=document.querySelector('[data-prog2]'); if(p2)p2.style.width=pct+'%';
  const acc=document.querySelector('[data-acc]'); if(acc)acc.textContent=done?Math.round(right/done*100)+'%':'—';
  let fresh=0; document.querySelectorAll('.vw').forEach(r=>{{if((S.v[r.dataset.w]||'new')!=='recalled')fresh++;}});
  const w=document.querySelector('[data-words]'); if(w)w.textContent=fresh;
}}
function paintQ(q){{
  const id=q.dataset.q, st=S.q[id], ans=q.dataset.al;
  const panel=q.querySelector('[data-panel]');
  if(!st){{panel.style.display='none';q.querySelectorAll('.opt').forEach(b=>{{b.classList.remove('chosen','correct','wrong');b.disabled=false;}});return;}}
  panel.style.display='block';
  q.querySelectorAll('.opt').forEach(b=>{{
    b.disabled=true; b.classList.remove('chosen','correct','wrong');
    if(b.dataset.l===ans)b.classList.add('correct');
    else if(b.dataset.l===st.a)b.classList.add('wrong');
    if(b.dataset.l===st.a&&st.a!==ans)b.classList.add('chosen');
  }});
  const v=q.querySelector('[data-verdict]');
  if(v) v.textContent = st.a===ans?'إجابتك صح':'إجابتك غلط';
  const more=q.querySelector('[data-more]');
  if(more) more.onclick=()=>panel.classList.toggle('open');
}}
document.querySelectorAll('.q').forEach(q=>{{
  paintQ(q);
  q.querySelectorAll('.opt').forEach(b=>b.addEventListener('click',()=>{{
    if(S.q[q.dataset.q])return;
    S.q[q.dataset.q]={{a:b.dataset.l,ok:b.dataset.l===q.dataset.al,t:Date.now()}};save();paintQ(q);counts();
  }}));
}});
counts();
</script>
</body></html>"""
    return body, cards, bank, total_q, {"skills": skills_html, "grammar": grammar_html,
                                        "vocab": vocab_html, "reading": reading_html,
                                        "listening": listening_html}


if __name__ == "__main__":
    page, cards, bank, total, _fr = build()
    out = os.path.join(HERE, "lesson1.html")
    open(out, "w").write(page)
    print("lesson1.html", os.path.getsize(out), "bytes ·", len(cards), "words ·", total, "questions")
