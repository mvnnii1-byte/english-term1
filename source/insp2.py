import re, json
s = open('out/unit1.html', encoding='utf-8').read()
m = re.search(r'<script id="pdata" type="application/json">(.*?)</script>', s, re.S)
print('has pdata', bool(m))
if m:
    d = json.loads(m.group(1))
    print('keys', list(d.keys()))
    print('tot', d.get('tot'))
    print('total', d.get('total'))
    print('qsec sample', list(d.get('qsec', {}).items())[:5])
# what the header says
for mm in re.finditer(r'<span class="num">(\d+)</span> سؤال', s):
    print('header num', mm.group(1))
i = s.find('data-unitp')
print(s[max(0, i-400):i+200].replace('\n', ' '))
