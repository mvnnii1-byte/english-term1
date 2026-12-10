# -*- coding: utf-8 -*-
import re, assess
def norm(t):
    t=t.lower(); t=re.sub(r'[^\w\s]',' ',t); return re.sub(r'\s+',' ',t).strip()
pg=assess.pages()
ans_txt='\n'.join(("\n".join(assess.clean(p))) for p in pg[46:58])
ans_n=norm(ans_txt)
bs=assess.blocks(pg,34,47)
for lesson,block,lines in bs[:2]:
    txt='\n'.join(lines)
    parts=re.split(r'\n(?=\d{1,2}[.\-]\s)',txt)
    print('==',lesson,block,'parts',len(parts))
    for p in parts[1:6]:
        head=re.sub(r'\s+',' ',p)[:80]
        n=norm(p)[:50]
        found=ans_n.find(n)
        tail=re.sub(r'\s+',' ',ans_txt[found+len(n):found+len(n)+110]) if found>=0 else None
        print('  Q:',head,'| found:',found>=0,'| tail:',tail)
