# -*- coding: utf-8 -*-
"""Listening recordings are read from the printed listening text on the page, and
nothing else.

The recordings the review caught were generated from the whole book page, so they
read footnotes, JRE boxes, "Think in English" notes, "Key facts for the exam" and
whole tables. This step rebuilds each <lN>_listening.mp3 from the paragraphs of
the page's own listening text (#lscript) with the one fixed voice, and rewrites
the duration note under the player to the real length.

Resumable: a recording is rebuilt only when the printed text changed (the source
hash is kept in listen_src.json at the project root).
"""
import glob
import hashlib
import html
import json
import os
import re
import subprocess
import sys
import wave

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")
SRC = os.path.join(HERE, "listen_src.json")
VOICE = "/tmp/voice/en_GB-alba-medium.onnx"
FF = "/opt/instinct/media/bin/ffmpeg"
PAUSE = 0.35  # seconds of silence between printed paragraphs


def printed_script(page):
    s = open(page, encoding="utf-8").read()
    m = re.search(r'id="lscript"[^>]*>(.*?)</div>', s, re.S)
    if not m:
        return None
    paras = []
    for p in re.findall(r"<p[^>]*>(.*?)</p>", m.group(1), re.S):
        t = html.unescape(re.sub(r"<[^>]+>", "", p))
        t = re.sub(r"\s+", " ", t).strip()
        if t:
            paras.append(t)
    return paras or None


def speak(paras, out_mp3):
    from piper import PiperVoice
    v = PiperVoice.load(VOICE)
    tmp = "/tmp/_lf_%d.wav" % os.getpid()
    frames = []
    rate = None
    width = None
    for i, p in enumerate(paras):
        wp = tmp + ".%d" % i
        with wave.open(wp, "wb") as w:
            v.synthesize_wav(p, w)
        with wave.open(wp, "rb") as r:
            rate, width = r.getframerate(), r.getsampwidth()
            frames.append(r.readframes(r.getnframes()))
        os.remove(wp)
    gap = b"\x00" * (int(rate * PAUSE) * width)
    with wave.open(tmp, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(width)
        w.setframerate(rate)
        for i, f in enumerate(frames):
            w.writeframes(f)
            if i != len(frames) - 1:
                w.writeframes(gap)
    subprocess.run([FF, "-loglevel", "error", "-y", "-i", tmp, "-ac", "1", "-b:a", "48k", out_mp3], check=True)
    with wave.open(tmp, "rb") as r:
        secs = r.getnframes() / float(r.getframerate())
    os.remove(tmp)
    return secs


def mmss(secs):
    secs = int(round(secs))
    return "%d:%02d" % (secs // 60, secs % 60)


def main():
    src = json.load(open(SRC, encoding="utf-8")) if os.path.exists(SRC) else {}
    pages = [p for p in sorted(glob.glob(OUT + "/*/listening.html"))
             if "_listening.mp3" in open(p, encoding="utf-8").read()]
    if not pages:
        print("listenfix: no listening pages")
        return
    made = 0
    for page in pages:
        d = os.path.dirname(page)
        s = open(page, encoding="utf-8").read()
        m = re.search(r'src="([^"]*_listening\.mp3)"', s)
        mp3 = os.path.join(d, m.group(1))
        paras = printed_script(page)
        if not paras:
            print("listenfix: no printed script in", page)
            continue
        text = "\n\n".join(paras)
        h = hashlib.sha1(text.encode("utf-8")).hexdigest()[:12]
        words = len(text.split())
        old = "?"
        if src.get(mp3) == h and os.path.exists(mp3):
            # already from this exact printed text; only the note may be stale
            secs = None
            if os.path.exists(mp3):
                try:
                    out = subprocess.run([FF, "-i", mp3], capture_output=True, text=True).stderr
                    t = re.search(r"Duration: (\d+):(\d+):([\d.]+)", out)
                    if t:
                        secs = int(t.group(1)) * 3600 + int(t.group(2)) * 60 + float(t.group(3))
                except Exception:
                    secs = None
        else:
            secs = speak(paras, mp3)
            src[mp3] = h
            made += 1
        if secs is not None:
            note = mmss(secs)
            s2 = re.sub(r"(Full recording|تسجيل كامل) · \d+:\d+", lambda mm: mm.group(1) + " · " + note, s)
            if s2 != s:
                open(page, "w", encoding="utf-8").write(s2)
            print("listenfix %s: %d printed words, %d paragraphs, recording %s"
                  % (os.path.relpath(page, OUT), words, len(paras), note))
    json.dump(src, open(SRC, "w", encoding="utf-8"), indent=0, sort_keys=True)
    print("listenfix: rebuilt", made, "recording(s)")


if __name__ == "__main__":
    main()
