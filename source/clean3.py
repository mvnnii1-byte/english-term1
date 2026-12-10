# -*- coding: utf-8 -*-
"""Review 3 leftovers: book debris inside question text and reading passages.

  * story: five stems end with the next section's instruction ("Write the name of
    the speaker.") and five carry the JRE answer frame ("Answer with JRE: Justify
    ... Reasoning ... Evidence ..."), both of which belong to other sections;
  * the story answer button said "Show the book answer" for answers that are ours;
  * l2 and l13 reading passages start with the book's own numbering
    ("2. Reading: ...", "2. Reading text: ...");
  * l17 reading passage has three JRE question boxes merged into the running text;
  * l5 reading passage kept the book's footnote numbers ("self-esteem 10 . 11 12");
  * l1/vocab V1.11 option c ends with the OCR smear "Fae";
  * story/ch1 has two words the extractor joined ("littleknown", "greyblue").
"""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")


def rd(p):
    return open(p, encoding="utf-8").read()


def wr(p, s):
    open(p, "w", encoding="utf-8").write(s)


def story():
    n = 0
    for f in sorted(os.listdir(os.path.join(OUT, "story"))):
        p = os.path.join(OUT, "story", f)
        s = rd(p)
        s2 = s.replace(" Write the name of the speaker.", "")
        s2 = re.sub(r"\s*Answer with JRE: Justify \(your opinion\), Reasoning \(why\), Evidence \(from the chapter\)\.", "", s2)
        s2 = s2.replace("Show the book answer", "Show our answer")
        s2 = s2.replace("littleknown", "little-known").replace("greyblue", "grey-blue")
        if s2 != s:
            wr(p, s2)
            n += 1
    print("clean3: story pages cleaned", n)


def reading_leads():
    n = 0
    for name in ("l2", "l13"):
        p = os.path.join(OUT, name, "reading.html")
        s = rd(p)
        m = re.search(r'(<p>)(\d+\.\s*Reading(?:\s*text)?:\s*)([^<]*)', s)
        if m:
            s = s[:m.start()] + m.group(1) + s[m.end():]
            wr(p, s)
            n += 1
            print("clean3: %s lead title removed" % name)
    print("clean3: reading leads cleaned", n)


def l17_jre():
    p = os.path.join(OUT, "l17", "reading.html")
    s = rd(p)
    pat = re.compile(r"\s*JRE QUESTION .*?E According to the text\.\.\.", re.S)
    s2, k = pat.subn("", s)
    if k:
        wr(p, s2)
    print("clean3: l17 inline JRE boxes removed", k)


def l5_footnotes():
    p = os.path.join(OUT, "l5", "reading.html")
    s = rd(p)
    s2 = re.sub(r"(\w)\s+\d{1,2}\s*\.\s*(?=\s)", r"\1. ", s)
    s2 = re.sub(r"\.\s+\d{1,2}\s+\d{1,2}\s+", ". ", s2)
    s2 = re.sub(r"(\w)\s+\d{1,2}\s+\d{1,2}\s+(?=[A-Z])", r"\1. ", s2)
    if s2 != s:
        wr(p, s2)
    print("clean3: l5 footnote numbers removed", s != s2)


def v111():
    p = os.path.join(OUT, "l1", "vocab.html")
    s = rd(p)
    s2 = s.replace("before choosing one. Fae", "before choosing one.")
    s2 = s2.replace("before choosing one. Fae</span>", "before choosing one.</span>")
    if s2 != s:
        wr(p, s2)
    print("clean3: V1.11 smear removed", s != s2)


if __name__ == "__main__":
    story()
    reading_leads()
    l17_jre()
    l5_footnotes()
    v111()
