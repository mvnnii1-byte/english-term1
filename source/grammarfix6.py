# -*- coding: utf-8 -*-
"""Placement fixes the grammar audit found.

L17: rule 3's table and note had landed inside the Q01 card; they belong directly
under the rule heading, which also gains its Explanation Book page reference.
L19: the book order is definition, table, Arabic note, corrections - the page had
the table last.
"""
import os, re

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")

# ---- L17 -------------------------------------------------------------------
P = os.path.join(OUT, "l17", "grammar.html")
s = open(P, encoding="utf-8").read()
head_old = '<p class="bp">3. Result in a new sentence: as a result, as a consequence, therefore, consequently</p>'
head_new = ('<div class="block-h"><span class="ins">Explanation Book · p345</span>'
            '<span class="ins" dir="ltr">3. Result in a new sentence: as a result, as a consequence, therefore, consequently</span></div>')
mt = re.search(r'<table class="g3">.*?</table>', s, re.S)
mn = re.search(r'<p class="bp ar2" dir="rtl" style="text-align:right">.*?</p>', s, re.S)
if not mt or not mn:
    print("grammarfix6: L17 table or note not found")
else:
    chunk = mt.group(0) + mn.group(0)
    s = s.replace(mt.group(0), "", 1).replace(mn.group(0), "", 1)
    if head_old in s:
        s = s.replace(head_old, head_new + chunk, 1)
    else:
        # heading already converted: put the chunk straight after it
        i = s.find(head_new)
        if i >= 0:
            s = s[:i + len(head_new)] + chunk + s[i + len(head_new):]
        else:
            print("grammarfix6: L17 heading not found")
    open(P, "w", encoding="utf-8").write(s)
    print("grammarfix6: L17 rule 3 table and note moved under the heading")

# ---- L19 -------------------------------------------------------------------
P = os.path.join(OUT, "l19", "grammar.html")
t = open(P, encoding="utf-8").read()
sent = "Sentence adverbs show the writer's attitude to the whole sentence."
si = t.find(sent)
if si < 0:
    print("grammarfix6: L19 sentence not found")
else:
    s_end = t.find("</p>", si) + 4
    ti = t.find('<table class="gtbl">', s_end)
    if ti < 0:
        print("grammarfix6: L19 table not found after the sentence")
    else:
        # the table wrapper that holds it
        wrap_start = t.rfind('<div class="tblwrap">', s_end, ti)
        if wrap_start < 0:
            wrap_start = ti
        tbl_end = t.find("</table>", ti) + len("</table>")
        wrap_end = t.find("</div>", tbl_end) + 6 if t[wrap_start:wrap_start + 19] == '<div class="tblwrap">' else tbl_end
        chunk = t[wrap_start:wrap_end]
        if "Luck" not in chunk:
            print("grammarfix6: L19 wrong table found")
        else:
            t = t[:wrap_start] + t[wrap_end:]
            # recompute the sentence end after removal
            si = t.find(sent)
            s_end = t.find("</p>", si) + 4
            t = t[:s_end] + chunk + t[s_end:]
            open(P, "w", encoding="utf-8").write(t)
            print("grammarfix6: L19 table moved directly under the defining sentence")
