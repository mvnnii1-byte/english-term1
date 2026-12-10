# -*- coding: utf-8 -*-
"""Fixed British-English audio, generated here with one voice (Piper en_GB-alba-medium).
usage: tts.py words|sents [seconds]  -- resumable, writes out/audio/<sha1[:10]>.mp3 and audio/index.json"""
import sys, os, json, hashlib, re, time, wave, subprocess, html
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, "out"); AUD = os.path.join(HERE, "audio_cache")
os.makedirs(AUD, exist_ok=True)
FF = "/opt/instinct/media/bin/ffmpeg"
def key(t): return hashlib.sha1(t.strip().encode("utf-8")).hexdigest()[:10]
def texts(kind):
    s = set()
    for f in sorted(os.listdir(OUT)):
        pass
    import glob
    for f in glob.glob(OUT + "/l*/vocab.html"):
        h = open(f, encoding="utf-8").read()
        if kind == "words":
            s |= {html.unescape(x) for x in re.findall(r'class="vw[^"]*"[^>]*data-w="([^"]+)"', h)}
        else:
            for x in re.findall(r'<div class="ex">(.*?)</div>', h, re.S):
                t = html.unescape(re.sub(r"<[^>]+>", "", x)).strip().strip('"\u201c\u201d')
                if t: s.add(t)
    return sorted(s)
def main():
    kind = sys.argv[1]; budget = float(sys.argv[2]) if len(sys.argv) > 2 else 90
    from piper import PiperVoice
    v = PiperVoice.load("/tmp/voice/en_GB-alba-medium.onnx")
    t0 = time.time(); n = 0
    todo = [t for t in texts(kind) if not os.path.exists(os.path.join(AUD, key(t) + ".mp3"))]
    print(kind, "todo", len(todo))
    for t in todo:
        if time.time() - t0 > budget: break
        wp = "/tmp/_t.wav"
        with wave.open(wp, "wb") as w: v.synthesize_wav(t, w)
        subprocess.run([FF, "-loglevel", "error", "-y", "-i", wp, "-ac", "1", "-b:a", "32k", os.path.join(AUD, key(t) + ".mp3")], check=True)
        n += 1
    print("made", n, "left", len(todo) - n)
if __name__ == "__main__":
    main()
