# -*- coding: utf-8 -*-
"""Put the book-topic images into the built pages (7 per lesson)."""
import json, os, re, html as H

MAN = "/downloads/english/page/img_manifest.json"
SECTIONS = ["skills", "grammar", "vocab", "reading", "listening"]


def fig(m, cls="fig", prefix=""):
    if not m:
        return ""
    m = dict(m); m["file"] = prefix + m["file"]
    artist = (m.get("artist") or "").strip()
    artist = artist.split(":")[-1].strip() if len(artist) > 40 else artist
    credit = " · ".join(x for x in [artist, m.get("license", "")] if x)
    src = "Openverse" if m.get("source") == "openverse" else "Wikimedia Commons"
    return (f'<figure class="{cls}"><img src="{m["file"]}" alt="" loading="lazy">'
            f'<figcaption>{H.escape(credit, quote=False)} · '
            f'<a href="{m["page"]}" target="_blank" rel="noopener">{src}</a></figcaption></figure>')


def _div_end(h, i):
    """Index of the closing </div> that matches the <div> opened at i."""
    pos, depth = i, 0
    rx = re.compile(r"<(/?)div\b")
    while True:
        m = rx.search(h, pos)
        if not m:
            return -1
        if m.group(1):
            depth -= 1
            if depth == 0:
                return m.start()
        else:
            depth += 1
        pos = m.end()


def mark(h):
    return h.replace('<div class="wrap">', '<div class="wrap withfig">', 1)


def after_opening(h, block):
    """Insert `block` as a sibling right after the first .bpart block."""
    i = h.find('<div class="bpart"')
    if i < 0:
        return None
    end = _div_end(h, i)
    if end < 0:
        return None
    return h[:end + 6] + block + h[end + 6:]


def run(out):
    man = json.load(open(MAN))
    n_placed = 0
    for n in (1, 2, 3, 4):
        lm = man.get(str(n), {})
        # lesson page: topic image above the section rows
        fp = os.path.join(out, "l%d" % n, "index.html")
        h = open(fp).read()
        if 'class="fig"' not in h and lm.get("topic"):
            marker = '<div class="lrow"'
            if marker in h:
                h = h.replace(marker, fig(lm["topic"], prefix="../") + marker, 1)
                open(fp, "w").write(h)
                n_placed += 1
        # section pages
        for s in SECTIONS:
            fp = os.path.join(out, "l%d" % n, s + ".html")
            if not os.path.exists(fp):
                continue
            h = open(fp).read()
            if 'class="fig"' in h:
                continue
            m = lm.get(s)
            if s == "reading" and lm.get("passage"):
                marker = '<div class="passage"'
                if marker in h:
                    h = h.replace(marker, fig(lm["passage"], "fig figp", "../") + marker, 1)
            if m:
                nh = after_opening(h, fig(m, prefix="../"))
                if nh is not None:
                    h = mark(nh)
            open(fp, "w").write(h)
            n_placed += 1
    return n_placed


if __name__ == "__main__":
    print("placed", run(os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")))
