# -*- coding: utf-8 -*-
"""The Exam Questions Book, unit by unit, read column by column.

Unit 1 numbers its tasks M.1.1, M.1.2 ...; units 2 to 5 number them 2.1.1,
2.1.2 ... and print the answers in two columns, sometimes several to a line.
Everything here works from the page's own printed lines, never from a guessed
reading order.
"""
import re
import pymupdf

BOOK = "/downloads/Sparkles_Exam_Questions_Book_Term1-ee353640.pdf"
FOOTER = re.compile(r"SPARKLES|Second Year Baccalaureate|WRITE HERE|^NOTES$|^\d{1,3}$")
MID = 300.0
_DOC = None


def doc():
    global _DOC
    if _DOC is None:
        _DOC = pymupdf.open(BOOK)
    return _DOC


def page_lines(idx):
    """Printed lines of one page, left column first, then the right column.

    Some pages set two columns and some run the full width, so the split is only
    used when the page really has a gutter down the middle.
    """
    page = doc()[idx]
    words = [w for w in page.get_text("words") if w[4].strip()]
    mid = [w for w in words if 250 <= w[0] <= 350]
    two = len(mid) < max(3, len(words) * 0.02)
    cols = ((0, MID), (MID, 9999)) if two else ((0, 9999),)
    out = []
    for lo, hi in cols:
        col = [w for w in words if lo <= w[0] < hi]
        rows = []
        for w in sorted(col, key=lambda w: (w[1], w[0])):
            if rows and abs(w[1] - rows[-1][0]) <= 3.5:
                rows[-1][1].append(w)
            else:
                rows.append([w[1], [w]])
        for y, ws in rows:
            t = " ".join(x[4] for x in sorted(ws, key=lambda w: w[0])).strip()
            if t and not FOOTER.search(t):
                out.append(t)
    return out


def page_text(idx):
    return " ".join(page_lines(idx))


def spans(unit=None):
    """{unit: dict(q, ans, ass, ass_ans)} as pdf page indexes."""
    marks = {}
    plain_answers = []
    for i in range(len(doc())):
        t = doc()[i].get_text()
        m = re.search(r"Answers · Assessments Unit (\d)", t)
        if m:
            marks.setdefault(int(m.group(1)), {})["ass_ans"] = i
            continue
        m = re.search(r"Assessments · Unit (\d)", t)
        if m:
            marks.setdefault(int(m.group(1)), {})["ass"] = i
            continue
        m = re.search(r"Answers · Unit (\d)", t)
        if m:
            marks.setdefault(int(m.group(1)), {})["ans"] = i
            continue
        if re.search(r"^\s*Answers\s*$", t, re.M):
            plain_answers.append(i)
    lessons = [i for i in range(len(doc()))
               if re.search(r"Lesson 1 ·|Unit Overview", doc()[i].get_text())]
    out = {}
    for u in sorted(marks):
        m = marks[u]
        if "ans" not in m:
            cand = [i for i in plain_answers if i < m.get("ass", len(doc()))]
            m["ans"] = max(cand) if cand else None
        prev = [v.get("ass_ans", 0) for k, v in marks.items() if k < u]
        floor = max(prev) if prev else 0
        before = [i for i in lessons if floor < i < (m["ans"] or m.get("ass", len(doc())))]
        m["q"] = min(before) if before else None
        out[u] = m
    return out


def id_pattern(unit):
    if unit == 1:
        return re.compile(r"(M\.\d\.\d+)\s+")
    return re.compile(r"(%d\.\d(?:\.\d+)?)\s+" % unit)


HEAD = re.compile(r"\s(?:Lesson \d\s*·|Section [A-Z]:|Unit Overview|[A-Z]\. (?:Answer|Match|Complete|Listen|Read|Write|Choose|Fill|Put|Correct|Rewrite|Find)|Listening:|Reading:|Inquiry question|Unit Test|Summative)")
CUT = ("Reflection questions", "Self-assessment", "Assessments", "Comprehension check",
       "Media analysis", "Grammar Focus", "Speaking and Presentation Task", "Speaking Listen",
       "Vocabulary Words", "Vocabulary A.", "T / F / NG", "Match Write your matches",
       "Mass media: Social media post for analysis", "B. State whether", "Note: if you mark",
       "A. Answer the following questions", "A. Match the following words",
       "A. Complete the sentences", "B. Write THREE sentences", "Before you write")


def trim(text, extra=()):
    out = text
    for m in CUT + tuple(extra):
        i = out.find(m)
        if i > 8:
            out = out[:i]
    return re.sub(r"\s+", " ", out).strip()


HEAD_LINE = re.compile(r"^(Lesson \d+ · .{3,70}|Section [A-Z]: .{3,90}|[A-Z]\. [A-Z].{3,70})$")



def split_opts(stem):
    """Pull the book's printed a-d options out of a stem that swallowed them."""
    m = re.search(r"\s([a-d])\.\s", stem)
    if not m:
        return stem, []
    head = stem[:m.start()].strip()
    opts = []
    for piece in re.split(r"\s(?=[a-d]\.\s)", stem[m.start():].strip()):
        mm = re.match(r"([a-d])\.\s*(.*)", piece.strip())
        if mm:
            opts.append([mm.group(1), mm.group(2).strip()])
    if len(opts) >= 2 and [o[0] for o in opts] == list("abcd")[:len(opts)]:
        return head, opts
    return stem, []


def match_table(unit):
    """Word/meaning matching tables: read the two printed columns apart.

    Returns {item id: (word, meanings)} so each matching task gets the printed
    a-e meanings of its own table as real options.
    """
    sp = spans(unit)[unit]
    out = {}
    for idx in range(sp["q"], sp["ans"]):
        words = [w for w in doc()[idx].get_text("words") if w[4].strip()]
        head = [w for w in words if w[4] == "Meanings"]
        if not head:
            continue
        y0 = head[0][1]
        table = [w for w in words if y0 - 4 <= w[1] <= y0 + 240]
        left = [w for w in table if w[0] < 150]
        rows = {}
        for w in left:
            rows.setdefault(round(w[1] / 4.0), []).append(w)
        local, yend = {}, y0
        for y in sorted(rows):
            row = sorted(rows[y], key=lambda w: w[0])
            tok = [w[4] for w in row]
            if not tok or not re.match(r"^\d+\.\d+\.\d+$", tok[0]):
                continue
            w = re.sub(r"\s*\.{3,}.*$", "", " ".join(tok[1:])).strip()
            if w and w[0].islower() and ":" not in w and len(w.split()) <= 3 and not re.match(
                    r"^(Write|Find|Identify|Explain|Read|Choose|Complete|Answer|Analyze|List|State|Reflect)\b", w):
                if local and row[0][1] - yend > 50:
                    break
                local[tok[0]] = w
                yend = max(yend, row[0][1] + 16)
        right = [w for w in table if w[0] >= 150 and w[1] <= yend]
        means, cur, cury = [], None, 0
        for w in sorted(right, key=lambda w: (round(w[1] / 3.0), w[0])):
            t = w[4]
            if re.match(r"^[a-z]\.$", t):
                cur = [t[0], ""]
                means.append(cur)
                cury = w[1]
                continue
            if cur is not None and w[1] - cury <= 46:
                cur[1] = (cur[1] + " " + t).strip()
        means = [[l, re.sub(r"\s*\.{3,}.*$", "", txt).strip()] for l, txt in means]
        means = [m for m in means if m[1]]
        if len(means) >= 3:
            for k, w in local.items():
                out[k] = (w, [list(x) for x in means])
    return out


def items(unit):
    """Every printed task of one unit, read line by line with its own heading."""
    sp = spans(unit)[unit]
    pat = id_pattern(unit)
    out, sec, cur = [], "", None
    for idx in range(sp["q"], sp["ans"]):
        for line in page_lines(idx):
            if HEAD_LINE.match(line) or re.match(r"^\d\.\d\s+Summative", line):
                sec, cur = line, None
                continue
            m = pat.match(line)
            if m:
                cur = {"id": m.group(1), "stem": trim(line[m.end():]), "sec": sec, "page": idx - 1}
                out.append(cur)
                continue
            if cur is not None:
                extra = trim(line)
                if extra:
                    cur["stem"] = trim(cur["stem"] + " " + extra)
    EXTRA = ("True (T), False (F)", "Not Given (NG)", "Read the information",
             "Choose the correct", "Complete the sentences", "Match the words",
             "Find the word or phrase", "Justify your answer", "Section done",
             "Vocabulary: match the words", "Words Meanings", "Word formation and error analysis",
             "N O T E S", "N O T E S", "Paragraph: ", "Self-assessment", "Comprehension check",
             "Vocabulary:", "Writing:", "Listen again", "compare and contrast", "Answer the following questions")
    table = match_table(unit)
    for q in out:
        got = table.get(q["id"])
        if got:
            w, means = got
            q["stem"] = "%s \u2192 \u2026\u2026\u2026\u2026\u2026\u2026" % w
            q["opts"] = [[l, t] for l, t in means]
    for q in out:
        q["stem"] = q["stem"].replace("W R I T E H E R E", "").strip().lstrip("\u00b7").strip()
        if not q.get("opts"):
            q["stem"], q["opts"] = split_opts(q["stem"])
        q["stem"] = trim(q["stem"], EXTRA)
        # a printed T / F / NG answer strip ends the statement; anything after it is the next task
        k = q["stem"].find("T F NG ")
        if k > 20:
            q["stem"] = q["stem"][:k + 6].strip()
        q["opts"] = [[l, re.sub(r"^[A-D]\.\s*", "", trim(t, EXTRA)).strip()] for l, t in q["opts"]]
    seen, keep = set(), []
    for q in out:
        if q["id"] in seen:
            continue
        seen.add(q["id"])
        keep.append(q)
    return keep


def answers(unit):
    sp = spans(unit)[unit]
    pat = id_pattern(unit)
    out, cur = {}, None
    for idx in range(sp["ans"], sp["ass"]):
        for line in page_lines(idx):
            pos = 0
            for m in pat.finditer(line):
                if cur is not None:
                    out[cur] = (out[cur] + " " + line[pos:m.start()]).strip()
                cur = m.group(1)
                out.setdefault(cur, "")
                pos = m.end()
            if cur is not None:
                out[cur] = (out[cur] + " " + line[pos:]).strip()
    return {k: re.sub(r"\s+", " ", v).strip() for k, v in out.items()}
