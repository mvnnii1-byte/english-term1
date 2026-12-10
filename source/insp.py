import re, json
for pg in ['out/l13/grammar.html', 'out/l1/grammar.html', 'out/l19/vocab.html', 'out/l2/grammar.html']:
    s = open(pg, encoding='utf-8').read()
    m = re.search(r'<script id="pdata" type="application/json">(.*?)</script>', s, re.S)
    d = json.loads(m.group(1))
    print(pg, 'qsec keys:', list(d.get('qsec', {}).keys())[:6])
    print('   data-q:', re.findall(r'data-q="([^"]+)"', s)[:4])
    print('   tot:', list(d.get('tot', {}).items())[:4])
