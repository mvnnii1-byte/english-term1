# -*- coding: utf-8 -*-
"""Written answers count as questions, and are never scored.

The written items (the p17 rewrite-the-bias sentences, the p18 comprehension
questions and the p24 write-two-sentences task) carried data-id but not data-q,
so the site's counters did not see them: l1/reading said 7 questions while it
carries 12 answerable items. This pass gives every written item a data-q equal
to its data-id, wraps the L2 write task in the same card shape, and adds the
small script that marks a written item answered when the box has text in it.

The mark is stored as {open:1} with no right/wrong field, so a written answer
counts towards the section's questions and never towards its accuracy.
"""
import glob
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")
SECS = ("skills", "grammar", "vocab", "reading", "listening")

SCRIPT = ('<script id="openmark">(function(){'
          'var K="eng2.v2";'
          'function load(){var s=null;try{s=JSON.parse(localStorage.getItem(K)||"null")}catch(e){}'
          's=s||{};s.q=s.q||{};return s}'
          'function save(s){try{localStorage.setItem(K,JSON.stringify(s))}catch(e){}}'
          'function bump(){'
          'var g=document.querySelector(".sfin[data-sec] [data-gr]");'
          'if(g){var ids=[],els=document.querySelectorAll("article[data-q]");'
          'for(var k=0;k<els.length;k++)ids.push(els[k].getAttribute("data-q"));'
          'var st=load().q||{},n=0;for(var k2=0;k2<ids.length;k2++)if(st[ids[k2]])n++;'
          'g.textContent=n+" / "+ids.length+" answered"}'
          'if(window.__paint){try{window.__paint()}catch(e){}}}'
          'var items=document.querySelectorAll("article.qopen");'
          'for(var i=0;i<items.length;i++)(function(a){'
          'var ta=a.querySelector("textarea.wans"),id=a.getAttribute("data-q");'
          'if(!ta||!id)return;'
          'ta.addEventListener("input",function(){'
          'var v=ta.value.trim(),s=load();'
          'if(v){if(!s.q[id]||!s.q[id].open){s.q[id]={open:1,t:Date.now()};save(s)}}'
          'else if(s.q[id]&&s.q[id].open){delete s.q[id];save(s)}bump();'
          '});'
          '})(items[i]);'
          '})();</script>')

WRITE_CARD = ('<article class="q qopen" data-kind="open" data-q="l2.p24.write" data-id="l2.p24.write" '
              'id="ql2.p24.write"><div class="meta"><span class="ins">Ministry Book \u00b7 p24</span>'
              '<span class="ins">Written answer</span></div>'
              '<p class="stem">Write TWO sentences using the vocabulary in bold that you identified in the text.</p>'
              '%s'
              '<div class="ans" data-panel style="display:none"><div class="ins">From the book</div>'
              '<div class="bar" dir="ltr"><span>The book prints no model answer for this task.</span>'
              '<span class="verdict"></span></div></div></article>')


def main():
    added = wrapped = scripts = counted = 0
    for f in sorted(glob.glob(os.path.join(OUT, "l*", "*.html"))):
        if os.path.basename(f) not in [s + ".html" for s in SECS]:
            continue
        s = open(f, encoding="utf-8").read()
        o = s
        sec = os.path.basename(f)[:-5]
        # 1. a written item with data-id and no data-q
        def addq(m):
            nonlocal added
            if 'data-q=' in m.group(0):
                return m.group(0)
            added += 1
            return m.group(0).replace('<article class="q qopen"',
                                      '<article class="q qopen" data-q="%s"' % m.group(1), 1)
        s = re.sub(r'<article class="q qopen"[^>]*data-id="([^"]+)"[^>]*>', addq, s)
        # 2. the L2 write task as a card of its own
        if 'l2.p24.write' not in s and 'Write TWO sentences using the vocabulary in bold' in s:
            m = re.search(r'<p class="bp"><b>2\. Write TWO sentences using the vocabulary in bold[^<]*</b></p>'
                          r'\s*(<textarea class="wans"[^>]*></textarea>)', s)
            if m:
                s = s[:m.start()] + (WRITE_CARD % m.group(1)) + s[m.end():]
                wrapped += 1
        # 3. the marking script, once per page that carries a written item
        if 'qopen' in s and 'id="openmark"' not in s:
            s = s.replace("</body>", SCRIPT + "</body>", 1)
            scripts += 1
        # 4. a section counter on the pages that carry written items, so the
        #    number moves while he types instead of only on the next load
        if 'class="sfin"' not in s and 'class="nextbar"' in s:
            block = ('<div class="secfoot"><div class="sfin" data-sec="%s">'
                     '<span class="gr" data-gr></span><span class="pct" data-p>0%%</span>'
                     '<span class="bar"><i></i></span>'
                     '<button class="sdone" id="sdone" data-id="%s">\u062e\u0644\u0635\u062a \u0627\u0644\u0642\u0633\u0645</button>'
                     '</div></div>' % (sec, sec))
            s = s.replace('<div class="nextbar">', block + '<div class="nextbar">', 1)
            counted += 1
        elif '<div class="sfin" data-sec=' in s and 'data-gr' not in s:
            s = s.replace('<span class="pct" data-p>0%</span>',
                          '<span class="gr" data-gr></span><span class="pct" data-p>0%</span>', 1)
            counted += 1
        if s != o:
            open(f, "w", encoding="utf-8").write(s)
    print("writtenq: %d written item(s) given a question id, %d write task(s) carded, "
          "%d page(s) given the marking script, %d section counter(s) added"
          % (added, wrapped, scripts, counted))


main()
