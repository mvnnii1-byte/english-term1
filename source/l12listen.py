# -*- coding: utf-8 -*-
"""Lesson 12 listening: the book's own section, questions and model answers.

The Explanation Book prints the listening text of 3.4 on printed pages 240-242
("Listening text: How Social Media Is Bringing Egyptian Discoveries to the
World") and its listening questions 3.4.11 to 3.4.19 on printed pages 253-254,
with the model answers on printed page 256. The lesson data carried the text but no
questions, so the site had no listening section for this lesson. Everything
below is the book's wording, with the answers exactly as its model-answer pages
print them.
"""
import os, re, shutil

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")

PAGE_TXT = "240-242"
PAGE_Q = "253"
PAGE_Q2 = "254"
PAGE_A = "256"

A_HEAD = "A. Listen and answer"
D_HEAD = "B. True (T), False (F) or Not Given (NG). Justify your answer"


def mcq(i, head, wording, opts, ans, page=PAGE_Q):
    return {"id": "3.4.%d" % i, "section": head, "category": "listening", "page": page,
            "wording": wording,
            "options": [{"letter": l, "text": t} for l, t in opts],
            "answer": ans, "answer_page": PAGE_A}


def opn(i, head, wording, ans, page=PAGE_Q):
    return {"id": "3.4.%d" % i, "section": head, "category": "listening", "page": page,
            "wording": wording, "answer": ans, "answer_page": PAGE_A}


QUESTIONS = [
    opn(11, A_HEAD, "Analyze According to the audio report, how was news of an archaeological discovery "
                    "shared with the public in the past? What were the limitations of this process?",
        "It was reported months later in specialist journals and reached only scholars and museum "
        "professionals. The public might wait years to see a photograph, and knowledge moved through "
        "official channels."),
    opn(12, A_HEAD, "Evaluate The speaker says social media allows Egypt's heritage to be shared at the very "
                    "moment it is found. Do you think this is more beneficial or harmful? Use ideas from the "
                    "audio.",
        "More beneficial: followers worldwide can watch history being uncovered in real time. But there are "
        "risks: fragile posts and accuracy problems, so expert involvement is needed."),
    opn(13, A_HEAD, "Analyze What three specific examples does the speaker give to show that social media "
                    "content can disappear or be unreliable?",
        "A post on X can be deleted; an Instagram story expires after twenty-four hours; a TikTok video may "
        "be removed by its creator or by moderation systems."),
    opn(14, A_HEAD, "Explain According to the audio report, what is the risk of sharing archaeological content "
                    "on social media without expert involvement?",
        "Not every post is published by experts, so images or claims can be misunderstood or shared out of "
        "context, which damages accuracy."),

    mcq(15, D_HEAD, "Social media now allows archaeological discoveries to be shared with the public much "
                    "faster than before.",
        [("T", "T"), ("F", "F"), ("NG", "NG")],
        "T. Posts can be shared with millions within hours.", page=PAGE_Q2),
    mcq(16, D_HEAD, "The speaker argues that social media is a complete replacement for careful academic "
                    "documentation and preservation.",
        [("T", "T"), ("F", "F"), ("NG", "NG")],
        "F. It is most valuable when it works alongside academic documentation.", page=PAGE_Q2),
    mcq(17, D_HEAD, "Instagram stories are available permanently and can always be accessed as part of a "
                    "digital archive.",
        [("T", "T"), ("F", "F"), ("NG", "NG")],
        "F. An Instagram story expires after twenty-four hours.", page=PAGE_Q2),
    # the book prints no model answer for 3.4.18 (its answer list jumps from
    # 3.4.17 to 3.4.19), so this item is a reveal, not a graded answer
    opn(18, D_HEAD, "Images or claims about discoveries on social media can sometimes be misunderstood or "
                    "shared out of context.",
        "The book prints no model answer for this item.", page=PAGE_Q2),
    mcq(19, D_HEAD, "Social media is presented as having no disadvantages when used to share archaeological "
                    "discoveries.",
        [("T", "T"), ("F", "F"), ("NG", "NG")],
        "F. The report lists challenges: deletion, fragility and accuracy.", page=PAGE_Q2),
]


TXT = os.path.join(HERE, "l12_listening_text.txt")


def printed_text():
    """The passage exactly as printed on pages 240-242.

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
    if "3.4.11" in have:
        return data
    data.setdefault("questions", [])
    data["questions"].extend(QUESTIONS)
    ls = data.setdefault("listening", {})
    if not ls.get("title"):
        ls["title"] = "Listening: How Social Media Is Bringing Egyptian Discoveries to the World"
    if not ls.get("page"):
        ls["page"] = PAGE_TXT
    # the PDF glues footnote numbers to the words ("entrance8"), prints the
    # reading JRE prompt inside the block, and follows the passage with the
    # vocabulary table and the key-facts box: none of it is read out
    ls["script"] = printed_text()
    return data


def audio():
    """The recording the page plays, next to the lesson pages."""
    src = os.path.join(HERE, "l12_listening.mp3")
    d = os.path.join(OUT, "l12")
    if os.path.exists(src) and os.path.isdir(d):
        dst = os.path.join(d, "l12_listening.mp3")
        if not os.path.exists(dst) or os.path.getsize(dst) != os.path.getsize(src):
            shutil.copy(src, dst)
            print("l12listen: recording in place (%d bytes)" % os.path.getsize(src))


LABEL = "Explanation Book \u00b7 pp240-242, 253-254"


def label():
    """The text is printed on pp240-242 and its questions on pp253-254; say so."""
    p = os.path.join(OUT, "l12", "listening.html")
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
    print("l12listen: %d label(s) set to %s" % (n, LABEL))


def tts():
    """Build l12_listening.mp3 from the cleaned printed text, with the one voice."""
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
                    "-b:a", "32k", os.path.join(HERE, "l12_listening.mp3")], check=True)
    with wave.open("/tmp/_l9.wav", "rb") as r:
        secs = r.getnframes() / float(r.getframerate())
    os.remove("/tmp/_l9.wav")
    words = len(scr.split())
    print("l12listen: %d words, %d paragraphs, %.1fs (%.2f words/s)"
          % (words, len(paras), secs, words / secs))


if __name__ == "__main__":
    import sys
    if "--tts" in sys.argv:
        tts()
    audio()
    label()
