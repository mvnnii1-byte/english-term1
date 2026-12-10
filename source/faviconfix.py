# -*- coding: utf-8 -*-
"""Every page points at an icon that actually exists (an inline SVG, so there is
   no file to 404 on and no extra request)."""
import glob, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'out')
ICON = ('<link rel="icon" href="data:image/svg+xml,'
        '%3Csvg%20xmlns=%22http://www.w3.org/2000/svg%22%20viewBox=%220%200%2032%2032%22%3E'
        '%3Crect%20width=%2232%22%20height=%2232%22%20rx=%226%22%20fill=%22%230B0B0B%22/%3E'
        '%3Ctext%20x=%2216%22%20y=%2222%22%20font-family=%22monospace%22%20font-size=%2216%22'
        '%20fill=%22%23EDEDED%22%20text-anchor=%22middle%22%3ES%3C/text%3E%3C/svg%3E">')
n = 0
for f in glob.glob(os.path.join(OUT, '**', '*.html'), recursive=True):
    s = open(f, encoding='utf-8').read()
    if 'rel="icon"' in s:
        continue
    if '</head>' not in s:
        continue
    open(f, 'w', encoding='utf-8').write(s.replace('</head>', ICON + '</head>', 1))
    n += 1
print('faviconfix:', n, 'pages')
