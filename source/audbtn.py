# -*- coding: utf-8 -*-
"""A play button on every word card, using the fixed audio files.

Cards that already carry a word button are left alone; a card whose audio file
is missing stays without one, and the build reports how many that is.
"""
import glob, html, os, re, shutil, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tts import key

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out"); CACHE = os.path.join(HERE, "audio_cache")
os.makedirs(os.path.join(OUT, "audio"), exist_ok=True)
used, added, nofile = set(), 0, 0
for f in sorted(glob.glob(os.path.join(OUT, "l*", "vocab.html"))):
    s = open(f, encoding="utf-8").read()
    parts = s.split('<div class="vw"')
    out = [parts[0]]
    for seg in parts[1:]:
        head = seg[:seg.find('class="armean"') if 'class="armean"' in seg else 400]
        if 'class="spk"' in head:
            out.append(seg); continue
        m = re.search(r'<span class="w">([^<]*)</span>', seg)
        if not m:
            out.append(seg); continue
        k = key(html.unescape(m.group(1)))
        if not os.path.exists(os.path.join(CACHE, k + ".mp3")):
            nofile += 1; out.append(seg); continue
        used.add(k); added += 1
        out.append(seg[:m.end()] + '<button class="spk" type="button" data-au="%s" aria-label="اسمع الكلمة">&#9654;</button>' % k + seg[m.end():])
    new = '<div class="vw"'.join(out)
    if new != s:
        open(f, "w", encoding="utf-8").write(new)
for k in used:
    shutil.copy(os.path.join(CACHE, k + ".mp3"), os.path.join(OUT, "audio", k + ".mp3"))
print("audbtn: added %d, no audio file for %d cards" % (added, nofile))
