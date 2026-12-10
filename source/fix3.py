p = 'css3.py'
s = open(p, encoding='utf-8').read()
old = ".stli{max-width:820px}"
new = ".stli{max-width:820px;margin-inline:auto}"
assert old in s
s = s.replace(old, new, 1)
old2 = 'body[data-page="today"] .dwrap > #qotd{grid-column:1/-1}'
new2 = 'body[data-page="today"] .dwrap > #qotd,body[data-page="today"] .dwrap > .dnote{grid-column:1/-1}body[data-page="today"] #qotdbox{max-width:860px;margin-inline:auto}'
assert old2 in s
s = s.replace(old2, new2, 1)
open(p, 'w', encoding='utf-8').write(s)
print('ok')
