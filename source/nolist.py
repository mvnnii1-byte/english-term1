# -*- coding: utf-8 -*-
"""The two lessons whose book page prints no listening part: no listening page,
   no recording, and the lesson page counts only the sections it still has."""
import glob, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'out')
gone = 0
for n in (2, 3):
    page = os.path.join(OUT, 'l%d' % n, 'listening.html')
    # a page that carries a recording is a text recording, not a listening part
    if os.path.exists(page) and '<audio' in open(page, encoding='utf-8').read():
        continue
    for f in glob.glob(os.path.join(OUT, 'l%d' % n, 'listening*')) + \
             glob.glob(os.path.join(OUT, 'l%d' % n, 'l%d_listening.mp3' % n)):
        if os.path.exists(f):
            os.remove(f)
            gone += 1

fixed = 0
for p in glob.glob(os.path.join(OUT, 'l*', 'index.html')):
    s = open(p, encoding='utf-8').read()
    rows = len(re.findall(r'class="lrow"', s))
    if not rows:
        continue
    # the finish panel's "All N sections finished" is a hardcoded literal
    new = re.sub(r'All \d+ sections finished', 'All %d sections finished' % rows, s)
    if new != s:
        open(p, 'w', encoding='utf-8').write(new)
        fixed += 1
print('nolist: removed', gone, 'files;', fixed, 'finish panels recounted')
