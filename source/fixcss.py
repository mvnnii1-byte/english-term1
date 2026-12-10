p = 'css3.py'
s = open(p, encoding='utf-8').read()
block = """
/* ---------- wide screens: use the width ---------- */
table{width:100%}
@media (max-width:767px){table{display:block;overflow-x:auto;-webkit-overflow-scrolling:touch}}
"""
b = block.strip()
i = s.rindex(b)
s = s[:i].rstrip() + "\n"
j = s.rindex('"""')
s = s[:j] + b + "\n" + s[j:]
open(p, 'w', encoding='utf-8').write(s)
print('moved inside')
