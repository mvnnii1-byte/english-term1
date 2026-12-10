# -*- coding: utf-8 -*-
"""The Exam Questions Book assessment sections, unit by unit.

The book prints each assessment task twice: as a task, and again at the back
with the model answer shaded. Tasks and their printed page come from the task
pages; answers come from the shaded copy, in the same order.
"""
import re
import pymupdf

BOOK = "/downloads/Sparkles_Exam_Questions_Book_Term1-ee353640.pdf"
# unit: (task pages start, answer pages start, section end)
SPANS = {2: (88, 103, 120), 3: (141, 150, 163), 4: (191, 205, 222), 5: (241, 255, 274)}
BLOCKS = ("Class Performance", "Home Assessment", "Weekly Assessment",
          "Story Assessment", "Unit Test", "Review")
OPT = re.compile(r"([a-d])\.\s")
LEAD = re.compile(r"^(\d+)\.\s*")
INSTR = re.compile(r"^(\d+)-\s+")
CUT = ("Read the information, then decide", "Choose the correct", "Find the word or phrase",
       "Complete the sentences", "Match the words", "Choose the correct translation",
       "Justify your answer.")
VERB = re.compile(r"^(Choose|Find|Complete|Read|Match|Write|Correct|Rewrite|Fill|Put|Answer|Translate|Use|Select|Underline|Circle)\b")
_DOC = None


def doc():
    global _DOC
    if _DOC is None:
        _DOC = pymupdf.open(BOOK)
    return _DOC



def _merged_page(idx):
    """True when the page prints its text twice, glued word on word."""
    words = [w[4] for w in doc()[idx].get_text("words") if w[4].strip()]
    dup = sum(1 for w in words if re.search(r"([a-z]{4,})\1", w))
    longw = sum(1 for w in words if len(w) > 18)
    glued = sum(1 for a, b in zip(words, words[1:]) if len(a) >= 4 and b.startswith(a))
    return dup >= 3 or longw >= 6 or glued >= 8


def unmerge(text):
    """Undo the doubled word layer: 'A A strong strong' was printed as 'AAstrongstrong'."""
    m = re.match(r"^(\d+[.-])\s*", text)
    head = (m.group(1) + " ") if m else ""
    body = (text[m.end():] if m else text).replace(" ", "")
    out, i, n = [], 0, len(body)
    while i < n:
        cut = None
        for size in range(1, 24):
            if body[i:i + size] and body[i:i + size] == body[i + size:i + 2 * size]:
                cut = size
                break
        if cut:
            out.append(body[i:i + cut])
            i += 2 * cut
        else:
            j = i
            while j < n and body[j].isalnum():
                j += 1
            if j == i:
                j = i + 1
            out.append(body[i:j])
            i = j
    return head + " ".join(out)



def _unmerge_stream(body):
    """Words of a doubled text stream, one copy each."""
    out, i, n = [], 0, len(body)
    while i < n:
        cut = None
        for size in range(1, 26):
            if body[i:i + size] and body[i:i + size] == body[i + size:i + 2 * size]:
                cut = size
                break
        if cut:
            out.append(body[i:i + cut])
            i += 2 * cut
        else:
            j = i
            while j < n and body[j].isalnum():
                j += 1
            if j == i:
                j = i + 1
            out.append(body[i:j])
            i = j
    return out

def rows(idx):
    page = doc()[idx]
    words = [w for w in page.get_text("words") if w[4].strip()]
    out, cur, cy = [], [], None
    for w in sorted(words, key=lambda w: (round(w[1]), w[0])):
        y = round(w[1] / 3.0)
        if cy is None or y == cy:
            cur.append(w)
            cy = y
        else:
            out.append(cur)
            cur, cy = [w], y
    if cur:
        out.append(cur)
    lines = [(min(w[1] for w in r), " ".join(w[4] for w in sorted(r, key=lambda w: w[0]))) for r in out]
    # a few pages print each word twice (a bold layer under the text): keep one
    lines = [(y, re.sub(r"\b(\w+)( \1\b)+", r"\1", t)) for y, t in lines]
    # a merged heading prints its number twice: "Lesson Lesson4: 4: Individual..."
    lines = [(y, re.sub(r"^(Lesson|Story)\s+\1\s*(\d+)\s*:\s*\2\s*:", r"\1 \2:", t, flags=re.I))
             for y, t in lines]
    def _head(t):
        m = re.match(r"^((?:Lesson|Story)[^:]{0,40}:)\s*(.*)$", t)
        if not m:
            return t
        return m.group(1) + " " + deglue(m.group(2))
    lines = [(y, (_head(t) if re.match(r"^(Lesson|Story)\b", t) else t)) for y, t in lines]
    # a merged page glues a heading's own words: "Class ClassPerformance Performance"
    lines = [(y, (deglue(t) if t not in BLOCKS and deglue(t) in BLOCKS else t)) for y, t in lines]
    if _merged_page(idx):
        # the page prints every word twice, glued: rebuild the text from the stream
        stream = "".join("".join(w[4] for w in r) for r in out)
        text = " ".join(_unmerge_stream(stream))
        text = re.sub(r"^\s*W\s?R\s?I\s?T\s?E\s?H\s?E\s?R\s?E\s*", "", text)
        text = re.sub(r"^(\d+)\s*\.\s*\1\s*\.\s*", r"\1. ", text)
        text = re.sub(r"\b(Lesson|Story)\s*(\d)", r"\1 \2", text)
        chunks = [c.strip() for c in re.split(r"(?=\b\d+\s*\.\s)", text) if c.strip()]
        return [(float(i), c) for i, c in enumerate(chunks)]
    return lines


def deglue(text):
    """'Individual Individualand andCollective CollectiveActions' -> one copy of each word."""
    out = []
    for tok in text.split():
        if out and len(tok) > len(out[-1]) and tok.lower().startswith(out[-1].lower()):
            out.append(tok[len(out[-1]):])
        else:
            out.append(tok)
    return " ".join(out)


def highlights(idx):
    page = doc()[idx]
    rects = [d["rect"] for d in page.get_drawings()
             if d.get("fill") and abs(d["fill"][0] - 1.0) < 0.02
             and abs(d["fill"][1] - 0.91) < 0.03 and abs(d["fill"][2] - 0.48) < 0.06]
    out = []
    for r in sorted(rects, key=lambda r: (round(r.y0), r.x0)):
        t = re.sub(r"\s+", " ", page.get_textbox(r)).strip()
        if t:
            out.append((r.y0, t))
    return out


def _walk(r0, r1, blocks=False, ys=False):
    """Tasks in printed order. With blocks=True each task keeps its heading."""
    out, flat, lesson, instr, item = [], [], None, 0, None
    for idx in range(r0, min(r1, len(doc()))):
        for y, text in rows(idx):
            t = text.strip()
            if not t or t in ("W R I T E H E R E", "N O T E S", "NOTES"):
                continue
            if re.match(r"^(SPARKLES|Second Year|Term \d|Unit \d+:)", t) or re.fullmatch(r"\d{1,3}", t):
                continue
            if "SPARKLES" in t.replace(" ", "") or "SecondYear" in t.replace(" ", ""):
                continue
            if re.match(r"^(Answers\s*·|Each task is repeated)", t):
                continue
            if blocks and re.match(r"^(Lesson \d+.*|Story.*)$", t) and len(t) < 70:
                lesson, instr, item = t, 0, None
                continue
            if blocks and t not in BLOCKS:
                w = t.split()
                if len(w) >= 2:
                    for B in BLOCKS:
                        bw = B.split()
                        if (w[0].lower() == bw[0].lower() and w[1].lower().startswith(bw[0].lower())
                                and B not in t[:len(B) + 2]):
                            instr, item = 0, None
                            out.append({"lesson": lesson or "", "block": B, "page": idx - 1, "items": []})
                            t = deglue(t)[len(B):].strip()
                            break
                    if not t:
                        continue
            if blocks and t in BLOCKS:
                instr, item = 0, None
                out.append({"lesson": lesson or "", "block": t, "page": idx - 1, "items": []})
                continue
            if INSTR.match(t) and VERB.match(t[INSTR.match(t).end():].strip()):
                instr, item = instr + 1, None
                continue
            m = LEAD.match(t) or re.match(r"^(\d+)-\s+", t)
            if m and VERB.match(t[m.end():].strip()):
                instr, item = instr + 1, None
                continue
            if m and not OPT.match(t):
                item = {"n": m.group(1), "grp": instr, "stem": t[m.end():], "opts": []}
                if ys:
                    item["_y"] = (idx, y)
                flat.append(item)
                if blocks:
                    if not out:
                        out.append({"lesson": lesson or "", "block": "", "page": idx - 1, "items": []})
                    out[-1]["items"].append(item)
                continue
            if blocks and out:
                out[-1].setdefault("_txt", []).append(t)
            if item is None:
                continue
            marks = list(OPT.finditer(t))
            if marks and marks[0].start() > 1 and not item["opts"] and len(marks) >= 3:
                item["stem"] = (item["stem"] + " " + t[:marks[0].start()]).strip()
                t = t[marks[0].start():]
                marks = list(OPT.finditer(t))
            if marks and marks[0].start() <= 1:
                for k, mk in enumerate(marks):
                    end = marks[k + 1].start() if k + 1 < len(marks) else len(t)
                    item["opts"].append([mk.group(1), t[mk.end():end].strip()])
                continue
            if item["opts"] and len(item["opts"]) < 4 and re.match(r"^[a-z]", t) and len(t) < 70:
                item["opts"][-1][1] = (item["opts"][-1][1] + " " + t).strip()
                continue
            item["stem"] = (item["stem"] + " " + t).strip()
    return out, flat


def _key(text):
    t = re.sub(r"_{2,}", " ", text.lower())
    return re.sub(r"[^a-z0-9]+", " ", t).strip()[:44]


def parse(unit):
    """Blocks of one unit's assessment section, each task with the book's answer."""
    a0, a1, a2 = SPANS[unit]
    blocks, tasks = _walk(a0, a1, blocks=True)
    # a block whose task is one printed piece (an essay, a JRE) still belongs on the page
    for b in blocks:
        if not b["items"] and b.get("_txt"):
            txt = " ".join(b["_txt"])
            txt = re.sub(r"\s+", " ", txt).strip()
            if len(txt) >= 40:
                b["items"].append({"n": "1", "grp": 1, "stem": txt, "opts": []})
    _, copy = _walk(a1, a2, ys=True)
    hl = {idx: highlights(idx) for idx in range(a1, min(a2, len(doc())))}
    expanded = []
    for c in copy:
        parts = [x for x in re.split(r"\s(?=\d\.\s)", c["stem"]) if x.strip()]
        if len(parts) > 1:
            for part in parts:
                q = dict(c)
                q["stem"] = re.sub(r"^\d\.\s*", "", part).strip()
                expanded.append(q)
        else:
            expanded.append(c)
    copy = expanded
    for k, it in enumerate(copy):
        page, y = it["_y"]
        nxt = copy[k + 1]["_y"] if k + 1 < len(copy) else (page + 1, 10 ** 6)
        got = []
        for y0, txt in hl.get(page, []):
            if y0 >= y - 2 and (page < nxt[0] or y0 < nxt[1] - 2):
                got.append(txt)
        it["shade"] = " ".join(got)
        it["stem"] = re.sub(r"\s+", " ", it["stem"]).strip()
    flat = [it for b in blocks for it in b["items"]]
    for it in flat:
        st = re.sub(r"\s+", " ", it["stem"]).strip()
        st = re.sub(r"(\s*\.\s*){3,}", " ..........", st)
        q = st.find("?")
        if 0 < q < len(st) - 2:
            st = st[:q + 1]
        it["stem"] = st
        it["ans"] = ""
        it["_m"] = None
    used = set()

    def take(pred, tag):
        for it in flat:
            if it["_m"] is not None:
                continue
            for n, c in enumerate(copy):
                if n in used:
                    continue
                if pred(it, c):
                    used.add(n)
                    it["_m"] = c
                    c["how"] = tag
                    break

    def by_options(it, c):
        if not it["opts"] or not c["opts"]:
            return False
        mine = {_key(o[1])[:26] for o in it["opts"] if len(_key(o[1])) >= 10}
        theirs = {_key(o[1])[:26] for o in c["opts"] if len(_key(o[1])) >= 10}
        return len(mine & theirs) >= (1 if not it["stem"] else 2)

    take(by_options, "options")
    def by_after(it, c):
        if "_______" not in it["stem"]:
            return False
        tail = it["stem"].split("_______")[-1].strip()
        k = _key(tail)[:30]
        return len(k) >= 10 and k in _key(c["stem"])

    take(by_after, "after")
    take(lambda it, c: len(_key(it["stem"])) >= 6
         and (_key(c["stem"]).startswith(_key(it["stem"])[:26])
              or _key(it["stem"]).startswith(_key(c["stem"])[:26])), "stem")

    for it in flat:
        c = it.pop("_m", None)
        it["_c"] = c
        if c is None:
            it["how"] = ""
            continue
        it["how"] = c.get("how", "")
        if re.match(r"^a\.\s", it["stem"]) and not re.match(r"^a\.\s", c["stem"]):
            it["stem"] = c["stem"].strip()
        if len(it.get("opts") or []) < 2 and len(c.get("opts") or []) >= 2:
            it["opts"] = [[l, t] for l, t in c["opts"]]
        if it["opts"] and not it["stem"]:
            it["stem"] = c["stem"].split("?")[0].strip() or c["stem"][:120]
        if it["opts"]:
            shade = c["shade"]
            for o in it["opts"]:
                if o[1] and o[1] in shade:
                    it["al"] = o[0]
                    it["ans"] = "%s. %s" % (o[0], o[1])
                    break
            if not it["ans"] and shade:
                it["ans"] = shade
        else:
            a, b = it["stem"], c["stem"]
            if "_______" in a:
                tail = a.split("_______")[-1].strip()
                pos = b.find(tail[:22]) if len(tail) >= 12 else -1
                if pos > 0:
                    it["ans"] = b[:pos].strip(" :,-")
                    continue
            k = 0
            while k < min(len(a), len(b)) and a[k].lower() == b[k].lower():
                k += 1
            while 0 < k < len(b) and b[k - 1].isalnum() and b[k].isalnum():
                k -= 1
            tail = re.sub(r"^\d+\s+", "", b[k:].strip(" :_-"))
            word = ""
            if re.search(r"(True|False):\s*_{3,}", it["stem"]):
                if re.search(r"True:\s*_{3,}", c["stem"]):
                    word = "False"
                elif re.search(r"False:\s*_{3,}", c["stem"]):
                    word = "True"
            ans = re.sub(r"\s+", " ", (word + " " + (tail or c["shade"]))).strip(" :")
            ans = re.sub(r"(?<=[.)])\s+\d{1,2}\s+(?=[a-z]{3,})", " ", ans)
            for cut in CUT:
                i = ans.find(cut)
                if i > 8:
                    ans = ans[:i].strip(" :")
            blank = it["stem"].rstrip().endswith("_______")
            it["ans"] = ans if (k >= 20 or word or (blank and k >= 6)) else ""
    # fill items whose answer stopped at the printed blank: the answer copy prints the
    # completed word on its own line under the sentence, so put it back in the sentence
    page_lines = {}
    for idx in range(a1, min(a2, len(doc()))):
        page_lines[idx] = sorted((b[1], re.sub(r"\s+", " ", b[4]).strip())
                                 for b in doc()[idx].get_text("blocks"))
    for it in flat:
        c = it.get("_c")
        a = it.get("ans") or ""
        if c is None or not re.search(r"(?:_{3,}|\.{3,}|\u2026)\s*$", a.strip()):
            continue
        page, y = c["_y"]
        word = ""
        for yy, txt in page_lines.get(page, []):
            if yy <= y + 2:
                continue
            if yy > y + 130:
                break
            if re.fullmatch(r"[A-Za-z][A-Za-z'\-]{2,22}", txt):
                word = txt
                break
        if not word and len(c["stem"]) > len(a) + 10:
            it["ans"] = c["stem"].strip()
            continue
        if word and re.search(r"(?:_{3,}|\.{3,}|\u2026)", c["stem"]):
            it["ans"] = re.sub(r"(?:_{3,}|\.{3,}|\u2026)", word, c["stem"], count=1).strip()
            it["ans"] = re.sub(r"\s*\([A-Za-z][A-Za-z'\-]*\)\s*[A-Za-z][A-Za-z'\-]*\s*$", "", it["ans"]).strip()
    for it in flat:
        it.pop("_c", None)
    def split_inline(stem):
        marks = list(re.finditer(r"(?:^|[\s.])([a-d])\.\s", stem))
        seq, want = [], "a"
        for m in marks:
            if m.group(1) == want:
                seq.append((m.start(1), m.group(1)))
                want = chr(ord(want) + 1)
        if len(seq) < 3:
            return stem, []
        head = stem[:seq[0][0]].strip()
        opts = []
        for i, (pos, l) in enumerate(seq):
            end = seq[i + 1][0] if i + 1 < len(seq) else len(stem)
            opts.append([l, stem[pos + 2:end].strip()])
        return head, opts

    PAREN = re.compile(r"\(([^()]{12,300})\)")
    for it in flat:
        if len(it.get("opts") or []) >= 2:
            continue
        m = PAREN.search(it["stem"])
        if not m:
            continue
        parts = [x.strip(" .") for x in m.group(1).split(" / ")]
        if len(parts) < 3 or any(len(x) < 2 for x in parts):
            continue
        letters = "abcd"[:len(parts)]
        head = (it["stem"][:m.start()] + ".........." + it["stem"][m.end():]).strip()
        it["stem"] = re.sub(r"\s{2,}", " ", head)
        it["opts"] = [[l, t] for l, t in zip(letters, parts)]
    for it in flat:
        # an item that already has buttons must not repeat the choice inside its stem
        if len(it.get("opts") or []) >= 2:
            m = PAREN.search(it["stem"])
            if m and len(m.group(1).split(" / ")) >= 3:
                it["stem"] = re.sub(r"\s{2,}", " ",
                                    it["stem"][:m.start()] + ".........." + it["stem"][m.end():]).strip()
    for it in flat:
        if len(it.get("opts") or []) < 2:
            head, opts = split_inline(it["stem"])
            if opts:
                it["stem"], it["opts"] = head, opts
                if it.get("ans"):
                    for o in opts:
                        if o[1] and o[1][:24] in (it["ans"] or ""):
                            it["al"] = o[0]
                            it["ans"] = "%s. %s" % (o[0], o[1])
                            break
    for it in flat:
        # an item that already has buttons must not repeat them inside its stem
        if it.get("opts") and re.search(r"(?:^|[\s.])a\.\s", it["stem"]):
            head, got = split_inline(it["stem"])
            if head and len(head) >= 8:
                it["stem"] = head
    SEC = re.compile(r"\s(?:[A-D]\.\s(?=[A-Z])|Group [A-D]\b)")
    for it in flat:
        m = SEC.search(it["stem"])
        if m and m.start() > 20:
            it["stem"] = it["stem"][:m.start()].strip()
    for it in flat:
        # "REVIEW" is a printed margin marker, not part of the sentence
        it["stem"] = re.sub(r"\s*\bREVIEW\b\s*", " ", it["stem"]).strip()
        it["stem"] = re.sub(r"\s{2,}", " ", it["stem"])
        for o in it.get("opts") or []:
            o[1] = re.sub(r"\s*\bREVIEW\b\s*", " ", o[1]).strip()
    # a task whose printed copy runs the question straight into its model answer
    STARTS = ("JRE (Justify", "Write a 150", "Prepare a short proposal", "Create the written content",
              "Your school plans to introduce", "Write an analytical essay", "Write a 150\u2013180")
    for it in flat:
        if it.get("ans") or it.get("opts"):
            continue
        key = _key(it["stem"])[:50]
        if len(key) < 20:
            continue
        for c in copy:
            cs = c["stem"]
            pos = cs.lower().find(it["stem"][:50].lower())
            if pos < 0:
                continue
            k = 0
            while (k < len(it["stem"]) and pos + k < len(cs)
                   and cs[pos + k].lower() == it["stem"][k].lower()):
                k += 1
            rest = cs[pos + k:]
            for st in STARTS:
                k = rest.find(st, 4)
                if k > 20:
                    rest = rest[:k]
            rest = rest.strip(" :,-")
            if len(rest) >= 60:
                it["ans"] = rest[:1500]
            break
    for b in blocks:
        b["items"] = [i for i in b["items"]
                      if i["opts"] or (len(i["stem"]) >= 15 and not i["stem"].startswith("Story \u2014"))]
    return {"blocks": [b for b in blocks if b["items"]], "tasks": len(tasks), "copy": len(copy)}
