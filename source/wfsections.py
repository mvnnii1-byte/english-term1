# -*- coding: utf-8 -*-
"""The two tables the book prints in every lesson and the site never carried:
"Synonyms and antonyms" and "Word families". Both are read from the printed
pages by wfextract.py into wftables.json and rendered here as their own
labelled sections on the vocabulary page, with the word's own pronunciation
button, the book's words exactly as printed, and no invented content.
"""
import hashlib, html as H, json, os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")
T = json.load(open(os.path.join(HERE, "wftables.json")))
E = lambda s: H.escape(str(s), quote=False)

def spk(word):
    k = hashlib.sha1(word.strip().encode()).hexdigest()[:10]
    if not os.path.exists(os.path.join(OUT, "audio", k + ".mp3")):
        return ""
    return ('<button class="spk" type="button" data-au="%s" aria-label="Hear the word">&#9654;</button>' % k)

def line(label, value):
    if not value or value.strip() in ("-", ""):
        return ""
    return '<div class="wder"><span class="wl">%s</span> %s</div>' % (label, E(value))

def row_syn(word, syn, ant):
    body = line("Synonyms", syn) + line("Antonyms", ant)
    return ('<div class="vw" data-w="%s">   <div class="vtop"><span class="w">%s</span>%s'
            '<span class="known">Known</span></div>%s</div>'
            % (H.escape(word, True), E(word), spk(word), body))

def row_wf(base, noun, adj, adv):
    body = line("Noun", noun) + line("Adjective", adj) + line("Adverb", adv)
    return ('<div class="vw" data-w="%s">   <div class="vtop"><span class="w">%s</span>%s'
            '<span class="known">Known</span></div>%s</div>'
            % (H.escape(base, True), E(base), spk(base), body))

n_done = 0
for n in range(1, 21):
    d = T[str(n)]
    p = os.path.join(OUT, "l%d" % n, "vocab.html")
    if not os.path.exists(p):
        print("wfsections: no l%d" % n); continue
    s = open(p, encoding="utf-8").read()
    if 'id="tsyn"' in s:
        continue
    syn_rows = [r for r in d["syn"] if r[0]]
    wf_rows = [r for r in d["wf"] if r[0]]
    syn_block = ('<div class="tb" id="tsyn"><div class="block-h">'
                 '<span class="ins">%d words · Explanation Book · p%d</span>'
                 '<span class="ins" dir="ltr">Synonyms and antonyms</span></div>'
                 '<div class="ins" style="margin-bottom:10px">From the book · the words, the synonyms and the '
                 'antonyms are the book\u2019s own, printed as they are</div>'
                 '<div class="vlist">%s</div></div>'
                 % (len(syn_rows), d["syn_page"], "".join(row_syn(*r[:3]) for r in syn_rows)))
    wf_block = ('<div class="tb" id="twf"><div class="block-h">'
                '<span class="ins">%d words · Explanation Book · p%d</span>'
                '<span class="ins" dir="ltr">Word families</span></div>'
                '<div class="ins" style="margin-bottom:10px">From the book · base word, noun, adjective and adverb '
                'as the book prints them · a dash means the book prints no common form</div>'
                '<div class="vlist">%s</div></div>'
                % (len(wf_rows), d["wf_page"], "".join(row_wf(*r[:4]) for r in wf_rows)))
    chips = ('<a href="#tsyn" class="wide">Synonyms and antonyms<span class="n">%d</span></a>'
             '<a href="#twf" class="wide">Word families<span class="n">%d</span></a>'
             % (len(syn_rows), len(wf_rows)))
    if '</div><div class="tb" id="tv0">' in s:
        s = s.replace('</div><div class="tb" id="tv0">', chips + '</div><div class="tb" id="tv0">', 1)
    anchor = None
    for cand in ('<div class="nextbar">', '<div class="sfin">', '<div class="qgroup"'):
        i = s.find(cand)
        if i > 0:
            anchor = i
            break
    if anchor is None:
        print("wfsections: no anchor on l%d" % n); continue
    s = s[:anchor] + syn_block + wf_block + s[anchor:]
    open(p, "w", encoding="utf-8").write(s)
    n_done += 1
print("wfsections: built both tables on", n_done, "vocabulary pages")
