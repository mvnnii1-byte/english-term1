import pymupdf, re, unicodedata, sys, json

AR = re.compile('[\u0621-\u064A\u064B-\u0652\u0670\u0640]')
MARKS = set(chr(i) for i in range(0x064B, 0x0653)) | {chr(0x0670), chr(0x0653), chr(0x0654), chr(0x0655)}


def is_mark(c):
    return c in MARKS or unicodedata.category(c) == 'Mn'


def find(doc, base_word, maxhits=3, dpi=300):
    """Find occurrences of a base-letter sequence, return list of (page_no, rect, letters_with_marks)."""
    hits = []
    want = list(base_word)
    for pno in range(len(doc)):
        page = doc[pno]
        d = page.get_text('rawdict')
        for b in d['blocks']:
            for l in b.get('lines', []):
                items = []
                for s in l['spans']:
                    for ch in s['chars']:
                        c = ch['c']
                        if AR.match(c):
                            items.append((c, ch['bbox']))
                bases = [i for i in items if not is_mark(i[0])]
                marks = [i for i in items if is_mark(i[0])]
                if not bases:
                    continue
                att = {id(x): [] for x in bases}
                for m in marks:
                    mc = (m[1][0] + m[1][2]) / 2
                    best = min(bases, key=lambda x: abs((x[1][0] + x[1][2]) / 2 - mc))
                    att[id(best)].append((m[0], m[1]))
                seq = sorted(bases, key=lambda x: -(x[1][0] + x[1][2]) / 2)
                for i in range(len(seq) - len(want) + 1):
                    if ''.join(x[0] for x in seq[i:i + len(want)]) != ''.join(want):
                        continue
                    grp = seq[i:i + len(want)]
                    x0 = min(g[1][0] for g in grp)
                    x1 = max(g[1][2] for g in grp)
                    y0 = min(g[1][1] for g in grp)
                    y1 = max(g[1][3] for g in grp)
                    # widen vertically to catch the marks
                    rect = pymupdf.Rect(x0 - 3, y0 - 8, x1 + 3, y1 + 8)
                    detail = []
                    for g in grp:
                        mk = [(m[0], round((m[1][0] + m[1][2]) / 2 - (g[1][0] + g[1][2]) / 2, 2)) for m in att[id(g)]]
                        detail.append((g[0], round((g[1][0] + g[1][2]) / 2, 2), mk))
                    hits.append((pno - 2, rect, detail))
                    if len(hits) >= maxhits:
                        return hits
    return hits


if __name__ == '__main__':
    doc = pymupdf.open('/downloads/Sparkles_Explanation_Book_Term1-9ccf00cf.pdf')
    words = sys.argv[1:]
    out = {}
    for w in words:
        hs = find(doc, w, maxhits=2)
        out[w] = [[h[0], [round(v, 1) for v in h[1]]] for h in hs]
        for k, (pno, rect, detail) in enumerate(hs[:1]):
            pix = doc[pno + 2].get_pixmap(clip=rect, dpi=400)
            fn = '/downloads/crop_%s_%d.png' % (w, pno)
            pix.save(fn)
            print('saved', fn, 'page', pno)
        print(w, '->', out[w])
        for pno, rect, detail in hs[:2]:
            print('   p', pno, [(c, x, m) for c, x, m in detail])
