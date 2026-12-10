# -*- coding: utf-8 -*-
"""Repairs the Arabic that pdftotext broke in the book's own glosses.

The ligature lam-alef (لا) comes out of the extraction as "ال", so the book's
footnotes print "نالحظ" for "نلاحظ", "عالمة صح" for "علامة صح", "إعالنات" for
"إعلانات". Every case below was read in its sentence on the built page before
it was put in this list; nothing is guessed and no other Arabic is touched.
"""
import glob, os

HERE = os.path.dirname(os.path.abspath(__file__))

# phrase first, then the single words; the longer form wins
FIX = [
    ("نفّس ر", "نفسّر"),          # interpret
    ("فوًر ا", "فورًا"),          # immediately
    ("ال نهائي", "لا نهائي"),      # infinite scroll
    ("نالحظ", "نلاحظ"),           # observe
    ("إعالنات", "إعلانات"),        # advertisements
    ("إعالمية", "إعلامية"),        # media literacy
    ("استهالك واٍع", "استهلاك واعٍ"),  # mindful consumption
    ("استهالك", "استهلاك"),
    ("العالمة", "العلامة"),        # brand-building
    ("عالمة", "علامة"),           # tick / branded / unbranded
    ("تفاٍن", "تفانٍ"),           # devotion
    # --- item 13: a diacritic that moved one letter in the extraction.
    # Each pair was checked against the glyph position of the mark on its own
    # book page (the mark is drawn over the letter it belongs to).
    ("ومن المسّلم به", "ومن المسلّم به"),   # p258
    ("بحًتا", "بحتًا"),             # p258
    ("تحٍّد", "تحدٍّ"),             # p9, p59
    ("تفّوت", "تفوّت"),            # p290
    ("تكّش", "تكشّ"),              # p123, p209 (تكشّف)
    ("تماماً", "تمامًا"),           # p5, p12
    ("جنًبا", "جنبًا"),            # p33
    ("حّول", "حوّل"),              # p5, p12
    ("قّيم", "قيّم"),              # p8, p63
    ("مشّفر", "مشفّر"),            # p177, p178
    ("مقدًما", "مقدمًا"),          # p290, p292
    ("مقّيد", "مقيّد"),            # p209, p211
    ("ملّونة", "ملوّنة"),          # p209
    ("يرّمم", "يرمّم"),            # p193, p196
    ("يرّوج", "يروّج"),            # p62, p209
    ("يقّدر", "يقدّر"),            # p177, p179
    ("يمّيز", "يميّز"),            # p209, p211
    ("ُكشف", "كُشف"),              # p34, p209
    ("ُمرّكب", "مُركّب"),           # p358
    ("ُنشر", "نُشر"),              # p4, p9
    ("ُمتعَّر ف", "مُتعرَّف"),   # p258 (مُتعرَّف عليه, recognized)
]

# a word whose Arabic gloss was cut short in the extraction
GLOSS = [('academic performance</td><td class="mg" dir="rtl">الأداء<',
          'academic performance</td><td class="mg" dir="rtl">الأداء الأكاديمي<')]


def run(out):
    n = 0
    for f in sorted(glob.glob(os.path.join(out, "**", "*.html"), recursive=True)):
        h = open(f, encoding="utf-8").read()
        o = h
        for a, b in FIX + GLOSS:
            if a in h:
                n += h.count(a)
                h = h.replace(a, b)
        if h != o:
            open(f, "w", encoding="utf-8").write(h)
    print("arfix", n, "Arabic repairs")


if __name__ == "__main__":
    run(os.path.join(HERE, "out"))
