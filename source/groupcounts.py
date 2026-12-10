"""Keep the printed prompt count separate from the online answer boxes."""
from collections import Counter
from pathlib import Path
import re

OUT = Path(__file__).resolve().parent / 'out'
TARGETS = {
    'l1': {'Error Correction (Spot the Mistake)', 'Text A: Relative clauses',
           'Text B: Relative clauses', 'Text C: Relative clauses and reduced clauses'},
    'l2': {'Text A: Participial phrases', 'Text B: Participial phrases'},
    'l4': {'Text B: Conditionals', 'Text C: Conditionals (inversion)'},
}
HEAD = re.compile(r'(<div class="qg-h">\s*<span class="ins" dir="ltr">([^<]+)</span>\s*'
                  r'<span class="ins ar2 num")(>)(\d+) questions(</span>)')
ARTICLE = re.compile(r'<article\b[^>]*\bdata-q="([^"]+)"[^>]*>')


def main():
    for lesson, wanted in TARGETS.items():
        p = OUT / lesson / 'grammar.html'
        h = p.read_text(encoding='utf-8')
        parts = h.split('<div class="qgroup">')
        found = Counter()
        for i, piece in enumerate(parts[1:], 1):
            m = HEAD.match(piece)
            if not m or m[2] not in wanted:
                continue
            found[m[2]] += 1
            printed, cards = int(m[4]), len(set(ARTICLE.findall(piece)))
            label = f'{printed} printed prompts · {cards} online answer ' + ('box' if cards == 1 else 'boxes')
            if lesson == 'l1' and m[2] == 'Error Correction (Spot the Mistake)':
                label += ' · 9 self-check cards above'
            parts[i] = piece[:m.start(3)] + ' data-print-online' + m[3] + label + piece[m.start(5):]
            print(f'groupcounts: {lesson} / {m[2]}: {label}')
        if found != Counter(wanted):
            raise ValueError(f'Expected one group per title in {lesson}; got {found}')
        p.write_text('<div class="qgroup">'.join(parts), encoding='utf-8')


if __name__ == '__main__':
    main()
