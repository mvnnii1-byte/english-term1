p = 'css3.py'
s = open(p, encoding='utf-8').read()
block = """
/* ---------- wide-screen refinements ---------- */
.figopen img,.figb img{max-width:900px;margin-inline:auto}
.stli{max-width:820px}
@media (min-width:900px){.wrap.withfig > .fig{justify-content:flex-start}}
@media (min-width:1200px){body[data-page="today"] .dwrap{align-items:stretch}body[data-page="today"] .dwrap > #qotd{grid-column:1/-1}}
@media (min-width:1440px){
 .bp,.passage p,.stli .stx p,.sup,.blist li{font-size:16.5px}
 .stli .stx b{font-size:16px}
 table{font-size:14.5px}
 .kt{font-size:16px}.ka{font-size:14.5px}.ke{font-size:14.5px}
 .lrow .t{font-size:16px}.srow .t{font-size:14.5px}
 .btn{font-size:15.5px}
}
"""
j = s.rindex('"""')
s = s[:j] + block.strip() + "\n" + s[j:]
open(p, 'w', encoding='utf-8').write(s)
print('css appended')
