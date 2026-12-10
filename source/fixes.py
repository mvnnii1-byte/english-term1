# -*- coding: utf-8 -*-
"""Targeted repairs for extraction artefacts on the built pages."""
import os, re

P22 = re.compile(r'<p class="bp arp">(?:(?!</p>).)*?\u0623\u0645\u0631\u064b\u0627(?:(?!</p>).)*?</p>', re.S)
ISO = '<span dir="ltr" style="unicode-bidi:isolate">%s</span>'
AR = '<span class="ar" dir="rtl">%s</span>'
P22_NEW = ('<p class="bp arp">'
           + AR % "\u064a\u0645\u0643\u0646 \u0623\u0646 \u062a\u0623\u062a\u064a \u062c\u0645\u0644\u0629 \u0627\u0644\u0646\u062a\u064a\u062c\u0629 \u0623\u0645\u0631\u064b\u0627 ("
           + ISO % "imperative" + " "
           + AR % "\u0623\u0648" + " "
           + ISO % "present simple" + " "
           + AR % "\u0623\u0648" + " "
           + ISO % "modal"
           + AR % "\u060c \u0648\u064a\u0645\u0643\u0646 \u0648\u0636\u0639" + " "
           + ISO % "if-clause" + " "
           + AR % "\u0641\u064a \u0623\u0648\u0644 \u0627\u0644\u062c\u0645\u0644\u0629 \u0623\u0648 \u0622\u062e\u0631\u0647\u0627." + '</p>')

CELL = [
    ('<td class="mn">7</td><td class="mw">academic performance</td><td class="mg" dir="rtl"></td>',
     '<td class="mn">7</td><td class="mw">academic performance</td><td class="mg" dir="rtl">\u0627\u0644\u0623\u062f\u0627\u0621</td>'),
    ('<td class="mn">5</td><td class="mw">respondents</td><td class="mg" dir="rtl"></td>',
     '<td class="mn">5</td><td class="mw">respondents</td><td class="mg" dir="rtl">\u0627\u0644\u0645\u0634\u0627\u0631\u0643\u0648\u0646 \u0641\u064a \u0627\u0644\u0627\u0633\u062a\u0628\u064a\u0627\u0646</td>'),
    ('<td class="mn">10</td><td class="mw">counseling</td><td class="mg" dir="rtl"></td>',
     '<td class="mn">10</td><td class="mw">counseling</td><td class="mg" dir="rtl">\u0627\u0644\u0625\u0631\u0634\u0627\u062f / \u0627\u0644\u0627\u0633\u062a\u0634\u0627\u0631\u0627\u062a</td>'),
]

L3_PAIRS = [
    (1, "responsibility", "\u0645\u0633\u0626\u0648\u0644\u064a\u0629"),
    (2, "agency", "\u0627\u0644\u0627\u0633\u062a\u0642\u0644\u0627\u0644\u064a\u0629"),
    (3, "nutritiously", "\u0628\u0634\u0643\u0644 \u0645\u0639\u064a\u0651\u0646"),
    (4, "external forces", "\u0642\u0648\u0649 \u062e\u0627\u0631\u062c\u064a\u0629"),
    (5, "landmark study", "\u062f\u0631\u0627\u0633\u0629 \u0645\u062d\u0648\u0631\u064a\u0629"),
    (6, "significantly", "\u0628\u0634\u0643\u0644 \u0648\u0627\u0636\u062d"),
    (7, "socioeconomic background", "\u062e\u0644\u0641\u064a\u0629 \u0627\u062c\u062a\u0645\u0627\u0639\u064a\u0629 \u0648\u0627\u0642\u062a\u0635\u0627\u062f\u064a\u0629"),
    (8, "limited income", "\u062f\u062e\u0644 \u0645\u062d\u062f\u0648\u062f"),
    (9, "brands", "\u0639\u0644\u0627\u0645\u0627\u062a \u062a\u062c\u0627\u0631\u064a\u0629"),
    (10, "entirely", "\u062a\u0645\u0627\u0645\u0627\u064b"),
    (11, "communities", "\u0645\u062c\u062a\u0645\u0639\u0627\u062a"),
    (12, "proponents", "\u0627\u0644\u0645\u0646\u0627\u0635\u0631\u0648\u0646"),
    (13, "freedom", "\u0627\u0644\u062d\u0631\u064a\u0629"),
    (14, "shift", "\u064a\u0639\u0628\u0651\u0631/ \u064a\u0628\u062f\u0651\u0644"),
]

L3_TBL = ('<div class="mtblwrap" dir="ltr"><table class="mtbl"><thead><tr><th>#</th>'
          '<th>Word</th><th style="text-align:right">Meaning</th></tr></thead><tbody>'
          + "".join('<tr><td class="mn">%d</td><td class="mw">%s</td>'
                    '<td class="mg" dir="rtl">%s</td></tr>' % r for r in L3_PAIRS)
          + "</tbody></table></div>")

L3 = re.compile(r'(<p class="bp(?: arp)?">)((?:(?!</p>).)*?)1 responsibility(?:(?!</p>).)*?</p>', re.S)

SIMPLE = [
    ("(Defining))", "(Defining)"),
    ("(Non-defining))", "(Non-defining)"),
    ("E S S AY Q U E S T I O N S", "ESSAY QUESTIONS"),
    ('class="bar" dir="ltr"><span>correct <b>', 'class="bar" dir="ltr"><span><b>'),
]


ROW = re.compile(r'<tr><td data-l="">([^<]*)</td><td data-l=""></td></tr>')


def _row(m):
    a = m.group(1)
    k = re.search(r"[\u0600-\u06FF]", a)
    if not k:
        return m.group(0)
    return ('<tr><td data-l="">%s</td><td data-l="">%s</td></tr>'
            % (a[:k.start()].strip(), a[k.start():].strip()))


def _swap_fnlist(h):
    """Lesson 3's 14-item glossary is rendered as a footnote list; replace it with the
    printed matching table (pairs read off the book page)."""
    i = h.find('<div class="fnlist">')
    while i != -1:
        if '>responsibility<' in h[i:i + 8000]:
            depth = 0
            end = None
            for m in re.finditer(r"<div\b|</div>", h[i:]):
                depth += 1 if m.group(0) != "</div>" else -1
                if depth == 0:
                    end = i + m.end()
                    break
            if end:
                return h[:i] + L3_TBL + h[end:]
        i = h.find('<div class="fnlist">', i + 1)
    return h


def run(out):
    n22 = ns = 0
    for root, _d, files in os.walk(out):
        for f in files:
            if not f.endswith(".html"):
                continue
            fp = os.path.join(root, f)
            h = open(fp, encoding="utf-8").read()
            o = h
            h, k = P22.subn(P22_NEW, h)
            n22 += k
            h, kr = ROW.subn(_row, h)
            ns += kr
            h, k3 = L3.subn(lambda m: m.group(1) + m.group(2) + L3_TBL, h)
            ns += k3
            h2 = _swap_fnlist(h)
            if h2 != h:
                ns += 1
                h = h2
            for a, b in CELL:
                if a in h:
                    ns += h.count(a)
                    h = h.replace(a, b)
            for a, b in SIMPLE:
                if a in h:
                    ns += h.count(a)
                    h = h.replace(a, b)
            if h != o:
                open(fp, "w", encoding="utf-8").write(h)
    print("fixes p22=%d simple=%d" % (n22, ns))
