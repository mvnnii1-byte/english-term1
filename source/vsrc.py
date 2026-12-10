import re,glob
# A vocab card says "From the book" only when the book's own word table prints it.
# A phrase that only appears in the lesson text gets "From the lesson text"; the
# rest are ours.
BOOK=open('/tmp/expl.txt',encoding='utf-8',errors='ignore').read().split('\f')
def norm(s):
    s=s.lower().replace('\u2019',"'")
    s=re.sub(r'\([^)]*\)',' ',s)
    return re.sub(r'\s+',' ',s).strip()
ALL=norm(' '.join(BOOK))
def has(hay,needle):
    if not needle: return False
    pat=r'(?<![a-z])'+re.escape(needle)+r'(?:s|es|ed|d|ing)?(?![a-z])'
    return re.search(pat,hay) is not None
def pages(a,b):
    return norm(' '.join(BOOK[p+2] for p in range(a,b+1) if p+2<len(BOOK)))
CARD=re.compile(r'<div class="vw" data-w="([^"]*)">(.*?)(?=\n</div>|</div></div>)',re.S)
def relabel(chunk,table):
    st=[0,0,0]
    def fix(mm):
        w,inner=mm.group(1),mm.group(2)
        if 'Our Arabic' in inner and inner.count('class="src"')==1:
            nw2=norm(w)
            lab=('From the book' if has(table,nw2) else
                 'From the lesson text' if has(ALL,nw2) else 'Our addition')
            st[2]+=1
            return '<div class="vw" data-w="%s">%s'%(w,inner.replace('>Our Arabic<','>Our Arabic</span><span class="src">'+lab+'<',1))
        if 'class="src"' not in inner:
            nw2=norm(w)
            lab=('From the book' if has(table,nw2) else
                 'From the lesson text' if has(ALL,nw2) else 'Our addition')
            st[2]+=1
            return '<div class="vw" data-w="%s">%s<div class="srcrow"><span class="src">%s</span></div>'%(w,inner,lab)
        nw=norm(w)
        if has(table,nw): st[0]+=1; return mm.group(0)
        if has(ALL,nw):
            st[1]+=1
            return '<div class="vw" data-w="%s">%s'%(w,inner.replace('>From the book<','>From the lesson text<',1))
        st[2]+=1
        return '<div class="vw" data-w="%s">%s'%(w,inner.replace('>From the book<','>Our addition<',1))
    return CARD.sub(fix,chunk),st
for f in sorted(glob.glob('out/l*/vocab.html')):
    s=open(f,encoding='utf-8').read()
    parts=re.split(r'(?=<div class="tb" )',s)
    out=[];tot=[0,0,0]
    for ch in parts:
        m=re.search(r'pp(\d+)\s*-\s*(\d+)',ch)
        table=pages(int(m.group(1)),int(m.group(2))) if m else ALL
        ch2,st=relabel(ch,table)
        out.append(ch2); tot=[a+b for a,b in zip(tot,st)]
    new=''.join(out)
    if new!=s: open(f,'w',encoding='utf-8').write(new)
    if f.split('/')[-2] in ('l1','l4','l13','l6'): print(f,"book/lessontext/other",tot)
print("done")
