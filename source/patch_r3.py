p = 'enfy.py'
s = open(p, encoding='utf-8').read()
old = r'\1 random questions from the ones you have answered. If you answered fewer than \2, they come from the curriculum.'
new = r'\1 questions you have not answered yet. Only those count toward your score.'
print('hits', s.count(old))
assert s.count(old) == 1
open(p, 'w', encoding='utf-8').write(s.replace(old, new))
print('enfy quiz line patched')
