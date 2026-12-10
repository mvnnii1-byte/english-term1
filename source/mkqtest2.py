import json

b = json.load(open('out/qbank.json', encoding='utf-8'))
qs = [q for q in b['qs'] if q.get('k') != 'open' and q.get('s') != '\u0627\u0644\u0642\u0635\u0629']
keep = [q['id'] for q in qs[:4]]
seed4 = {q['id']: {'a': 'a', 'ok': 1, 't': 1} for q in qs if q['id'] not in keep}
seed0 = {q['id']: {'a': 'a', 'ok': 1, 't': 1} for q in qs}

tpl = """<!doctype html><meta charset="utf-8">
<style>html,body{margin:0;background:#0A0A0A}iframe{width:1440px;height:820px;border:0;display:block}</style>
<iframe id=f src="about:blank"></iframe>
<script>
localStorage.setItem('eng2.v2',JSON.stringify({q:%s,redo:{},days:{'2026-12-09':5}}));
document.getElementById('f').src='quiz.html';
</script>"""

open('out/_q4.html', 'w', encoding='utf-8').write(tpl % json.dumps(seed4))
open('out/_q0.html', 'w', encoding='utf-8').write(tpl % json.dumps(seed0))
print('quiz test pages written', len(seed4), len(seed0))
