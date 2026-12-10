import json, re
p = 'summative1.json'
d = json.load(open(p, encoding='utf-8'))
raw = json.load(open('/tmp/summ_ans.json', encoding='utf-8'))['1.5.8.4']
cut = raw.split('UNIT 2 ')[0].strip()
print('restoring 1.5.8.4:', cut[:130])
for it in d['items']:
    if it['id'] == '1.5.8.4':
        it['answer'] = cut
json.dump(d, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
for it in d['items']:
    for k in ('stem', 'answer'):
        v = it.get(k) or ''
        if re.search(r'[A-Z]{2,}$', v) or v.endswith(' ') or len(v) < 12:
            print('CHECK', it['id'], k, '|', v[-70:])
