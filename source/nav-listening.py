# -*- coding: utf-8 -*-
"""Put a Listening row in a lesson's section list once it has a listening page."""
import re
from pathlib import Path

OUT = Path(__file__).resolve().parent / "out"


def main():
    added = 0
    for n in range(1, 21):
        d = OUT / ("l%d" % n)
        page = d / "listening.html"
        idx = d / "index.html"
        if not page.is_file() or not idx.is_file():
            continue
        s = idx.read_text(encoding="utf-8")
        if 'href="listening.html"' in s:
            continue
        m = re.search(r'(<a class="mrow" data-sec="reading" href="reading\.html">.*?</a>)', s, re.S)
        if not m:
            continue
        row = (m.group(1).replace('data-sec="reading"', 'data-sec="listening"')
               .replace('reading.html', 'listening.html')
               .replace('<span class="idx">04</span>', '<span class="idx">05</span>')
               .replace('>Reading<', '>Listening<'))
        s = s[:m.end()] + "\n" + row + s[m.end():]
        idx.write_text(s, encoding="utf-8")
        added += 1
    print("nav-listening:", added, "lesson pages linked")


if __name__ == "__main__":
    main()
