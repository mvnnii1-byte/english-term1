# -*- coding: utf-8 -*-
"""Lesson 20 listening: the book's own section, questions and model answers.

The Explanation Book prints the listening and reading text of 5.4 on printed
pages 386-387 ("Young Egyptians Taking Action for Our Planet") and its questions
5.4.6 to 5.4.16 on printed page 396, with the model answers on printed page 398. The lesson data carried the text but no
questions, so the site had no listening section for this lesson. Everything
below is the book's wording, with the answers exactly as its model-answer pages
print them.
"""
import os, re, shutil

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")

PAGE_TXT = "386-387"
PAGE_Q = "396"
PAGE_A = "398"

A_HEAD = "Comprehension check"
B_HEAD = "Find the word or phrase in the text that could replace each meaning"
D_HEAD = "Answer the following questions"


def mcq(i, head, wording, opts, ans, page=PAGE_Q):
    return {"id": "5.4.%d" % i, "section": head, "category": "listening", "page": page,
            "wording": wording,
            "options": [{"letter": l, "text": t} for l, t in opts],
            "answer": ans, "answer_page": PAGE_A}


def opn(i, head, wording, ans, page=PAGE_Q):
    return {"id": "5.4.%d" % i, "section": head, "category": "listening", "page": page,
            "wording": wording, "answer": ans, "answer_page": PAGE_A}


QUESTIONS = [
    mcq(6, A_HEAD, "Find a word in paragraph 1 which is similar in meaning to a strong will to finish a task.",
        [("a", "communication"), ("b", "innovation"), ("c", "determination"), ("d", "participation")],
        "c. determination"),
    mcq(7, A_HEAD, "Which detail shows that Omar's idea is affordable for many families?",
        [("a", "It was presented at a conference."), ("b", "It uses solar energy."),
         ("c", "It can reduce electricity bills."),
         ("d", "The materials cost less than 3000 Egyptian pounds.")],
        "d. The materials cost less than 3000 Egyptian pounds."),
    mcq(8, A_HEAD, "Which of the following does the article suggest young Egyptian activists are NOT doing?",
        [("a", "Using innovation and technology"), ("b", "Organizing community campaigns"),
         ("c", "Ignoring environmental problems"), ("d", "Working with community volunteers")],
        "c. Ignoring environmental problems"),

    opn(9, B_HEAD, "persistence (paragraph 1)", "determination"),
    opn(10, B_HEAD, "inexpensive (paragraph 2)", "low-cost"),
    opn(11, B_HEAD, "unforgettable (paragraph 3)", "memorable"),
    opn(12, B_HEAD, "very well-placed (paragraph 4)", "specially positioned"),
    opn(13, B_HEAD, "representative (paragraph 4)", "delegate"),

    opn(14, D_HEAD, "Explain What specific example of youth innovation does the text provide involving clean energy "
                    "for Egyptian homes?",
        "Omar Taha's low-cost solar water heater that can be installed on ordinary rooftops."),
    opn(15, D_HEAD, "Explain What message did Farida give to other young people?",
        "Take action, however small, in your local community."),
    opn(16, D_HEAD, "Analyze What challenge does Farida Mustafa warn about, and what evidence does she give that "
                    "young people can make a difference?",
        "She warns that the river is changing rapidly. Her Nile clean-up, started with five friends, grew to "
        "over two hundred volunteers within a year."),
]


TXT = os.path.join(HERE, "l20_listening_text.txt")


def printed_text():
    """The passage exactly as printed on pages 386-387.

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
    if "5.4.6" in have:
        return data
    data.setdefault("questions", [])
    data["questions"].extend(QUESTIONS)
    ls = data.setdefault("listening", {})
    if not ls.get("title"):
        ls["title"] = "Listening: Young Egyptians Taking Action for Our Planet"
    if not ls.get("page"):
        ls["page"] = PAGE_TXT
    # the PDF glues footnote numbers to the words ("entrance8"), prints the
    # reading JRE prompt inside the block, and follows the passage with the
    # vocabulary table and the key-facts box: none of it is read out
    ls["script"] = printed_text()
    return data


def audio():
    """The recording the page plays, next to the lesson pages."""
    src = os.path.join(HERE, "l20_listening.mp3")
    d = os.path.join(OUT, "l20")
    if os.path.exists(src) and os.path.isdir(d):
        dst = os.path.join(d, "l20_listening.mp3")
        if not os.path.exists(dst) or os.path.getsize(dst) != os.path.getsize(src):
            shutil.copy(src, dst)
            print("l20listen: recording in place (%d bytes)" % os.path.getsize(src))


LABEL = "Explanation Book \u00b7 pp386-387, 396"


def label():
    """The text is printed on pp386-387 and its questions on p396; say so."""
    p = os.path.join(OUT, "l20", "listening.html")
    if not os.path.exists(p):
        return
    h = open(p, encoding="utf-8").read()
    new, n = re.subn(r'(<span class="ins">)Explanation Book \u00b7 [^<]*(</span>\s*</div>\s*<div class="player">)',
                     lambda m: m.group(1) + LABEL + m.group(2), h, count=1, flags=re.S)
    if not n:
        # this page carries no source line yet: put one next to the block title
        new, n = re.subn(r'(<div class="block-h">\s*<span class="ins" dir="ltr">[^<]*</span>)',
                         lambda m: m.group(1) + '<span class="ins">' + LABEL + '</span>', h, count=1)
    if n:
        open(p, "w", encoding="utf-8").write(new)
    print("l20listen: %d label(s) set to %s" % (n, LABEL))


def tts():
    """Build l20_listening.mp3 from the cleaned printed text, with the one voice."""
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
                    "-b:a", "32k", os.path.join(HERE, "l20_listening.mp3")], check=True)
    with wave.open("/tmp/_l9.wav", "rb") as r:
        secs = r.getnframes() / float(r.getframerate())
    os.remove("/tmp/_l9.wav")
    words = len(scr.split())
    print("l20listen: %d words, %d paragraphs, %.1fs (%.2f words/s)"
          % (words, len(paras), secs, words / secs))


if __name__ == "__main__":
    import sys
    if "--tts" in sys.argv:
        tts()
    audio()
    label()
