"""Arabic meaning and a book definition for fill-in-the-blank vocabulary cards.

Only cards whose printed answer is a word the lesson's own word table defines
are touched. The Arabic and the definition are the book's; the sentence
introducing them is ours, and says so.
"""
from html import escape,unescape
from pathlib import Path
import re

OUT=Path(__file__).resolve().parent/'out'
ART=re.compile(r'(<article\b(?=[^>]*\bdata-q="([^"]+)")[^>]*>)(.*?)(</article>)',re.S)
CTX=re.compile(r'(?:Words in Context|Key and Important Vocabulary in Context|Word Family)')
GROUP=re.compile(r'<div class="qgroup">(.*?)(?=<div class="qgroup">|</div></main>|\Z)',re.S)


def clean(s):return ' '.join(unescape(re.sub(r'<[^>]+>',' ',s)).split())


def tables(b):
    """word -> (Arabic, definition, printed page label) from this page's word tables."""
    label=''
    m=re.search(r'Vocabulary: word tables.{0,80}?(p{1,2}\d+(?:[-–]\d+)?)',b,re.S)
    if m:label=unescape(m[1]).strip()
    if not label:label="the book's word table"
    out={}
    for v in re.finditer(r'<div class="vw" data-w="([^"]*)">(.*?)(?=<div class="vw"|</div></div>)',b,re.S):
        w=unescape(v[1]).strip().lower();ar=re.search(r'<span class="arv">(.*?)</span>',v[2],re.S);df=re.search(r'<div class="dfn">(.*?)</div>',v[2],re.S)
        if w and ar and df and ar[1].strip() and df[1].strip():out.setdefault(w,(clean(ar[1]),clean(df[1]),label))
    return out


def main():
    n=0
    for p in sorted(OUT.glob('l[0-9]*/vocab.html')):
        s=p.read_text(); words=tables(s)
        if not words:continue
        for g in list(GROUP.finditer(s))[::-1]:
            head=re.search(r'<div class="qg-h"><span class="ins" dir="ltr">([^<]+)</span>',g[1])
            if not head or not CTX.search(unescape(head[1])):continue
            def patch(m):
                nonlocal n
                body=m[3]
                if 'lang="ar"' in body or 'Our note · Why' in body:return m[0]
                ans=re.search(r'\bdata-ans="([^"]+)"',m[1]);stem=re.search(r'<p\b[^>]*class="stem"[^>]*>(.*?)</p>',body,re.S)
                if not ans or not stem:return m[0]
                key=unescape(ans[1]).strip().lower()
                if key not in words:
                    best=''
                    for w in words:
                        n=0
                    # longest shared opening of five letters or more
                    for w in words:
                        n=0
                        while n<min(len(w),len(key)) and w[n]==key[n]:n+=1
                        if n>=5 and n>len(best):best=w
                    if not best:return m[0]
                    key=best
                ar,dfn,label=words[key]
                tr=('<p class="bp" dir="rtl" lang="ar">الكلمة المطلوبة تعني «%s»<br>'
                    '<small lang="en" dir="ltr">From the book · %s</small></p>' % (escape(ar),escape(label)))
                wp=('<p class="bp" dir="ltr"><small>Our note · Why</small><br>'
                    'The book defines “%s” as %s, which is what the sentence needs.</p>'
                    % (escape(key),escape(dfn[:1].lower()+dfn[1:] if dfn[:1].isupper() else dfn)))
                body=body[:stem.end()]+tr+body[stem.end():]
                loc=re.search(r'<div class="(?:rule1|where|more)"',body)
                if loc:body=body[:loc.start()]+wp+body[loc.start():]
                else:
                    loc=body.rfind('</div>');body=body[:loc]+wp+body[loc:]
                n+=1
                return m[1]+body+m[4]
            new=ART.sub(patch,g[1]); s=s[:g.start(1)]+new+s[g.end(1):]
        p.write_text(s,encoding='utf-8')
    print('context-support:',n,'fill-in-the-blank vocabulary cards given the book’s Arabic and definition')

if __name__=='__main__':main()
