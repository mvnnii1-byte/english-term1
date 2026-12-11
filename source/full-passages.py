# -*- coding: utf-8 -*-
"""Put the whole printed passage on a reading page that carried only a fragment.

The four passages here were located in the Explanation Book by their printed
title, and each one's opening sentence was checked against the fragment already
on the page before it was used. The text is the book's, with the footnote
numbers dropped and nothing else changed; the page number is cited above it.
"""
import json, re
from html import escape, unescape
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "out"
DATA = HERE / "full-passages.json"
CITE = {"l10": "Explanation Book · pp208-209",
        "l11": "Explanation Book · pp226-227",
        "l14": "Explanation Book · pp278-279",
        "l16": "Explanation Book · pp312-313"}


FROM_LISTENING = ["l9", "l12", "l15", "l20"]


def listening_passage(lesson):
    """The same printed text, already on the lesson's listening page."""
    page = OUT / lesson / "listening.html"
    if not page.is_file():
        return [], ""
    s = page.read_text(encoding="utf-8")
    m = re.search(r'<div class="passage[^"]*"[^>]*>(.*?)</div>', s, re.S)
    if not m:
        return [], ""
    paras = []
    for chunk in re.findall(r"<p\b[^>]*>(.*?)</p>", m.group(1), re.S):
        t = " ".join(unescape(re.sub(r"<[^>]+>", " ", chunk)).split())
        if t and not re.match(r"^\d+\.\s*(Reading|Listening)", t):
            paras.append(t)
    hdr = re.search(r'<div class="block-h">\s*<span class="ins" dir="ltr">[^<]*</span>\s*<span class="ins">([^<]*)</span>', s)
    return paras, (unescape(hdr.group(1)).strip() if hdr else "")


def main():
    data = json.loads(DATA.read_text(encoding="utf-8"))
    for lesson in FROM_LISTENING:
        paras, cite = listening_passage(lesson)
        if paras and cite:
            data[lesson] = paras
            CITE[lesson] = cite
    for lesson, paras in data.items():
        page = OUT / lesson / "reading.html"
        if not page.is_file() or not paras:
            continue
        s = page.read_text(encoding="utf-8")
        m = re.search(r'(<div class="passage[^"]*"[^>]*>)(.*?)(</div>)', s, re.S)
        if not m:
            continue
        block = "".join('<p class="bp">%s</p>' % escape(p) for p in paras)
        s = s[:m.start(2)] + block + s[m.end(2):]
        # cite the printed pages on the block header above the passage
        hdr = None
        for h in re.finditer(r'(<span class="ins">)([^<]*)(</span>)', s):
            if h.start() < m.start():
                hdr = h
        if hdr and lesson in CITE:
            s = s[:hdr.start(2)] + CITE[lesson] + s[hdr.end(2):]
        page.write_text(s, encoding="utf-8")
        print("%s: %d paragraphs, %d words on the reading page" % (lesson, len(paras), sum(len(p.split()) for p in paras)))


if __name__ == "__main__":
    main()
