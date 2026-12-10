# -*- coding: utf-8 -*-
"""Reads the built pages and writes out/qbank.json: every answerable question + vocab words per lesson."""
import re, glob, json, os, html
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
SEC = {"skills": "سكيلز", "grammar": "جرامر", "vocab": "فوكاب", "reading": "ريدينج", "listening": "ليسننج"}
qs, words, seen = [], {}, set()
for f in sorted(glob.glob(OUT + "/l*/*.html")):
    m = re.search(r"/l(\d+)/(\w+)\.html$", f)
    if not m or m.group(2) not in SEC:
        continue
    l, sec = int(m.group(1)), m.group(2)
    s = open(f, encoding="utf-8").read()
    # passage that carries the gaps of a "Blank (n)" group, keyed by question id
    ctxmap = {}
    for grp in s.split('<div class="qgroup">')[1:]:
        pm = re.search(r'<div class="passage"[^>]*>(.*?)</div>', grp, re.S)
        if not pm:
            continue
        ptxt = html.unescape(re.sub(r"<[^>]+>", " ", pm.group(1)))
        ptxt = re.sub(r"\s+", " ", ptxt).strip()
        for qid2 in re.findall(r'<article class="q" data-q="([^"]+)"', grp):
            ctxmap[qid2] = ptxt
    for a in re.finditer(r'<article class="q" data-q="([^"]+)"([^>]*)>(.*?)</article>', s, re.S):
        qid, attrs, body = a.groups()
        ma = re.search(r'data-al="([^"]+)"', attrs); mn = re.search(r'data-ans="([^"]*)"', attrs)
        if not ma or not mn:
            continue
        al = ma.group(1)
        if qid in seen:
            continue
        st = re.search(r'<p class="stem">(.*?)</p>', body, re.S)
        opts = re.findall(r'<button class="opt" data-l="([^"]+)"[^>]*><span class="ltr">[^<]*</span>\s*<span>(.*?)</span></button>', body, re.S)
        ans = mn
        if not st or len(opts) < 2 or not ans:
            continue
        seen.add(qid)
        qs.append({"id": qid, "l": l, "u": (l - 1) // 4 + 1, "s": SEC[sec],
                   "p": "l%d/%s.html" % (l, sec), "stem": st.group(1), "al": al,
                   "o": [[k, html.unescape(re.sub(r"<[^>]+>", "", v))] for k, v in opts],
                   "ans": html.unescape(ans.group(1))})
        if re.match(r"^\s*Blank\s*\(\d+\)\s*$", re.sub(r"<[^>]+>", "", st.group(1))) and qid in ctxmap:
            qs[-1]["ctx"] = ctxmap[qid]
    for a in re.finditer(r'<article class="q qopen" data-q="([^"]+)"[^>]*>(.*?)</article>', s, re.S):
        qid, body = a.groups()
        if qid in seen:
            continue
        st = re.search(r'<p class="stem">(.*?)</p>', body, re.S)
        an = re.search(r'<div class="bar"[^>]*><span>(.*?)</span>', body, re.S)
        if not st or not an:
            continue
        seen.add(qid)
        qs.append({"id": qid, "l": l, "u": (l - 1) // 4 + 1, "s": SEC[sec], "p": "l%d/%s.html" % (l, sec),
                   "stem": st.group(1), "k": "open",
                   "ans": html.unescape(re.sub(r"<[^>]+>", "", an.group(1))).strip()})
    if sec == "vocab":
        ws = re.findall(r'class="vw[^"]*"[^>]*data-w="([^"]+)"', s) or re.findall(r'data-w="([^"]+)"[^>]*class="vw', s)
        words[l] = sorted(set(html.unescape(w) for w in ws))

# ---- story chapters: same questions, own section, so mistakes and redo see them
for f in sorted(glob.glob(OUT + "/story/ch*.html")):
    mc = re.search(r"/ch(\d+)\.html$", f)
    if not mc:
        continue
    ch = int(mc.group(1))
    s = open(f, encoding="utf-8").read()
    page = "story/ch%d.html" % ch
    for a in re.finditer(r'<article class="q" data-q="([^"]+)"([^>]*)>(.*?)</article>', s, re.S):
        qid, attrs, body = a.groups()
        ma = re.search(r'data-al="([^"]+)"', attrs); mn = re.search(r'data-ans="([^"]*)"', attrs)
        if not ma or not mn or qid in seen:
            continue
        st = re.search(r'<p class="stem">(.*?)</p>', body, re.S)
        opts = re.findall(r'<button class="opt" data-l="([^"]+)"[^>]*><span class="ltr">[^<]*</span>\s*<span>(.*?)</span></button>', body, re.S)
        if not st or len(opts) < 2:
            continue
        seen.add(qid)
        qs.append({"id": qid, "l": None, "u": ch if ch <= 5 else None, "s": "القصة", "p": page,
                   "c": ch, "term": ch <= 5, "stem": st.group(1), "al": ma.group(1),
                   "o": [[k, html.unescape(re.sub(r"<[^>]+>", "", v))] for k, v in opts],
                   "ans": html.unescape(mn.group(1))})
    for a in re.finditer(r'<article class="q qopen" data-q="([^"]+)"[^>]*>(.*?)</article>', s, re.S):
        qid, body = a.groups()
        if qid in seen:
            continue
        st = re.search(r'<p class="stem">(.*?)</p>', body, re.S)
        an = re.search(r'<div class="bar"[^>]*><span>(.*?)</span>', body, re.S)
        if not st or not an:
            continue
        seen.add(qid)
        qs.append({"id": qid, "l": None, "u": ch if ch <= 5 else None, "s": "القصة", "p": page,
                   "c": ch, "term": ch <= 5, "stem": st.group(1), "k": "open",
                   "ans": html.unescape(re.sub(r"<[^>]+>", "", an.group(1))).strip()})

# ---- unit grammar exercise pages (unit2..5-grammar.html): same cards, no lesson number
for f in sorted(glob.glob(OUT + "/unit*-grammar.html")):
    mu = re.search(r"/unit(\d+)-grammar\.html$", f)
    if not mu:
        continue
    u = int(mu.group(1))
    s = open(f, encoding="utf-8").read()
    page = "unit%d-grammar.html" % u
    for a in re.finditer(r'<article class="q" data-q="([^"]+)"([^>]*)>(.*?)</article>', s, re.S):
        qid, attrs, body = a.groups()
        ma = re.search(r'data-al="([^"]+)"', attrs); mn = re.search(r'data-ans="([^"]*)"', attrs)
        if not ma or not mn or qid in seen:
            continue
        st = re.search(r'<p class="stem">(.*?)</p>', body, re.S)
        opts = re.findall(r'<button class="opt" data-l="([^"]+)"[^>]*><span class="ltr">[^<]*</span>\s*<span>(.*?)</span></button>', body, re.S)
        if not st or len(opts) < 2:
            continue
        seen.add(qid)
        qs.append({"id": qid, "l": None, "u": u, "s": "جرامر", "p": page, "ug": True,
                   "stem": st.group(1), "al": ma.group(1),
                   "o": [[k, html.unescape(re.sub(r"<[^>]+>", "", v))] for k, v in opts],
                   "ans": html.unescape(mn.group(1))})
    for a in re.finditer(r'<article class="q qopen" data-q="([^"]+)"[^>]*>(.*?)</article>', s, re.S):
        qid, body = a.groups()
        if qid in seen:
            continue
        st = re.search(r'<p class="stem">(.*?)</p>', body, re.S)
        an = re.search(r'<div class="bar"[^>]*><span>(.*?)</span>', body, re.S)
        if not st or not an:
            continue
        seen.add(qid)
        qs.append({"id": qid, "l": None, "u": u, "s": "جرامر", "p": page, "ug": True, "k": "open",
                   "stem": st.group(1),
                   "ans": html.unescape(re.sub(r"<[^>]+>", "", an.group(1))).strip()})
# ---- each question carries the heading of the group it sits in (Synonyms /
# Antonyms / Grammar Focus ...), and a flag when two questions on the same page
# share a stem but not an answer: the card alone would be ambiguous there.
HEAD = re.compile(r'<div class="qg-h">(.*?)</div>', re.S)
ART = re.compile(r'<article class="q[^"]*" data-q="([^"]+)"')
_heads = {}
for _p in sorted({q["p"] for q in qs}):
    _f = os.path.join(OUT, _p)
    if not os.path.exists(_f):
        continue
    _s = open(_f, encoding="utf-8").read()
    _marks = []
    for m in HEAD.finditer(_s):
        t = html.unescape(re.sub(r"<[^>]+>", " ", m.group(1)))
        t = re.sub(r"\s+", " ", t).strip()
        t = re.sub(r"\s*\d+\s*questions?$", "", t).strip()   # the group counter, not the title
        _marks.append((m.start(), t))
    _cur = ""
    for m in ART.finditer(_s):
        while _marks and _marks[0][0] < m.start():
            _cur = _marks.pop(0)[1]
        _heads[m.group(1)] = _cur
HEADS = []
for q in qs:
    h = _heads.get(q["id"])
    if not h:
        continue
    if h not in HEADS:
        HEADS.append(h)
    q["h"] = HEADS.index(h)


def _stemkey(q):
    t = re.sub(r"<[^>]+>", "", str(q.get("stem", "")))
    t = html.unescape(t)
    return re.sub(r"\s+", " ", t).strip().lower()


_groups = {}
for q in qs:
    _groups.setdefault((q["p"], _stemkey(q)), []).append(q)
_amb = 0
for _k, _v in _groups.items():
    if len(_v) > 1:
        for x in _v:
            x["amb"] = 1
        _amb += len(_v)
print("qbank headings", sum(1 for q in qs if q.get("h")), "ambiguous", _amb)

json.dump({"qs": qs, "words": words, "heads": HEADS}, open(OUT + "/qbank.json", "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
print("qbank", len(qs), "questions", sum(len(v) for v in words.values()), "words", os.path.getsize(OUT + "/qbank.json"), "bytes")
