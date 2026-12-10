"""Attach reviewed Arabic prompts and why lines without rewriting existing cards."""
from pathlib import Path
from html import escape
import re
ROOT=Path(__file__).resolve().parent
ART=re.compile(r'(<article\b(?=[^>]*\bdata-q="([^"]+)")[^>]*>)(.*?)(</article>)',re.S)


def main():
    notes={}
    for f in sorted(ROOT.glob('support-u*.txt')):
        for line in f.read_text().splitlines():
            if not line.strip() or line.startswith('#'):continue
            q,ar,why=line.split(' | ',2)
            assert q not in notes,q
            notes[q]=(ar,why)
    done=set()
    for p in sorted((ROOT/'out').glob('l[0-9]*/*.html')):
        s=p.read_text();
        def patch(m):
            q=m[2]
            if q not in notes:return m[0]
            if q in done:raise ValueError('Duplicate support ID '+q)
            ar,why=notes[q]; body=m[3]
            tr='<p class="bp" dir="rtl" lang="ar">'+escape(ar)+'<br><small lang="en" dir="ltr">Our Arabic</small></p>'
            wp='<p class="bp" dir="ltr"><small>Our note · Why</small><br>'+escape(why)+'</p>'
            body,n=re.subn(r'(<p\b[^>]*class="stem"[^>]*>.*?</p>)',lambda z:z[1]+tr,body,count=1,flags=re.S)
            if n!=1:raise ValueError('No stem for support ID '+q)
            if 'data-panel' in body:
                loc=re.search(r'<div class="(?:rule1|where|more)"',body)
                if loc:body=body[:loc.start()]+wp+body[loc.start():]
                else:
                    loc=body.rfind('</div>');body=body[:loc]+wp+body[loc:]
            else: body+=wp
            done.add(q);return m[1]+body+m[4]
        t=ART.sub(patch,s)
        if t!=s:p.write_text(t,encoding='utf-8')
    assert done==set(notes), sorted(set(notes)-done)
    print('Card support:',len(done),'reviewed questions')

if __name__=='__main__':main()
