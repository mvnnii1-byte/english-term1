import re, glob, sys

AR = re.compile('[\u0600-\u06FF]')
LAT = re.compile(r'[A-Za-z]')
# a run of latin text that should be isolated inside an RTL paragraph
RUN = re.compile(r'[A-Za-z0-9(][A-Za-z0-9 \t,.;:+\-=/()\'\u2019\u2018]*[A-Za-z0-9.)]|[A-Za-z0-9]')
SPAN = re.compile(r'(<span class="ar" dir="rtl">.*?</span>)', re.S)
P = re.compile(r'<p class="bp arp"([^>]*)>(.*?)</p>', re.S)

def fix_inner(inner):
    parts = SPAN.split(inner)
    out = []
    for part in parts:
        if part.startswith('<span class="ar"'):
            out.append(part)
        else:
            out.append(RUN.sub(lambda m: '<bdi dir="ltr">' + m.group(0) + '</bdi>', part))
    return ''.join(out)

def fix_p(m):
    attrs, inner = m.group(1), m.group(2)
    if 'dir="rtl"' in attrs:
        return m.group(0)
    if not AR.search(inner) or not LAT.search(inner):
        return m.group(0)
    return '<p class="bp arp" dir="rtl"' + attrs + '>' + fix_inner(inner) + '</p>'

total = 0
for f in glob.glob('out/**/*.html', recursive=True):
    h = open(f, encoding='utf-8').read()
    new, n = P.subn(fix_p, h)
    if n:
        open(f, 'w', encoding='utf-8').write(new)
        total += n
print('rtlfix: mixed paragraphs isolated', total)
