# -*- coding: utf-8 -*-
"""Put the book's synonym, antonym and word family on the word's own card.

Data: the Explanation Book's "5. Synonyms and antonyms" and "7. Word families"
tables, read lesson by lesson. Nothing is invented: a card gets only what the
book prints for its word. The two reference sections at the end of each
vocabulary page are then trimmed to the words that are not in the lesson's word
list, so nothing is duplicated and nothing is lost.
"""
import re, json
from html import escape, unescape
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "out"
DATA = Path("/tmp/vocab_extra2.json")
DICT = HERE / "vocab-reviewed.json"
FAMD = HERE / "vocab-longman.json"


def head(w):
    t = w.strip().lower()
    return re.sub(r"\s+(word|words|language|adjective|noun|phrase|expression)$", "", t)


def pick(word, table):
    w = word.strip().lower()
    if w in table:
        return table[w]
    h = head(w)
    return table.get(h)


def line_for(word, syn_t, fam_t, dic=None, famd=None):
    a = pick(word, syn_t) or {}
    f = pick(word, fam_t) or {}
    bits = []
    if a.get("syn", "").strip(" -"):
        bits.append('<span class="vxs"><b>syn</b> ' + escape(a["syn"]) + "</span>")
    if a.get("ant", "").strip(" -"):
        bits.append('<span class="vxa"><b>ant</b> ' + escape(a["ant"]) + "</span>")
    forms = []
    for pos in ("noun", "adj", "adv"):
        v = (f.get(pos) or "").strip()
        if v and v != "-":
            forms.append("<i>%s</i> %s" % (pos, escape(v)))
    if forms:
        bits.append('<span class="vxf"><b>family</b> ' + "; ".join(forms) + "</span>")
    # anything the book did not print comes from the dictionary, and says so
    if dic:
        d = dic.get(word.strip().lower())
        if d:
            if d.get("syn") and not a.get("syn", "").strip(" -"):
                bits.append('<span class="vxs" data-src="dict"><b>syn* (Merriam-Webster)</b> ' + escape(d["syn"]) + "</span>")
            if d.get("ant") and not a.get("ant", "").strip(" -"):
                bits.append('<span class="vxa" data-src="dict"><b>ant* (Merriam-Webster)</b> ' + escape(d["ant"]) + "</span>")
    if famd and not forms:
        f2 = famd.get(word.strip().lower())
        if f2:
            ff = []
            for pos in ("noun", "adj", "verb", "adv"):
                v = (f2.get(pos) or "").strip()
                if v:
                    ff.append("<i>%s</i> %s" % (pos, escape(v)))
            if ff:
                bits.append('<span class="vxf" data-src="dict"><b>family* (Longman)</b> ' + "; ".join(ff) + "</span>")
    return bits


def main():
    if not DATA.is_file():
        print("vocab-line: no table data")
        return
    d = json.loads(DATA.read_text())
    dic = {int(k): v for k, v in json.loads(DICT.read_text()).items()} if DICT.is_file() else {}
    famd = json.loads(FAMD.read_text()) if FAMD.is_file() else {}
    syn = {int(k): v for k, v in d["syn"].items()}
    fam = {int(k): v for k, v in d["fam"].items()}
    cards = gs = ga = gf = none = 0
    trimmed = dropped = 0
    for n in range(1, 21):
        page = OUT / ("l%d" % n) / "vocab.html"
        if not page.is_file():
            continue
        s = page.read_text(encoding="utf-8", errors="ignore")
        S, F = syn.get(n, {}), fam.get(n, {})

        # the words that will carry their data on a card
        main_words = set()
        for sec_id in ("tv0","tv1","tv2","tv3","tv4","tv5","tv6","tv7","tsx"):
            mm = re.search(r'<div class="tb" id="%s">.*?(?=<div class="tb"|<div class="qgroup"|$)' % sec_id, s, re.S)
            if mm:
                main_words |= {unescape(w).strip().lower() for w in re.findall(r'data-w="([^"]+)"', mm.group(0))}

        # 1. every card in the lesson's word lists (the reference sections carry
        #    their own columns already, so they are left alone)
        parts = s.split('<div class="vw"')
        out = [parts[0]]
        for chunk in parts[1:]:
            m = re.match(r' data-w="([^"]+)">', chunk)
            if not m or 'class="wder"' in chunk:
                out.append('<div class="vw"' + chunk)
                continue
            cards += 1
            word = unescape(m.group(1))
            bits = line_for(word, S, F, dic.get(n, {}), famd)
            if bits:
                gs += any(x.startswith('<span class="vxs"') for x in bits)
                ga += any(x.startswith('<span class="vxa"') for x in bits)
                gf += any(x.startswith('<span class="vxf"') for x in bits)
                line = '<div class="vx">' + "".join(bits) + "</div>"
                if '<div class="dfn">' in chunk:
                    chunk = re.sub(r'(<div class="dfn">.*?</div>)', lambda mm: mm.group(1) + line, chunk, count=1, flags=re.S)
                else:
                    i = chunk.rfind("</div>")
                    chunk = chunk[:i] + line + chunk[i:]
            else:
                none += 1
            out.append('<div class="vw"' + chunk)
        s = "".join(out)

        # 2. the two reference sections: drop entries that now live on a card
        for sec in ("tsyn", "twf"):
            m = re.search(r'<div class="tb" id="%s">.*?(?=<div class="tb"|<div class="qgroup"|$)' % sec, s, re.S)
            if not m:
                continue
            block = m.group(0)
            keep = []
            for chunk in block.split('<div class="vw"')[1:]:
                wm = re.match(r' data-w="([^"]+)">', chunk)
                if not wm:
                    continue
                w = unescape(wm.group(1))
                if w.strip().lower() in main_words and line_for(w, S, F, dic.get(n, {}), famd):
                    dropped += 1          # duplicated on its card now
                else:
                    keep.append('<div class="vw"' + chunk)
            if keep:
                head_html = re.match(r'.*?<div class="vlist">', block, re.S)
                newblock = (head_html.group(0) if head_html else '') + "".join(keep) + "</div></div>"
                newblock = re.sub(r'<span class="ins">\d+ words ·', '<span class="ins">%d words ·' % len(keep), newblock, count=1)
                s = s[:m.start()] + newblock + s[m.end():]
                trimmed += 1
            else:
                s = s[:m.start()] + s[m.end():]
                dropped += 1
        if 'data-src="dict"' in s and 'class="vxleg"' not in s:
            leg = '<div class="vxleg">* from the named dictionary, not from the book · everything without a star is the book\u2019s own</div>'
            s = s.replace('<div class="vlist">', leg + '<div class="vlist">', 1)
        page.write_text(s, encoding="utf-8")
    print("vocab-line: %d cards; syn %d, ant %d, family %d, cards without any addition %d; reference sections trimmed %d, entries removed %d"
          % (cards, gs, ga, gf, none, trimmed, dropped))


if __name__ == "__main__":
    main()
