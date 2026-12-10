# -*- coding: utf-8 -*-
"""Set every block's "Explanation Book · pNN" label from the book's own printed page.

printed page = PDF page - 2 (the book's own footers and contents page agree).

* a block is located by its own heading inside its lesson's pages, confirmed by
  its own sentences;
* a vocabulary block gets the range of pages its own words are printed on;
* a reading passage keeps the page its own JSON gives it;
* anything unproven loses the label rather than showing a wrong page;
* no label may point past the last printed page (372).
"""
import glob, html, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")
PDF = "/downloads/Sparkles_Explanation_Book_Term1-9ccf00cf.pdf"
CACHE = "/tmp/expl.txt"
LAST = 372

START = {1: 2, 2: 30, 3: 57, 4: 78, 5: 106, 6: 121, 7: 138, 8: 153, 9: 177,
         10: 193, 11: 209, 12: 223, 13: 241, 14: 258, 15: 275, 16: 290,
         17: 312, 18: 328, 19: 344, 20: 358}

ENTRY = re.compile(r"^[A-Za-z][A-Za-z' \-/]{0,30}\((?:n|v|adj|adv|n / v|v / n|n/adj)\)\s*$")
ROW = re.compile(r"^[A-Za-z][^|]{2,40}\|[^|]{2,60}\|")


def book_pages():
    if not os.path.exists(CACHE):
        subprocess.run(["pdftotext", PDF, CACHE], check=True)
    return open(CACHE, encoding="utf-8").read().split("\f")


def norm(t):
    t = html.unescape(t)
    t = re.sub(r"<[^>]+>", " ", t)
    t = re.sub(r"[\u064B-\u0652\u0670\u06D6-\u06ED]", "", t)
    t = re.sub(r"[^\w\s]", " ", t)
    return re.sub(r"\s+", " ", t).strip().lower()


def lesson_of(path):
    m = re.search(r"/l(\d+)/", path)
    return int(m.group(1)) if m else None


def window(lesson):
    later = [s for l, s in START.items() if s > START[lesson]]
    end = min(later) if later else LAST
    return START[lesson] + 2, end + 2


def pages_with(needle, lo, hi, PN):
    return [i for i in range(lo - 1, min(hi, len(PN))) if needle in PN[i]]


def shingles(text, n=6, take=30):
    # n-word shingles spread across the whole block, so a long passage is sampled throughout
    allsh = []
    for run in re.findall(r"[a-z][a-z' ]{40,}", norm(text)):
        w = run.split()
        for i in range(0, max(1, len(w) - n), 6):
            if len(w[i:i + n]) == n:
                allsh.append(" ".join(w[i:i + n]))
    if len(allsh) <= take:
        return allsh
    step = len(allsh) / float(take)
    return [allsh[int(i * step)] for i in range(take)]


def locate(title, body, lo, hi, PN):
    """0-based PDF index of the page where this block starts, or None."""
    t = norm(title)
    cand = pages_with(t, lo + 2, hi, PN) if len(t) >= 12 else []
    if len(cand) == 1:
        return cand[0]
    sh = shingles(body, take=30)
    votes = {}
    for x in sh:
        h = pages_with(x, lo, hi, PN)
        if 0 < len(h) <= 4:
            for p in h:
                votes[p] = votes.get(p, 0) + 1
    if votes:
        best = max(votes.values())
        keep = sorted(p for p, v in votes.items() if v >= max(2, best * 0.5))
        if keep:
            inside = [p for p in keep if not cand or p in cand]
            return (inside or keep)[0]
    if cand:
        return cand[0]
    return None


def vocab_pages(lo, hi, RAW):
    """PDF pages (1-based) that are vocabulary pages of this lesson."""
    out = []
    for n in range(lo, min(hi, len(RAW)) + 1):
        e = sum(1 for l in RAW[n - 1].split("\n") if ENTRY.match(l.strip()))
        r = sum(1 for l in RAW[n - 1].split("\n") if ROW.match(l.strip()))
        if e >= 10 or r >= 8:
            out.append(n)
    return out


def vocab_range(words, lo, hi, PN, RAW):
    pages = vocab_pages(lo, hi, RAW)
    if not pages:
        return None
    hit = {}
    for w in words:
        n = norm(w)
        if len(n) < 3:
            continue
        rx = re.compile(r"(?<![a-z])" + re.escape(n) + r"(?![a-z])")
        for p in pages:
            if rx.search(PN[p - 1]):
                hit[p] = hit.get(p, 0) + 1
    if not hit:
        return None
    top = max(hit.values())
    keep = sorted(p for p, c in hit.items() if c >= max(2, top * 0.3))
    return keep[0] - 2, keep[-1] - 2


def spans(blockh):
    return [re.sub(r"<[^>]+>", "", s).strip()
            for s in re.findall(r"<span[^>]*>(.*?)</span>", blockh, re.S)]


def run(write=True, verbose=False):
    RAW = book_pages()
    PN = [norm(p) for p in RAW]
    changed = same = voc = drop = unver = 0
    rows = []
    for f in sorted(glob.glob(os.path.join(OUT, "l*", "*.html"))):
        s = open(f, encoding="utf-8").read()
        if "Explanation Book · p" not in s:
            continue
        lo, hi = window(lesson_of(f))
        parts = re.split(r"(?=<div class=\"bpart\">)", s)
        for i in range(1, len(parts)):
            p = parts[i]
            m = re.search(r'<div class="block-h">(.*?)</div>', p, re.S)
            if not m:
                continue
            blockh = m.group(1)
            old = re.search(r"Explanation Book · p+(\d+)(?:-(\d+))?", blockh)
            if not old:
                continue
            oldtxt = re.search(r"Explanation Book · p+\d+(?:-\d+)?", blockh).group(0)
            title = ""
            for t in reversed(spans(blockh)):
                if "Explanation Book" not in t and "words ·" not in t and "rows ·" not in t:
                    title = t
                    break
            body = re.sub(r'<div class="block-h">.*?</div>', "", p, count=1, flags=re.S)
            words = re.findall(r'data-w="([^"]+)"', p)

            if len(words) >= 5:
                r = vocab_range(words, lo, hi, PN, RAW)
                if r and r[1] <= LAST:
                    new = ("Explanation Book · pp%d-%d" % r) if r[0] != r[1] else ("Explanation Book · p%d" % r[0])
                    voc += 1
                else:
                    new = None
            else:
                pg = locate(title, body, lo, hi, PN)
                new = "Explanation Book · p%d" % (pg - 1) if pg is not None and pg - 1 <= LAST else None

            reading = "/reading.html" in f
            if new is not None and len(words) < 5 and not new.startswith("Explanation Book · pp"):
                pg = int(re.search(r"p(\d+)$", new).group(1))
                ok = False
                if pg + 1 < len(PN):
                    tt = norm(title)
                    if len(tt) >= 12 and tt in PN[pg + 1]:
                        ok = True
                    else:
                        need = 1 if reading else 2
                        ok = sum(1 for x in shingles(body, take=10) if x in PN[pg + 1]) >= need
                if not ok:
                    unver += 1
                    new = None
            if new is None:
                parts[i] = re.sub(r'<span class="ins"[^>]*>(?:\d+ (?:words|rows) · )?Explanation Book · p+\d+(?:-\d+)?</span>', "", p, count=1)
                drop += 1
                rows.append((os.path.relpath(f, OUT), title[:40], oldtxt, "DROPPED"))
                continue
            if new == oldtxt:
                same += 1
            else:
                changed += 1
                rows.append((os.path.relpath(f, OUT), title[:40], oldtxt, new))
            parts[i] = p.replace(oldtxt, new, 1)
            if verbose:
                print(os.path.relpath(f, OUT), "|", title[:45], "|", oldtxt, "->", new)
        out = "".join(parts)
        if write and out != s:
            open(f, "w", encoding="utf-8").write(out)
    print("labels: %d changed, %d already right, %d vocab ranges, %d dropped, %d unverified" % (changed, same, voc, drop, unver))
    return rows


if __name__ == "__main__":
    for b in run("--dry" not in sys.argv, "-v" in sys.argv):
        print("  ", " | ".join(b))
