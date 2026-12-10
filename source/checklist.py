# -*- coding: utf-8 -*-
"""Turn the flattened "Checklist / Question / Check" tables into a real checklist.

The book prints these as a two-column table; the page carried the cells run
together as paragraphs, so a question and its check line got glued
("Did I give my opinion or a In my opinion ... balanced view?").
The rows are read back from the Explanation Book's layout text, where the
columns survive, and each question keeps the book's own wording.
"""
import re, glob, os

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
TXT = "/tmp/expl402.txt"
CSS = (".chk{margin:14px 0;border:1px solid #2A2A2A;border-radius:10px;overflow:hidden}"
       ".chk-h{display:flex;justify-content:space-between;gap:8px;padding:10px 12px;border-bottom:1px solid #2A2A2A;font-size:13px}"
       ".chk-t{font-weight:600;direction:ltr;text-align:left}"
       ".chk-n{color:#8A8A8A;white-space:nowrap}"
       ".chkrow{display:flex;gap:10px;align-items:flex-start;padding:10px 12px;border-bottom:1px solid #1E1E1E;font-size:14px;line-height:1.5;direction:ltr;text-align:left}"
       ".chkrow:last-child{border-bottom:0}"
       ".chkrow input{width:18px;height:18px;margin:2px 0 0;flex:0 0 auto;accent-color:#E2E2E2}"
       ".chkq{flex:1 1 auto}"
       ".chkh{color:#8A8A8A;font-size:12px;flex:1 1 45%;text-align:right}"
       ".chkrow.done .chkq{color:#8A8A8A;text-decoration:line-through}")

# --- read the tables back from the book's layout text -----------------------
lines = open(TXT, encoding="utf-8", errors="ignore").read().split("\n")
tables, i = [], 0
while i < len(lines) - 1:
    if lines[i].strip().startswith("Checklist") and "Question" in lines[i + 1] and "Check" in lines[i + 1]:
        hdr = lines[i + 1]
        qcol, ccol = hdr.index("Question"), hdr.index("Check")
        rows, j = [], i + 2
        while j < len(lines) and lines[j].strip():
            L = lines[j]
            q = L[qcol:ccol].strip() if len(L) > qcol else ""
            c = L[ccol:].strip() if len(L) > ccol else ""
            if q and c:
                rows.append([q, c])
            elif q and rows:
                # the book wraps a long question onto a second line: same row
                rows[-1][0] = (rows[-1][0] + " " + q).strip()
            elif c and rows:
                rows[-1][1] = (rows[-1][1] + " " + c).strip()
            j += 1
        if len(rows) >= 3:
            tables.append(rows)
        i = j
        continue
    i += 1

def words(t):
    return set(re.findall(r"[a-z]{4,}", t.lower()))

pages = {}
for f in sorted(glob.glob(os.path.join(OUT, "**", "*.html"), recursive=True)):
    s = open(f, encoding="utf-8").read()
    if "Checklist" not in s:
        continue
    ps = [re.sub(r"<[^>]+>", "", p).strip() for p in re.findall(r'<p class="bp">(.*?)</p>', s, re.S)]
    hit = [k for k, p in enumerate(ps) if p.startswith("Checklist")]
    if hit:
        pages[f] = (s, ps, hit[0])

def esc(t):
    return (t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"))

for rows in tables:
    tw = words(" ".join(" ".join(r) for r in rows))
    f, (s, ps, first) = max(pages.items(), key=lambda kv: len(tw & words(" ".join(kv[1][1]))))
    key = os.path.basename(os.path.dirname(f)) + ".skills"
    if 'data-chk="%s"' % key in s:
        print("checklist: %s already done" % f); continue
    # region: the Checklist paragraph through the paragraph holding the last check line
    last = rows[-1][1]
    end_para = None
    for k in range(first, len(ps)):
        if last[:40] in ps[k]:
            end_para = k; break
    if end_para is None:
        print("checklist: could not bound the table on", f); continue
    m0 = re.search(r'<p class="bp">(.*?)</p>', s[s.find('<p class="bp">'):], re.S)
    start_idx = s.find('<p class="bp">')
    # walk paragraphs to find the first and the ending one by index
    pos, starts, ends = 0, [], []
    for mm in re.finditer(r'<p class="bp">.*?</p>', s, re.S):
        starts.append(mm.start()); ends.append(mm.end())
    if first >= len(starts) or end_para >= len(ends):
        print("checklist: paragraph map mismatch on", f); continue
    a, b = starts[first], ends[end_para]
    title = re.sub(r"\s+", " ", ps[first].split("Question")[0]).strip() or "Checklist"
    body = "".join('<label class="chkrow"><input type="checkbox" data-k="%s.%d"><span class="chkq">%s</span>'
                   '<span class="chkh">%s</span></label>' % (key, n + 1, esc(q), esc(c))
                   for n, (q, c) in enumerate(rows))
    html = ('<div class="chk" data-chk="%s"><div class="chk-h"><span class="chk-t">%s</span>'
            '<span class="chk-n" data-n>0 of %d</span></div>%s</div>' % (key, esc(title), len(rows), body))
    s = s[:a] + html + s[b:]
    if ".chkrow{" not in s:
        s = s.replace("</style>", CSS + "</style>", 1)
    open(f, "w", encoding="utf-8").write(s)
    print("checklist: %s -> %d rows" % (f, len(rows)))
