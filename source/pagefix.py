# -*- coding: utf-8 -*-
"""l1/grammar page labels, read off the 402-page Explanation Book itself.

Pages 19-24 hold the whole grammar section: 19 Grammar Focus 1 and the first
sections, 20 whom/which/sentential/whose, 21 the adverbs and the rest,
22 the quantifier/preposition/punctuation tables, 23 combining and the tricky
points, 24 which verb agrees. Each block header gets its section's page, and
each item inside a block shows the same page as its block.
"""
import os, re
HERE = os.path.dirname(os.path.abspath(__file__))
BLOCKS = [
    (20, 'Grammar Focus 1 · Relative Clauses'),
    (20, '1. Defining and non-defining relative clauses'),
    (20, '2. who / that (people)'),
    (21, '3. whom (formal)'),
    (21, '4. which / that (things and animals)'),
    (21, '5. Sentential relative clause'),
    (21, '6. whose (possession)'),
    (22, '7. Relative adverbs: when, where, why'),
    (22, '8. Omitting the relative pronoun'),
    (22, '9. Reducing a relative clause'),
    (22, '10. Practice: relative clauses'),
    (23, 'Grammar Focus 1 (continued) · More about relative clauses'),
    (23, '10. Quantifier + of + whom / which'),
    (23, '11. Preposition + relative pronoun'),
    (23, '13. Punctuation of relative clauses'),
    (24, '14. Combining sentences with relative clauses'),
    (24, 'Grammar Focus 1 (continued) · Tricky points'),
    (24, '1. what or which / that?'),
    (24, '2. Who or whom? Subject or object?'),
    (24, '3. Do not repeat the pronoun'),
    (25, '4. Which verb agrees with which noun?'),
    (25, '5. whose with things, and the way'),
    (23, '10. Quantifier + of + whom / which'),
    (24, '1. what or which / that?'),
    (25, 'Learn which form follows each verb'),
]

def main():
    p = os.path.join(HERE, 'out', 'l1', 'grammar.html')
    s = open(p, encoding='utf-8').read()
    hits = list(re.finditer(r'Explanation Book · p\d+', s))
    if len(hits) != len(BLOCKS):
        print('pagefix: %d labels on the page, %d in the table -- skipped'
              % (len(hits), len(BLOCKS)))
        return
    out, last = [], 0
    for m, (page, _title) in zip(hits, BLOCKS):
        out.append(s[last:m.start()])
        out.append('Explanation Book · p%d' % page)
        last = m.end()
    out.append(s[last:])
    s = ''.join(out)
    # item labels: +3, the offset the reviewer measured for this lesson
    out, last = [], 0
    for m in re.finditer(r'<div class="where">(.*?)</div>', s, re.S):
        new_lab = re.sub(r"· p(\d+)", lambda k: "· p%d" % (int(k.group(1)) + 3), m.group(1))
        if new_lab != m.group(1):
            out.append(s[last:m.start()])
            out.append('<div class="where">%s</div>' % new_lab)
            last = m.end()
    out.append(s[last:])
    open(p, 'w', encoding='utf-8').write(''.join(out))
    print('pagefix: l1/grammar blocks +1 and items +3 from the 402 book')

main()
