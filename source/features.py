# -*- coding: utf-8 -*-
"""Wave 1 progress layer: today / mistakes / quiz pages, app.js on every page, links from home.
Runs after counters.py. Content of questions and explanations is never touched."""
import glob, os, re, shutil
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")
import subprocess
subprocess.run(["python3", os.path.join(HERE, "qbank.py")], check=True)
shutil.copy(os.path.join(HERE, "app.js"), os.path.join(OUT, "app.js"))

home = open(os.path.join(OUT, "index.html"), encoding="utf-8").read()
HEAD = home[:home.index("<body>")]
HEAD = re.sub(r"<title>.*?</title>", "<title>{t}</title>", HEAD, flags=re.S)

def page(name, title, page_id, body):
    h = HEAD.replace("{t}", title) + '<body data-page="%s">' % page_id + body
    h += '<script src="app.js"></script></body></html>'
    open(os.path.join(OUT, name), "w", encoding="utf-8").write(h)

NAV = '<div class="lab"><a href="index.html">→ الرئيسية</a></div>'
page("today.html", "النهارده — Sparkles English", "today", f"""<div class="wrap dwrap">{NAV}
 <div class="dhead"><h1>النهارده</h1><div class="dsub">درس واحد، كلمات تراجعها، وآخر حاجة وقفت عندها</div></div>
 <div class="kcard" id="streakcard"></div>
 <div class="kcard" id="lesson"></div>
 <div class="kcard" id="words"></div>
 <div class="kcard" id="last"></div>
 <div class="kcard" id="qotd"></div>
 <div class="dnote">الأرقام محفوظة على جهازك بس. لو مسحت بيانات المتصفح هتبدأ من الأول.</div>
</div>""")
page("mistakes.html", "الغلطات — Sparkles English", "mistakes", f"""<div class="wrap dwrap">{NAV}
 <div class="dhead"><h1>الغلطات</h1><div class="dsub">كل سؤال غلطت فيه، بدرسه ونوعه · وإعادة بعد يوم ثم 3 أيام ثم أسبوع</div></div>
 <div id="redo"></div><div id="redomsg" class="ins"></div>
 <div class="lab" style="margin:18px 0 8px">كل الغلطات</div>
 <div id="list"></div>
</div>""")
page("quiz.html", "اختبرني — Sparkles English", "quiz", f"""<div class="wrap dwrap">{NAV}
 <div class="dhead"><h1>اختبرني</h1><div class="dsub">10 أسئلة عشوائية من اللي حليته · لو حليت أقل من 10 بتيجي من المنهج</div></div>
 <div id="score" class="lab"></div><div id="quiz"></div><div id="finishbox"></div>
</div>""")

# links card on home, once
hp = os.path.join(OUT, "index.html")
s = home
if 'href="today.html"' not in s:
    card = ('<div class="kcard"><div class="kh"><div class="kt">أدوات المذاكرة</div>'
            '<div class="kp"><span class="num" data-streak>0</span> يوم ستريك</div></div>'
            '<div class="srow"><a class="btn" href="today.html">النهارده</a></div>'
            '<div class="srow"><a class="btn ghost" href="mistakes.html">الغلطات</a></div>'
            '<div class="srow"><a class="btn ghost" href="quiz.html">اختبرني</a></div></div>')
    s = s.replace('<div class="kcard"><div class="kh"><div class="kt">إجمالي اللي حلّيته</div>', card + '<div class="kcard"><div class="kh"><div class="kt">إجمالي اللي حلّيته</div>', 1)
s = s.replace("<body>", '<body data-page="home">', 1)
open(hp, "w", encoding="utf-8").write(s)

# app.js on every content page
n = 0
for f in glob.glob(OUT + "/**/*.html", recursive=True):
    rel = os.path.relpath(f, OUT)
    if rel in ("today.html", "mistakes.html", "quiz.html"):
        continue
    t = open(f, encoding="utf-8").read()
    if "app.js" in t:
        continue
    src = "app.js" if os.sep not in rel else "../app.js"
    t = t.replace("</body>", '<script src="%s"></script></body>' % src, 1)
    open(f, "w", encoding="utf-8").write(t); n += 1
# study links in every three-dot menu
m = 0
for fp in glob.glob(OUT + "/**/*.html", recursive=True):
    t = open(fp, encoding="utf-8").read()
    if 'class="mfoot"' not in t or "today.html" in t:
        continue
    pre = "../" if os.sep in os.path.relpath(fp, OUT) else ""
    extra = ('<div class="mfoot"><a href="%stoday.html">النهارده</a><a href="%smistakes.html">الغلطات</a>'
             '<a href="%squiz.html">اختبرني</a></div>' % (pre, pre, pre))
    t = re.sub(r'(<div class="mfoot">.*?</div>)', lambda mo: mo.group(1) + extra, t, count=1, flags=re.S)
    open(fp, "w", encoding="utf-8").write(t); m += 1
print("features: menu links on", m, "pages")
print("features: app.js added to", n, "pages")
