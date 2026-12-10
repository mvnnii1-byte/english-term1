# -*- coding: utf-8 -*-
"""Renumber the Explanation Book page labels to the 402-page edition.

page_map.csv lists each label whose page changed: the file, the block title, the
old 374-edition page, the new 402-edition page and the reviewer's certainty.
A row covers every occurrence of that block title on that old page. `exact`
rows are applied as given; `interp` rows only with --interp.
"""
import csv, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")
CSV = os.path.join(HERE, "page_map.csv")
DRY = "--dry" in sys.argv
APPLY_INTERP = "--interp" in sys.argv

def main():
    rows = []
    with open(CSV, encoding='utf-8') as f:
        r = csv.reader(f); next(r)
        for c in r:
            if len(c) < 6: continue
            rows.append((c[1], ','.join(c[2:-3]), int(c[-3]), int(c[-2]), c[-1]))
    try:
        with open(os.path.join(HERE, 'interp_resolved.csv'), encoding='utf-8') as f:
            r = csv.reader(f); next(r)
            for c in r:
                if len(c) < 4: continue
                rows.append((c[0], c[1], int(c[2]), int(c[3]), 'exact'))
    except FileNotFoundError:
        pass
    by_file = {}
    for f, where, old, new, cert in rows:
        by_file.setdefault(f, []).append((where, old, new, cert))
    rewritten = skipped = notfound = 0
    skipped_list, missing = [], []
    for f, items in sorted(by_file.items()):
        p = os.path.join(OUT, f)
        if not os.path.exists(p):      # a page this build no longer produces
            continue
        s = open(p, encoding='utf-8').read()
        for where, old, new, cert in items:
            if where.startswith('Explanation Book header'):
                title = 'Explanation Book'
                pat = re.compile(r'Explanation Book · p' + str(old) + r'(?!\d)')
            else:
                name = where[6:] if where.startswith('item: ') else where
                m = re.match(r'^(.*) · p(\d+)$', name)
                if m:
                    title = m.group(1)
                    pat = re.compile(r'(<span dir="ltr">)?' + re.escape(title) +
                                     r'(</span>)?\.? · p' + str(old) + r'(?!\d)')
                else:
                    # the map truncates long titles: match the title prefix and
                    # whatever the site prints after it
                    title = name.strip().rstrip('·').strip()
                    pat = re.compile(re.escape(title) + r'[^<]*(</span>)?\.? · p' + str(old) + r'(?!\d)')
            if cert.startswith('interp') and not APPLY_INTERP:
                skipped += 1
                skipped_list.append((f, title, old, new, 'interp'))
                continue
            s, n = pat.subn(lambda mm: mm.group(0)[:-len('p%d' % old)] + 'p%d' % new, s)
            if n == 0:
                notfound += 1; missing.append((f, title + ' · p%d' % old))
            else:
                rewritten += n
        if not DRY:
            open(p, 'w', encoding='utf-8').write(s)
    print("labels rewritten", rewritten, "| interp rows skipped", skipped,
          "| rows with no match", notfound)
    for x in missing[:8]: print("  no match", x)
    open('/tmp/pagemap_skipped.txt', 'w', encoding='utf-8').write(
        '\n'.join('%s | %s | p%d -> p%d | %s' % x for x in skipped_list))

main()
