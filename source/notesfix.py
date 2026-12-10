import re,glob
# Remove the printed margin label NOTES from the book text (parent: it is a page
# margin label, not part of the text). Nothing else is touched.
def fix(s):
    s = re.sub(r'<h4 class="bh4">NOTES</h4>', '', s)
    s = re.sub(r'(^|(?<=[\s>]))NOTES[ \t]+', r'\1', s, flags=re.M)
    s = re.sub(r'[ \t]+NOTES(?=<)', '', s)
    return s
n=0
for f in glob.glob('out/**/*.html', recursive=True):
    a=open(f,encoding='utf-8').read()
    b=fix(a)
    if b!=a:
        open(f,'w',encoding='utf-8').write(b); n+=1
print("pages changed:",n)
