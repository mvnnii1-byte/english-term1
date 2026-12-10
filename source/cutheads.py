import json, re
p = 'summative1.json'
d = json.load(open(p, encoding='utf-8'))
pat = re.compile(r'\s+[A-Z][A-Z ,\u00b7]{5,}$')
n = 0
for it in d['items']:
    for k in ('stem', 'answer'):
        v = it.get(k)
        if isinstance(v, str):
            w = pat.sub('', v).strip()
            if w != v:
                n += 1
                print('CUT', it['id'], k, '|', v[-50:], '=>', w[-30:])
                it[k] = w
json.dump(d, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('cut', n)
