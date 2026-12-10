# -*- coding: utf-8 -*-
"""Every page points at its own unit page, whatever depth the template wrote."""
import glob, os, re, sys

PAT = re.compile(r'(?:\.\./)*unit\d+\.html')


def unit_of(path, out):
    rel = os.path.relpath(path, out).replace(os.sep, "/")
    m = re.match(r'l(\d+)/', rel)
    if m:
        n = int(m.group(1))
        return (n - 1) // 4 + 1
    m = re.match(r'story/ch(\d+)\.html$', rel)
    if m:
        return int(m.group(1))
    m = re.match(r'unit(\d+)\.html$', rel)
    if m:
        return int(m.group(1))
    return None


def run(out):
    n = 0
    files = glob.glob(os.path.join(out, "*", "*.html")) + glob.glob(os.path.join(out, "*.html"))
    for fp in files:
        rel = os.path.relpath(fp, out).replace(os.sep, "/")
        u = unit_of(fp, out)
        m = re.match(r'story/ch(\d+)\.html$', rel)
        unitless = bool(m) and int(m.group(1)) > 5
        h = open(fp, encoding="utf-8").read()
        h2 = h
        if unitless:
            # chapters 6-10 have no unit page: point those links at the story index
            h2 = PAT.sub("index.html", h2)
        elif u:
            depth = os.path.relpath(fp, out).count(os.sep)
            target = ("../" * depth) + "unit%d.html" % u
            h2 = PAT.sub(target, h2)
        depth = os.path.relpath(fp, out).count(os.sep)
        if depth == 0:
            # root pages: a ../unitN.html link escapes the site root
            m2 = re.match(r'unit(\d+)-grammar\.html$', rel)
            home = ("unit%s.html" % m2.group(1)) if m2 else "index.html"
            h2 = re.sub(r'\.\./unit(\d+)\.html', home, h2)
        h2 = h2.replace('<span class="rl">rule</span>', "")
        if '<div class="rule1"></div>' in h2:
            h2 = h2.replace('<div class="rule1"></div>', "")
            if "ansgap" not in h2:
                h2 = h2.replace("</style>", ".ans .bar+.why{margin-top:12px}/*ansgap*/</style>", 1)
        if h2 != h:
            open(fp, "w", encoding="utf-8").write(h2)
            n += 1
    return n


if __name__ == "__main__":
    print("links", run(os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")))
