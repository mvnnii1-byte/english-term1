# -*- coding: utf-8 -*-
import glob, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build3 as B3
import build4 as B4
import build5 as B5
import story as ST
import qfix
import unit2 as U2

OUT = os.path.join(HERE, "out")
FILES = {2: "/downloads/unit1-lesson2-ca9f982c.json",
         3: "/downloads/unit1-lesson3-3f2cee0a.json",
         4: "/downloads/unit1-lesson4-65d868e8.json"}
OPTS = {2: "/downloads/unit1-lesson2-46cc9819.json",
        3: "/downloads/unit1-lesson3-e5956fc8.json",
        4: "/downloads/unit1-lesson4-a029f8f5.json"}

# ---- lesson 1 (new vocab page)
old = B3.FR["vocab"]; cut = old.index('<div class="qgroup"')
STORY1 = ST.load(ST.CH1)
B3.DATA["words"] = 175 + len(STORY1["words"])
B3.FR["vocab"] = B5.build_vocab("/downloads/unit1-lesson1-0549b998.json", old[cut:])
B3.FR["listening"] = B3.FR["listening"].replace("1:30", "3:30")
og = B3.FR["grammar"]; gcut = og.index('<div class="qgroup"')
B3.FR["grammar"] = B5.build_grammar("/downloads/unit1-lesson1-0549b998.json", og[gcut:])
L1_TOT = dict(B3.TOT)
open(os.path.join(OUT, "l1", "index.html"), "w").write(B3.build_lesson())
for i, (sid, nm, en, desc) in enumerate(B3.SECTIONS, 1):
    open(os.path.join(OUT, "l1", sid + ".html"), "w").write(B3.build_section(sid, nm, en, desc, i))

# ---- lessons 2-4
DUR = {4: "1:53"}   # l2 and l3 print no listening part in the book
LES = {1: ("Social Media and Self-Image", sum(L1_TOT.values()), [s[0] for s in B3.SECTIONS])}
for n, f in FILES.items():
    vhead = B5.build_vocab(f, "") if n in (2, 3, 4) else None
    DATA = json.load(open(f))
    if n == 3:                      # the book's own section 8, verb patterns
        import l3gram
        DATA = l3gram.add(DATA)
    if n in (2, 3):     # the book prints no listening part in these two lessons
        DATA.pop("listening", None)
        DATA["questions"] = [q for q in DATA.get("questions", [])
                             if "listen" not in ((q.get("group") or "") + (q.get("section") or "")).lower()]
    DATA, nmerged = qfix.merge_into(DATA, OPTS.get(n))
    print("merge l%d %d" % (n, nmerged))
    au = ("l%d_listening.mp3" % n) if n in DUR else None
    T, tot, secs = B4.build_lesson(n, DATA, audio=au, dur=DUR.get(n), vocab_head=vhead)
    LES[n] = (DATA["lesson"]["title"], tot, secs)

# ---- unit page with all four live
B3.LESSONS = [("الدرس 1 · Social Media and Self-Image", "Social Media and Self-Image", True),
              ("الدرس 2 · Exploring Modern Lifestyles", "Exploring Modern Lifestyles", True),
              ("الدرس 3 · Shared Responsibility", "Shared Responsibility", True),
              ("الدرس 4 · Living Under Pressure", "Living Under Pressure", True)]
qmap, qtsum = {}, {}
for n, f in [(1, "/downloads/unit1-lesson1-0549b998.json")] + list(FILES.items()):
    for q in json.load(open(f))["questions"]:
        k = "l%d:%s" % (n, q["category"])
        qmap[q["id"]] = k
        qtsum[k] = qtsum.get(k, 0) + 1
open(os.path.join(OUT, "unit1.html"), "w", encoding="utf-8").write(
    U2.unit_page(1, LES, "l%d/", B3.topbar('index.html', 'Unit 1', './', None, 'lessons'),
                 qmap, qtsum, "", None, "Living Well in a Complex World"))
print("all built")

import fixes
fixes.run(OUT)



# ---- listening: transcript hidden behind a button
GATE = """<button class="btn-step tgl" type="button" id="lgtoggle" aria-expanded="false">أظهر النص المسموع</button>"""
GATE_JS = """<script>
(function(){var b=document.getElementById('lgtoggle'),p=document.getElementById('lscript');if(!b||!p)return;
function open(){p.classList.remove('hide');b.textContent='اخفي النص المسموع';b.setAttribute('aria-expanded','true');}
function close(){p.classList.add('hide');b.textContent='أظهر النص المسموع';b.setAttribute('aria-expanded','false');}
b.addEventListener('click',function(){p.classList.contains('hide')?open():close();});
document.addEventListener('click',function(e){if(e.target.closest('.opt')||e.target.closest('.sdone')||e.target.closest('[data-self]'))open();},true);
})();
</script>"""
for n in (1, 2, 3, 4):
    fp = os.path.join(OUT, "l%d" % n, "listening.html")
    if not os.path.exists(fp):      # a lesson the book prints without a listening part
        continue
    h = open(fp).read()
    marker = '<div class="passage" dir="ltr" style="text-align:left">'
    if marker in h and "lgtoggle" not in h:
        h = h.replace(marker, GATE + marker.replace('class="passage"', 'class="passage hide" id="lscript"'), 1)
        h = h.replace("</body>", GATE_JS + "</body>", 1)
        open(fp, "w").write(h)
        print("gated l%d" % n)

import mount_images
print("images", mount_images.run(OUT))

import figs
figs.run(OUT, force=bool(os.environ.get("FIGS_REBUILD")))

print("story", ST.run(OUT))

import book_imgs
print("book_imgs", book_imgs.run(OUT))

print("qfix", qfix.run(OUT, {
    "l1": ("/downloads/unit1-lesson1-0549b998.json", "/downloads/unit1-lesson1-572cff01.json"),
    "l2": ("/downloads/unit1-lesson2-ca9f982c.json", "/downloads/unit1-lesson2-46cc9819.json"),
    "l3": ("/downloads/unit1-lesson3-3f2cee0a.json", "/downloads/unit1-lesson3-e5956fc8.json"),
    "l4": ("/downloads/unit1-lesson4-65d868e8.json", "/downloads/unit1-lesson4-a029f8f5.json")}))

# words_stamp: the review counter must equal the cards actually on the page
vp = os.path.join(OUT, "l1", "vocab.html")
if os.path.exists(vp):
    nwords = open(vp, encoding="utf-8").read().count('class="vw"')
    for fp in glob.glob(os.path.join(OUT, "l1", "*.html")):
        h = open(fp, encoding="utf-8").read()
        h2 = re.sub(r'"words": \d+', '"words": %d' % nwords, h)
        if h2 != h:
            open(fp, "w", encoding="utf-8").write(h2)
    print("words_stamp", nwords)
