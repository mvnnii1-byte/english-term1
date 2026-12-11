# -*- coding: utf-8 -*-
"""A recording for every lesson that prints a text, not only a listening one.

A lesson whose book prints a listening script already has that recording. A
lesson whose book prints only a reading passage gets the passage read aloud,
with the page cited, and the page says plainly that the book prints no listening
part for that lesson. A lesson whose books print no text at all gets a page that
says so and no audio.

Nothing is written for the audio: the words are the passage already on the
lesson's reading page, which was taken from the printed page.
"""
import re
from html import escape, unescape
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "out"
TEMPLATE = OUT / "l9" / "listening.html"


def head(lesson):
    s = TEMPLATE.read_text(encoding="utf-8")
    h = s[:s.find("</head>") + len("</head>")]
    return re.sub(r"<title>[^<]*</title>", "<title>Listening — Lesson %d</title>" % lesson, h)


def passage_of(page):
    s = page.read_text(encoding="utf-8")
    m = re.search(r'<div class="passage[^"]*"[^>]*>(.*?)</div>', s, re.S)
    hdr = None
    if m:
        for h in re.finditer(r'<div class="block-h">\s*<span class="ins" dir="ltr">([^<]*)</span>\s*'
                             r'<span class="ins">([^<]*)</span>', s):
            if h.start() < m.start():
                hdr = h
    title = unescape(hdr.group(1)).strip() if hdr else ""
    cite = unescape(hdr.group(2)).strip() if hdr else ""
    if not m:
        return title, cite, []
    paras = []
    for chunk in re.findall(r"<p\b[^>]*>(.*?)</p>", m.group(1), re.S):
        t = " ".join(unescape(re.sub(r"<[^>]+>", " ", chunk)).split())
        if not t:
            continue
        if re.match(r"^\d+\.\s*Reading text:", t):
            continue
        paras.append(t)
    return title, cite, paras


def write_page(lesson, title, cite, paras):
    page = OUT / ("l%d" % lesson) / "listening.html"
    body = [head(lesson), '<body>\n<div class="wrap">\n<div class="shead">\n'
            '<div class="lab">Section <span class="num">5</span> of <span class="num">5</span></div>\n'
            '<h1>Listening</h1>\n<div class="ssub">The lesson text read aloud</div>\n</div>\n']
    if not paras:
        body.append('<div class="bpart"><div class="block-h"><span class="ins" dir="ltr">No text to read</span></div>'
                    '<p class="bp" dir="ltr">The Sparkles books print no reading passage and no listening script '
                    'for this lesson, so there is nothing to read aloud and this page has no recording.</p></div>\n')
        page.write_text("".join(body) + "</div>\n</body></html>\n", encoding="utf-8")
        return "no text"
    body.append('<div class="bpart"><div class="block-h"><span class="ins" dir="ltr">Text recording: %s</span>'
                '<span class="ins">%s</span></div>' % (escape(title or "lesson text"), escape(cite)))
    body.append('<div class="player"><button class="pbtn" type="button">▶ Play the recording</button>'
                '<span class="pspeeds"><button type="button" data-rate="0.75">0.75×</button>'
                '<button type="button" data-rate="1" class="on">1×</button>'
                '<button type="button" data-rate="1.25">1.25×</button></span>'
                '<span class="pnote">Full recording</span><audio preload="metadata" src="l%d_listening.mp3"></audio></div>' % lesson)
    body.append('<p class="bp" dir="ltr"><small>From the book</small><br>The Sparkles books print no listening part '
                'for this lesson. This is the lesson\'s reading text, printed on %s, read aloud exactly as printed; '
                'nothing has been added for the audio.</p>' % escape(cite))
    body.append('<div class="passage" dir="ltr" style="text-align:left">')
    body.append("".join('<p class="bp">%s</p>' % escape(p) for p in paras))
    body.append('</div></div>\n</div>\n</body></html>\n')
    page.write_text("".join(body), encoding="utf-8")
    return "%d paragraphs" % len(paras)


def nav_row(index):
    """Put a Listening row in the lesson's section list, once."""
    s = index.read_text(encoding="utf-8")
    if 'href="listening.html"' in s:
        return False
    m = re.search(r'(<a class="mrow" data-sec="reading" href="reading\.html">.*?</a>)', s, re.S)
    if not m:
        return False
    row = m.group(1).replace('data-sec="reading"', 'data-sec="listening"').replace('reading.html', 'listening.html')
    row = row.replace('<span class="idx">04</span>', '<span class="idx">05</span>').replace('>Reading<', '>Listening<')
    s = s[:m.end()] + "\n" + row + s[m.end():]
    index.write_text(s, encoding="utf-8")
    return True


def main():
    made = []
    for n in range(1, 21):
        lp = OUT / ("l%d" % n) / "listening.html"
        rp = OUT / ("l%d" % n) / "reading.html"
        if lp.is_file():
            s = lp.read_text(encoding="utf-8")
            if "<audio" in s and "Text recording:" not in s:
                continue
            if "Text recording:" in s:
                # rewrite only when the passage on the reading page has changed
                _t, _c, _p = passage_of(rp) if rp.is_file() else ("", "", [])
                old = re.search(r'<div class="passage[^"]*"[^>]*>(.*?)</div>', s, re.S)
                old_n = len(re.findall(r"<p\b", old.group(1))) if old else 0
                if old_n == len(_p):
                    continue
        if not rp.is_file():
            continue
        title, cite, paras = passage_of(rp)
        words = sum(len(p.split()) for p in paras)
        if words < 60:
            continue
        state = write_page(n, title, cite, paras)
        idx = OUT / ("l%d" % n) / "index.html"
        if idx.is_file():
            nav_row(idx)
        made.append((n, title, cite, state))
        print("l%d: %s | %s | %s" % (n, title[:52], cite, state))
    print("reading-audio:", len(made), "lesson pages written")


if __name__ == "__main__":
    main()
