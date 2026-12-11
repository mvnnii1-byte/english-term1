# -*- coding: utf-8 -*-
"""Small repairs that apply to every built page.

- a section header that cannot wrap and pushes the page wider than the screen;
- a play button whose audio file was never made;
- a page script that assumes a reveal button exists on every card.
"""
import re
from pathlib import Path

OUT = Path(__file__).resolve().parent / "out"

WRAP_CSS = ("<style>.block-h{flex-wrap:wrap}"
            ".block-h span.ins,.block-h .ins,span.ins{white-space:normal !important;"
            "overflow-wrap:anywhere;word-break:break-word;min-width:0}"
            ".bpart,.block-h,.qgroup,article.q{max-width:100%}</style>")

REV_GUARD_OLD = "a.querySelector('.rev').addEventListener('click',function(){"
REV_GUARD_NEW = ("var _rev=a.querySelector('.rev');if(_rev)_rev.addEventListener('click',function(){")


L1_NOTE = ('<p class="bp" dir="ltr"><small>Our note</small><br>This lesson has no separate '
           'reading text. The text below is the listening text of this lesson, printed in the '
           'Explanation Book under Lesson 1 \u00b7 Social Media and Self-Image, pp5-6, and the '
           'listening questions are set on it.</p>')

L13_OLD = ("better 27. These changes do not cost a lot of money. If these recommendations<sup>28</sup> habits are followed")
L13_NEW = ("better habits<sup>27</sup>. These changes do not cost a lot of money. If these recommendations<sup>28</sup> are followed")


def fix_l1(s):
    if "no separate reading text" in s:
        return s
    anchor = '<span class="ins" dir="ltr">Listening text: The Impossible Standard</span><span class="ins">Explanation Book \u00b7 p5</span></div>'
    if anchor in s:
        return s.replace(anchor, anchor + L1_NOTE, 1)
    return s


def fix_l13(s):
    s = s.replace(L13_OLD, L13_NEW)
    m = re.search(r'(<div class="passage[^"]*"[^>]*>)(.*?)(</div>)', s, re.S)
    if not m:
        return s
    body = m.group(2)
    k = body.find("a few years.")
    if k > 0:
        end = body.find("</p>", k)
        if end > 0:
            body = body[:end + 4]
            s = s[:m.start(2)] + body + s[m.end(2):]
    return s


GAP_SUP = re.compile(r"(<sup>\d{1,2}</sup>)\s+([.,;:])")
GAP_PLAIN = re.compile(r"([A-Za-z])\s+([.,;:])")


def close_gaps(s):
    def fix_block(m):
        body = GAP_SUP.sub(r"\1\2", m.group(2))
        body = GAP_PLAIN.sub(r"\1\2", body)
        return m.group(1) + body + m.group(3)
    return re.sub(r'(<div class="passage[^"]*"[^>]*>)(.*?)(</div>)', fix_block, s, flags=re.S)


def main():
    css_added = dead_buttons = guarded = 0
    for p in sorted(OUT.rglob("*.html")):
        s = p.read_text(encoding="utf-8", errors="ignore")
        orig = s
        s = close_gaps(s)
        if p.parent.name == "l1" and p.name == "reading.html":
            s = fix_l1(s)
        if p.parent.name == "l4" and p.name == "reading.html":
            s = s.replace("Explanation Book \u00b7 p84</span>", "Explanation Book \u00b7 pp83-84</span>")
        if p.parent.name == "l13" and p.name == "reading.html":
            s = fix_l13(s)
        if "</head>" in s and ".block-h{flex-wrap:wrap}" not in s:
            s = s.replace("</head>", WRAP_CSS + "</head>", 1)
            css_added += 1
        # a speaker button whose file is not there
        def drop(m):
            nonlocal dead_buttons
            tag = m.group(0)
            au = re.search(r'data-au="([^"]+)"', tag)
            if au and not (p.parent / "audio" / (au.group(1) + ".mp3")).is_file() \
                    and not (OUT / "audio" / (au.group(1) + ".mp3")).is_file():
                dead_buttons += 1
                return ""
            return tag
        s = re.sub(r'<button class="spk"[^>]*>.*?</button>', drop, s, flags=re.S)
        if REV_GUARD_OLD in s:
            s = s.replace(REV_GUARD_OLD, REV_GUARD_NEW)
            guarded += 1
        if s != orig:
            p.write_text(s, encoding="utf-8")
    print("site-fixes: css on %d pages, %d dead play buttons removed, %d reveal guards" %
          (css_added, dead_buttons, guarded))


if __name__ == "__main__":
    main()
