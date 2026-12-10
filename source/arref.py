import pymupdf, re, unicodedata, json, sys

AR = re.compile('[\u0621-\u064A\u064B-\u0652\u0670\u0640]')


def is_mark(c):
    return unicodedata.category(c) == 'Mn' or c in '\u0670\u0653\u0654\u0655'


def page_words(page):
    """Rebuild Arabic words from glyph positions: each mark joins the letter it is drawn over."""
    words = []
    d = page.get_text('rawdict')
    for b in d['blocks']:
        for l in b.get('lines', []):
            items = []
            for s in l['spans']:
                for ch in s['chars']:
                    c = ch['c']
                    x0, y0, x1, y1 = ch['bbox']
                    items.append((c, (x0 + x1) / 2, x1 - x0))
            if not items:
                continue
            # split into runs on any char that is not Arabic letter/mark (space, punctuation, latin)
            runs = []
            cur = []
            for it in items:
                if AR.match(it[0]):
                    cur.append(it)
                else:
                    if cur:
                        runs.append(cur)
                        cur = []
            if cur:
                runs.append(cur)
            for run in runs:
                bases = [c for c in run if not is_mark(c[0])]
                marks = [c for c in run if is_mark(c[0])]
                if not bases:
                    continue
                att = {id(x): [] for x in bases}
                for m in marks:
                    best = min(bases, key=lambda x: abs(x[1] - m[1]))
                    att[id(best)].append(m[0])
                seq = []
                for x in sorted(bases, key=lambda c: -c[1]):
                    seq.append(x[0] + ''.join(sorted(att[id(x)], key=lambda m: ord(m))))
                words.append(''.join(seq))
    return words


if __name__ == '__main__':
    d = pymupdf.open(sys.argv[1])
    out = {}
    expl = 'Explanation' in sys.argv[1]
    for i, p in enumerate(d):
        for w in page_words(p):
            out.setdefault(w, []).append(i - 2 if expl else i)
    json.dump(out, open(sys.argv[2], 'w'), ensure_ascii=False)
    print(len(out), 'tokens')
