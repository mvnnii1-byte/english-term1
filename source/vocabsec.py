# -*- coding: utf-8 -*-
"""The two vocabulary sections the nav promised but the pages never had.

l4/vocab.html lists "Expressions and idioms 24" but has no tv6 section: the
book prints that table on Explanation Book p93, so it is built from there,
English and Arabic exactly as printed.

l1/vocab.html lists "Chapter words · Chapter 1" pointing at #tsx, but the story
block never landed on the page. It is built from the chapter-1 words file the
story pages already use, with the same markup as the other lessons' #tsx.
"""
import hashlib, html as H, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")
E = lambda s: H.escape(str(s), quote=False)

def key(t):
    return hashlib.sha1(t.strip().encode("utf-8")).hexdigest()[:10]

def spk(word):
    k = key(word)
    if not os.path.exists(os.path.join(OUT, "audio", k + ".mp3")):
        return ""
    return ('<button class="spk" type="button" data-au="%s" aria-label="Hear the word">&#9654;</button>' % k)

# the book's extraction splits the lam-alef ligature and misplaces the tanween
def fixar(s):
    s = s.replace("\u0627\u0623\u0644", "\u0627\u0644\u0623")
    s = s.replace("\u0627\u0625\u0644", "\u0627\u0644\u0625")
    s = s.replace("\u0627\u0622\u0644", "\u0627\u0644\u0622")
    s = re.sub("[\u064b\u064c\u064d]\u0627", lambda m: m.group(0), s)
    s = re.sub("([\u064b])([^\s])", r"\2\1", s)
    return s.strip()

L4 = [("at least", "على الأقل"), ("even after", "حتى بعد"), ("in contrast", "على النقيض"),
      ("moderate to high levels", "مستويات متوسطة إلى عالية"),
      ("primary sources of stress", "المصادر الأساسية للتوتر"),
      ("a significant gap in access", "فجوة كبيرة في الوصول"),
      ("under pressure", "تحت الضغط"), ("stressed out", "مضغوط بشدة"),
      ("on edge", "متوتر"), ("at the end of one's tether", "وصل إلى آخر طاقته"),
      ("a weight off one's shoulders", "زال عنه حمل ثقيل"),
      ("burn out", "يحترق نفسيًا من الإرهاق"),
      ("a shoulder to cry on", "من يواسيك وتبكي عنده"),
      ("keep calm and carry on", "حافظ على هدوئك وواصل"),
      ("in the same boat", "في نفس الموقف"),
      ("get something off your chest", "يبوح بما في صدره"),
      ("bottle up your feelings", "يكبت مشاعره"),
      ("lose sleep over", "يفقد نومه بسبب"),
      ("a vicious circle", "حلقة مفرغة"),
      ("take it one day at a time", "خذها يومًا بيوم"),
      ("look on the bright side", "انظر إلى الجانب المشرق"),
      ("bounce back", "يتعافى بسرعة"),
      ("rise to the challenge", "يرتقي لمستوى التحدي"),
      ("a blessing in disguise", "نعمة في ثوب نقمة")]

def row(word, ar):
    return ('<div class="vw" data-w="%s">   <div class="vtop"><span class="w">%s</span>%s'
            '<span class="known">Known</span></div>   '
            '<div class="armean"><span class="arv">%s</span><span class="src">From the book</span></div>'
            '          </div>' % (H.escape(word, True), E(word), spk(word), E(ar)))

# ---- l4: Expressions and idioms
p = os.path.join(OUT, "l4", "vocab.html")
s = open(p, encoding="utf-8").read()
if 'id="tv6"' not in s:
    blk = ('<div class="tb" id="tv6"><div class="block-h">'
           '<span class="ins">24 words · Explanation Book · p93</span>'
           '<span class="ins" dir="ltr">Expressions and idioms</span></div>'
           '<div class="vlist">%s</div></div>' % "".join(row(w, a) for w, a in L4))
    i = s.find('<div class="tb" id="tv7"')
    if i < 0:
        print("vocabsec: tv7 anchor missing on l4")
    else:
        s = s[:i] + blk + s[i:]
        open(p, "w", encoding="utf-8").write(s)
        print("vocabsec: built l4 tv6 with 24 printed expressions")

# ---- l1: Words from the Chapter 1
p = os.path.join(OUT, "l1", "vocab.html")
s = open(p, encoding="utf-8").read()
if 'id="tsx"' not in s:
    d = json.load(open("/downloads/story-chapter1-words-d778c7d4.json"))
    rows = []
    for word, v in d["words"].items():
        der = [x for x in (v.get("derivatives") or []) if x]
        derh = ('<div class="wder"><span class="wl">عائلة الكلمة</span> %s</div>'
                % E(" · ".join(der))) if der else ""
        ex = ('<p class=wex>%s</p>' % E(v["example"])) if v.get("example") else ""
        rows.append('<div class="stli"><div class="stx"><b>%s<span class="war">%s</span></b>'
                    '<p>%s</p>%s%s</div></div>'
                    % (E(word), E(v.get("arabic") or ""), E(v.get("definition") or ""), ex, derh))
    blk = ('<div class="tb" id="tsx"><div class="block-h">'
           '<span class="ins">Story book · Chapter 1</span>'
           '<span class="ins" dir="ltr">Words from the Chapter</span></div>'
           '<div class="ins" style="margin-bottom:10px">الزيادة · العربي والمثال وعائلة الكلمة من عندنا · '
           'التعريف زي ما هو في الكتاب</div>%s</div>' % "".join(rows))
    i = s.find('<div class="qgroup"')
    if i < 0:
        i = s.find('<div class="nextbar">')
    if i < 0:
        print("vocabsec: no anchor found on l1")
    else:
        s = s[:i] + blk + s[i:]
        open(p, "w", encoding="utf-8").write(s)
        print("vocabsec: built l1 #tsx with", len(rows), "chapter words")
