# -*- coding: utf-8 -*-
"""Wave 2: the shared ui.js on every page (print button, word count + writing
time, your answer beside the book model). Nothing else is touched."""
import glob, os, shutil
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'out')
shutil.copy(os.path.join(HERE, 'ui.js'), os.path.join(OUT, 'ui.js'))
import hashlib, re
H = hashlib.md5(open(os.path.join(HERE, 'ui.js'), 'rb').read()).hexdigest()[:10]
TAG = '<script src="/english-term1/v3/ui.js?v=%s"></script>' % H
OLD = re.compile(r'<script src="/english-term1/v3/ui\.js(?:\?v=[0-9a-f]+)?"></script>')
n = 0
for f in glob.glob(os.path.join(OUT, '**', '*.html'), recursive=True):
    s = open(f, encoding='utf-8').read()
    if '</body>' not in s: continue
    if OLD.search(s):
        s2 = OLD.sub(TAG, s)
        if s2 != s:
            open(f, 'w', encoding='utf-8').write(s2)
            n += 1
        continue
    s = s.replace('</body>', TAG + '</body>', 1)
    open(f, 'w', encoding='utf-8').write(s)
    n += 1
print('wave2: ui.js added to', n, 'pages')
