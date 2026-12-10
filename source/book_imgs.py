# -*- coding: utf-8 -*-
"""The explanation book's own pictures, placed where the book puts them."""
import glob, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
OUT = os.path.join(HERE, "out")

# f: file in out/img, w: natural width (never upscaled), page: where it goes,
# after: marker to insert after, cap: one-line credit
IMGS = [
    dict(f='u1p07.jpg', w=327, page='unit1.html', cls='class="dhead"', cap='كتاب الشرح · ص1 · Unit 1 opening'),
    dict(f='u1p33.jpg', w=1000, page='l2/index.html', cls='class="lhead"', cap='كتاب الشرح · ص30 · Lesson 1.2 opener'),
    dict(f='u1p34.jpg', w=324, page='l2/reading.html', text='Reading: Exploring Modern Lifestyles', cap='What it means to be part of modern life'),
    dict(f='u1p36.jpg', w=358, page='l2/skills.html', text='Speaking model', cap='Lesson 1.2 dialogue'),
    dict(f='u1p61.jpg', w=1000, page='l3/index.html', cls='class="lhead"', cap='كتاب الشرح · ص57 · Lesson 1.3 opener'),
    dict(f='u1p62.jpg', w=348, page='l3/reading.html', text='Reading: Shared Responsibility', cap='Section B: who is responsible for the way we live'),
    dict(f='u1p64.jpg', w=327, page='l3/vocab.html', text='A · A. Key vocabulary', cap='Lesson 1.3 vocabulary'),
    dict(f='u1p83.jpg', w=1000, page='l4/index.html', cls='class="lhead"', cap='كتاب الشرح · ص78 · Lesson 1.4 opener'),
    dict(f='u1p84.jpg', w=324, page='l4/reading.html', text='Listening text: Under Pressure', cap='What it means to live under pressure'),
    dict(f='u1p86.jpg', w=327, page='l4/skills.html', text='Speaking model', cap='Lesson 1.4 speaking model: Nour and Counselor Mona'),
    dict(f='u2p113.jpg', w=1000, page='unit2.html', cls='class="dhead"', cap='كتاب الشرح · ص105 · Unit 2 opening'),
    dict(f='u2p114.jpg', w=1000, page='l5/index.html', cls='class="lhead"', cap='كتاب الشرح · ص106 · Lesson 2.1 opener'),
    dict(f='u2p115.jpg', w=324, page='l5/reading.html', text='Reading: Screen Time and Young People', cap=''),
    dict(f='u2p121.jpg', w=327, page='l5/reading.html', text='Reading: Screen Time and Young People', cap=''),
    dict(f='u2p130.jpg', w=1000, page='l6/index.html', cls='class="lhead"', cap='كتاب الشرح · ص121 · Lesson 2.2 opener'),
    dict(f='u2p131.jpg', w=324, page='l6/reading.html', text='Reading: Creative Arts as Leisure Activities', cap=''),
    dict(f='u2p138.jpg', w=327, page='l6/reading.html', text='Reading: Creative Arts as Leisure Activities', cap=''),
    dict(f='u2p148.jpg', w=1000, page='l7/index.html', cls='class="lhead"', cap='كتاب الشرح · ص138 · Lesson 2.3 opener'),
    dict(f='u2p149.jpg', w=324, page='l7/reading.html', text='Reading: Moving More: Why Sport Matters for Young People', cap=''),
    dict(f='u2p156.jpg', w=327, page='l7/reading.html', text='Reading: Moving More: Why Sport Matters for Young People', cap=''),
    dict(f='u2p164.jpg', w=1000, page='l8/index.html', cls='class="lhead"', cap='كتاب الشرح · ص153 · Lesson 2.4 opener'),
    dict(f='u2p165.jpg', w=324, page='l8/reading.html', text='Reading: Not Exactly a Relaxing Day', cap=''),
    dict(f='u3p189.jpg', w=1000, page='unit3.html', cls='class="dhead"', cap='كتاب الشرح · ص176 · Unit 3 opening'),
    dict(f='u3p190.jpg', w=1000, page='l9/index.html', cls='class="lhead"', cap='كتاب الشرح · ص177 · Lesson 3.1 opener'),
    dict(f='u3p191.jpg', w=324, page='l9/reading.html', text='2. Reading and listening text: Sites of Memory', cap=''),
    dict(f='u3p208.jpg', w=1000, page='l10/index.html', cls='class="lhead"', cap='كتاب الشرح · ص193 · Lesson 3.2 opener'),
    dict(f='u3p209.jpg', w=324, page='l10/reading.html', text='2. Reading text: A Journey Through Time', cap=''),
    dict(f='u3p225.jpg', w=1000, page='l11/index.html', cls='class="lhead"', cap='كتاب الشرح · ص209 · Lesson 3.3 opener'),
    dict(f='u3p226.jpg', w=324, page='l11/reading.html', text='2. Reading text: The Viral Past', cap=''),
    dict(f='u3p240.jpg', w=1000, page='l12/index.html', cls='class="lhead"', cap='كتاب الشرح · ص223 · Lesson 3.4 opener'),
    dict(f='u3p241.jpg', w=324, page='l12/reading.html', text='2. Listening text: How Social Media Is Bringing Egyptian Discoveries to the World', cap=''),
    dict(f='u4p259.jpg', w=1000, page='unit4.html', cls='class="dhead"', cap='كتاب الشرح · ص240 · Unit 4 opening'),
    dict(f='u4p260.jpg', w=1000, page='l13/index.html', cls='class="lhead"', cap='كتاب الشرح · ص241 · Lesson 4.1 opener'),
    dict(f='u4p261.jpg', w=324, page='l13/reading.html', text='2. Reading text: The Causes of Food Waste in Egyptian Homes', cap=''),
    dict(f='u4p278.jpg', w=1000, page='l14/index.html', cls='class="lhead"', cap='كتاب الشرح · ص258 · Lesson 4.2 opener'),
    dict(f='u4p279.jpg', w=324, page='l14/reading.html', text='2. Reading text: More Than a Logo: How Brands Shape What We Buy', cap=''),
    dict(f='u4p296.jpg', w=1000, page='l15/index.html', cls='class="lhead"', cap='كتاب الشرح · ص275 · Lesson 4.3 opener'),
    dict(f='u4p297.jpg', w=324, page='l15/reading.html', text='2. Listening and reading text: Digital Consumption', cap=''),
    dict(f='u4p312.jpg', w=1000, page='l16/index.html', cls='class="lhead"', cap='كتاب الشرح · ص290 · Lesson 4.4 opener'),
    dict(f='u4p313.jpg', w=324, page='l16/reading.html', text='2. Reading text: The Psychology of the Sale', cap=''),
    dict(f='u5p335.jpg', w=1000, page='unit5.html', cls='class="dhead"', cap='كتاب الشرح · ص311 · Unit 5 opening'),
    dict(f='u5p336.jpg', w=1000, page='l17/index.html', cls='class="lhead"', cap='كتاب الشرح · ص312 · Lesson 5.1 opener'),
    dict(f='u5p337.jpg', w=324, page='l17/reading.html', text='2. Reading text: The Climate Crisis', cap=''),
    dict(f='u5p353.jpg', w=1000, page='l18/index.html', cls='class="lhead"', cap='كتاب الشرح · ص328 · Lesson 5.2 opener'),
    dict(f='u5p355.jpg', w=324, page='l18/reading.html', text='2. Listening and reading text: Renewable Energy: Powering a Sustainable Future', cap=''),
    dict(f='u5p370.jpg', w=1000, page='l19/index.html', cls='class="lhead"', cap='كتاب الشرح · ص344 · Lesson 5.3 opener'),
    dict(f='u5p385.jpg', w=1000, page='l20/index.html', cls='class="lhead"', cap='كتاب الشرح · ص358 · Lesson 5.4 opener'),
    dict(f='u5p386.jpg', w=324, page='l20/reading.html', text='2. Listening and reading text: Young Egyptians Taking Action for Our Planet', cap=''),
]


def _div_end(h, i):
    pos, depth = i, 0
    rx = re.compile(r"<(/?)div\b")
    while True:
        m = rx.search(h, pos)
        if not m:
            return -1
        if m.group(1):
            depth -= 1
            if depth == 0:
                return m.start()
        else:
            depth += 1
        pos = m.end()


def fig_html(f, w, cap, prefix="../"):
    return ('<figure class="fig figb">'
            '<img src="%simg/%s" alt="" loading="lazy" style="max-width:%dpx;margin:0 auto">'
            '%s</figure>' % (prefix, f, w, ('<figcaption>%s</figcaption>' % cap) if cap else ''))


def run(out):
    n = 0
    for it in IMGS:
        fp = os.path.join(out, it["page"])
        if not os.path.exists(fp):
            continue
        h = open(fp, encoding="utf-8").read()
        if it["f"] in h:
            continue
        if it.get("cls"):
            i = h.find("<div " + it["cls"])
            if i < 0:
                continue
            j = _div_end(h, i)
            if j < 0:
                continue
            k = j + 6
        else:
            i = h.find(it["text"])
            if i < 0:
                continue
            k = h.find("</div>", i) + 6
        prefix = "../" if "/" in it["page"] else ""
        h = h[:k] + fig_html(it["f"], it["w"], it["cap"], prefix) + h[k:]
        open(fp, "w", encoding="utf-8").write(h)
        n += 1
    return n


if __name__ == "__main__":
    print("book images", run(OUT))
