# -*- coding: utf-8 -*-
"""Restore reviewed Section A items to the open-ended form in the book.

The checked items, book exercise headings, citations, and complete GuideAnswer
models travel with the source in openconvert-items.json. Section B is not used.
"""
from collections import defaultdict
from html import escape
import json
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
OUT = HERE / 'out'
ITEMS = json.loads((HERE / 'openconvert-items.json').read_text(encoding='utf-8'))


def article(qid, stem, r, meta='From the book'):
    model = r['model']
    book, ref, page = (escape(r[k]) for k in ('book', 'ref', 'page'))
    answer = (f'<p><b>{escape(model)}</b></p>' if model else
              '<p>The book prints no model answer for this task.</p>')
    caption = 'GuideAnswer model answer' if model else 'Book answer note'
    return (f'<article class="q qopen" data-kind="open" data-q="{qid}" '
            f'data-openconvert="{qid}" id="q{qid}">'
            f'<div class="meta"><span class="ins">{meta}</span>'
            '<span class="ins">Open answer · from the book</span></div>'
            f'<p class="stem">{stem}</p>'
            '<textarea class="wans" rows="3" aria-label="Write your answer" placeholder="Write your answer here"></textarea>'
            '<button class="btn-step rev" type="button">' +
            ('Show the book answer' if model else 'Show the source') + '</button>'
            f'<div class="ans" data-panel="{qid}" style="display:none" dir="ltr">'
            f'<div class="ins">{caption}</div>{answer}'
            f'<div class="where">{book} · {ref} · p{page}</div></div></article>')


def instruction(exercise):
    _, sep, line = exercise.partition(' - ')
    if not sep or not line:
        raise ValueError(f'Missing exercise instruction: {exercise}')
    return f'<p class="bp" data-open-instruction><b>{escape(line)}</b></p>'


def convert_page(page, rows):
    path = OUT / page
    s = path.read_text(encoding='utf-8')
    gaps = defaultdict(list)
    seen_groups = set()
    for qid, r in rows:
        exercise = r['exercise']
        key = re.escape(qid)
        m = re.search(r'<article class="q" data-q="' + key + r'".*?</article>', s, re.S)
        if not m:
            if 'gap_stem' not in r:
                raise ValueError(f'{qid} is absent on {page}, with no checked gap stem')
            gaps[exercise].append(article(qid, escape(r['gap_stem']), r))
            continue
        blk = m[0]
        stem = re.search(r'<p class="stem">(.*?)</p>', blk, re.S)
        if not stem:
            raise ValueError(f'No stem for {qid} on {page}')
        meta = re.search(r'<span class="ins">([^<]*)</span>', blk[:stem.start()])
        prefix = ''
        if exercise not in seen_groups:
            prefix = instruction(exercise)
            seen_groups.add(exercise)
        s = s[:m.start()] + prefix + article(qid, stem[1].strip(), r, meta[1] if meta else 'From the book') + s[m.end():]
    for exercise, cards in gaps.items():
        title = exercise.partition(' - ')[0]
        group = re.compile(r'(<div class="qgroup"><div class="qg-h">(?:(?!</div>).)*?>' + re.escape(title) +
                           r'</span>(?:(?!</div>).)*?</div>)(<div class="passage"[^>]*>.*?</p></div>)', re.S)
        s, n = group.subn(lambda m: m[1] + instruction(exercise) + m[2] + ''.join(cards), s, count=1)
        if n != 1:
            raise ValueError(f'Cannot find passage for {exercise} on {page}')
    for qid, _ in rows:
        if s.count(f'data-openconvert="{qid}"') != 1:
            raise ValueError(f'Expected exactly one restored card for {qid} on {page}')
    path.write_text(s, encoding='utf-8')
    print(f'openconvert: {page} -> {len(rows)} restored, {sum(map(len, gaps.values()))} previously missing cards')


def main():
    pages = defaultdict(list)
    for qid, r in ITEMS.items():
        pages[r['site']].append((qid, r))
    for page, rows in pages.items():
        convert_page(page, rows)
    print(f'openconvert: {len(ITEMS)} checked items restored')


if __name__ == '__main__':
    main()
