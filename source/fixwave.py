# -*- coding: utf-8 -*-
"""Three fixes from the second review.

1. A5-7-3: the answer printed under the two-part question belonged to another
   item. The book's answer key (printed page 260) answers both parts; that text
   is used here.
2. lesson1.html: an orphan page nothing links to, with dead links of its own.
3. The Arabic on exam pages used its own font declaration; it now uses the same
   stack and isolation as the rest of the site.
"""
import glob, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")

A573 = ("1. What shows the project combines innovation and collective action: the students "
        "design (innovate) a low-cost solar device themselves, and then work with volunteers "
        "(collective action) to install similar devices throughout their community. "
        "2. Evidence needed to evaluate success: data such as the number of devices installed, "
        "how many households now use them, measurable energy savings, or feedback from the "
        "community on the device\u2019s usefulness.")

page = os.path.join(OUT, "exam", "unit5-assessments.html")
s = open(page, encoding="utf-8").read()
m = re.search(r'<article[^>]*id="qA5-7-3".*?</article>', s, re.S)
if m:
    art = m.group(1) if False else m.group(0)
    new = re.sub(r'(<div class="bar"[^>]*>\s*<span[^>]*>)(?:<b>)?.*?(?:</b>)?(</span>)',
                 lambda mm: mm.group(1) + A573 + mm.group(2), art, count=1, flags=re.S)
    if new != art:
        s = s.replace(art, new, 1)
        print("fixwave: A5-7-3 answer replaced with the book's answer key text")
else:
    print("fixwave: A5-7-3 not found")
open(page, "w", encoding="utf-8").write(s)

# 2. the orphan page
orphan = os.path.join(OUT, "lesson1.html")
if os.path.exists(orphan):
    os.remove(orphan)
    print("fixwave: removed the orphan lesson1.html")

# 3. one Arabic font across the site
CSS = ('<style id="arfont">.arv,.ar,.ar2,.armean,.noar,.fng,.fnh-ar{'
       'font-family:var(--ar,"IBM Plex Sans Arabic",system-ui,sans-serif);'
       'unicode-bidi:isolate}</style>')
n = 0
for f in glob.glob(os.path.join(OUT, "exam", "*.html")):
    t = open(f, encoding="utf-8").read()
    if 'id="arfont"' in t:
        continue
    t = t.replace("</head>", CSS + "</head>", 1)
    open(f, "w", encoding="utf-8").write(t)
    n += 1
print("fixwave: Arabic font unified on", n, "exam pages")
