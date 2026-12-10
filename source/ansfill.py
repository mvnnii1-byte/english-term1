import re,glob
# An answer bar must never be empty: when the item carries data-ans, print it.
n=0
for f in glob.glob('out/**/*.html',recursive=True):
    s=open(f,encoding='utf-8').read(); a=s
    def fix(m):
        seg=m.group(0)
        ans=re.search(r'data-ans="([^"]*)"',seg)
        if not ans or not ans.group(1).strip(): return seg
        if re.search(r'<div class="bar"[^>]*><span>\s*(</b>)?\s*</span>',seg):
            return re.sub(r'(<div class="bar"[^>]*><span>)\s*(?:</b>)?\s*(</span>)', lambda k: k.group(1)+ans.group(1).strip()+k.group(2), seg, count=1)
        return seg
    b=re.sub(r'<article class="q[ "].*?</article>', fix, a, flags=re.S)
    if b!=a: open(f,'w',encoding='utf-8').write(b); n+=1
print("filled empty answer bars on",n,"pages")
