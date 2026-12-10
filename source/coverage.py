"""Audit answer cards, their visible hints and dashboard counts without editing files."""
from pathlib import Path
from html import unescape
from collections import Counter
import json,re

ROOT=Path(__file__).resolve().parent/'out'
SECTIONS=('vocab','reading','grammar','skills','listening')
ART=re.compile(r'<article\b(?=[^>]*data-q="([^"]+)")([^>]*)>(.*?)</article>',re.S)
MAP=re.compile(r'<script id="pdata"[^>]*>(.*?)</script>',re.S)


def text(s):return ' '.join(unescape(re.sub(r'<[^>]+>','',s)).split())


def scan():
    results=[]
    for l in range(1,21):
        path=ROOT/f'l{l}'; idx=path/'index.html'; data=json.loads(MAP.search(idx.read_text())[1]); out=Counter(); unresolved={}
        for sec in SECTIONS:
            p=path/f'{sec}.html'; cards=list(ART.finditer(p.read_text())) if p.is_file() else []
            assert len(cards)==data['tot'].get(sec,0),(l,sec)
            id_list=[m[1] for m in cards]; assert len(set(id_list))==len(id_list),(l,sec,'duplicate ids')
            for m in cards:
                assert data['qsec'].get(m[1])==sec,(l,sec,m[1]); out['cards']+=1
                if sec=='listening':out['listening held']+=1;continue
                body=m[3]; flag=[]
                if not re.search(r'<(?:div|p)\b[^>]*\bdata-panel(?:=|>|\s)',body):flag.append('answer panel')
                if 'lang="ar"' not in body:flag.append('Arabic')
                if 'Our note · Why' not in body and 'rule box' not in body:flag.append('reason')
                if flag:
                    out['pending']+=1;unresolved[m[1]]=flag
                else:out['card support checked']+=1
        assert out['cards']==data['total'],l
        results.append({'lesson':l,**out,'remaining':unresolved})
    return results


if __name__=='__main__':
    rows=scan(); import argparse
    a=argparse.ArgumentParser();a.add_argument('--json',action='store_true'); opt=a.parse_args();
    if opt.json:print(json.dumps(rows,ensure_ascii=False,indent=2))
    else:
        sums=Counter()
        for d in rows:
            print('L%d: %d cards with Arabic and why; %d pending; %d listening held' % (d['lesson'],d.get('card support checked',0),d.get('pending',0),d.get('listening held',0)))
            sums.update({k:v for k,v in d.items() if k not in ('lesson','remaining')})
        print(dict(sums))
