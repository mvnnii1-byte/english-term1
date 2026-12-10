"""Add the original Sparkles Questions Book vocabulary blocks missing from L15."""
from collections import defaultdict
from html import escape
import json
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
DATA = json.loads((HERE / 'l15-printed-questions.json').read_text())
NOTES = json.loads((HERE / 'l15-print-notes.json').read_text())


def support(row, answer):
    _, _, group, n = map(int, row['id'].split('.'))
    word = re.search(r'"([^"]+)"', row['wording'])
    word = word[1] if word else None
    if group == 1:
        return (f'ما معنى «{word}»؟' ,
                f'In this lesson, “{word}” means {answer}. Arabic meaning: {NOTES["terms"][n-1]}.')
    if group == 2:
        return NOTES['context'][n-1]
    if group in (3, 4):
        syn = group == 3
        if answer == '-':
            return ('اختر عكس كلمة «app».', 'The guide marks the dash: it lists no antonym for “app” here.')
        return (f'اختر الكلمة {"الأقرب إلى معنى" if syn else "المضادة لكلمة"} «{word}».',
                f'In this exercise, “{answer}” is ' + ('closest in meaning to ' if syn else 'the opposite of ') + f'“{word}”.')
    return NOTES['family'][n-1]


def card(row):
    qid = row['id']
    al, answer = row['answer'].split('. ', 1)
    ar, why = support(row, answer)
    assert any(o['letter'] == al and o['text'] == answer for o in row['options']), qid
    opts = ''.join(f'<button type="button" class="opt" data-l="{opt["letter"]}">'
                   f'<span class="ltr">{opt["letter"]}</span><span>{escape(opt["text"])}</span></button>'
                   for opt in row['options'])
    return (f'<article class="q" data-q="{qid}" data-al="{al}" data-ans="{escape(answer)}" id="q{qid}">'
            f'<div class="meta"><span class="ins" dir="ltr">{qid}</span><span class="ins">From the book</span></div>'
            f'<p class="stem" dir="ltr">{escape(row["wording"])}</p>'
            f'<p class="bp" lang="ar" dir="rtl">{escape(ar)}<br><small lang="en" dir="ltr">Our Arabic</small></p>'
            f'<div class="opts">{opts}</div><div class="ans" data-panel="{qid}" style="display:none">'
            f'<div class="bar"><span><b>{escape(answer)}</b></span><span data-verdict="{qid}" class="verdict"></span></div>'
            f'<p class="bp" dir="ltr"><small>Our note · Why</small><br>{escape(why)}</p>'
            f'<div class="where">Questions Book · p{row["page"]} | GuideAnswer · p{row["answer_page"]}</div></div></article>')


def main():
    f = HERE / 'out/l15/vocab.html'
    text = f.read_text()
    anchor = '<div class="qgroup" data-l15quiz>'
    if text.count(anchor) != 2:
        raise ValueError('L15 vocabulary quiz anchor missing')
    old_note = re.compile(r'(<p class="bp">)([^<]*)(</p>)')
    text = old_note.sub(lambda m: (m[1] + re.sub(r'The book prints no vocabulary exercise for this lesson, so the questions are ours\.', 'This extra quiz is ours. The printed Questions Book exercises are above.', m[2], count=1) + m[3])
                          if re.search(r'(prints? no vocabulary exercise|no vocabulary exercise)', m[2], re.I) else m[0], text)
    rows = defaultdict(list)
    for row in DATA['questions']:
        rows[row['id'].rsplit('.', 1)[0]].append(row)
    blocks = ['<div class="bpart"><div class="block-h"><span class="ins">Sparkles Questions Book · pp261–270</span></div>'
              '<p class="bp">The five exercises below keep the printed questions and options. The shorter extra quizzes follow.</p></div>']
    for group in DATA['sections']:
        questions = rows[group['id']]
        assert len(questions) == group['count']
        blocks.append(f'<div class="qgroup" data-l15-printed="{group["id"]}"><div class="qg-h">'
                      f'<span class="ins" dir="ltr">{escape(group["name"])}</span><span class="ins ar2 num">{len(questions)} questions</span></div>'
                      f'<p class="bp" dir="ltr"><b>{escape(group["instructions"])}</b></p>'+
                      ''.join(map(card,questions))+'</div>')
    i = text.index(anchor)
    f.write_text(text[:i]+''.join(blocks)+text[i:], encoding='utf-8')
    print('L15 printed vocabulary: 129 questions in 5 exercises, with Arabic and why notes')


if __name__ == '__main__':
    main()
