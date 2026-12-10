import re,glob
# Answer bars must show the answer only. When the book's answer copy prints the
# prompt (with its ........ / ______ blanks) followed by the hint in brackets and
# then the answer, keep just the answer.
BLANK=re.compile(r'(_{3,}|[.·…]{3,})')
PAREN=re.compile(r'\(([^)]{1,25})\)')
def fix(m):
    head,inner,tail=m.group(1),m.group(2),m.group(3)
    if '<' in inner: return m.group(0)
    if not BLANK.search(inner): return m.group(0)
    cands=[p for p in PAREN.finditer(inner) if inner[p.end():].strip()]
    if cands:
        t=inner[cands[-1].end():].strip()
        if t: return head+t+tail
    hits=list(BLANK.finditer(inner))
    t=inner[hits[-1].end():].strip()
    return head+t+tail if t else m.group(0)
n=0
for f in glob.glob('out/**/*.html',recursive=True):
    a=open(f,encoding='utf-8').read()
    b=re.sub(r'(<div class="bar" dir="ltr"><span>)(.*?)(</span>)', fix, a, flags=re.S)
    if b!=a: open(f,'w',encoding='utf-8').write(b); n+=1
print("pages changed:",n)
# second rule: "<prompt fragment>. (hint) answer" -> just the answer
HINT=re.compile(r'\.\s*\(([a-z][a-z\'\- ]{0,20})\)\s*([^()]{1,70})$')
n2=0
for f in glob.glob('out/**/*.html',recursive=True):
    a=open(f,encoding='utf-8').read()
    def fix2(m):
        if '<' in m.group(2): return m.group(0)
        h=HINT.search(m.group(2))
        return m.group(1)+h.group(2).strip()+m.group(3) if h and h.group(2).strip() else m.group(0)
    b=re.sub(r'(<div class="bar" dir="ltr"><span>)(.*?)(</span>)', fix2, a, flags=re.S)
    if b!=a: open(f,'w',encoding='utf-8').write(b); n2+=1
print("pages changed (hint rule):",n2)


# third rule: printed item number, "(hint/with slash)", and a short answer glued
# after an instruction sentence.
NUM=re.compile(r'^\s*\d{1,2}[.)]?\s+(?=\S)')
SLASH=re.compile(r'\(([a-z][a-z\'\- /]{0,30})\)\s*([^()]{1,70})$')
INSTR=re.compile(r'Choose an? |Choose the |Complete the |Rewrite |Correct the |Fill in |Use the ')
FRAG=re.compile(r'^(.{25,}?[.!?])\s*([^.!?]{1,40})$')
n3=0
for f in glob.glob('out/**/*.html',recursive=True):
    s=open(f,encoding='utf-8').read()
    def fix3(m):
        head,inner,tail=m.group(1),m.group(2),m.group(3)
        if '<' in inner: return m.group(0)
        t=inner
        t2=NUM.sub('',t)
        if t2!=t and t2.strip() and len(t)<80: t=t2
        sm=SLASH.search(t)
        if sm and sm.group(2).strip(): t=sm.group(2).strip()
        else:
            fm=FRAG.match(t.strip())
            if (fm and len(t)<400
                    and not fm.group(2).strip().startswith('(')
                    and 'words)' not in fm.group(2)
                    and not fm.group(2).strip().endswith(('.', ':', ','))
                    and len(fm.group(2).split())<=5):
                t=fm.group(2).strip()
        return head+t+tail
    b=re.sub(r'(<div class="bar" dir="ltr"><span>)(.*?)(</span>)', fix3, s, flags=re.S)
    if b!=s: open(f,'w',encoding='utf-8').write(b); n3+=1
print("pages changed (third rule):",n3)
