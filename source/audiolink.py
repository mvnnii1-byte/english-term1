# -*- coding: utf-8 -*-
"""Tap-to-hear on vocab pages: a small play button on every word and every example sentence.
Only adds a button when the fixed audio file exists."""
import glob, os, re, shutil, html
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, "out"); CACHE = os.path.join(HERE, "audio_cache")
from tts import key
os.makedirs(OUT + "/audio", exist_ok=True)
used = set(); nw = ns = 0
def btn(k, label): return '<button class="spk" type="button" data-au="%s" aria-label="%s">&#9654;</button>' % (k, label)
for f in glob.glob(OUT + "/l*/vocab.html"):
    s = open(f, encoding="utf-8").read()
    # per-card guard below is idempotent: only cards without a button get one
    def word(m):
        global nw
        w = html.unescape(m.group(2)); k = key(w)
        if not os.path.exists(CACHE + "/" + k + ".mp3"): return m.group(0)
        used.add(k); nw += 1
        return m.group(1) + btn(k, "اسمع الكلمة") + m.group(3)
    s = re.sub(r'(<div class="vw"[^>]*data-w="([^"]+)">\s*<div class="vtop"><span class="w">[^<]*</span>(?:<span class="pos">[^<]*</span>)?)(<span class="known">|<span class="coll2">|<button class="spk")', word, s)
    def ex(m):
        global ns
        t = html.unescape(re.sub(r"<[^>]+>", "", m.group(2))).strip().strip('"\u201c\u201d')
        k = key(t)
        if not t or not os.path.exists(CACHE + "/" + k + ".mp3"): return m.group(0)
        used.add(k); ns += 1
        return '<div class="ex">' + m.group(2) + btn(k, "اسمع الجملة") + '</div>'
    s = re.sub(r'(<div class="ex">)(.*?)</div>', ex, s, flags=re.S)
    open(f, "w", encoding="utf-8").write(s)
for k in used: shutil.copy(CACHE + "/" + k + ".mp3", OUT + "/audio/" + k + ".mp3")
print("audiolink: words", nw, "sentences", ns, "files", len(used))
