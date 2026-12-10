# -*- coding: utf-8 -*-
"""Make every question answerable.

A question that reached the page as an MCQ but carries no options (the book
prints "True / False" in the stem, or prints nothing at all) gets real options:
True/False becomes two clickable options, anything else becomes the same
reveal-and-self-assess block the open questions use.
"""
import glob, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build4 as B4

ART = re.compile(r'<article class="q" data-q="([^"]+)" data-ans="([^"]*)" data-al="">(.*?)</article>', re.S)
TF = re.compile(r"\s*□\s*True\s*□\s*False\s*")
LABEL = '<span class="ins">زيادة · خيارات من عندنا</span>'

SELF = ('<div class="self"><span class="ins">قيّم نفسك</span>'
        '<button class="btn-step" type="button" data-self="ok" data-for="%s">أجبتها صح</button>'
        '<button class="btn-step" type="button" data-self="no" data-for="%s">أجبتها غلط</button></div>')


def _opts(qid, pairs):
    return "".join(f'<button class="opt" data-l="{l}" data-q="{qid}">'
                   f'<span class="ltr">{l}</span><span>{t}</span></button>' for l, t in pairs)


def _fix_one(m):
    qid, ans, inner = m.group(1), m.group(2), m.group(3)
    if '<div class="opts"></div>' not in inner:
        return m.group(0)
    stem_m = re.search(r'<p class="stem">(.*?)</p>', inner, re.S)
    stem = stem_m.group(1) if stem_m else ""
    plain = re.sub(r"<[^>]+>", "", ans).strip().lower()
    if TF.search(stem):
        al = "a" if plain.startswith("true") else "b"
        inner = inner.replace('<div class="opts"></div>', '<div class="opts">%s</div>' % _opts(qid, [("a", "True"), ("b", "False")]))
        newstem = TF.sub(" ", stem)
        newstem = re.sub(r"\s{2,}", " ", newstem).strip()
        inner = inner.replace(stem, newstem, 1)
        inner = re.sub(r'(<div class="meta">)(.*?)(</div>)',
                       lambda k: k.group(1) + k.group(2) + LABEL + k.group(3), inner, count=1)
        return ('<article class="q" data-q="%s" data-ans="%s" data-al="%s">%s</article>'
                % (qid, ans, al, inner))
    # no options in the book: reveal + self-assess, like the open questions
    inner = inner.replace('<div class="opts"></div>', "")
    k = inner.rindex("</div>")
    inner = inner[:k] + (SELF % (qid, qid)) + inner[k:]
    inner = inner.replace("</p>", '</p>\n  <button class="btn-step rev" type="button">شوف إجابة الكتاب</button>', 1)
    return '<article class="q qopen" data-q="%s" data-kind="open">%s</article>' % (qid, inner)


ATTR = re.compile(r'(data-ans=")(.*?)(" data-al=")', re.S)


def repair_quotes(h):
    """Answers that print a quotation mark used to cut the data-ans attribute short."""
    return ATTR.sub(lambda m: m.group(1) + m.group(2).replace('"', "&quot;") + m.group(3), h)


def _apply_options(h, opts):
    """Clickable options written for the book's open questions, keyed by id."""
    byid = {o["id"]: o for o in opts}

    def rep(m):
        qid, inner = m.group(1), m.group(3)
        o = byid.get(qid)
        if not o or not o.get("options") or '<div class="opts"></div>' not in inner:
            return m.group(0)
        pairs = [(x.get("letter", ""), x.get("text", "")) for x in o["options"]]
        inner = inner.replace('<div class="opts"></div>', '<div class="opts">%s</div>' % _opts(qid, pairs))
        inner = re.sub(r'(<div class="meta">)(.*?)(</div>)',
                       lambda k: k.group(1) + k.group(2) + LABEL + k.group(3), inner, count=1)
        return ('<article class="q" data-q="%s" data-ans="%s" data-al="%s">%s</article>'
                % (qid, m.group(2), o.get("correct", ""), inner))

    return ART.sub(rep, h)


QG_S = '<div class="qgroup">'


def _sections(data):
    """[(name, passage html, [question ids in order])] from the lesson JSON."""
    out, seen = [], {}
    for s in data.get("question_sections") or []:
        seen[s.get("name")] = s
    order = []
    for q in data.get("questions") or []:
        if q["section"] not in [x[0] for x in out]:
            out.append((q["section"], (seen.get(q["section"]) or {}).get("passage") or [], []))
        for row in out:
            if row[0] == q["section"]:
                row[2].append(q["id"])
    return out


def enrich(h, data, opts):
    """Insert each cloze passage above its group and give open questions clickable options."""
    secs = _sections(data)
    byid = {o["id"]: o for o in (opts or [])}
    parts = h.split(QG_S)
    gi = 0
    for k in range(1, len(parts)):
        part = parts[k]
        m = re.search(r'class="ins" dir="ltr">(.*?)</span>', part, re.S)
        title = m.group(1) if m else ""
        sec = next((s for s in secs if s[0] == title), None)
        if sec is None and gi < len(secs):
            sec = secs[gi]
        gi += 1
        if sec is None:
            continue
        ps = [x for x in (sec[1] or []) if (x or "").strip()]
        if not ps and "Blank (" in part:
            # a cloze group with no passage would show naked blanks: hold the group back
            parts[k] = ""
            continue
        if ps:
            phtml = "".join("<p>%s</p>" % x.replace("&", "&amp;").replace("<", "&lt;") for x in ps)
            cut = part.find("</div>") + 6
            part = part[:cut] + '<div class="passage" dir="ltr" style="text-align:left">%s</div>' % phtml + part[cut:]
        ids = list(sec[2])
        pos = [0]

        def rep(mm):
            qid, ans, inner = mm.group(1), mm.group(2), mm.group(3)
            j = pos[0]
            pos[0] += 1
            if j >= len(ids) or '<div class="opts"></div>' not in inner:
                return mm.group(0)
            o = byid.get(ids[j])
            if not o or not o.get("options"):
                return mm.group(0)
            pairs = [(x.get("letter", ""), x.get("text", "")) for x in o["options"]]
            inner = inner.replace('<div class="opts"></div>', '<div class="opts">%s</div>' % _opts(qid, pairs))
            inner = re.sub(r'(<div class="meta">)(.*?)(</div>)',
                           lambda k2: k2.group(1) + k2.group(2) + LABEL + k2.group(3), inner, count=1)
            return ('<article class="q" data-q="%s" data-ans="%s" data-al="%s">%s</article>'
                    % (qid, ans, o.get("correct", ""), inner))

        part = ART.sub(rep, part)
        parts[k] = part
    return QG_S.join(parts)


def run(out, optmap=None):
    optmap = optmap or {}
    n = 0
    for fp in glob.glob(os.path.join(out, "*", "*.html")) + glob.glob(os.path.join(out, "story", "*.html")):
        h = open(fp, encoding="utf-8").read()
        orig = h
        h2 = repair_quotes(h)
        key = os.path.basename(os.path.dirname(fp))
        if key in optmap:
            jp, op = optmap[key]
            if os.path.exists(jp):
                h2 = enrich(h2, json.load(open(jp)), json.load(open(op)) if os.path.exists(op) else [])
        h = h2
        nh, k = ART.subn(_fix_one, h)
        if k and "qopen" in nh and "S.q[id]={a:'self'" not in nh:
            nh = nh.replace("</body>", "<script>" + B4.OPEN_JS + "</script></body>")
        if nh != orig:
            open(fp, "w", encoding="utf-8").write(nh)
            n += 1
    return n


def merge_options(data, path):
    """Options written for the book's open questions, keyed by question id.

    The wording and the book answer stay untouched; only the clickable options
    are added, and they are labelled as an addition on the page.
    """
    if not os.path.exists(path):
        return 0
    opt = json.load(open(path))
    n = 0
    for q in data.get("questions") or []:
        o = opt.get(q.get("id"))
        if not o or q.get("options"):
            continue
        q["options"] = o.get("options") or []
        if o.get("answer_letter"):
            q["answer_letter"] = o["answer_letter"]
        q["options_ours"] = True
        n += 1
    return n


if __name__ == "__main__":
    print("questions fixed", run(os.path.join(HERE, "out")))


def merge_into(data, optpath):
    """Options for questions the book printed without any, keyed by the lesson JSON question id."""
    if not optpath:
        return data, 0
    opts = {o["id"]: o for o in json.load(open(optpath))}
    n = 0
    for q in data.get("questions") or []:
        o = opts.get(q["id"])
        if not o or not o.get("options"):
            continue
        q["options"] = o["options"]
        cor = next((x for x in o["options"] if x["letter"] == o.get("correct")), None)
        q["answer"] = ("%s. %s" % (cor["letter"], cor["text"])) if cor else q.get("answer", "")
        q["ours"] = True
        n += 1
    return data, n
