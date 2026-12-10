import re, glob, os, json
lines=open('/tmp/expl402.txt',encoding='utf-8',errors='ignore').read().split('\n')
tables=[]
i=0
while i < len(lines):
    ln=lines[i]
    if ln.strip()=='Checklist' or ln.strip().startswith('Checklist ') and 'Question' in ln:
        hdr=lines[i+1] if i+1<len(lines) else ''
        if 'Question' in hdr and 'Check' in hdr:
            qcol=hdr.index('Question'); ccol=hdr.index('Check')
            rows=[]; j=i+2
            while j<len(lines) and lines[j].strip():
                L=lines[j]
                q=L[qcol:ccol].strip() if len(L)>qcol else ''
                c=L[ccol:].strip() if len(L)>ccol else ''
                if q: rows.append([q,c])
                elif c and rows: rows[-1][1]=(rows[-1][1]+' '+c).strip()
                j+=1
            if rows: tables.append(rows)
            i=j; continue
    i+=1
print('tables parsed:',len(tables),[len(t) for t in tables])
pages={}
for f in glob.glob('out/**/*.html',recursive=True):
    s=open(f,encoding='utf-8').read()
    if 'Checklist' not in s: continue
    ps=[re.sub(r'<[^>]+>','',p).strip() for p in re.findall(r'<p class="bp">(.*?)</p>',s,re.S)]
    idx=[k for k,p in enumerate(ps) if p.startswith('Checklist')]
    if idx: pages[f]=(ps,idx[0])
print('pages:',list(pages))
def words(t): return set(re.findall(r'[a-z]{4,}',t.lower()))
for t in tables:
    tw=words(' '.join(' '.join(r) for r in t))
    best=max(pages.items(), key=lambda kv: len(tw & words(' '.join(kv[1][0]))))
    sc=len(tw & words(' '.join(best[1][0])))
    print('table',len(t),'->',best[0],'score',sc,'|',t[0][0][:50])
