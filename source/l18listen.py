# -*- coding: utf-8 -*-
"""Lesson 18 listening: the book's own section, questions and model answers.

The Explanation Book prints the listening and reading text of 5.2 on printed
pages 354-355 ("Renewable Energy: Powering a Sustainable Future", a podcast
interview) and its listening questions 5.2.5 to 5.2.20 on printed pages 366-367,
with the model answers on printed pages 368-369. The lesson data carried the text but no
questions, so the site had no listening section for this lesson. Everything
below is the book's wording, with the answers exactly as its model-answer pages
print them.
"""
import os, re, shutil

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")

PAGE_TXT = "354-355"
PAGE_Q = "366"
PAGE_Q2 = "367"
PAGE_A = "368-369"

A_HEAD = "Powering a Sustainable Future"
B_HEAD = "Listen again: identify the FOUR true statements"
C_HEAD = "Listen again and answer"
D_HEAD = "Complete the Green Energy podcast summary"


def mcq(i, head, wording, opts, ans, page=PAGE_Q):
    return {"id": "5.2.%d" % i, "section": head, "category": "listening", "page": page,
            "wording": wording,
            "options": [{"letter": l, "text": t} for l, t in opts],
            "answer": ans, "answer_page": PAGE_A}


def opn(i, head, wording, ans, page=PAGE_Q):
    return {"id": "5.2.%d" % i, "section": head, "category": "listening", "page": page,
            "wording": wording, "answer": ans, "answer_page": PAGE_A}


STATEMENTS = ("1. Renewable energy is now cheaper than fossil fuels in many countries. "
              "2. All governments have committed to 100% renewable energy by 2050. "
              "3. Wind and solar together provide a significant share of global electricity. "
              "4. The transition will create no new jobs. "
              "5. Developing nations are leapfrogging fossil fuels. "
              "6. Battery technology remains a major obstacle. "
              "7. Green hydrogen is a promising solution for heavy industry. "
              "8. Public investment alone is enough.")

QUESTIONS = [
    mcq(5, A_HEAD, "Which renewable energy source is currently the fastest growing worldwide?",
        [("a", "Hydroelectric"), ("b", "Wind"), ("c", "Solar"), ("d", "Geothermal")],
        "c. Solar"),
    mcq(6, A_HEAD, "The cost of solar panels has fallen by approximately how much in the last decade?",
        [("a", "30%"), ("b", "50%"), ("c", "70%"), ("d", "90%")],
        "d. 90%"),
    mcq(7, A_HEAD, "The podcast focuses mainly on ......",
        [("a", "the barriers to adoption"), ("b", "the success stories and potential"),
         ("c", "government policy failures"), ("d", "the environmental impact of turbines")],
        "b. the success stories and potential"),
    mcq(8, A_HEAD, "Dr. Hussain stated that battery storage technology has become important because it ......",
        [("a", "reduces the cost of wind turbines"), ("b", "solves the problem of intermittency"),
         ("c", "creates jobs in manufacturing"), ("d", "reduces carbon emissions directly")],
        "b. solves the problem of intermittency"),

    opn(10, B_HEAD, "Identify the FOUR true statements. " + STATEMENTS,
        "True: 1, 3, 5, 7."),

    opn(11, C_HEAD, "Why is Dr. Hussain optimistic about the energy transition despite current challenges?",
        "Because costs are falling, batteries are solving intermittency, and the move to renewables is now an "
        "economic choice too.", page=PAGE_Q2),
    opn(12, C_HEAD, "What specific example does she give of a country that has successfully transitioned to high "
                    "levels of renewable energy?",
        "Denmark generates over sixty percent of its electricity from wind.", page=PAGE_Q2),
    opn(13, C_HEAD, "What will the next part of the podcast discuss?",
        "The policy frameworks that make the transition possible.", page=PAGE_Q2),

    opn(14, D_HEAD, "Blank (1) the global ......... energy transition", "renewable", page=PAGE_Q2),
    opn(15, D_HEAD, "Blank (2) the move away from ......... fuels", "fossil", page=PAGE_Q2),
    opn(16, D_HEAD, "Blank (3) no longer just an environmental choice but an ......... one", "economic",
        page=PAGE_Q2),
    opn(17, D_HEAD, "Blank (4) the biggest challenge remains the ......... of renewable energy", "intermittency",
        page=PAGE_Q2),
    opn(18, D_HEAD, "Blank (5) advances in ......... storage", "battery", page=PAGE_Q2),
    opn(19, D_HEAD, "Blank (6) the right ......... from governments and businesses", "investment", page=PAGE_Q2),
    opn(20, D_HEAD, "Blank (7) a fully renewable energy grid is ......... within our lifetime", "achievable",
        page=PAGE_Q2),
]


TXT = os.path.join(HERE, "l18_listening_text.txt")


def printed_text():
    """The passage exactly as printed on pages 354-355.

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
    if "5.2.5" in have:
        return data
    data.setdefault("questions", [])
    data["questions"].extend(QUESTIONS)
    ls = data.setdefault("listening", {})
    if not ls.get("title"):
        ls["title"] = "Listening: Powering a Sustainable Future"
    if not ls.get("page"):
        ls["page"] = PAGE_TXT
    # the PDF glues footnote numbers to the words ("entrance8"), prints the
    # reading JRE prompt inside the block, and follows the passage with the
    # vocabulary table and the key-facts box: none of it is read out
    ls["script"] = printed_text()
    return data


def audio():
    """The recording the page plays, next to the lesson pages."""
    src = os.path.join(HERE, "l18_listening.mp3")
    d = os.path.join(OUT, "l18")
    if os.path.exists(src) and os.path.isdir(d):
        dst = os.path.join(d, "l18_listening.mp3")
        if not os.path.exists(dst) or os.path.getsize(dst) != os.path.getsize(src):
            shutil.copy(src, dst)
            print("l18listen: recording in place (%d bytes)" % os.path.getsize(src))


LABEL = "Explanation Book \u00b7 pp354-355, 366-367"


def label():
    """The text is printed on pp354-355 and its questions on pp366-367; say so."""
    p = os.path.join(OUT, "l18", "listening.html")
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
    print("l18listen: %d label(s) set to %s" % (n, LABEL))


def tts():
    """Build l18_listening.mp3 from the cleaned printed text, with the one voice."""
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
                    "-b:a", "32k", os.path.join(HERE, "l18_listening.mp3")], check=True)
    with wave.open("/tmp/_l9.wav", "rb") as r:
        secs = r.getnframes() / float(r.getframerate())
    os.remove("/tmp/_l9.wav")
    words = len(scr.split())
    print("l18listen: %d words, %d paragraphs, %.1fs (%.2f words/s)"
          % (words, len(paras), secs, words / secs))


if __name__ == "__main__":
    import sys
    if "--tts" in sys.argv:
        tts()
    audio()
    label()
