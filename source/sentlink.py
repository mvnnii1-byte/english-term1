# -*- coding: utf-8 -*-
"""Feature 10 (reading text + grammar explanation): tap a sentence to hear it.
gen  : generate the fixed audio for every English sentence on those pages (resumable)
link : wrap each sentence in a tappable span, only where its audio exists"""
import glob, os, re, sys, html, shutil, subprocess, wave, time
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, "out")
CACHE = os.path.join(HERE, "audio_cache"); FF = "/opt/instinct/media/bin/ffmpeg"
from tts import key
AR = re.compile(r"[\u0600-\u06FF]")
def ok(t):
    t = t.strip()
    if not (12 <= len(t) <= 240): return False
    if AR.search(t): return False
    if not re.search(r"[A-Za-z]{3}", t): return False
    return True
def paras():
    for pat in ["out/l*/reading.html", "out/l*/grammar.html"]:
        for f in sorted(glob.glob(os.path.join(HERE, pat))):
            yield f, open(f, encoding="utf-8").read()
SPLIT = re.compile(r'(?<=[.!?])\s+(?=[A-Z"\u201c(\u202b])')
def sents(txt):
    return [s for s in SPLIT.split(txt) if ok(html.unescape(s))]
def collect():
    got = {}
    for f, s in paras():
        for m in re.finditer(r'<p class="(bp[^"]*)"[^>]*>(.*?)</p>', s, re.S):
            plain = "<" not in m.group(2)
            for t in sents(html.unescape(m.group(2)) if plain else re.sub(r"<[^>]+>", " ", m.group(2))):
                got.setdefault(t.strip(), plain)
    return got
def gen(budget):
    from piper import PiperVoice
    v = PiperVoice.load("/tmp/voice/en_GB-alba-medium.onnx")
    todo = [t for t in collect() if not os.path.exists(os.path.join(CACHE, key(t) + ".mp3"))]
    print("sentlink gen: todo", len(todo)); t0 = time.time(); n = 0
    for t in todo:
        if time.time() - t0 > budget: break
        wp = "/tmp/_s.wav"
        with wave.open(wp, "wb") as w: v.synthesize_wav(t, w)
        subprocess.run([FF, "-loglevel", "error", "-y", "-i", wp, "-ac", "1", "-b:a", "32k",
                        os.path.join(CACHE, key(t) + ".mp3")], check=True)
        n += 1
    print("sentlink gen: made", n, "left", len(todo) - n)
def link():
    used = set(); nsn = 0; nfile = 0
    for f, s in paras():
        if 'class="sn"' in s: continue
        def wrap(m):
            nonlocal_dummy = None
            head, inner = m.group(1), m.group(2)
            if "<" in inner: return m.group(0)
            parts = SPLIT.split(inner); out = []
            for i, p in enumerate(parts):
                t = html.unescape(p).strip()
                k = key(t)
                if ok(t) and os.path.exists(os.path.join(CACHE, k + ".mp3")):
                    used.add(k)
                    out.append('<span class="sn" data-au="%s">%s</span>' % (k, p))
                else:
                    out.append(p)
            return head + "".join(out) + "</p>"
        s2 = re.sub(r'(<p class="(?:bp[^"]*)"[^>]*>)(.*?)</p>', wrap, s, flags=re.S)
        if s2 != s:
            nsn += s2.count('class="sn"'); nfile += 1
            open(f, "w", encoding="utf-8").write(s2)
    os.makedirs(OUT + "/audio", exist_ok=True)
    for k in used: shutil.copy(CACHE + "/" + k + ".mp3", OUT + "/audio/" + k + ".mp3")
    print("sentlink: files", nfile, "sentences", nsn, "audio", len(used))
if sys.argv[1] == "gen": gen(float(sys.argv[2]) if len(sys.argv) > 2 else 90)
else: link()
