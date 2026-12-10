# -*- coding: utf-8 -*-
"""Every page with a word-audio button must actually load the script that plays
it. Three vocabulary pages (l1, l2, l15) and words.html were served without
app.js, so their buttons did nothing: 395 of them on l2 alone. This runs last,
after every page has been rewritten, and puts both shared scripts back with a
content hash.
"""
import glob, hashlib, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")

H_APP = hashlib.md5(open(os.path.join(HERE, "app.js"), "rb").read()).hexdigest()[:10]
H_UI = hashlib.md5(open(os.path.join(HERE, "ui.js"), "rb").read()).hexdigest()[:10]

APP_RE = re.compile(r'<script src="(?:\.\./)?app\.js(?:\?v=[0-9a-f]+)?"></script>')
UI_RE = re.compile(r'<script src="/english-term1/v3/ui\.js(?:\?v=[0-9a-f]+)?"></script>')

fixed = 0
for f in glob.glob(os.path.join(OUT, "**", "*.html"), recursive=True):
    s = open(f, encoding="utf-8").read()
    if "</body>" not in s:
        continue
    if 'class="spk"' not in s:
        # not an audio page: only keep a stale app.js hash from being served
        new = APP_RE.sub(lambda m: m.group(0), s)
        if APP_RE.search(s) and H_APP not in s:
            s2 = re.sub(r'app\.js\?v=[0-9a-f]+', 'app.js?v=' + H_APP, s)
            if s2 != s:
                open(f, "w", encoding="utf-8").write(s2)
                fixed += 1
        continue
    depth = os.path.relpath(f, OUT).count(os.sep)
    app_tag = '<script src="%sapp.js?v=%s"></script>' % ("../" * depth, H_APP)
    ui_tag = '<script src="/english-term1/v3/ui.js?v=%s"></script>' % H_UI
    orig = s
    s = APP_RE.sub(app_tag, s) if APP_RE.search(s) else s.replace("</body>", app_tag + "</body>", 1)
    s = UI_RE.sub(ui_tag, s) if UI_RE.search(s) else s.replace("</body>", ui_tag + "</body>", 1)
    if s != orig:
        open(f, "w", encoding="utf-8").write(s)
        fixed += 1
print("audiofix: audio scripts on %d pages" % fixed)
