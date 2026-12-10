"""Rewrite every page's pdata (qsec/tot) from qbank.json so the counters use the
ids the pages actually write. Also align the unit-page header number with the
same total. Runs last, after qbank.json exists."""
import json, os, re

OUT = 'out'
B = json.load(open(os.path.join(OUT, 'qbank.json'), encoding='utf-8'))
QS = [q for q in B['qs'] if q.get('l')]

by_page, by_lesson, by_unit = {}, {}, {}
for q in QS:
    p = q.get('p') or ''
    m = re.match(r'l(\d+)/([a-z]+)\.html$', p)
    if not m:
        continue
    les, sec = int(m.group(1)), m.group(2)
    by_page.setdefault(p, [])
    if q['id'] not in by_page[p]:
        by_page[p].append(q['id'])
    by_lesson.setdefault(les, {})
    by_lesson[les][sec] = by_lesson[les].get(sec, 0) + 1
    u = q.get('u') or ((les - 1) // 4 + 1)
    k = 'l%d:%s' % (les, sec)
    by_unit.setdefault(u, {})
    by_unit[u][k] = by_unit[u].get(k, 0) + 1


def write_pdata(path, qsec, tot, header=False):
    s = open(path, encoding='utf-8').read()
    m = re.search(r'(<script id="pdata" type="application/json">)(.*?)(</script>)', s, re.S)
    if not m:
        return False
    d = json.loads(m.group(2))
    d['qsec'] = qsec
    d['tot'] = tot
    d['total'] = sum(tot.values())
    s = s[:m.start(2)] + json.dumps(d, ensure_ascii=False, separators=(',', ':')) + s[m.end(2):]
    if header:
        total = sum(tot.values())
        def fix(mm):
            return re.sub(r'(<span class="num">)\d+(</span>)', r'\g<1>%d\g<2>' % total, mm.group(1), count=1)
        s = re.sub(r'(<div class="dsub">.*?</div>)', fix, s, count=1, flags=re.S)
    open(path, 'w', encoding='utf-8').write(s)
    return True


n = 0
for p, ids in by_page.items():
    path = os.path.join(OUT, p)
    if os.path.exists(path):
        sec = p.split('/')[-1].replace('.html', '')
        n += 1 if write_pdata(path, {i: sec for i in ids}, {sec: len(ids)}) else 0

for les, tot in by_lesson.items():
    path = os.path.join(OUT, 'l%d' % les, 'index.html')
    if os.path.exists(path):
        qsec = {}
        for p, ids in by_page.items():
            if p.startswith('l%d/' % les):
                sec = p.split('/')[-1].replace('.html', '')
                for i in ids:
                    qsec[i] = sec
        n += 1 if write_pdata(path, qsec, tot) else 0

for u, tot in by_unit.items():
    path = os.path.join(OUT, 'unit%d.html' % u)
    if os.path.exists(path):
        qsec = {}
        for p, ids in by_page.items():
            les = int(p.split('/')[0][1:])
            if (les - 1) // 4 + 1 != u:
                continue
            sec = p.split('/')[-1].replace('.html', '')
            for i in ids:
                qsec[i] = 'l%d:%s' % (les, sec)
        n += 1 if write_pdata(path, qsec, tot, header=True) else 0

print('pdata rewritten on', n, 'pages')
print('unit totals:', {u: sum(t.values()) for u, t in sorted(by_unit.items())})
