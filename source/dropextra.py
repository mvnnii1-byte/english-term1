import re,glob,os
# One copy only of a JRE question that we turned into an MCQ twice on the same
# page. The twin (Q04) repeats the Q01 stem; Q01 stays.
DROP={'6.skills.4','7.skills.4','14.skills.4'}
n=0
for f in glob.glob('out/**/*.html',recursive=True):
    s=open(f,encoding='utf-8').read(); a=s
    for qid in DROP:
        pat=re.compile(r'<article class="q" data-q="'+re.escape(qid)+r'".*?</article>',re.S)
        s2=pat.sub('',s)
        if s2!=s: s=s2; n+=1
    if s!=a: open(f,'w',encoding='utf-8').write(s)
print("dropped twins on",n,"pages")
