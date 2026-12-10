# -*- coding: utf-8 -*-
"""Two L8 word cards the page was missing, from the book's own word tables.

The audit listed six L8 entries as absent. Four of them (direct, give up,
outdoors, step by step) are already on l8/vocab.html as cards; at first and
finally were the only two genuinely missing. Both rows come from the
Explanation Book's Lesson 8 word table, with the book's Arabic, definition,
example and collocation.
"""
import hashlib
import os

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = os.path.join(HERE, "out", "l8", "vocab.html")
MARK = "at first"

CARDS = [
    ("at first", "expr", "في البداية", "in the beginning",
     "At first, everything felt calm.", "at first + comma"),
    ("finally", "adv", "أخيرًا", "after a long time",
     "Finally, we stopped.", "finally + comma"),
]


def key(t):
    return hashlib.sha1(t.strip().encode("utf-8")).hexdigest()[:10]


def card(w, pos, ar, dfn, ex, coll):
    return ('<div class="vw" data-w="%s"> <div class="vtop"><span class="w">%s</span>'
            '<span class="pos">%s</span>'
            '<button class="spk" type="button" data-au="%s" aria-label="Hear the word">&#9654;</button>'
            '<span class="known">Known</span></div> '
            '<div class="armean"><span class="arv">%s</span><span class="src">From the book</span></div> '
            '<div class="ex">%s<button class="spk" type="button" data-au="%s" '
            'aria-label="Hear the sentence">&#9654;</button></div> '
            '<div class="coll">%s</div> <div class="dfn">%s</div> </div>'
            % (w, w, pos, key(w), ar, ex, key(ex), coll, dfn))


def main():
    s = open(PAGE, encoding="utf-8").read()
    if 'data-w="at first"' in s and 'data-w="finally"' in s:
        print("addwords: l8 already carries both cards")
        return
    i = s.find('<div class="nextbar">')
    if i < 0:
        raise SystemExit("addwords: no nextbar anchor in l8/vocab.html")
    j = s.rfind('</div></div>', 0, i)
    if j < 0:
        raise SystemExit("addwords: cannot find the end of the word list")
    new = "".join(card(*c) for c in CARDS if 'data-w="%s"' % c[0] not in s)
    s = s[:j] + new + s[j:]
    open(PAGE, "w", encoding="utf-8").write(s)
    print("addwords: l8/vocab.html -> %d card(s) added" % len(CARDS))


main()
