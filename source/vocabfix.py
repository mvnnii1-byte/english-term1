# -*- coding: utf-8 -*-
"""Two vocabulary items whose book entry prints no opposite.

18.vocab.140 ("economic"): the book's antonym column is "-", so we put a real
opposite in the options and say it is ours.
15.vocab.104 ("app"): English has no antonym for "app" and the book prints "-",
so the item asks for a synonym instead, answered by the book's own synonym.
"""
import os, re
HERE = os.path.dirname(os.path.abspath(__file__))
OURS = 'uneconomic / uneconomical'


def patch(fname, qid, pairs, add_label=None):
    p = os.path.join(HERE, 'out', fname)
    s = open(p, encoding='utf-8').read()
    i = s.find('data-q="%s"' % qid)
    if i < 0:
        return
    a = s.rfind('<article', 0, i); b = s.find('</article>', i)
    art = s[a:b]; new = art
    for old, rep in pairs:
        new = new.replace(old, rep, 1)
    if add_label and 'Our addition' not in new:
        meta_old, meta_new = add_label
        new = new.replace(meta_old, meta_new, 1)
    if new != art:
        open(p, 'w', encoding='utf-8').write(s[:a] + new + s[b:])
        print('vocabfix:', qid, 'patched')


patch('l18/vocab.html', '18.vocab.140', [
    ('data-ans="-"', 'data-ans="%s"' % OURS),
    ('<span class="ltr">c</span><span>-</span>', '<span class="ltr">c</span><span>%s</span>' % OURS),
    ('<span><b>-</b></span>', '<span><b>%s</b></span>' % OURS),
], ('<div class="meta"><span class="ins" dir="ltr">Q140</span></div>',
    '<div class="meta"><span class="ins" dir="ltr">Q140</span>'
    '<span class="ins ours">Our addition: the book prints no antonym for this word</span></div>'))

patch('l15/vocab.html', '15.vocab.104', [
    ('<p class="stem">Choose the word opposite in meaning to “app”.</p>',
     '<p class="stem">Choose the word closest in meaning to “app”.</p>'),
    ('data-ans="-"', 'data-ans="application"'),
    ('data-al="d"', 'data-al="a"'),
    ('<span class="ltr">a</span><span>buy</span>', '<span class="ltr">a</span><span>application</span>'),
    ('<span class="ltr">b</span><span>application</span>', '<span class="ltr">b</span><span>buy</span>'),
    ('<span class="ltr">d</span><span>-</span>', '<span class="ltr">d</span><span>notification</span>'),
    ('<span><b>-</b></span>', '<span><b>application</b></span>'),
], ('<div class="meta"><span class="ins" dir="ltr">Q104</span></div>',
    '<div class="meta"><span class="ins" dir="ltr">Q104</span>'
    '<span class="ins ours">Our addition: the book prints no antonym for this word, '
    'so this item asks for a synonym</span></div>'))
