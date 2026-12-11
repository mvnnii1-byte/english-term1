# -*- coding: utf-8 -*-
"""Arabic and a why line for vocabulary questions the word table already covers.

The book's own word table on each lesson's vocabulary page prints the English
word, its Arabic and, for most words, a definition. A question whose word is in
that table gets:

  - the book's Arabic for that word, labelled as the book's;
  - a why line that quotes the book's definition, labelled as our note because
    the sentence joining the question to the definition is ours.

Nothing is invented: a word the table does not carry is left alone, and a word
whose Arabic came out of the PDF with the diacritics in the wrong place is left
alone too, for a later pass against the printed page.
"""
import json, re, sys
from html import unescape
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "out"
ART = re.compile(r'(<article\b(?=[^>]*data-q="([^"]+)")[^>]*>)(.*?)(</article>)', re.S)
AR = re.compile(r"[\u0600-\u06FF]")
BROKEN = re.compile(r"[\u0600-\u06FF]\s+[\u0600-\u06FF]\b")  # a word split in two


def text(s):
    return " ".join(unescape(re.sub(r"<[^>]+>", "", s)).split())


def word_table(html):
    table = {}
    for m in re.finditer(r'<div class="vw" data-w="([^"]+)">(.*?)(?=<div class="vw" |</div>\s*</div>\s*<div class="tb"|\Z)',
                         html, re.S):
        w, body = m.group(1), m.group(2)
        ar = re.search(r'<span class="arv">(.*?)</span>', body, re.S)
        df = re.search(r'<div class="dfn">(.*?)</div>', body, re.S)
        table[w.lower()] = (text(ar.group(1)) if ar else "", text(df.group(1)) if df else "")
    return table


def forms(w):
    """The word and the base forms a question may use it in."""
    out = {w}
    for suf, base in (("ed", ""), ("d", ""), ("ing", ""), ("ing", "e"), ("s", ""), ("es", ""), ("ied", "y")):
        if w.endswith(suf) and len(w) > len(suf) + 2:
            out.add(w[: -len(suf)] + base)
    return out


def find(stem, ans, table):
    cands = []
    for q in re.findall(r'[\u201c"]([A-Za-z][A-Za-z \-]{2,30})[\u201d"]', stem):
        cands.append(q.lower().strip())
    if ans:
        cands.append(ans.lower().strip())
    cands += [w.lower() for w in re.findall(r"[A-Za-z][A-Za-z-]{2,}", stem)]
    for c in cands:
        for f in forms(c):
            if f in table:
                return f, table[f]
    return None, None


def main(lessons):
    total = 0
    for n in lessons:
        for sec in ("vocab",):
            p = OUT / ("l%d" % n) / ("%s.html" % sec)
            if not p.is_file():
                continue
            s = p.read_text(encoding="utf-8")
            table = word_table(s)
            if not table:
                continue
            added = 0

            def patch(m):
                nonlocal added
                body = m[3]
                if 'lang="ar"' in body:
                    return m[0]
                st = re.search(r'<p\b[^>]*class="stem"[^>]*>.*?</p>', body, re.S)
                if not st:
                    return m[0]
                ans = re.search(r'data-ans="([^"]*)"', m[1])
                res = find(text(st.group(0)), ans.group(1) if ans else "", table)
                if not res or not res[0]:
                    return m[0]
                word, pair = res
                ar, dfn = pair if pair else ("", "")
                if not ar or BROKEN.search(ar):
                    return m[0]
                why = ('The book defines "%s" as: %s' % (word, dfn)) if dfn else \
                      ('The book gives "%s" as %s.' % (word, ar))
                arabic = ('<p class="bp" dir="rtl" lang="ar">%s<br>'
                          '<small lang="en" dir="ltr">From the book · the word\'s Arabic</small></p>'
                          % ar)
                note = ('<p class="bp" dir="ltr"><small>Our note · Why</small><br>%s</p>' % why)
                added += 1
                return m[1] + body[:st.end()] + arabic + note + body[st.end():] + m[4]

            s2 = ART.sub(patch, s)
            if s2 != s:
                p.write_text(s2, encoding="utf-8")
            print("l%d %s: %d cards given the book's word and a why line" % (n, sec, added))
            total += added
    print("vocab-why:", total)


if __name__ == "__main__":
    main([int(a) for a in sys.argv[1:]] or list(range(1, 21)))
