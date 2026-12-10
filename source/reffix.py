# -*- coding: utf-8 -*-
"""Page references that pointed one page past the block, or at another lesson.

The book prints each block on a page; these labels now match the printed footer
of the page the block sits on.
"""
import os, re

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")

FIX = [
    ("l1/grammar.html", "Verb patterns: Verbs followed by -ing (gerund)", "p140", "p19"),
    ("l6/grammar.html", "2. Verbs followed by the infinitive", "p141", "p140"),
    ("l6/grammar.html", "3. Verbs that take both forms with the same meaning", "p141", "p140"),
    ("l6/grammar.html", "5. Preposition + -ing", "p142", "p141"),
    ("l6/grammar.html", "6. Fixed expressions followed by -ing", "p142", "p141"),
    ("l16/grammar.html", "2. Uses", "p320", "p319"),
    ("l18/grammar.html", "Language Focus · Modal verbs", "p362", "p361"),
    ("l18/grammar.html", "2. Possibility", "p363", "p362"),
    ("l18/grammar.html", "3. Ability", "p363", "p362"),
    ("l18/grammar.html", "4. Permission, requests and suggestions", "p363", "p362"),
]

n = 0
for rel, title, old, new in FIX:
    p = os.path.join(OUT, rel)
    s = open(p, encoding="utf-8").read()
    # the block header that carries this title
    pat = re.compile(r'(<div class="block-h">(?:(?!</div>).)*?%s(?:(?!</div>).)*?</div>)' % re.escape(title), re.S)
    m = pat.search(s)
    if not m:
        print("reffix: no header for", title, "in", rel)
        continue
    hdr = m.group(1)
    if "Explanation Book · " + old not in hdr:
        print("reffix: %s in %s does not carry %s" % (title, rel, old))
        continue
    s = s[:m.start()] + hdr.replace("Explanation Book · " + old, "Explanation Book · " + new) + s[m.end():]
    open(p, "w", encoding="utf-8").write(s)
    n += 1
print("reffix: corrected", n, "page references")
