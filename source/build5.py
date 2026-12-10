# -*- coding: utf-8 -*-
"""Rebuild lesson 1's vocabulary page from the corrected lesson1 JSON (175 words, 5 tables)."""
import json, os, re, sys, html as H

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build3 as B3
import build4 as B4

E = lambda s: H.escape(str(s), quote=False)
DASH = "\u2013"
OUT = os.path.join(HERE, "out")


def card(c, show_noar=True, pair=False):
    w = (c.get("as_printed") or c["word"]).strip()
    base = re.sub(r"\s*\(.*?\)\s*$", "", (c.get("word") or w)).strip()
    pos = (c.get("pos") or "").strip()
    ar = (c.get("arabic") or "").strip()
    coll = c.get("collocations") or ""
    if isinstance(coll, list):
        coll = " · ".join(x for x in coll if x)
    coll = coll.strip()
    dfn = (c.get("definition") or "").strip()
    ex = (c.get("example") or "").strip()
    if ar:
        arline = f'<div class="armean"><span class="arv">{E(ar)}</span><span class="src">من الكتاب</span></div>'
    elif show_noar:
        arline = '<div class="noar">الكتاب مش كاتب لها ترجمة</div>'
    else:
        arline = ""
    if pair:
        head = ('<div class="vtop"><span class="w">' + E(base) + '</span>'
                '<span class="coll2">' + E(coll) + "</span></div>")
        return f"""<div class="vw" data-w="{E(base.lower())}">
  {head}
  {arline}
</div>"""
    poshtml = ('<span class="pos">' + E(pos) + "</span>") if pos else ""
    head = ('<div class="vtop"><span class="w">' + E(base) + "</span>" + poshtml +
            '<span class="known">عرفتها</span></div>')
    return f"""<div class="vw" data-w="{E(base.lower())}">
  {head}
  {arline}
  {f'<div class="ex">{E(ex)}</div>' if ex else ''}
  {f'<div class="coll">{E(coll)}</div>' if coll not in ("", "-", DASH) else ''}
  {f'<div class="dfn">{E(dfn)}</div>' if dfn else ''}
</div>"""


def _table_rows_html(tb):
    """A vocabulary-study table comes as headers + rows; render it as a real table."""
    hdrs = tb.get("headers") or []
    rows = tb.get("rows") or []
    th = "".join(f"<th>{E(h)}</th>" for h in hdrs)
    def cell(i, c):
        lab = (hdrs[i] if i < len(hdrs) else "").strip().replace('"', "&quot;")
        return f'<td data-l="{lab}">{E(c)}</td>'
    trs = "".join("<tr>" + "".join(cell(i, c) for i, c in enumerate(r)) + "</tr>" for r in rows)
    return (f'<div class="gtblwrap" dir="ltr"><table class="gtbl"><thead><tr>{th}</tr></thead>'
            f'<tbody>{trs}</tbody></table></div>')


def vocab_tables(d):
    """[(title, kind, payload)]: lettered word tables A-E first, then study tables in book order."""
    cards = []
    for c in d.get("vocab") or []:
        t = (c.get("table") or "").strip()
        if t not in [x[0] for x in cards]:
            cards.append((t, "cards", []))
        for x in cards:
            if x[0] == t:
                x[2].append(c)
    lettered = [g for g in cards if re.match(r"^[A-Z]\.", g[0])]
    rest = [g for g in cards if not re.match(r"^[A-Z]\.", g[0])]
    lettered.sort(key=lambda g: g[0])
    cards = lettered + rest
    study = []
    for tb in d.get("vocab_tables") or []:
        title = (tb.get("title") or tb.get("name") or "").strip()
        study.append((title, "rows", tb))
    return cards + study


def build_vocab(lesson_json, keep_from):
    d = json.load(open(lesson_json))
    groups = vocab_tables(d)
    bar, blocks = [], []
    for i, (title, kind, payload) in enumerate(groups):
        label = chr(65 + i) if i < 26 else str(i + 1)
        tid = "tv%d" % i
        if kind == "cards":
            items = payload
            pair = title.lower().startswith("verbal collocations")
            lettered_tbl = bool(re.match(r"^[A-Z]\.", title))
            any_ar = lettered_tbl and any((c.get("arabic") or "").strip() for c in items)
            pgs = sorted({c.get("page") for c in items if c.get("page")})
            pr = f"pp{pgs[0]}-{pgs[-1]}" if len(pgs) > 1 else (f"p{pgs[0]}" if pgs else "")
            body = ('<div class="vlist">' +
                    "".join(card(c, show_noar=any_ar, pair=pair) for c in items) + "</div>")
            meta = f"{len(items)} {'صف' if pair else 'كلمة'} · كتاب الشرح · {pr}"
            name = title
        else:
            body = _table_rows_html(payload)
            nrows = len(payload.get("rows") or [])
            pg = payload.get("page")
            meta = f"{nrows} صف · كتاب الشرح · {('ص%s' % pg) if pg else ''}"
            name = title
        lettered = bool(re.match(r"^[A-Z]\.", title))
        blabel = label if lettered else title
        wcls = "" if lettered else ' class="wide"'
        cnt = len(payload) if kind == "cards" else len(payload.get("rows") or [])
        bar.append('<a href="#' + tid + '"' + wcls + '>' + E(blabel) +
                   '<span class="n">' + str(cnt) + "</span></a>")
        blocks.append(
            f'<div class="tb" id="{tid}"><div class="block-h">'
            f'<span class="ins">{meta}</span>'
            f'<span class="ins" dir="ltr">{(label + " · ") if lettered else ""}{E(name)}</span></div>{body}</div>')
    head = f'<div class="tbar" dir="ltr">{"".join(bar)}</div>'
    return head + "".join(blocks) + keep_from


def build_grammar(lesson_json, keep_from):
    d = json.load(open(lesson_json))
    return B4.grammar_body(d) + keep_from


if __name__ == "__main__":
    old = B3.FR["vocab"]
    cut = old.index('<div class="qgroup"')
    B3.DATA["words"] = 175
    B3.FR["vocab"] = build_vocab("/downloads/unit1-lesson1-8f09632c.json", old[cut:])
    open(os.path.join(OUT, "l1", "index.html"), "w").write(B3.build_lesson())
    for i, (sid, nm, en, desc) in enumerate(B3.SECTIONS, 1):
        open(os.path.join(OUT, "l1", sid + ".html"), "w").write(B3.build_section(sid, nm, en, desc, i))
    open(os.path.join(OUT, "unit1.html"), "w").write(B3.build_unit())
    print("ok", os.path.getsize(os.path.join(OUT, "l1", "vocab.html")))
