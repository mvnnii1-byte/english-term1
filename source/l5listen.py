# -*- coding: utf-8 -*-
"""Lesson 5 listening: the book's own section, questions and model answers.

The Explanation Book prints the listening part of 2.1 on printed pages 124-125
(questions 2.1.8 to 2.1.24) and its model answers on printed page 128. The
lesson data carried the listening text but no questions, so the site had no
listening section for this lesson. Everything below is the book's wording, with
the answers exactly as the book's own model-answer page prints them.
"""
import os, re, shutil

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")

PAGE_Q = "124"
PAGE_C = "125"
PAGE_D = "125"
PAGE_D2 = "126"
PAGE_A = "128"

A_HEAD = "A. Choose the correct answer"
B_HEAD = "B. Listen again and fill in the blanks"
C_HEAD = "C. Listen again and answer the following questions"
D_HEAD = "D. True (T), False (F) or Not Given (NG). Justify your answer"

FILL = ("Research consistently shows that taking regular breaks from screens can improve mood, "
        "(1) ......... , and sleep quality. Outdoor activities and creative hobbies offer advantages "
        "that screens cannot (2) ......... . Studies show that even short periods in nature can "
        "(3) ......... feelings of stress. Experts recommend the 20-20-20 rule: every 20 minutes, "
        "look at something (4) ......... feet away for at least 20 seconds. Finally, young people who "
        "set clear boundaries, such as avoiding phones before bed, feel more in (5) ......... of their habits.")


def mcq(i, head, wording, opts, ans, page=PAGE_Q):
    return {"id": "2.1.%d" % i, "section": head, "category": "listening", "page": page,
            "wording": wording,
            "options": [{"letter": l, "text": t} for l, t in opts],
            "answer": ans, "answer_page": PAGE_A}


def opn(i, head, wording, ans, page=PAGE_Q):
    return {"id": "2.1.%d" % i, "section": head, "category": "listening", "page": page,
            "wording": wording, "answer": ans, "answer_page": PAGE_A}


QUESTIONS = [
    mcq(8, A_HEAD, "What is the speaker's main purpose in this text?",
        [("a", "To prove that screens are completely harmful and should be banned."),
         ("b", "To describe the problems of screen time and suggest ways to find a healthy balance."),
         ("c", "To advertise the benefits of video gaming for teenagers."),
         ("d", "To explain how social media platforms like TikTok work.")],
        "b. To describe the problems of screen time and suggest ways to find a healthy balance."),
    mcq(9, A_HEAD, "According to the speaker, the most important message about screen use is",
        [("a", "screens are essential, so we should not worry about them."),
         ("b", "the goal is to eliminate screen time completely."),
         ("c", "balance between screen use and offline activities is crucial."),
         ("d", "only social media is harmful, while gaming is always beneficial.")],
        "c. balance between screen use and offline activities is crucial."),

    opn(10, B_HEAD, "Blank (1). Research consistently shows that taking regular breaks from screens "
                    "can improve mood, (1) ......... , and sleep quality.", "concentration"),
    opn(11, B_HEAD, "Blank (2). Outdoor activities and creative hobbies offer advantages that screens "
                    "cannot (2) ......... .", "replicate"),
    opn(12, B_HEAD, "Blank (3). Studies show that even short periods in nature can (3) ......... "
                    "feelings of stress.", "reduce"),
    opn(13, B_HEAD, "Blank (4). Experts recommend the 20-20-20 rule: every 20 minutes, look at something "
                    "(4) ......... feet away for at least 20 seconds.", "twenty"),
    opn(14, B_HEAD, "Blank (5). Finally, young people who set clear boundaries, such as avoiding phones "
                    "before bed, feel more in (5) ......... of their habits.", "control"),

    opn(15, C_HEAD, "Identify According to the audio, how long do teenagers spend on screens each day, "
                    "not including school time?", "An average of seven hours a day.", page=PAGE_C),
    opn(16, C_HEAD, "Analyze What does the audio say about the effect of social media on self-esteem? "
                    "Use evidence from the audio.",
        "It can harm self-esteem. Platforms such as Instagram and TikTok show carefully chosen images, so "
        "young users compare themselves negatively with others, and heavy use is linked to anxiety, "
        "loneliness and depression.", page=PAGE_C),
    opn(17, C_HEAD, "Analyze What positive effects of gaming does the audio mention? What are the risks?",
        "Gaming can develop problem-solving skills, hand-eye coordination and teamwork. The risks are "
        "addiction, and interference with sleep, schoolwork and real-world relationships. The WHO "
        "recognised gaming disorder in 2019.", page=PAGE_C),
    opn(18, C_HEAD, "Identify What is the audio's key message about screen time and balance?",
        "Screens are not entirely harmful because they are part of modern life, but balance matters.",
        page=PAGE_C),
    opn(19, C_HEAD, "Explain Explain the 20-20-20 rule in your own words.",
        "Every 20 minutes of screen use, look at something about 20 feet away for at least 20 seconds "
        "to rest your eyes.", page=PAGE_C),
    opn(20, C_HEAD, "How can gaming be both a useful activity and a harmful one? Give evidence from the audio.",
        "Claim: gaming is useful in moderation and harmful when addictive. Reason: it builds skills but "
        "can take over life. Evidence: it develops problem-solving and teamwork, but it can interfere with "
        "sleep and schoolwork, and the WHO recognised gaming disorder in 2019.", page=PAGE_C),

    mcq(21, D_HEAD, "Teenagers spend an average of seven hours on screens, including school screen time.",
        [("T", "T"), ("F", "F"), ("NG", "NG")],
        "F. The seven-hour figure does not include school screen time.", page=PAGE_D),
    mcq(22, D_HEAD, "Heavy social media use is linked to increased anxiety and loneliness.",
        [("T", "T"), ("F", "F"), ("NG", "NG")],
        "T. The audio says studies link heavy use to anxiety and loneliness.", page=PAGE_D),
    mcq(23, D_HEAD, "The WHO recognized gaming disorder as a mental health condition in 2019.",
        [("T", "T"), ("F", "F"), ("NG", "NG")],
        "T. The audio states this directly.", page=PAGE_D),
    mcq(24, D_HEAD, "Taking regular breaks from screens can improve mood and sleep quality.",
        [("T", "T"), ("F", "F"), ("NG", "NG")],
        "T. Research consistently shows this.", page=PAGE_D),
    mcq(25, D_HEAD, "All forms of screen time are equally harmful to mental health.",
        [("T", "T"), ("F", "F"), ("NG", "NG")],
        "F. The audio says screens are not entirely harmful and that balance matters.", page=PAGE_D2),
]


def add(data):
    """Give lesson 5 the listening questions the book prints, once."""
    have = {q.get("id") for q in data.get("questions") or []}
    if "2.1.8" in have:
        return data
    data.setdefault("questions", [])
    data["questions"].extend(QUESTIONS)
    ls = data.setdefault("listening", {})
    ls.setdefault("title", "Listening: Screen Time and Young People (research report)")
    ls.setdefault("page", PAGE_Q)
    # the PDF glues footnote numbers to the words ("self-esteem. 11 12") and
    # repeats the section heading as the first line: neither is read out
    import listen_clean
    ls["script"] = listen_clean.clean(ls.get("script") or "")
    return data


def audio():
    """The recording the page plays, next to the lesson pages."""
    src = os.path.join(HERE, "l5_listening.mp3")
    d = os.path.join(OUT, "l5")
    if os.path.exists(src) and os.path.isdir(d):
        dst = os.path.join(d, "l5_listening.mp3")
        if not os.path.exists(dst) or os.path.getsize(dst) != os.path.getsize(src):
            shutil.copy(src, dst)
            print("l5listen: recording in place (%d bytes)" % os.path.getsize(src))


LABEL = "Explanation Book \u00b7 pp115, 124-126"


def label():
    """The listening questions are printed on pp124-125; say so."""
    p = os.path.join(OUT, "l5", "listening.html")
    if not os.path.exists(p):
        return
    h = open(p, encoding="utf-8").read()
    new, n = re.subn(r'(<span class="ins">)Explanation Book \u00b7 p[0-9-]+(</span>\s*</div>\s*<div class="player">)',
                     lambda m: m.group(1) + LABEL + m.group(2), h, count=1, flags=re.S)
    if n:
        open(p, "w", encoding="utf-8").write(new)
    print("l5listen: %d label(s) set to %s" % (n, LABEL))


if __name__ == "__main__":
    audio()
    label()
