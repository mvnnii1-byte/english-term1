# -*- coding: utf-8 -*-
"""Read the printed listening text aloud, exactly as the page prints it.

Every recording on the site is the Sparkles book's own printed script read
aloud. This script takes the passage the listening page already shows (the same
words, taken from the printed pages), drops the heading line and the book's
vocabulary table, and synthesises one mp3 per lesson with the single voice used
across the site. It replaces the existing file rather than adding a second one.
"""
import os, re, subprocess, sys, wave

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")
VOICE = "/tmp/voice/en_GB-alba-medium.onnx"
FF = "/opt/instinct/media/bin/ffmpeg"

AR = re.compile(r"[\u0600-\u06FF]")
SKIP = re.compile(r"^\s*(#?\s*Word\s+Meaning|\d+\.\s*Listening text:|Listening text:)", re.I)


def paragraphs(lesson):
    p = os.path.join(OUT, lesson, "listening.html")
    s = open(p, encoding="utf-8").read()
    m = re.search(r'<div class="passage[^"]*"[^>]*>(.*?)</div>', s, re.S)
    if not m:
        return []
    out = []
    for chunk in re.findall(r"<p\b[^>]*>(.*?)</p>", m.group(1), re.S):
        t = re.sub(r"<[^>]+>", " ", chunk)
        t = re.sub(r"\s+", " ", t).strip()
        if not t or AR.search(t) or SKIP.match(t):
            continue
        if len(t.split()) < 4:
            continue
        out.append(t)
    return out


def build(lesson):
    paras = paragraphs(lesson)
    if not paras:
        return "no passage"
    from piper import PiperVoice
    v = PiperVoice.load(VOICE)
    frames, rate, width = [], None, None
    for i, para in enumerate(paras):
        wp = "/tmp/_tts_%s_%d.wav" % (lesson, i)
        with wave.open(wp, "wb") as w:
            v.synthesize_wav(para, w)
        with wave.open(wp, "rb") as r:
            rate, width = r.getframerate(), r.getsampwidth()
            frames.append(r.readframes(r.getnframes()))
        os.remove(wp)
    gap = b"\x00" * (int(rate * 0.35) * width)
    full = "/tmp/_tts_%s.wav" % lesson
    with wave.open(full, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(width)
        w.setframerate(rate)
        for i, f in enumerate(frames):
            w.writeframes(f)
            if i != len(frames) - 1:
                w.writeframes(gap)
    dst = os.path.join(OUT, lesson, "%s_listening.mp3" % lesson)
    subprocess.run([FF, "-loglevel", "error", "-y", "-i", full, "-ac", "1",
                    "-b:a", "32k", dst], check=True)
    with wave.open(full, "rb") as r:
        secs = r.getnframes() / float(r.getframerate())
    os.remove(full)
    words = len(" ".join(paras).split())
    return "%d words, %d paragraphs, %.1fs (%.0f wpm)" % (
        words, len(paras), secs, words / secs * 60 if secs else 0)


if __name__ == "__main__":
    for lesson in sys.argv[1:] or ["l1", "l4", "l5", "l9", "l12", "l15", "l18", "l19", "l20"]:
        print(lesson, build(lesson))
