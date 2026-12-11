# -*- coding: utf-8 -*-
"""Carry the hands-free vocabulary player through every build.

The player was added straight to the live repo: one vocabplayer.js, one cue map
per lesson inside its vocab page, and one MP3 per lesson under audio/. A build
regenerates out/ from scratch, so this step puts all three back after the pages
are written: the script, the twenty recordings, and the cue block plus script tag
at the end of each lesson's vocabulary page.
"""
import json, re, shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "out"
PLAYER = HERE / "player"


def main():
    js = PLAYER / "vocabplayer.js"
    if js.is_file():
        shutil.copyfile(js, OUT / "vocabplayer.js")
    (OUT / "audio").mkdir(parents=True, exist_ok=True)
    copied = 0
    for n in range(1, 21):
        src = PLAYER / "mp3" / ("vocab-l%d.mp3" % n)
        dst = OUT / "audio" / ("vocab-l%d.mp3" % n)
        if src.is_file() and (not dst.is_file() or dst.stat().st_size != src.stat().st_size):
            shutil.copyfile(src, dst)
            copied += 1
    tagged = 0
    for n in range(1, 21):
        page = OUT / ("l%d" % n) / "vocab.html"
        cues = PLAYER / ("cues-l%d.json" % n)
        if not page.is_file() or not cues.is_file():
            continue
        s = page.read_text(encoding="utf-8", errors="ignore")
        block = ('<script id="vp-cues" type="application/json">' + cues.read_text(encoding="utf-8").strip() +
                 '</script><script src="../vocabplayer.js?v=11"></script>')
        old_block = re.search(r'<script id="vp-cues" type="application/json">.*?</script>'
                              r'<script src="\.\./vocabplayer\.js\?v=\d+"></script>', s, re.S)
        if old_block:
            s = s[:old_block.start()] + block + s[old_block.end():]
        elif "</body>" in s:
            s = s.replace("</body>", block + "</body>", 1)
        else:
            s = s + block
        page.write_text(s, encoding="utf-8")
        tagged += 1
    print("vocab-player: %d recordings copied, %d vocabulary pages tagged" % (copied, tagged))


if __name__ == "__main__":
    main()
