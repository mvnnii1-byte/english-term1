# -*- coding: utf-8 -*-
"""Revision Book extraction that keeps the printed columns apart.

The book sets two columns per page (plus a narrow difficulty column), so reading
PyMuPDF text line by line glues the columns together: answers get cut at the
comma and an option swallows the next section heading. This reads the page as
blocks, keeps each block's own lines, and orders blocks column by column.
"""
import re
import pymupdf

BOOK = "/downloads/Sparkles_Revision_Book_Term1-3280769d.pdf"
_DOC = None
MID = 295.0          # page middle: left column ends, right column starts
FOOTER = re.compile(r"SPARKLES|Second Year Baccalaureate|Revision Book|^\d{1,3}$")


def doc():
    global _DOC
    if _DOC is None:
        _DOC = pymupdf.open(BOOK)
    return _DOC


def blocks(idx):
    """[(x0, y0, x1, y1, [lines])] in reading order: left column, then right."""
    out = []
    for b in doc()[idx].get_text("blocks"):
        t = b[4].strip()
        if not t:
            continue
        lines = [l.strip() for l in t.split("\n") if l.strip() and not FOOTER.search(l.strip())]
        if lines:
            out.append([b[0], b[1], b[2], b[3], lines])
    out.sort(key=lambda b: (0 if b[0] < MID else 1, round(b[1], 1)))
    return out


def _split_wide(b):
    """A block that spans both columns holds two table cells side by side."""
    x0, y0, x1, y1, lines = b
    if x1 < MID + 5:
        return [b]
    left, right = [], []
    for l in lines:
        (left if len(l) < 0 else left).append(l)
    # the line text cannot be split, so re-read the words of this block
    words = [w for w in doc_words(y0, y1, x0, x1)]
    def cell(lo, hi):
        rows = {}
        for w in words:
            if lo <= w[0] < hi:
                rows.setdefault(round((w[1] + w[3]) / 2 / 5.0), []).append(w)
        return [" ".join(x[4] for x in sorted(rows[k], key=lambda w: w[0])) for k in sorted(rows)]
    out = []
    for lo, hi in ((x0 - 1, MID), (MID, x1 + 1)):
        ls = [l for l in cell(lo, hi) if l.strip()]
        if ls:
            out.append([lo, y0, hi, y1, ls])
    return out


_CUR = [None]


def doc_words(y0, y1, x0, x1):
    page = _CUR[0]
    return [w for w in page.get_text("words")
            if w[0] >= x0 - 2 and w[2] <= x1 + 2 and w[1] >= y0 - 2 and w[3] <= y1 + 2]


def set_page(idx):
    _CUR[0] = doc()[idx]


COLUMNS = ((40, 140, 140, 298), (298, 398, 398, 560))


def _cell_lines(idx, lo, hi, y0, y1):
    """[(y, text)] for the words of one table cell, one entry per printed line."""
    page = doc()[idx]
    ws = [w for w in page.get_text("words") if lo <= w[0] < hi and y0 <= w[1] <= y1]
    ws.sort(key=lambda w: (w[1], w[0]))
    rows = []
    for w in ws:
        if rows and abs(w[1] - rows[-1][0]) <= 3.5:
            rows[-1][1].append(w)
        else:
            rows.append([w[1], [w]])
    return [(y, " ".join(x[4] for x in sorted(v, key=lambda w: w[0]))) for y, v in rows]


def _entries(lines, gap=14.0):
    """Group printed lines into entries: a jump of more than one line starts a new one."""
    out = []
    for y, t in lines:
        if out and y - out[-1][0] < gap:
            out[-1][1].append(t)
        else:
            out.append([y, [t]])
    return [re.sub(r"\s+", " ", " ".join(v)).strip() for _, v in out]


def vocab():
    """The KEY VOCABULARY REVISION table, one (term, definition) per entry.

    A definition starts a new entry; the term is every printed term line that
    falls between this definition's first line and the next one's, so a term
    printed over three lines stays one term.
    """
    out = []
    for tlo, thi, dlo, dhi in COLUMNS:
        terms = _cell_lines(2, tlo, thi, 128, 535)
        dlines = _cell_lines(2, dlo, dhi, 128, 535)
        ty = [y for y, _ in terms]
        defs, first, last = [], [], None
        for y, t in dlines:
            aligned = any(abs(y - k) <= 3.5 for k in ty)
            if not defs or (aligned and last is not None and y - last > 12):
                defs.append(t)
                first.append(y)
            else:
                defs[-1] = defs[-1] + " " + t
            last = y
        defs = [re.sub(r"\s+", " ", d).strip() for d in defs]
        for i, text in enumerate(defs):
            lo = first[i] - 2
            hi = first[i + 1] - 2 if i + 1 < len(first) else 10 ** 6
            word = " ".join(t for y, t in terms if lo <= y < hi)
            out.append((re.sub(r"\s+", " ", word).strip(), text))
    return out



def spans(unit=None):
    """{unit: dict(start, test, ans, end)} as pdf page indexes.

    The vocabulary page of unit 1 also carries the test heading, so the start is
    the first page of the unit that is neither its test page nor its answers page.
    """
    seen = {}
    for i in range(len(doc())):
        text = doc()[i].get_text()
        m = re.search(r"UNIT (\d) · REVISION", text)
        if not m:
            continue
        u = int(m.group(1))
        d = seen.setdefault(u, {"pages": [], "test": None, "ans": None})
        d["pages"].append(i)
        if re.search(r"UNIT %d · REVISION ANSWERS" % u, text):
            d["ans"] = i
        elif re.search(r"UNIT %d · REVISION TEST" % u, text):
            d["test"] = i
    out = {}
    for u, d in seen.items():
        cand = [i for i in d["pages"] if i != d["ans"]]
        out[u] = {"start": min(cand) if cand else None, "test": d["test"], "ans": d["ans"]}
    starts = sorted(v["start"] for v in out.values() if v["start"] is not None)
    for u, v in out.items():
        later = [x for x in starts if x > v["start"]]
        v["end"] = later[0] if later else len(doc())
    return out



def page_lines(idx):
    """Printed lines of one page, left column first, then the right column."""
    page = doc()[idx]
    words = [w for w in page.get_text("words") if w[4].strip()]
    # the narrow right column only holds the printed difficulty tag (Easy/Medium/Hard);
    # it is not part of the question text
    words = [w for w in words if not (w[0] >= 500 and w[4] in ("Easy", "Medium", "Hard"))]
    mid = [w for w in words if 250 <= w[0] <= 350]
    two = len(mid) < max(3, len(words) * 0.02)
    cols = ((0, 295.0), (295.0, 9999)) if two else ((0, 9999),)
    out = []
    for lo, hi in cols:
        rows = []
        for w in sorted([w for w in words if lo <= w[0] < hi], key=lambda w: (w[1], w[0])):
            if rows and abs(w[1] - rows[-1][0]) <= 3.5:
                rows[-1][1].append(w)
            else:
                rows.append([w[1], [w]])
        for y, ws in rows:
            t = " ".join(x[4] for x in sorted(ws, key=lambda w: w[0])).strip()
            if t and not FOOTER.search(t):
                out.append(t)
    return out


def unit_items(unit):
    """The printed revision items of one unit, read line by line.

    The unit's vocabulary table sits above the test heading on the same page, so
    nothing is read until the test heading itself appears.
    """
    sp = spans(unit)[unit]
    start = re.compile(r"UNIT %d · REVISION TEST" % unit)
    stop = re.compile(r"UNIT %d · REVISION ANSWERS" % unit)
    out, sec, cur, started = [], "", None, False
    for idx in range(sp["test"], (sp["ans"] + 1) if sp["ans"] else sp["end"]):
        for line in page_lines(idx):
            if stop.search(line):
                started = False
                break
            if start.search(line):
                started = True
                continue
            if not started:
                continue
            head = next((h for h in HEADINGS if line.startswith(h)), None)
            if head:
                sec, cur = head, None
                continue
            m = re.match(r"R%d\.(\d+)\s+(.*)$" % unit, line)
            if m:
                cur = {"n": int(m.group(1)), "sec": sec, "page": idx - 1, "body": m.group(2)}
                out.append(cur)
            elif cur is not None:
                cur["body"] += " " + line
    for it in out:
        body = it.pop("body")
        body = re.sub(r"\s+\b(?:Easy|Medium|Hard)\b\s*$", "", body).strip()
        body = re.sub(r"\s{2,}", " ", body)
        marks = [(m.start(1), m.group(1)) for m in re.finditer(r"(?:^|\s)([a-d])\.\s", body)]
        seq, want = [], "a"
        for pos, l in marks:
            if l == want:
                seq.append((pos, l))
                want = chr(ord(want) + 1)
        if len(seq) >= 2:
            it["stem"] = body[:seq[0][0]].strip()
            it["opts"] = []
            for i, (pos, l) in enumerate(seq):
                end = seq[i + 1][0] if i + 1 < len(seq) else len(body)
                it["opts"].append((l, body[pos + 2:end].strip()))
        else:
            it["stem"], it["opts"] = body.strip(), []
    # a section heading printed under the last option is not part of the option
    CUTP = ("Vocabulary: Words in Context", "Error Correction and Practice",
            "Choose the correct word to complete each sentence",
            "Each sentence has a grammar mistake", "Vocabulary: Definitions",
            "Vocabulary: Synonyms", "Vocabulary: Antonyms", "Essay Questions (JRE)",
            "Grammar: ")
    for it in out:
        fixed = []
        for l, t in it.get("opts", []):
            for c in CUTP:
                i = t.find(c)
                if i > 4:
                    t = t[:i].strip(" :,-")
            fixed.append((l, t))
        if fixed:
            it["opts"] = fixed
        for c in CUTP:
            i = it["stem"].find(c)
            if i > 12:
                it["stem"] = it["stem"][:i].strip(" :,-")
    return out


def unit_answers(unit):
    sp = spans()[unit]
    out = {}
    started = False
    for idx in range(sp["ans"], min(sp["end"] + 1, len(doc()))):
        for b in blocks(idx):
            text = " ".join(b[4])
            if not started:
                if re.search(r"UNIT %d · REVISION ANSWERS" % unit, text):
                    started = True
                continue
            m = re.search(r"\bR%d\.(\d+)\b" % unit, text)
            if not m:
                continue
            n = int(m.group(1))
            body = (text[:m.start()] + " " + text[m.end():]).strip()
            out[n] = (out.get(n, "") + " " + body).strip() if n in out else body
    return out


def unit_vocab(unit):
    """KEY VOCABULARY REVISION for one unit, one (term, definition) per entry."""
    sp = spans()[unit]
    out = []
    for idx in range(sp["start"], max(sp["test"], sp["start"] + 1)):
        page = doc()[idx]
        height = page.rect.height
        top, bottom = 60.0, height - 55
        for blk in page.get_text("blocks"):
            t = re.sub(r"\s+", " ", blk[4])
            if "KEY VOCABULARY REVISION" in t or "K E Y V O C A B U L A RY" in t.upper():
                top = max(top, blk[3] + 6)
            if re.search(r"UNIT %d · REVISION TEST" % unit, t):
                bottom = min(bottom, blk[1] - 4)
        for tlo, thi, dlo, dhi in COLUMNS:
            terms = _cell_lines(idx, tlo, thi, top, bottom)
            dlines = _cell_lines(idx, dlo, dhi, top, bottom)
            if not dlines:
                continue
            ty = [y for y, _ in terms]
            defs, first, last = [], [], None
            for y, t in dlines:
                aligned = any(abs(y - k) <= 3.5 for k in ty)
                if not defs or (aligned and last is not None and y - last > 12):
                    defs.append(t)
                    first.append(y)
                else:
                    defs[-1] = defs[-1] + " " + t
                last = y
            for i, d in enumerate(defs):
                lo = first[i] - 2
                hi = first[i + 1] - 2 if i + 1 < len(first) else 10 ** 6
                word = " ".join(t for y, t in terms if lo <= y < hi)
                word, d = re.sub(r"\s+", " ", word).strip(), re.sub(r"\s+", " ", d).strip()
                if word and d:
                    out.append((word, d))
    return out


HEADINGS = ("Vocabulary: Definitions", "Synonyms", "Antonyms", "Grammar", "Essay Questions (JRE)")
DIFF = re.compile(r"\b(Easy|Medium|Hard)\b")


def items():
    """The 65 printed revision items, each with its printed section."""
    out, sec, cur = [], "", None
    for idx in range(2, 9):
        for b in blocks(idx):
            text = " ".join(b[4])
            text = DIFF.sub(" ", text)
            text = re.sub(r"\s+", " ", text).strip()
            if not text:
                continue
            if text.startswith("UNIT 1 · REVISION ANSWERS"):
                return out, sec
            head = next((h for h in HEADINGS if text.startswith(h)), None)
            if head:
                sec = head
                cur = None
                continue
            m = re.match(r"R1\.(\d+)\s+(.*)$", text)
            if m:
                cur = {"n": int(m.group(1)), "sec": sec, "page": idx - 1, "body": m.group(2)}
                out.append(cur)
            elif cur is not None:
                cur["body"] += " " + text
    for it in out:
        body = it.pop("body")
        body = re.sub(r"\s+\b(?:Easy|Medium|Hard)\b\s*$", "", body).strip()
        body = re.sub(r"\s{2,}", " ", body)
        marks = [(m.start(1), m.group(1)) for m in re.finditer(r"(?:^|\s)([a-d])\.\s", body)]
        seq, want = [], "a"
        for pos, l in marks:
            if l == want:
                seq.append((pos, l))
                want = chr(ord(want) + 1)
        if len(seq) >= 2:
            it["stem"] = body[:seq[0][0]].strip()
            it["opts"] = []
            for i, (pos, l) in enumerate(seq):
                end = seq[i + 1][0] if i + 1 < len(seq) else len(body)
                it["opts"].append((l, body[pos + 2:end].strip()))
        else:
            it["stem"], it["opts"] = body.strip(), []
    # a section heading printed under the last option is not part of the option
    CUTP = ("Vocabulary: Words in Context", "Error Correction and Practice",
            "Choose the correct word to complete each sentence",
            "Each sentence has a grammar mistake", "Vocabulary: Definitions",
            "Vocabulary: Synonyms", "Vocabulary: Antonyms", "Essay Questions (JRE)",
            "Grammar: ")
    for it in out:
        fixed = []
        for l, t in it.get("opts", []):
            for c in CUTP:
                i = t.find(c)
                if i > 4:
                    t = t[:i].strip(" :,-")
            fixed.append((l, t))
        if fixed:
            it["opts"] = fixed
        for c in CUTP:
            i = it["stem"].find(c)
            if i > 12:
                it["stem"] = it["stem"][:i].strip(" :,-")
    return out, sec


def answers():
    """{n: text} from the printed answer section, columns kept apart."""
    out = {}
    for idx in (9, 10):
        for b in blocks(idx):
            lines = list(b[4])
            text = " ".join(lines)
            if text.startswith("UNIT 2"):
                return out
            # the marker can land inside a wrapped line: put it back in front
            m = re.search(r"\bR1\.(\d+)\b", text)
            if not m:
                continue
            n = int(m.group(1))
            body = (text[:m.start()] + " " + text[m.end():]).strip()
            if n in out:
                out[n] = (out[n] + " " + body).strip()
            else:
                out[n] = body
    return out
