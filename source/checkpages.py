import re,glob,os
BOOK=open('/tmp/expl402.txt',encoding='utf-8',errors='ignore').read().split('\f')
P={i-1:re.sub(r'\s+',' ',re.sub(r'[^a-z0-9]+',' ',p.lower())).strip() for i,p in enumerate(BOOK)}
ok=weak=fail=nolabel=0; fails=[]
for f in sorted(glob.glob('out/**/*.html',recursive=True)):
    s=open(f,encoding='utf-8').read()
    for m in re.finditer(r'Explanation Book · p(\d+)',s):
        pg=int(m.group(1))
        a=s.rfind('<div class="bpart"',0,m.start()); a=max(a,s.rfind('<article',0,m.start()))
        b=s.find('</div>',m.end())
        seg=re.sub(r'<[^>]+>',' ',s[a:m.end()+1200])
        ws=[w for w in re.findall(r'[A-Za-z]{6,}',seg)][:12]
        if not ws: nolabel+=1; continue
        t=P.get(pg,'')
        hit=sum(1 for w in ws if w.lower() in t)
        r=hit/len(ws)
        if r>=0.6: ok+=1
        elif r>=0.3: weak+=1
        else:
            fail+=1; fails.append((os.path.relpath(f,'out'),pg,round(r,2),ws[:4]))
print("labels ok:",ok,"weak:",weak,"fail:",fail,"no-text:",nolabel)
for x in fails[:8]: print("  ",x)
