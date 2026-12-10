# -*- coding: utf-8 -*-
"""Clean an extracted listening text before it is printed or read out.

The Explanation Book's listening text comes out of the PDF with three kinds of
debris: a repeated section heading, the footnote numbers the book glues to the
words ("activities20", "self-esteem. 11 12"), and the reading section's JRE
prompt that was printed in the middle of the passage. None of it is part of the
text a student listens to, so it is removed here, once, for every lesson.
"""
import re

HEAD = re.compile(r"^\s*(?:\d+(?:\.\d+)*\.?\s*)?Listening(?: and reading)? text:[^\n]*\n+", re.I)
JRE = re.compile(r"JRE QUESTION\s+.*?E According to the text\.\.\.\s*", re.S | re.I)
GLUED = re.compile(r"(?<=[A-Za-z])\d+(?=[\s,.;:)]|$)")
AFTER_STOP = re.compile(r"(?<=\.)\s+\d{1,2}(?:\s+\d{1,2})*(?=\s+[A-Z])")
BRACKET = re.compile(r"\s*\(\d{1,2}\)")
SPACES = re.compile(r"[ \t]{2,}")


ARABIC = re.compile(r"[\u0600-\u06FF]")
STOP_HEAD = re.compile(r"^(THINK IN ENGLISH|Key facts for the exam)", re.I)
# the book's vocabulary table follows the passage: its Arabic column arrives as
# bare RTL embedding marks, and the THINK IN ENGLISH / key-facts boxes follow it
RTL = re.compile(r"[\u202a-\u202e]")
STOP_ANY = re.compile(r"(THINK IN ENGLISH|Key facts for the exam)", re.I)


def _cut_boxes(scr):
    """Stop where the passage stops: at the vocabulary table's RTL marks, the
    THINK IN ENGLISH box or the key-facts box, even mid-paragraph."""
    cut = len(scr)
    for rx in (RTL, STOP_ANY, ARABIC):
        m = rx.search(scr)
        if m and m.start() < cut:
            cut = m.start()
    t = scr[:cut]
    # the vocabulary table opens with "1 research report", "2 preserving": a
    # number and a word or two that are not part of the passage
    t = re.sub(r"\s*\d{1,2}(?:\s+[A-Za-z][A-Za-z'\u2019-]*){1,3}\s*$", "", t)
    return t


def passage(scr):
    """The listening text only: everything the book prints as the passage.

    What follows the passage in the extracted block is the book's vocabulary
    table (Arabic columns), its THINK IN ENGLISH box and its key-facts box.
    None of it is read out, so the text stops where the passage stops."""
    scr = _cut_boxes(scr or "")
    paras = [p.strip() for p in re.split(r"\n\s*\n", scr) if p.strip()]
    out = []
    for p in paras:
        if ARABIC.search(p) or STOP_HEAD.match(p):
            break
        if re.fullmatch(r"Listening text", p, re.I):
            continue
        out.append(p)
    return "\n\n".join(out)


def clean(scr):
    if not scr:
        return scr
    scr = HEAD.sub("", scr)
    scr = JRE.sub("", scr)
    scr = GLUED.sub("", scr)
    scr = AFTER_STOP.sub("", scr)
    scr = BRACKET.sub("", scr)
    scr = SPACES.sub(" ", scr)
    scr = re.sub(r"\n{3,}", "\n\n", scr).strip()
    return passage(scr)
