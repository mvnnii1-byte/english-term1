# -*- coding: utf-8 -*-
"""Read the book's own synonym/antonym and word-family tables, lesson by lesson.

Columns are split on runs of two or more spaces: the first field is the word,
a line that starts with a space is the continuation of the row above.
"""
import re, json
from pathlib import Path

TXT = Path('/tmp/exp402.txt').read_text(encoding='utf-8', errors='ignore')
LINES = TXT.split('\n')

LESSON = re.compile(r'^\s*Lesson (\d+) ·')
SEC_SYN = re.compile(r'^\s*5\.\s*Synonyms and antonyms\s*$')
SEC_FAM = re.compile(r'^\s*7\.\s*Word families')
SECTION = re.compile(r'^\s*\d\.\s+[A-Z]')


def fields(line):
    return [f.strip() for f in re.split(r'\s{2,}', line.strip()) if f.strip() != '']


def collect(start, stop_re):
    out = []
    for ln in LINES[start:]:
        if stop_re.match(ln) and out:
            break
        out.append(ln)
    return out


def parse_table(lines, keys):
    rows = {}
    started = False
    for ln in lines:
        if not ln.strip():
            continue
        if not started:
            if any(k.lower() in ln.lower() for k in keys):
                started = True
            continue
        if re.match(r'^\s*\d+\s*$', ln) or 'S PA R K L E S' in ln:
            continue
        cont = ln.startswith('  ')
        f = fields(ln)
        if not f:
            continue
        if not cont:
            word = f[0]
            if not re.match(r'^[A-Za-z]', word):
                continue
            rows[word.lower()] = [x for x in f[1:]]
        else:
            if not rows:
                continue
            last = list(rows)[-1]
            for i, v in enumerate(f):
                if i < len(rows[last]):
                    if not rows[last][i].endswith(v):
                        rows[last][i] = (rows[last][i] + ' ' + v).strip()
                else:
                    rows[last].append(v)
    return rows


def main():
    syn, fam = {}, {}
    lesson = None
    seq = 0
    i = 0
    while i < len(LINES):
        ln = LINES[i]
        m = LESSON.match(ln)
        if m:
            seq += 1
            lesson = seq
        if SEC_SYN.match(ln) and lesson:
            rows = parse_table(collect(i + 1, SECTION), ['Synonyms', 'Antonyms'])
            for w, v in rows.items():
                if not re.match(r'^[A-Za-z][A-Za-z \'-]{0,28}$', w) or w.lower() in ('word', 'base word'):
                    continue
                syn.setdefault(lesson, {})[w] = {'syn': v[0] if len(v) > 0 else '', 'ant': v[1] if len(v) > 1 else ''}
        if SEC_FAM.match(ln) and lesson:
            rows = parse_table(collect(i + 1, SECTION), ['Base word', 'Noun'])
            for w, v in rows.items():
                if not re.match(r'^[A-Za-z][A-Za-z \'-]{0,28}$', w) or w.lower() in ('word', 'base word'):
                    continue
                fam.setdefault(lesson, {})[w] = {'noun': v[0] if len(v) > 0 else '',
                                                 'adj': v[1] if len(v) > 1 else '',
                                                 'adv': v[2] if len(v) > 2 else ''}
        i += 1
    print('lessons with synonyms:', len(syn), '| rows:', sum(len(v) for v in syn.values()))
    print('lessons with families:', len(fam), '| rows:', sum(len(v) for v in fam.values()))
    for L in sorted(syn)[:2]:
        k = list(syn[L])[:3]
        print(' L%d' % L, [(x, syn[L][x]) for x in k])
    for L in sorted(fam)[:3]:
        k = list(fam[L])[:4]
        print(' F%d' % L, [(x, fam[L][x]) for x in k])
    Path('/tmp/vocab_extra.json').write_text(json.dumps({'syn': syn, 'fam': fam}, ensure_ascii=False))


if __name__ == '__main__':
    main()
