# -*- coding: utf-8 -*-
"""Lesson 19 listening: the book's own section, questions and model answers.

The Explanation Book prints the listening and reading text of 5.3 on printed
pages 371-372 ("Egypt's Journey Towards a Greener Future") and its listening
questions 5.3.6 to 5.3.20 on printed pages 381-382, with the model answers on
printed page 384. The lesson data carried the text but no
questions, so the site had no listening section for this lesson. Everything
below is the book's wording, with the answers exactly as its model-answer pages
print them.
"""
import os, re, shutil

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")

PAGE_TXT = "371-372"
PAGE_Q = "381"
PAGE_Q2 = "382"
PAGE_A = "384"

A_HEAD = "Listening: Greening Projects in Egypt"
B_HEAD = "Listen again and complete each sentence"
D_HEAD = "Listen again: write True (T) or False (F) and correct the false ones"


def mcq(i, head, wording, opts, ans, page=PAGE_Q):
    return {"id": "5.3.%d" % i, "section": head, "category": "listening", "page": page,
            "wording": wording,
            "options": [{"letter": l, "text": t} for l, t in opts],
            "answer": ans, "answer_page": PAGE_A}


def opn(i, head, wording, ans, page=PAGE_Q):
    return {"id": "5.3.%d" % i, "section": head, "category": "listening", "page": page,
            "wording": wording, "answer": ans, "answer_page": PAGE_A}


QUESTIONS = [
    mcq(6, A_HEAD, "What is the purpose of the Benban Solar Park?",
        [("a", "To create jobs"), ("b", "To produce clean electricity and reduce pollution"),
         ("c", "To attract tourists"), ("d", "To replace all fossil fuel plants")],
        "b. To produce clean electricity and reduce pollution"),
    mcq(7, A_HEAD, "What does the Go Green Initiative encourage people to do?",
        [("a", "Travel less"), ("b", "Buy more products"),
         ("c", "Reduce plastic use and recycle waste"), ("d", "Build more factories")],
        "c. Reduce plastic use and recycle waste", page=PAGE_Q2),
    mcq(8, A_HEAD, "What does the Green Cities Program aim to do?",
        [("a", "Build more buildings in Cairo"), ("b", "Make cities healthier and more sustainable"),
         ("c", "Increase traffic"), ("d", "Reduce the number of schools")],
        "b. Make cities healthier and more sustainable", page=PAGE_Q2),
    mcq(9, A_HEAD, "What is done about electronic waste in Egypt?",
        [("a", "It is sent to other countries."), ("b", "New laws and programs help manage it safely."),
         ("c", "It is burned for energy."), ("d", "Nothing is done.")],
        "b. New laws and programs help manage it safely.", page=PAGE_Q2),
    mcq(10, A_HEAD, "What does the speaker say is needed for Egypt's sustainability efforts to succeed?",
        [("a", "Only government action"), ("b", "Only individual action"),
         ("c", "Both government action and individual behavior change"), ("d", "International help only")],
        "c. Both government action and individual behavior change", page=PAGE_Q2),

    opn(11, B_HEAD, "The Benban Solar Park produces clean electricity using .........", "sunlight",
        page=PAGE_Q2),
    opn(12, B_HEAD, "The Go Green Initiative aims to raise ......... among citizens about protecting natural "
                    "resources.", "awareness", page=PAGE_Q2),
    opn(13, B_HEAD, "The Green Cities Program includes projects in Cairo such as waste recycling, clean "
                    "......... , and energy efficiency in buildings.", "transportation", page=PAGE_Q2),
    opn(14, B_HEAD, "New laws and programs help manage ......... waste safely.", "electronic (e-waste)",
        page=PAGE_Q2),
    opn(15, B_HEAD, "In Sharm El-Sheikh, hotels use ......... energy.", "solar", page=PAGE_Q2),
    opn(16, B_HEAD, "Success depends not only on governments but also on ......... who must change their daily "
                    "habits.", "individuals", page=PAGE_Q2),

    mcq(17, D_HEAD, "The Benban Solar Park uses fossil fuels.",
        [("T", "T"), ("F", "F"), ("NG", "NG")],
        "F. It uses sunlight to produce clean electricity.", page=PAGE_Q2),
    mcq(18, D_HEAD, "The Go Green Initiative is led by the Ministry of Environment.",
        [("T", "T"), ("F", "F"), ("NG", "NG")],
        "T. It was launched by the Ministry of Environment.", page=PAGE_Q2),
    mcq(19, D_HEAD, "Recycling projects are not supported by the government.",
        [("T", "T"), ("F", "F"), ("NG", "NG")],
        "F. The government and international organizations support recycling projects.", page=PAGE_Q2),
    mcq(20, D_HEAD, "Individuals do not have a role in protecting the environment.",
        [("T", "T"), ("F", "F"), ("NG", "NG")],
        "F. Individuals must change their daily habits and support green solutions.", page=PAGE_Q2),
]


TXT = os.path.join(HERE, "l19_listening_text.txt")


def printed_text():
    """The passage exactly as printed on pages 371-372.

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
    if "5.3.6" in have:
        return data
    data.setdefault("questions", [])
    data["questions"].extend(QUESTIONS)
    ls = data.setdefault("listening", {})
    if not ls.get("title"):
        ls["title"] = "Listening: Greening Projects in Egypt"
    if not ls.get("page"):
        ls["page"] = PAGE_TXT
    # the PDF glues footnote numbers to the words ("entrance8"), prints the
    # reading JRE prompt inside the block, and follows the passage with the
    # vocabulary table and the key-facts box: none of it is read out
    ls["script"] = printed_text()
    return data


def audio():
    """The recording the page plays, next to the lesson pages."""
    src = os.path.join(HERE, "l19_listening.mp3")
    d = os.path.join(OUT, "l19")
    if os.path.exists(src) and os.path.isdir(d):
        dst = os.path.join(d, "l19_listening.mp3")
        if not os.path.exists(dst) or os.path.getsize(dst) != os.path.getsize(src):
            shutil.copy(src, dst)
            print("l19listen: recording in place (%d bytes)" % os.path.getsize(src))


LABEL = "Explanation Book \u00b7 pp371-372, 381-382"


def label():
    """The text is printed on pp371-372 and its questions on pp381-382; say so."""
    p = os.path.join(OUT, "l19", "listening.html")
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
    print("l19listen: %d label(s) set to %s" % (n, LABEL))


def tts():
    """Build l19_listening.mp3 from the cleaned printed text, with the one voice."""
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
                    "-b:a", "32k", os.path.join(HERE, "l19_listening.mp3")], check=True)
    with wave.open("/tmp/_l9.wav", "rb") as r:
        secs = r.getnframes() / float(r.getframerate())
    os.remove("/tmp/_l9.wav")
    words = len(scr.split())
    print("l19listen: %d words, %d paragraphs, %.1fs (%.2f words/s)"
          % (words, len(paras), secs, words / secs))


if __name__ == "__main__":
    import sys
    if "--tts" in sys.argv:
        tts()
    audio()
    label()
