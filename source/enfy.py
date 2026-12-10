# -*- coding: utf-8 -*-
"""English UI pass: every interface string on every built page becomes English.
Study material stays Arabic: vocab translations (.arv .war .mg .ar, meaning/why), the
book's own printed Arabic rule paragraphs (.bp)."""
import re, glob, os, json
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
AR = re.compile(r"[\u0600-\u06FF]")

PROT = [
    r'<span class="(?:arv|war|ar)"[^>]*>.*?</span>',
    r'<td class="mg"[^>]*>.*?</td>',
    r'<div class="(?:meaning|why)">.*?</div>',
    r'<p class="bp">.*?</p>',
    r'<span class="fng"[^>]*>.*?</span>',
    r'<(td|th)[^>]*>[^<A-Za-z]*[\u0600-\u06FF][^<A-Za-z]*</(?:td|th)>',
    r'<script[^>]*json[^>]*>.*?</script>',
]
PROT_RE = re.compile("|".join("(?:%s)" % p for p in PROT), re.S)


def pl(n, one, many):
    return "%s %s" % (n, one if str(n) == "1" else many)

# (regex, replacement | callable) applied in order
RULES = []
def R(p, r): RULES.append((re.compile(p, re.S), r))

NUM = r'(<span class="num">\d+</span>|\d+)'
def cnt(word_one, word_many):
    return lambda m: pl(m.group(1), word_one, word_many)

# counted nouns first
R(r'(\d+) (?:سؤالين|سؤال|أسئلة)', cnt('question', 'questions'))
R(r'(\d+) (?:كلمة|كلمات)', cnt('word', 'words'))
R(r'(\d+) (?:صف|صفوف)', cnt('row', 'rows'))
R(r'(\d+) (?:قاعدة|قواعد)(?: في هذا الدرس)?', lambda m: pl(m.group(1), 'rule in this lesson', 'rules in this lesson'))
R(r'(\d+) (?:درس|دروس)', cnt('lesson', 'lessons'))
R(r'(\d+) (?:قسم|أقسام)', cnt('section', 'sections'))
R(r'(\d+) (?:يوم|أيام)', cnt('day', 'days'))
R(r'(\d+) (?:فصل|فصول)', cnt('chapter', 'chapters'))
# structure
R(r'الوحدة (\d+) · الدرس (\d+)', r'Unit \1 · Lesson \2')
R(r'الوحدة (\d+) · القصة · الفصل (\d+)', r'Unit \1 · Story · Chapter \2')
R(r'القصة · الفصل (\d+) — ', r'Story · Chapter \1 — ')
R(r'الوحدة (\d+) · القصة', r'Unit \1 · Story')
R(r'الوحدة (\d+) · تمارين جرامر', r'Unit \1 · Grammar practice')
R(r'الوحدة (\d+) · القسم', r'Unit \1 · Section')
R(r'تمارين جرامر الوحدة (\d+)', r'Unit \1 grammar practice')
R(r'الوحدة (\d+)', r'Unit \1')
R(r'الدرس (\d+) · ', r'Lesson \1 · ')
R(r'الدرس (\d+) — ', r'Lesson \1 — ')
R(r'(سكيلز|جرامر|فوكاب|ريدينج|ليسننج) — الدرس (\d+)', lambda m: {'سكيلز':'Skills','جرامر':'Grammar','فوكاب':'Vocabulary','ريدينج':'Reading','ليسننج':'Listening'}[m.group(1)] + ' — Lesson ' + m.group(2))
R(r'الدرس (\d+)', r'Lesson \1')
R(r'القسم (<span class="num">\d+</span>) من (<span class="num">\d+</span>)', r'Section \1 of \2')
R(r'الإجابة من قسم (.*?)\.</div>', r'Answer from section \1.</div>')
R(r'الإجابة من قسم (.*?)\.', r'Answer from section \1.')
R(r'&lt;span dir="ltr"&gt;(.*?)&lt;/span&gt;', r'\1')
R(r'فاضل (<span class="num" data-rem>\d+</span>) سؤال في الدرس', r'\1 questions left in this lesson')
R(r'الفصل (<span class="num">\d+</span>)', r'Chapter \1')
R(r'>→</a>', '>←</a>')
R(r'ص(\d+)', r'p\1')
R(r'كتاب القصة · ص', 'Story book · p')
R(r'كتاب القصة', 'Story book')
R(r'</span> من <span', '</span> of <span')
R(r'كتاب القصة · الفصل (\d+)', r'Story book · Chapter \1')
R(r'كتاب القصة · ص', r'Story book · p')
R(r'مطبوعة في آخر الوحدة', 'Printed at the end of the unit')
# plain strings (longest first)
D = {
 'من الكتاب':'From the book','خطوة':'Steps','عرفتها':'Known','اسمع الكلمة':'Hear the word','اسمع الجملة':'Hear the sentence',
 'زيادة · خيارات من عندنا':'Extra · options added by us','زيادة':'Extra','خيارات من عندنا':'options added by us',
 'الإجابة من كتاب الإجابات.':'Answer from the Answer Book.','إجابة من كتاب الإجابات':'Answer from the Answer Book',
 'شوف إجابة الكتاب':'Show the book answer','قيّم نفسك':'Rate yourself','أجبتها صح':'I got it right','أجبتها غلط':'I got it wrong',
 'عائلة الكلمة':'Word family','إجابتك صح':'Your answer is right','إجابتك غلط':'Your answer is wrong',
 'سكيلز':'Skills','جرامر':'Grammar','فوكاب':'Vocabulary','ريدينج':'Reading','ليسننج':'Listening','القصة':'Story',
 'النهارده':'Today','اختبرني':'Quiz me','الغلطات':'Mistakes','رجوع':'Back','القائمة':'Menu','إغلاق':'Close',
 'أقسام الدرس':'Lesson sections','صفحة الدرس':'Lesson page','صفحة الوحدة':'Unit page','دروس الوحدة':'Unit lessons','اللوحة':'Dashboard',
 'خلصت القسم':'Finish section','ابدأ':'Start','ابدأ الدرس':'Start lesson','ابدأ من أول قسم ناقص':'Start from the first unfinished section',
 'فاضل':'left','سؤال في الدرس':'question in this lesson','افتح الفصل':'Open chapter','افتح الوحدة':'Open unit','افتح القصة':'Open the story','افتح الدرس':'Open lesson','افتح التمارين':'Open the exercises',
 'الكتاب مش كاتب ترجمة':'The book gives no translation','كلمات الدرس من الكتاب والترجمة بتاعتنا':'Lesson words from the book, with our translation',
 'دوس على الكلمة لما تحس إنك عرفتها، هتتشال من كلمات المراجعة':'Tap a word when you know it. It leaves the review words.',
 'النص زي ما هو في كتاب الشرح · أسئلة عليه':'The text as printed in the Explanation Book · questions on it',
 'الكتابة والكلام زي كتاب الشرح · الأسئلة بعد كل جزء':'Writing and speaking as in the Explanation Book · questions after each part',
 'من كتاب الشرح · وأسئلة كتاب الأسئلة بعد كل جزء':'From the Explanation Book · and Questions Book questions after each part',
 'الزيادة · العربي والمثال وعائلة الكلمة من عندنا · التعريف زي ما هو في الكتاب':'Extras · the Arabic, the example and the word family are ours · the definition is as printed in the book',
 'شخصيات · تايم لاين · كلمات · نص الفصل · أسئلة':'Characters · Timeline · Words · Chapter text · Questions',
 'شخصيات (مفيش جديد) · تايم لاين · كلمات · نص الفصل · أسئلة':'Characters (nothing new) · Timeline · Words · Chapter text · Questions',
 'خلصت الفصل':'Finish chapter','الفصل':'Chapter','القسم':'Section','هوامش النص':'Footnotes','أقسام':'sections',
 'النص المسموع · تسجيل كامل وأسئلته':'Listening text · full recording and its questions','▶ تشغيل التسجيل':'▶ Play the recording','أظهر النص المسموع':'Show the listening text',
 '→ الرئيسية':'← Home','الرئيسية':'Home','أربعة دروس':'four lessons','خمس وحدات':'five units','الوحدات الخمس':'The five units','التقدم':'Progress','لسه ما بدأتش':'Not started yet',
 'إجمالي اللي حلّيته':'Total answered','حلّيت':'Answered','كل الغلطات':'All mistakes',
 'مراجعة':'Review','الوحدات':'Units',
}
D.update({
 'راجع الدرس من الأول':'Review the lesson from the start','راجع الدرس':'Review lesson','كمّل الدرس':'Continue lesson','القسم خلصان':'Section done',
 '■ وقف':'■ Stop','الدرس خلصان ✓':'Lesson done ✓','الأقسام الخمسة اخلصت · دقة الإجابات':'All five sections done · Answer accuracy',
 'رجوع للوحدة':'Back to the unit','اخفي النص المسموع':'Hide the listening text','راجع':'Review','كمّل':'Continue',

 'تمارين جرامر الوحدة':'Unit grammar practice','الوحدة':'Unit','سؤال':'questions',
 'True or False, and Justify (علّل)':'True or False, and Justify','Read, then Answer (مقالي)':'Read, then Answer',
 'Essay Questions (مقالي) JRE':'JRE Essay Questions','تسجيل كامل':'Full recording',
 'Practice و Error Correction':'Practice and Error Correction','كلمات الشابتر':'Chapter words',
 'درس واحد، كلمات تراجعها، وآخر حاجة وقفت عندها':'One lesson, words to review, and where you stopped last',
 'الأرقام محفوظة على جهازك بس. لو مسحت بيانات المتصفح هتبدأ من الأول.':'Your numbers are saved on this device only. If you clear your browser data, you start over.',
 'بيتحول لصفحة الدرس…':'Redirecting to the lesson page…',
 'فصول الترم ده · خمس فصول · فصل لكل وحدة':'This term\'s chapters · five chapters · one chapter per unit',
 'فصول إضافية':'Extra chapters','فصول':'chapters',
 'مش في منهج الترم الأول — من نفس الكتاب، للمراجعة أو لو حبيت تقراها.':'Not in the Term 1 syllabus. From the same book, for review or if you want to read it.',
 'كل سؤال غلطت فيه، بدرسه ونوعه · وإعادة بعد يوم ثم 3 days ثم أسبوع':'Every question you got wrong, with its lesson and type · redo after 1 day, then 3 days, then a week',
})
R(r'(\d+) questions عشوائية من اللي حليته · لو حليت أقل من (\d+) بتيجي من المنهج', r"\1 questions you have not answered yet. Only those count toward your score.")
R(r'كل سؤال غلطت فيه، بدرسه ونوعه · وإعادة بعد يوم ثم (\d+) (?:days|أيام) ثم أسبوع', r'Every question you got wrong, with its lesson and type · redo after 1 day, then \1 days, then a week')
R(r'<div class="la">[^<]*</div>', '')
for k in sorted(D, key=len, reverse=True):
    R(re.escape(k), D[k])
R(r'كتاب الشرح', 'Explanation Book')
R(r'كتاب الأسئلة', 'Questions Book')
R(r'كتاب القصة', 'Story book')

def curly(s):
    out = []; opn = True
    for i, seg in enumerate(re.split(r'(<[^>]+>)', s)):
        if i % 2 or not seg:
            out.append(seg); continue
        def q(m):
            nonlocal opn
            r = '\u201c' if opn else '\u201d'; opn = not opn; return r
        out.append(re.sub(r'&quot;|"', q, seg))
    return ''.join(out)


def tx(s):
    s = re.sub(r'الإجابة من قسم (.*?)\.(?=</div>)', r'Answer from section \1.', s, flags=re.S)
    s = s.replace(' (علّل)', '').replace(' (مقالي)', '')
    toks = []
    def keep(m):
        toks.append(m.group(0)); return "\x00%d\x00" % (len(toks) - 1)
    s = PROT_RE.sub(keep, s)
    for rx, rep in RULES:
        s = rx.sub(rep, s)
    s = re.sub(r"\x00(\d+)\x00", lambda m: toks[int(m.group(1))], s)
    return s

EXTRA_CSS = ('<style id="enfy">'
 '.arv,.war,.mg,.ar,.meaning,.why,.bp.arp,.fng{unicode-bidi:isolate;font-family:var(--ar,"IBM Plex Sans Arabic",system-ui,sans-serif);letter-spacing:0}'
 '.arv,.war,.mg,.meaning,.why,.fng{direction:rtl}'
 'body,button,.btn,.btn-step,.kt,.kp,.ka,.nm,.lab,.dnote,.lrem,.shead h1,.shead .ssub,.ins,.ins.ar2,.vw .src,.vw .known,.ans .rule1,.noar,.lrow .t,.lrow .mid,.brow,.ke,.sh-h h3,.mfoot a,.lh,.lhead h1{font-family:var(--disp,"Space Grotesk",system-ui,sans-serif)}'
 '.ins[dir="ltr"]{font-family:var(--mono,"JetBrains Mono",monospace)}'
 '.arv,.war,.mg,.ar,.meaning,.why,.fng{font-family:var(--ar,"IBM Plex Sans Arabic",system-ui,sans-serif)}'
 '.ke,.lhead h1,.block-h .ins[dir="ltr"],.htitle,.htitle .en,.hsub{text-align:left}'
 '.ans .rule1,.noar{direction:ltr;text-align:left}'
 '.block-h{align-items:flex-start}'
 '.jrebox{border:1px solid var(--line);padding:10px 12px;margin:14px 0;max-width:72ch}.jrebox .jrel{font-family:var(--mono,"JetBrains Mono",monospace);font-size:10px;letter-spacing:.14em;text-transform:uppercase;color:var(--muted);margin-bottom:6px}.jrebox p.bp{margin:0}'
 '.ctxbox{border:1px solid var(--line);padding:10px 12px;margin:0 0 14px;font-size:14px;line-height:1.65;color:var(--muted);text-align:left;direction:ltr;max-width:72ch}.ctxbox b{color:var(--ink);font-weight:600}'
 '.ctxbox .cx2{margin-top:8px}.ctxbox summary{cursor:pointer;font-size:11.5px;color:var(--ink);text-transform:uppercase;letter-spacing:.1em}.ctxbox .cx2 div{margin-top:8px;border-top:1px solid var(--line);padding-top:8px}'
 '.lrow .t small{display:block;margin:5px 0 0}.lrow .t{line-height:1.45;max-width:72ch}.lrow .brow .ins{white-space:normal;line-height:1.5}'
 '@media (min-width:1024px){body[data-page="mistakes"] #list{grid-column:1/-1;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));column-gap:56px}'
 'body[data-page="mistakes"] #redo,body[data-page="mistakes"] #redomsg{grid-column:1/-1}'
 'body[data-page="mistakes"] #redo .q{max-width:none}body[data-page="mistakes"] #redo .opts{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px}'
 'body[data-page="today"] #qotdbox .opts,body[data-page="quiz"] .opts{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px}}'
 'body[data-page="today"] .dwrap{align-items:start}body[data-page="today"] #qotdbox{max-width:none;margin:0}'
 '</style>')

def run():
    n = 0
    for f in glob.glob(OUT + "/**/*.html", recursive=True):
        s = open(f, encoding="utf-8").read()
        t = tx(s)
        t = re.sub(r'(<p class="stem">.*?</p>|<span>[^<]*"[^<]*</span>|<div class="(?:bar|ins|meaning)"[^>]*>.*?</div>)', lambda m: curly(m.group(0)), t, flags=re.S)
        t = t.replace('<html lang="ar" dir="rtl">', '<html lang="en" dir="ltr">')
        if 'id="enfy"' not in t:
            t = t.replace("</head>", EXTRA_CSS + "</head>", 1)
        if t != s:
            open(f, "w", encoding="utf-8").write(t); n += 1
    print("enfy: rewrote", n, "pages")

def leftovers():
    import collections
    c = collections.Counter(); ex = {}
    for f in glob.glob(OUT + "/**/*.html", recursive=True) + [OUT + "/app.js"]:
        s = open(f, encoding="utf-8").read()
        s = PROT_RE.sub("", s) if f.endswith(".html") else s
        if f.endswith(".html"):
            for sc in re.findall(r"<script[^>]*>(.*?)</script>", s, re.S):
                for t in re.findall(r"'([^'\n]*)'|\"([^\"\n]*)\"", sc):
                    t = (t[0] or t[1]).strip()
                    if AR.search(t):
                        k = re.sub(r"\d+", "#", t); c[k] += 1; ex.setdefault(k, os.path.relpath(f, OUT) + " [js]")
        for m in re.findall(r">([^<>]*)<", s) + re.findall(r'(?:aria-label|title|placeholder|alt|content)="([^"]*)"', s):
            m = m.strip()
            if AR.search(m):
                k = re.sub(r"\d+", "#", m); c[k] += 1; ex.setdefault(k, os.path.relpath(f, OUT))
    return c, ex


def hyphen_fix():
    """Remove the space after a hyphen inside broken words: 'self- esteem' -> 'self-esteem'."""
    n = 0
    for f in glob.glob(os.path.join(OUT, "**", "*.html"), recursive=True):
        t = open(f, encoding="utf-8").read()
        t2 = re.sub(r'(?<=[A-Za-z])- (?=[A-Za-z])', '-', t)
        if t2 != t:
            open(f, "w", encoding="utf-8").write(t2); n += 1
    print("hyphen fix: %d pages" % n)


def text_fixes():
    """Stray extraction marks: trailing underscores on an option, a stem's stray comma,
    and a word-family option printed as 'require (required)'."""
    import re as _re
    def fix_opt(m):
        w, form = m.group(1), m.group(2)
        if w[:4].lower() == form[:4].lower():
            return "<span>%s</span>" % w
        return m.group(0)
    n = 0
    for f in glob.glob(os.path.join(OUT, "**", "*.html"), recursive=True):
        t = open(f, encoding="utf-8").read()
        t2 = _re.sub(r'(?<=[a-z]) _+(?=</span>|</b>|")', '', t)
        t2 = _re.sub(r'(<p class="stem">[^<]*?)\s*,\s*(</p>)', r'\1\2', t2)
        t2 = _re.sub(r'<span>([a-z]{3,}) \(([a-z]{3,})\)</span>', fix_opt, t2)
        if t2 != t:
            open(f, "w", encoding="utf-8").write(t2); n += 1
    print("text fixes: %d pages" % n)

if __name__ == "__main__":
    run()
    hyphen_fix()
    text_fixes()
    c, ex = leftovers()
    print("leftover unique", len(c), "total", sum(c.values()))
    json.dump([[k, v, ex[k]] for k, v in c.most_common()], open("/tmp/left.json", "w"), ensure_ascii=False)
