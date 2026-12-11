# -*- coding: utf-8 -*-
"""The book's rule box on the writing and speaking questions.

A skills page prints its rule in a block above the questions ("Language in
context: neutral language and hedging", "Writing", "Speaking model"). The book
prints those in English only, so the Arabic is ours and says so on the line.
The English line is the book's own wording, cited to its page.
"""
import re, sys
from html import escape
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "out"
import importlib.util
_spec = importlib.util.spec_from_file_location("family_support", str(HERE / "family-support.py"))
fs = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(fs)

ART = re.compile(r'(<article\b(?=[^>]*data-q="([^"]+)")[^>]*>)(.*?)(</article>)', re.S)
GROUP = fs.GROUP

LABEL = "Our Arabic · the book prints this rule in English only"

# Our own short Arabic, one per writing family. Plain and short, the way the
# book's own Arabic reads.
OUR_AR = [
    ("Language in context: neutral language and hedging",
     "في الكتابة المحايدة نستخدم may و might و some و often و research suggests لنخفف الادعاء، ونتجنب الكلمات المطلقة مثل every و always و never، ونذكر الدليل."),
    ("Writing",
     "نتبع أجزاء الكتابة التي يحددها الكتاب بالترتيب، ونبدأ بجملة موضوع ثم سبب ثم دليل ثم نتيجة."),
    ("Speaking model",
     "في الحوار نستخدم عبارات مهذبة قصيرة، ونستمع ثم نرد، ونطرح سؤالا واحدا في كل مرة."),
    ("Writing Guide",
     "نستخدم ظروف الدرجة والتكرار مثل very و quite و often و sometimes لنجعل الفكرة أدق."),
]


def arabic_for(block):
    for key, txt in OUR_AR:
        if key.lower() in block["hdr"].lower():
            return txt
    return ""


def main(lessons):
    total = 0
    for n in lessons:
        p = OUT / ("l%d" % n) / "skills.html"
        if not p.is_file():
            continue
        s = p.read_text(encoding="utf-8")
        bl = [b for b in fs.blocks(s) if b["en"]]
        if not bl:
            continue
        added = 0
        for g in list(GROUP.finditer(s))[::-1]:
            head = re.search(r'<div class="qg-h"><span class="ins"[^>]*>([^<]+)</span>', g[1])
            if not head:
                continue
            name = fs.clean(head[1])
            if re.search(r"printed prompt", name, re.I):
                continue
            words=set(re.findall(r'[a-z]{4,}',name.lower()))
            best,score=None,0
            for b in bl:
                sc=len(words & set(re.findall(r'[a-z]{4,}',b['hdr'].lower())))
                if sc>score:best,score=b,sc
            rule=best or bl[0]
            ar = rule["ar"] or arabic_for(rule)
            if not ar:
                continue
            cite = ("From the book · rule box · p%s" % rule["page"]) if rule["page"] else "From the book · rule box"
            arp = ('<p class="bp" dir="rtl" lang="ar">%s<br><small lang="en" dir="ltr">%s</small></p>'
                   % (escape(ar), escape(LABEL if not rule["ar"] else "From the book")))
            enp = ('<p class="bp" dir="ltr"><small>%s</small><br>%s</p>'
                   % (escape(cite), escape(rule["en"])))

            def patch(m, arp=arp, enp=enp):
                nonlocal added
                body = m[3]
                if 'lang="ar"' in body or "Our note · Why" in body:
                    return m[0]
                st = re.search(r'<p\b[^>]*class="stem"[^>]*>.*?</p>', body, re.S)
                if not st:
                    return m[0]
                added += 1
                return m[1] + body[:st.end()] + arp + enp + body[st.end():] + m[4]

            new = ART.sub(patch, g[1])
            s = s[:g.start(1)] + new + s[g.end(1):]
        if added:
            p.write_text(s, encoding="utf-8")
        print("l%d skills: %d cards given the rule box" % (n, added))
        total += added
    print("skills-support:", total)


if __name__ == "__main__":
    main([int(a) for a in sys.argv[1:]] or list(range(1, 21)))
