"""Bilingual support for exact vocabulary relation questions, without rewriting stems.

Adds only where the printed type and an explicit target are identifiable. A
stock ‘correct answer’ line is not used for cloze or reading questions, where
learning value depends on a question-specific explanation.
"""
from html import escape,unescape
from pathlib import Path
import re
from collections import Counter

OUT=Path(__file__).resolve().parent/'out'
GROUP='<div class="qgroup">'
ART=re.compile(r'(<article\b[^>]*>)(.*?)(</article>)',re.S)

def text(s):return re.sub(r'\s+',' ',unescape(re.sub(r'<[^>]+>','',s))).strip()

def info(group,stem):
    q=re.search(r'[“"‘\']([^“”"‘’\']+)[”"’\']',stem)
    if not q:return None
    if group=='Definitions' and re.search(r'\bwhat does .+? mean',stem,re.I):return 'definition',q[1]
    if group=='Synonyms' and re.search(r'(closest in meaning to|has a similar meaning to|is closest in$)',stem,re.I):return 'synonym',q[1]
    if group=='Antonyms' and re.search(r'(opposite in meaning to|is opposite in$|antonym of)',stem,re.I):return 'antonym',q[1]
    return None

def content(kind,word,answer):
    ar={'definition':'ما معنى', 'synonym':'اختر الكلمة الأقرب إلى معنى', 'antonym':'اختر الكلمة المضادة لـ'}[kind]
    if kind=='definition':why=f'“{word}” means {answer[:1].lower()+answer[1:]}'
    elif kind=='synonym':why=f'“{answer}” is the closest match to “{word}” in this exercise.'
    else:why=f'“{answer}” contrasts with “{word}” in this exercise.'
    if why[-1] not in '.!?':why+='.'
    return f'{ar} «{word}»؟',why

def main():
    counts=Counter()
    for p in sorted(OUT.glob('l[0-9]*/vocab.html')):
        s=p.read_text(); pieces=s.split(GROUP)
        for i,seg in enumerate(pieces[1:],1):
            h=re.match(r'<div class="qg-h"><span class="ins" dir="ltr">([^<]+)</span>',seg)
            if not h:continue
            group=unescape(h[1]);
            if group not in ('Definitions','Synonyms','Antonyms'):continue
            def f(m):
                body=m[2]
                if 'lang="ar"' in body or 'Our note · Why' in body:return m[0]
                sm=re.search(r'<p class="stem"[^>]*>(.*?)</p>',body,re.S); ans=re.search(r'\bdata-ans="([^"]+)"',m[1]);
                if not sm or not ans:return m[0]
                target=info(group,text(sm[1])); answer=text(ans[1]);
                if not target or not re.search(r'[a-zA-Z]',answer):return m[0]
                ar,why=content(*target,answer)
                ap=f'<p class="bp" lang="ar" dir="rtl">{escape(ar)}<br><small dir="ltr" lang="en">Our Arabic</small></p>'
                wp=f'<p class="bp" dir="ltr"><small>Our note · Why</small><br>{escape(why)}</p>'
                body=body[:sm.end()]+ap+body[sm.end():]
                loc=re.search(r'<div class="(?:rule1|more)"',body)
                if not loc:return m[0]
                counts[p.parent.name]+=1
                return m[1]+body[:loc.start()]+wp+body[loc.start():]+m[3]
            pieces[i]=ART.sub(f,seg)
        t=GROUP.join(pieces)
        if t!=s:p.write_text(t,encoding='utf-8')
    print('vocab-support:',sum(counts.values()),'exact meaning and word-relation questions',dict(counts))

if __name__=='__main__':main()
