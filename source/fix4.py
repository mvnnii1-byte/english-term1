import re
p = 'app.js'
s = open(p, encoding='utf-8').read()
old = """  if(!el)return;
  bank(function(b){"""
new = """  if(!el)return;
  window.ENG.bank(function(b){"""
assert old in s
s = s.replace(old, new, 1)
open(p, 'w', encoding='utf-8').write(s)

p = 'make.sh'
s = open(p, encoding='utf-8').read()
add = """python3 qbank.py         # the bank the site reads at runtime
python3 pdatafix.py      # every page's qsec/tot uses the ids the pages actually write
"""
if 'qbank.py' not in s:
    s = s.rstrip() + "\n" + add
open(p, 'w', encoding='utf-8').write(s)
print('patched app.js + make.sh')
