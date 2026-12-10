# -*- coding: utf-8 -*-
"""Lesson 15 listening: the book's own section, questions and model answers.

The Explanation Book prints the listening and reading text of 4.3 on printed
pages 296-298 ("Digital Consumption") and its listening questions 4.3.6 to
4.3.27 on printed pages 307-309, with the model answers on printed page 310. The lesson data carried the text but no
questions, so the site had no listening section for this lesson. Everything
below is the book's wording, with the answers exactly as its model-answer pages
print them.
"""
import os, re, shutil

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")

PAGE_TXT = "296-298"
PAGE_Q = "307"
PAGE_Q2 = "308"
PAGE_Q3 = "309"
PAGE_A = "310"

A_HEAD = "A. Choose the correct answer"
B_HEAD = "B. Listen again and complete the sentences"
C_HEAD = "C. Listen again and answer"
D_HEAD = "D. True (T), False (F) or Not Given (NG). Justify your answer"


def mcq(i, head, wording, opts, ans, page=PAGE_Q):
    return {"id": "4.3.%d" % i, "section": head, "category": "listening", "page": page,
            "wording": wording,
            "options": [{"letter": l, "text": t} for l, t in opts],
            "answer": ans, "answer_page": PAGE_A}


def opn(i, head, wording, ans, page=PAGE_Q):
    return {"id": "4.3.%d" % i, "section": head, "category": "listening", "page": page,
            "wording": wording, "answer": ans, "answer_page": PAGE_A}


QUESTIONS = [
    mcq(6, A_HEAD, "According to the recording, what happens to the data apps collect about you?",
        [("a", "It is deleted after 24 hours."), ("b", "It is sold to advertising companies."),
         ("c", "It is shared with other users."), ("d", "It is kept private.")],
        "b. It is sold to advertising companies."),
    mcq(7, A_HEAD, "What two features does the speaker mention as being designed to keep users online?",
        [("a", "Notifications and alerts"), ("b", "Infinite scroll and autoplay"),
         ("c", "Videos and images"), ("d", "Messages and comments")],
        "b. Infinite scroll and autoplay"),
    mcq(8, A_HEAD, "What does research say about the effect of notifications?",
        [("a", "They help students focus better."),
         ("b", "They only affect concentration if you read them."),
         ("c", "They make it harder to concentrate even if not opened."),
         ("d", "They have no effect on concentration.")],
        "c. They make it harder to concentrate even if not opened."),
    mcq(9, A_HEAD, "What is the speaker's main message about apps and social media?",
        [("a", "They should be banned for teenagers."),
         ("b", "They are completely harmful and should be avoided."),
         ("c", "They have benefits but users should understand how they work."),
         ("d", "They are the most important part of modern life.")],
        "c. They have benefits but users should understand how they work."),

    opn(12, B_HEAD, "Every minute you spend ......... , the app is collecting data about you.",
        "scrolling", page=PAGE_Q2),
    opn(13, B_HEAD, "Features like infinite scroll and ......... were not created by accident.",
        "autoplay", page=PAGE_Q2),
    opn(14, B_HEAD, "By the age of ......... , the average teenager has spent more time on social media than in "
                    "school.", "17", page=PAGE_Q2),
    opn(15, B_HEAD, "Simply receiving a ......... , even if you do not open it, can make it harder to focus.",
        "notification", page=PAGE_Q2),
    opn(16, B_HEAD, "Students who keep their phones ......... while studying perform less well.",
        "nearby", page=PAGE_Q2),
    opn(17, B_HEAD, "The first step to being in control of your digital habits is knowing that your ......... "
                    "has value.", "attention", page=PAGE_Q2),

    opn(18, C_HEAD, "Explain If you are not paying for the product, you are the product. What does this mean?",
        "When an app is free, you pay with your time, attention and data, which are sold to advertisers, so "
        "you become what is being sold.", page=PAGE_Q2),
    opn(19, C_HEAD, "Explain What two features does the article say apps use to keep users engaged?",
        "Infinite scroll and autoplay.", page=PAGE_Q2),
    opn(20, C_HEAD, "Explain What does research show about the effect of notifications?",
        "Even an unopened notification makes it harder to focus, because the brain waits for the reward of "
        "checking.", page=PAGE_Q2),
    opn(21, C_HEAD, "Evaluate Do you think understanding how social media platforms work is enough to help people "
                    "control their digital habits? Why or why not?",
        "Open answer. It is the first step, but it also needs self-discipline and habits such as keeping phones "
        "away while studying.", page=PAGE_Q2),
    opn(22, C_HEAD, "Evaluate The speaker says that your attention has a value. Do you agree that users should "
                    "take more responsibility for protecting their attention online? Justify using ideas from the "
                    "audio.",
        "Open answer. Agree: companies profit from our attention, so we must set limits.", page=PAGE_Q2),

    mcq(23, D_HEAD, "Social media apps sell user data to advertising companies.",
        [("T", "T"), ("F", "F"), ("NG", "NG")],
        "T. The data is sold to companies who want to show advertisements.", page=PAGE_Q2),
    mcq(24, D_HEAD, "Infinite scroll was created by mistake by app designers.",
        [("T", "T"), ("F", "F"), ("NG", "NG")],
        "F. It was not created by accident; it was built to keep users online.", page=PAGE_Q2),
    mcq(25, D_HEAD, "By age 17, the average teenager has spent more time on social media than in school.",
        [("T", "T"), ("F", "F"), ("NG", "NG")],
        "T. Stated in paragraph 2.", page=PAGE_Q3),
    mcq(26, D_HEAD, "Notifications only affect concentration if you open and read them.",
        [("T", "T"), ("F", "F"), ("NG", "NG")],
        "F. Even if you do not open it, a notification can make it harder to focus.", page=PAGE_Q3),
    mcq(27, D_HEAD, "The article says that social media apps should be banned for teenagers.",
        [("T", "T"), ("F", "F"), ("NG", "NG")],
        "F. It says apps are not completely bad.", page=PAGE_Q3),
]


TXT = os.path.join(HERE, "l15_listening_text.txt")


def printed_text():
    """The passage exactly as printed on pages 296-298.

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
    if "4.3.6" in have:
        return data
    data.setdefault("questions", [])
    data["questions"].extend(QUESTIONS)
    ls = data.setdefault("listening", {})
    if not ls.get("title"):
        ls["title"] = "Listening: The Tricks Behind Digital Consumption"
    if not ls.get("page"):
        ls["page"] = PAGE_TXT
    # the PDF glues footnote numbers to the words ("entrance8"), prints the
    # reading JRE prompt inside the block, and follows the passage with the
    # vocabulary table and the key-facts box: none of it is read out
    ls["script"] = printed_text()
    return data


def audio():
    """The recording the page plays, next to the lesson pages."""
    src = os.path.join(HERE, "l15_listening.mp3")
    d = os.path.join(OUT, "l15")
    if os.path.exists(src) and os.path.isdir(d):
        dst = os.path.join(d, "l15_listening.mp3")
        if not os.path.exists(dst) or os.path.getsize(dst) != os.path.getsize(src):
            shutil.copy(src, dst)
            print("l15listen: recording in place (%d bytes)" % os.path.getsize(src))


LABEL = "Explanation Book \u00b7 pp296-298, 307-309"


def label():
    """The text is printed on pp296-298 and its questions on pp307-309; say so."""
    p = os.path.join(OUT, "l15", "listening.html")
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
    print("l15listen: %d label(s) set to %s" % (n, LABEL))


def tts():
    """Build l15_listening.mp3 from the cleaned printed text, with the one voice."""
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
                    "-b:a", "32k", os.path.join(HERE, "l15_listening.mp3")], check=True)
    with wave.open("/tmp/_l9.wav", "rb") as r:
        secs = r.getnframes() / float(r.getframerate())
    os.remove("/tmp/_l9.wav")
    words = len(scr.split())
    print("l15listen: %d words, %d paragraphs, %.1fs (%.2f words/s)"
          % (words, len(paras), secs, words / secs))


if __name__ == "__main__":
    import sys
    if "--tts" in sys.argv:
        tts()
    audio()
    label()
