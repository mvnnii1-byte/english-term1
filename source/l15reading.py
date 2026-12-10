"""Add Arabic reading support beside the unchanged Sparkles L15 passage."""
from html import escape
import json,re
from pathlib import Path
H=Path(__file__).resolve().parent
F=H/'out/l15/reading.html'

def main():
    text=F.read_text(); ar=json.loads((H/'l15-bilingual-reading.json').read_text());
    anchors=['Many teenagers use social media','1. You are the product.','2. Apps are designed to keep you online','3. The effects on concentration are also serious.','4. How such platforms work.']
    for start, translation in zip(anchors,ar):
        pat=r'(<p(?: class="bp")?>\s*'+re.escape(start)+r'.*?</p>)';
        text,n=re.subn(pat,lambda m:m[1]+f'<p class="bp" dir="rtl" lang="ar">{escape(translation)}<br><small dir="ltr">Our Arabic</small></p>',text,count=1,flags=re.S)
        if n!=1: raise ValueError(start)
    text,n=re.subn(r'<span class="ins">Explanation Book · p297</span>', '<span class="ins">Explanation Book · pp297–299</span>',text,count=1);assert n==1
    F.write_text(text)
    print('L15 reading: 5 passage paragraphs supported in Arabic')

if __name__=='__main__':main()
