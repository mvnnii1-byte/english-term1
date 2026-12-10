import json

b = json.load(open('out/qbank.json', encoding='utf-8'))
qs = [q for q in b['qs'] if q.get('k') != 'open' and q.get('s') != '\u0627\u0644\u0642\u0635\u0629']
print('eligible', len(qs))
keep = [q['id'] for q in qs[:4]]
seed = {q['id']: {'a': 'a', 'ok': 1, 't': 1} for q in qs if q['id'] not in keep}
print('seeded', len(seed), 'fresh', keep)
html = """<!doctype html><meta charset="utf-8">
<style>html,body{margin:0;background:#0A0A0A}iframe{width:1440px;height:900px;border:0;display:block}</style>
<iframe id=f src="about:blank"></iframe>
<script>
var seed=%s;
localStorage.setItem('eng2.v2',JSON.stringify({q:seed,redo:{},days:{'2026-12-09':5}}));
document.getElementById('f').src='quiz.html';
</script>""" % json.dumps(seed)
open('out/_t4.html', 'w', encoding='utf-8').write(html)
print('test page written')
