# -*- coding: utf-8 -*-
"""Lesson 9 listening: the book's own section, questions and model answers.

The Explanation Book prints the listening text of 3.1 on printed page 191
("Listening text: The Stones That Remember: A Walk Through Karnak") and its
listening questions 3.1.12 to 3.1.26 on printed pages 203-204, with the model
answers on printed pages 205-206. The lesson data carried the text but no
questions, so the site had no listening section for this lesson. Everything
below is the book's wording, with the answers exactly as its model-answer pages
print them.
"""
import os, re, shutil

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")

PAGE_TXT = "191"
PAGE_Q = "203"
PAGE_Q2 = "204"
PAGE_A = "205-206"

A_HEAD = "A. Listen and answer"
B_HEAD = "B. Listen again and complete the statements"
C_HEAD = "C. Listen again. Answer in full sentences"
D_HEAD = "D. True (T), False (F) or Not Given (NG). Justify your answer"


def mcq(i, head, wording, opts, ans, page=PAGE_Q):
    return {"id": "3.1.%d" % i, "section": head, "category": "listening", "page": page,
            "wording": wording,
            "options": [{"letter": l, "text": t} for l, t in opts],
            "answer": ans, "answer_page": PAGE_A}


def opn(i, head, wording, ans, page=PAGE_Q):
    return {"id": "3.1.%d" % i, "section": head, "category": "listening", "page": page,
            "wording": wording, "answer": ans, "answer_page": PAGE_A}


QUESTIONS = [
    opn(12, A_HEAD, "Identify Where is the speaker standing at the beginning of the recording?",
        "At the entrance to Karnak Temple Complex in Luxor."),
    opn(13, A_HEAD, "Identify Over how many years was Karnak Temple built?",
        "More than two thousand years."),
    opn(14, A_HEAD, "Identify What does the speaker find most significant?",
        "Not what has survived, but the question the site invites Egyptians to ask today."),

    opn(15, B_HEAD, "The Hypostyle Hall contains ......... columns.", "134 massive"),
    opn(16, B_HEAD, "The columns were designed to communicate that the pharaoh was the gods' "
                    "......... on earth.", "representative"),
    opn(17, B_HEAD, "The speaker says history is not only observed, but also ......... and carried forward.",
        "interpreted"),
    opn(18, B_HEAD, "The speaker believes that every Egyptian student should feel encouraged to "
                    "......... these questions.", "explore"),

    opn(19, C_HEAD, "Explain Why does the speaker contrast silence with size at the beginning of the "
                    "recording? What effect does this create?",
        "He says he was struck not by the size but by the silence. The contrast makes the reader notice "
        "the quiet, thoughtful feeling of the place and creates a sense that time has stopped."),
    opn(20, C_HEAD, "Analyze The speaker says Karnak is a landscape of accumulated memory. What does this "
                    "phrase mean? Give evidence from the recording.",
        "It means many layers of memory built up over time. Each pharaoh added, changed or inscribed "
        "something, leaving layers of devotion and ambition in stone."),
    opn(21, C_HEAD, "Evaluate Why does the speaker say the Hypostyle Hall was designed not simply to "
                    "impress? What was its real purpose?",
        "Its real purpose was to communicate: it belonged to the gods and showed the pharaoh as their "
        "representative on earth."),

    mcq(22, D_HEAD, "The speaker visited Karnak Temple in the early morning.",
        [("T", "T"), ("F", "F"), ("NG", "NG")],
        "T. He says he went in the early morning, before the tour groups arrive.", page=PAGE_Q2),
    mcq(23, D_HEAD, "The speaker visited Karnak to avoid the crowds.",
        [("T", "T"), ("F", "F"), ("NG", "NG")],
        "NG. The recording gives the time but not the reason. It would need to say: I visited early to "
        "avoid the crowds.", page=PAGE_Q2),
    mcq(24, D_HEAD, "The avenue of ram-headed sphinxes is made of sandstone.",
        [("T", "T"), ("F", "F"), ("NG", "NG")],
        "T. Each one is carved from sandstone.", page=PAGE_Q2),
    mcq(25, D_HEAD, "The Hypostyle Hall contains 134 columns.",
        [("T", "T"), ("F", "F"), ("NG", "NG")],
        "T. The recording says it contains 134 massive columns.", page=PAGE_Q2),
    mcq(26, D_HEAD, "The speaker gives a clear and final answer to the questions asked.",
        [("T", "T"), ("F", "F"), ("NG", "NG")],
        "F. He asks questions and encourages students to explore them, without a final answer.",
        page=PAGE_Q2),
]


TXT = os.path.join(HERE, "l9_listening_text.txt")


def printed_text():
    """The passage exactly as printed on pages 191-192.

    The block extracted into the lesson JSON has the right words in the wrong
    order (the PDF reflow put "years, from the reign" after the following
    sentence and pulled "added, changed, or inscribed" out of place), so the
    text here is taken from the printed pages themselves, paragraph for
    paragraph, and only the footnote numbers are dropped."""
    import listen_clean
    scr = open(TXT, encoding="utf-8").read().strip()
    return listen_clean.clean(scr)


def paragraphs(scr, target=380):
    """The extracted block is one long paragraph; the book prints it in blocks.
    Break it at sentence ends so the page reads well and the recording pauses."""
    sents = [x.strip() for x in re.split(r"(?<=[.!?])\s+", scr.strip()) if x.strip()]
    out, cur = [], ""
    for s_ in sents:
        cur = (cur + " " + s_).strip() if cur else s_
        if len(cur) >= target:
            out.append(cur)
            cur = ""
    if cur:
        out.append(cur)
    return "\n\n".join(out)


def add(data):
    """Give lesson 9 the listening questions the book prints, once."""
    have = {q.get("id") for q in data.get("questions") or []}
    if "3.1.12" in have:
        return data
    data.setdefault("questions", [])
    data["questions"].extend(QUESTIONS)
    ls = data.setdefault("listening", {})
    ls.setdefault("title", "Listening: The Stones That Remember: A Walk Through Karnak")
    ls.setdefault("page", PAGE_TXT)
    # the PDF glues footnote numbers to the words ("entrance8"), prints the
    # reading JRE prompt inside the block, and follows the passage with the
    # vocabulary table and the key-facts box: none of it is read out
    ls["script"] = printed_text()
    return data


def audio():
    """The recording the page plays, next to the lesson pages."""
    src = os.path.join(HERE, "l9_listening.mp3")
    d = os.path.join(OUT, "l9")
    if os.path.exists(src) and os.path.isdir(d):
        dst = os.path.join(d, "l9_listening.mp3")
        if not os.path.exists(dst) or os.path.getsize(dst) != os.path.getsize(src):
            shutil.copy(src, dst)
            print("l9listen: recording in place (%d bytes)" % os.path.getsize(src))


LABEL = "Explanation Book \u00b7 pp191-192, 203-204"


def label():
    """The text is printed on p191 and its questions on pp203-204; say so."""
    p = os.path.join(OUT, "l9", "listening.html")
    if not os.path.exists(p):
        return
    h = open(p, encoding="utf-8").read()
    new, n = re.subn(r'(<span class="ins">)Explanation Book \u00b7 p[0-9, -]+(</span>\s*</div>\s*<div class="player">)',
                     lambda m: m.group(1) + LABEL + m.group(2), h, count=1, flags=re.S)
    if n:
        open(p, "w", encoding="utf-8").write(new)
    print("l9listen: %d label(s) set to %s" % (n, LABEL))


def tts():
    """Build l9_listening.mp3 from the cleaned printed text, with the one voice."""
    import subprocess, wave, json, html
    import listen_clean
    from piper import PiperVoice
    scr = printed_text()
    paras = [p.strip() for p in scr.split("\n\n") if p.strip()]
    v = PiperVoice.load("/tmp/voice/en_GB-alba-medium.onnx")
    FF = "/opt/instinct/media/bin/ffmpeg"
    frames, rate, width = [], None, None
    for i, p in enumerate(paras):
        wp = "/tmp/_l9_%d.wav" % i
        with wave.open(wp, "wb") as w:
            v.synthesize_wav(p, w)
        with wave.open(wp, "rb") as r:
            rate, width = r.getframerate(), r.getsampwidth()
            frames.append(r.readframes(r.getnframes()))
        os.remove(wp)
    gap = b"\x00" * (int(rate * 0.35) * width)
    with wave.open("/tmp/_l9.wav", "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(width)
        w.setframerate(rate)
        for i, f in enumerate(frames):
            w.writeframes(f)
            if i != len(frames) - 1:
                w.writeframes(gap)
    subprocess.run([FF, "-loglevel", "error", "-y", "-i", "/tmp/_l9.wav", "-ac", "1",
                    "-b:a", "32k", os.path.join(HERE, "l9_listening.mp3")], check=True)
    with wave.open("/tmp/_l9.wav", "rb") as r:
        secs = r.getnframes() / float(r.getframerate())
    os.remove("/tmp/_l9.wav")
    words = len(scr.split())
    print("l9listen: %d words, %d paragraphs, %.1fs (%.2f words/s)"
          % (words, len(paras), secs, words / secs))


if __name__ == "__main__":
    import sys
    if "--tts" in sys.argv:
        tts()
    audio()
    label()
