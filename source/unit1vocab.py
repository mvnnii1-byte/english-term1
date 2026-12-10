"""Restore Questions Book vocabulary independently of the word cards and Ministry blocks."""
from collections import defaultdict
from html import escape
import json
from pathlib import Path

HERE=Path(__file__).resolve().parent

def card(row,notes):
    qid=row['id']; ar,why=notes; answer=row['answer']; options=row['options']; label=''; opts=''; open_q=not options
    if options:
        al,answer=answer.split('. ',1)
        assert [x['text'] for x in options if x['letter']==al]==[answer],qid
        label=f' data-al="{al}" data-ans="{escape(answer)}"'
        opts='<div class="opts">'+''.join(f'<button class="opt" type="button" data-l="{x["letter"]}"><span class="ltr">{x["letter"]}</span><span>{escape(x["text"])}</span></button>' for x in options)+'</div>'
    else:
        opts=('<textarea class="wans" rows="3" aria-label="Write your answer" placeholder="Write your answer here"></textarea>'
              '<button class="btn-step rev" type="button">Show the book answer</button>')
        label=' data-kind="open"'
    cls='q qopen' if open_q else 'q'
    return (f'<article class="{cls}" data-q="{qid}" id="q{qid}"{label}>'
            f'<div class="meta"><span class="ins">{qid}</span><span class="ins">From the book</span></div>'
            f'<p class="stem" dir="ltr">{escape(row["wording"])}</p><p class="bp" dir="rtl" lang="ar">{escape(ar)}<br><small dir="ltr">Our Arabic</small></p>'
            f'{opts}<div class="ans" data-panel="{qid}" style="display:none">'
            f'<div class="bar" dir="ltr"><span><b>{escape(answer)}</b></span><span class="verdict"></span></div>'
            f'<p class="bp" dir="ltr"><small>Our note · Why</small><br>{escape(why)}</p>'
            f'<div class="where">Questions Book · p{row["page"]} | GuideAnswer · p{row["answer_page"]}</div></div></article>')


def main():
    for ln in (1,2):
        data=json.loads((HERE/f'l{ln}-printed-vocab.json').read_text()); nb=(HERE/f'l{ln}-vocab-notes.txt').read_text().splitlines(); rr=data['questions']; assert len(nb)==len(rr)
        recs=defaultdict(list)
        for question,line in zip(rr,nb):
            ar,why=line.split(' | ',1); recs[question['id'].rsplit('.',1)[0]].append(card(question,(ar,why)))
        blocks=[]
        for sec in data['sections']:
            entries=recs[sec['id']];assert len(entries)==sec['count']; blocks.append(f'<div class="qgroup" data-u1-printed="{sec["id"]}"><div class="qg-h"><span class="ins" dir="ltr">{escape(sec["name"])}</span><span class="ins ar2 num">{len(entries)} questions</span></div><p class="bp"><b>{escape(sec["instructions"])}</b></p>'+''.join(entries)+'</div>')
        path=HERE/f'out/l{ln}/vocab.html'; h=path.read_text(); anchor='<div class="nextbar">'; assert h.count(anchor)==1; path.write_text(h.replace(anchor,''.join(blocks)+anchor,1)); print(f'unit1vocab: L{ln}: {len(rr)} printed questions restored')


if __name__=='__main__':main()
