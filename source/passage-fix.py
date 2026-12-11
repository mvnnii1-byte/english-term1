# -*- coding: utf-8 -*-
"""Rebuild a lesson's reading passage from the printed pages, column for column.

The earlier extraction read the two-column PDF row by row, which interleaved
sentences and left footnote numbers as bare digits. This reads the page with
pdftotext -layout (already saved page by page), keeps the passage region, drops
the JRE boxes, and turns a footnote number into a superscript.
"""
import re, sys
from html import escape
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "out"
EXP = Path("/tmp/exp402.txt")
EXAM = Path("/tmp/examq.txt")


def pages(path):
    return path.read_text(encoding="utf-8", errors="ignore").split("\f")


def strip_jre(txt):
    return re.sub(r"(?s)JRE QUESTION.*?According to the text\.\.\.", " ", txt)


def sup(txt):
    """A digit glued to a word, or a bare number before punctuation, is a footnote."""
    txt = re.sub(r"(?<=[A-Za-z])\s?(\d{1,2})(?=[\s,.;:)])", r"<sup>\1</sup>", txt)
    txt = re.sub(r"(<sup>\d{1,2}</sup>)\s(\d{1,2})(?=[\s,.;:)])", r"\1<sup>\2</sup>", txt)
    return txt


def passage(raw):
    txt = strip_jre(raw)
    # drop running heads, page numbers and the footnote table at the foot
    lines = []
    for ln in txt.split("\n"):
        s = ln.rstrip()
        if re.search(r"S ?P ?A ?R ?K ?L ?E ?S|WRITE HERE|^\s*\d+\s*$", s):
            continue
        if re.match(r"^\s*\d{1,2}\s+[A-Za-z].*[\u0600-\u06FF]", s):
            continue
        lines.append(s)
    txt = "\n".join(lines)
    # a blank-line separated block is a paragraph
    paras = [" ".join(p.split()) for p in re.split(r"\n\s*\n", txt)]
    out = []
    for p in paras:
        if len(p.split()) < 12:
            continue
        if re.match(r"^(Lesson \d|Section [A-D]|Key idea|REMEMBER|\d\.\s)", p):
            continue
        out.append(sup(p))
    return out


def build(lesson, source, first, last, start_marker):
    src = pages(EXP if source == "exp" else EXAM)
    raw = "\n".join(src[first - 1:last])
    i = raw.find(start_marker)
    if i >= 0:
        raw = raw[i:]
    paras = passage(raw)
    return paras


if __name__ == "__main__":
    tests = {
        "l7": ("exp", 151, 152, "2. Reading text: Moving More"),
        "l8": ("exp", 178, 181, "2. Reading text"),
        "l9": ("exp", 193, 194, "Reading and listening text"),
        "l18": ("exp", 356, 357, "Listening and reading text"),
    }
    for k, (src, a, b, mark) in tests.items():
        ps = build(k, src, a, b, mark)
        print("== %s: %d paragraphs, %d words" % (k, len(ps), sum(len(re.sub('<[^>]+>', '', p).split()) for p in ps)))
        for p in ps[:3]:
            print("   >", re.sub("<[^>]+>", "", p)[:150])


# --- writer -----------------------------------------------------------------
CONFIG = {
    # lesson: (source, first pdf page, last pdf page, start marker, stop marker)
    "l7": ("exp", 151, 152, "2. Reading text: Moving More", "THINK IN ENGLISH"),
    "l9": ("exp", 193, 194, "Reading and listening text", "When I stood at the entrance"),
    "l8": ("exp", 167, 168, "2. Reading text (literary extract): Not Exactly a Relaxing Day", "THINK IN ENGLISH"),
}


def write(lesson):
    src, a, b, start, stop = CONFIG[lesson]
    paras = build(lesson, src, a, b, start)
    if stop:
        keep = []
        for p in paras:
            if stop in p:
                break
            keep.append(p)
        paras = keep
    page = OUT / lesson / "reading.html"
    s = page.read_text(encoding="utf-8")
    m = re.search(r'(<div class="passage[^"]*"[^>]*>)(.*?)(</div>)', s, re.S)
    if not m:
        return "no passage div"
    block = "".join('<p class="bp">%s</p>' % p for p in paras)
    s = s[:m.start(2)] + block + s[m.end(2):]
    page.write_text(s, encoding="utf-8")
    return "%d paragraphs, %d words" % (len(paras), sum(len(re.sub('<[^>]+>', '', p).split()) for p in paras))




# --- straight repairs inside a passage that is otherwise right --------------
L4_PARA = ("Cultural background also was a significant factor in how teenagers managed stress. Students from families with "
           "strong collectivist<sup>6</sup> values were considerably more likely to seek emotional support from parents or "
           "siblings when facing difficulties. In contrast<sup>7</sup>, students from more individualistic<sup>8</sup> "
           "household environments tended to rely on individual coping strategies, such as listening to music, exercising "
           "alone, or spending time in nature. Neither approach was found to be universally more effective; rather, the study "
           "suggested that the availability and quality of support networks were the decisive<sup>9</sup> variables.")

THALER_PARA = ('<p class="bp">Economist Richard Thaler' + chr(8217) + 's concept of the ' + chr(8220) + 'nudge' + chr(8221) +
               ' captures this idea precisely: small, well-designed changes to the context in which decisions are made can '
               'shift<sup>14</sup> behavior without restricting freedom. From this viewpoint, responsibility is not abandoned '
               'by the individual ' + chr(8212) + ' it is supported and shared by the structures around them.</p>')

REPAIRS = {
    "l3": [("the healthier choice becomes the easier choice.</p>",
            "the healthier choice becomes the easier choice.</p>" + THALER_PARA),
           ("to eat nutritiously , to sleep well", "to eat nutritiously<sup>3</sup>, to sleep well"),
           ("do not remove individual freedom " + chr(8212) + " they reshape",
            "do not remove individual freedom<sup>13</sup> " + chr(8212) + " they reshape")],
    "l4": [("The researchers also noted a significant gap", L4_PARA + "</p><p class=\"bp\">The researchers also noted a significant gap")],
    "l18": [("the policy 15 that are making this possible", "the policy frameworks<sup>15</sup> that are making this possible")],
}


def repair(lesson):
    page = OUT / lesson / "reading.html"
    s = page.read_text(encoding="utf-8")
    before = s
    for old, new in REPAIRS.get(lesson, []):
        s = s.replace(old, new)
    if lesson == "l3":
        m = re.search(r'(<div class="passage[^"]*"[^>]*>)(.*?)(</div>)', s, re.S)
        if m:
            body = re.sub(r"(?<=[A-Za-z])\s?(\d{1,2})(?=[\s,.;:)])", r"<sup>\1</sup>", m.group(2))
            paras = re.findall(r'<p class="bp">.*?</p>', body, re.S)
            keep = []
            for p_ in paras:
                plain = re.sub(r"<[^>]+>", " ", p_)
                if re.search(r"[\u0600-\u06FF]", plain) and re.search(r"\d", plain):
                    break
                keep.append(p_)
            body = "".join(keep) if keep else body
            s = s[:m.start(2)] + body + s[m.end(2):]
        m = re.search(r'(<div class="passage[^"]*"[^>]*>)(.*?)(</div>)', s, re.S)
        if m:
            body = re.sub(r'(?<=[A-Za-z])\s?(\d{1,2})(?=[\s,.;:)])', r'<sup>\1</sup>', m.group(2))
            body = re.sub(r'(<sup>\d{1,2}</sup>)\s(\d{1,2})(?=[\s,.;:)])', r'\1<sup>\2</sup>', body)
            kept = []
            for p_ in re.findall(r'<p class="bp">.*?</p>', body, re.S):
                plain = ' '.join(re.sub(r'<[^>]+>', ' ', p_).split())
                if re.match(r'(JRE QUESTION|J claim R because|\d\. Reading:)', plain):
                    continue
                kept.append(p_)
            if kept:
                body = ''.join(kept)
            if lesson == "l4" and "no separate reading text" not in body:
                body = '<p class="bp" dir="ltr"><small>Our note</small><br>This lesson has no separate reading text. The text below is the listening text of this lesson, printed in the Explanation Book under Lesson 4 · Living Under Pressure, pp83-84, and the listening questions are set on it.</p>' + body
            s = s[:m.start(2)] + body + s[m.end(2):]
    if s != before:
        page.write_text(s, encoding="utf-8")
        return "repaired"
    return "unchanged"


if __name__ == "__main__" and len(sys.argv) > 1:
    for lesson in sys.argv[1:]:
        if lesson in CONFIG:
            print(lesson, write(lesson))
        print(lesson, repair(lesson))
