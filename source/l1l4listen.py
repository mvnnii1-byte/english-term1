# -*- coding: utf-8 -*-
"""Lesson 1 and lesson 4 listening: the book's title and the page the text is
printed on.

Lesson 1: the text is printed in the Exam Questions Book on printed page 3
(pdf p5); the Explanation Book names it on printed page 6 as
"Listening text: The Impossible Standard". The page carried no title at all.
Lesson 4: the text on the page comes from the Exam Questions Book, printed
page 21 (pdf p23, "Lesson 4 · Living Under Pressure"), not from the
Explanation Book page 84 the page was labelled with.
"""
import os, re

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")

L1_TITLE = "Listening text: The Impossible Standard"
L1_SRC = "Exam Questions Book · p2-3"
L4_SRC = "Exam Questions Book · pp21-23"

HDR = re.compile(r'(<div class="block-h"><span class="ins" dir="ltr">)([^<]*)(</span>'
                 r'<span class="ins">)([^<]*)(</span></div>)')

def insert_header(path, title, src):
    """A page whose listening block has no header line at all: put the book's
    title and the printed page above the player."""
    if not os.path.exists(path):
        return "missing"
    s = open(path, encoding="utf-8").read()
    if 'class="block-h"' in s[:s.find('class="player"')] if 'class="player"' in s else False:
        return patch(path, title, src)
    head = ('<div class="block-h"><span class="ins" dir="ltr">%s</span>'
            '<span class="ins">%s</span></div>' % (title, src))
    s = s.replace('<div class="player">', head + '\n <div class="player">', 1)
    open(path, "w", encoding="utf-8").write(s)
    return "%r | %r (inserted)" % (title, src)


def patch(path, title=None, src=None):
    if not os.path.exists(path):
        return "missing"
    s = open(path, encoding="utf-8").read()
    i = s.find('class="player"')
    if i < 0:
        return "no player"
    m = None
    for m in HDR.finditer(s, 0, i):
        pass
    if not m:
        one = re.compile(r'(<div class="block-h"><span class="ins" dir="ltr">)([^<]*)(</span></div>)')
        last = None
        for last in one.finditer(s, 0, i):
            pass
        if last and src:
            s = s[:last.start()] + last.group(1) + last.group(2) + last.group(3) + \
                '<span class="ins">%s</span></div>' % src + s[last.end():]
            open(path, "w", encoding="utf-8").write(s)
            return "%r (page cite added)" % src
        return "no header"
    new_title = title if title is not None else m.group(2)
    new_src = src if src is not None else m.group(4)
    s = s[:m.start()] + m.group(1) + new_title + m.group(3) + new_src + m.group(5) + s[m.end():]
    open(path, "w", encoding="utf-8").write(s)
    return "%r | %r" % (new_title, new_src)

print("l1 listening:", insert_header(os.path.join(OUT, "l1", "listening.html"), L1_TITLE, L1_SRC))
print("l4 listening:", patch(os.path.join(OUT, "l4", "listening.html"), None, L4_SRC))
