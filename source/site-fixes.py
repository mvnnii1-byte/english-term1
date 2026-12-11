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


def main():
    css_added = dead_buttons = guarded = 0
    for p in sorted(OUT.rglob("*.html")):
        s = p.read_text(encoding="utf-8", errors="ignore")
        orig = s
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
