"""One printed rule line per grammar family, shared by the cards in that family.

The English and Arabic wording is the Explanation Book's own rule box for the
family; nothing here is written by us. A card whose family has no matching box
is left for a written note instead of getting a vague rule.
"""
from html import escape,unescape
from pathlib import Path
import re

OUT=Path(__file__).resolve().parent/'out'
ART=re.compile(r'(<article\b(?=[^>]*\bdata-q="([^"]+)")[^>]*>)(.*?)(</article>)',re.S)
GROUP=re.compile(r'<div class="qgroup">(.*?)(?=<div class="qgroup">|</main>|\Z)',re.S)
BLOCK=re.compile(r'<div class="bpart">(.*?)(?=<div class="bpart">|<div class="qgroup">|</main>)',re.S)
AR=re.compile(r'[\u0600-\u06FF]')

# group header keyword -> rule box header keyword
MAP={
 1:[('when, where and why','Relative adverbs'),('preposition','Preposition + relative pronoun'),
    ('only one sentence','Tricky points in relative clauses'),('tricky points','Tricky points in relative clauses'),
    ('check your understanding','Tricky points in relative clauses'),('who, whom and whose','who / that (people)'),
    ('which and that','which / that (things')],
 2:[('active and passive','8. Participial adjectives'),('only one sentence','4. Participial phrase or relative clause'),
    ('special cases','Special cases of participial'),('getting started','1. Present participial phrases'),
    ('check your understanding','5. Common mistakes'),('advanced','3. Perfect participial phrases'),
    ('grammar in context','4. Participial phrase or relative clause')],
 4:[('inversion','Inversion in conditionals'),('unit 1 grammar review','Grammar Focus 3 · Conditional Structures'),
    ('conditional types','Grammar Focus 3 · Conditional Structures'),('getting started','2. First conditional'),
    ('special cases','6. Inverted (formal) conditionals'),('check your understanding','7. Common mistakes'),
    ('only one sentence','7. Common mistakes')],
}
FALLBACK={1:'1. Defining and non-defining relative clauses',2:'1. Present participial phrases'}


def clean(s):return ' '.join(unescape(re.sub(r'<[^>]+>',' ',s)).split())


def sentence_cut(t,n):
    if len(t)<=n:return t
    part=t[:n]; i=max(part.rfind('. '),part.rfind('؟ '),part.rfind('.'))
    if i>60:return part[:i+1].strip()
    return (t if len(t)<=n*1.8 else part).strip()


def blocks(html):
    out=[]
    for b in BLOCK.finditer(html):
        head=re.search(r'<span class="ins"[^>]*>([^<]*)</span>',b[1]); title=re.search(r'<span class="ins">([^<]*)</span>',b[1])
        hdr=clean(b[1][:b[1].find('</div>')])
        # only the rule text itself: what follows an <h4> sub-heading is a
        # how-to-decide note or a practice line, not the rule box.
        body=b[1]
        # paragraphs under a sub-heading such as "How to decide ..." are a note
        # about the rule, not the rule itself; a real rule section may open with
        # an <h4>, so those paragraphs are kept when nothing else is printed.
        SKIP_H=re.compile(r'how to decide|practice|worked example|check your understanding',re.I)
        segs=re.split(r'<h4 class="bh4">(.*?)</h4>',body,flags=re.S)
        keep=[segs[0]]
        for i in range(1,len(segs),2):
            head_txt=clean(segs[i])
            if not SKIP_H.search(head_txt):
                keep.append(segs[i+1] if i+1<len(segs) else '')
        pre=[clean(x) for x in re.findall(r'<(?:p|li)\b[^>]*>(.*?)</(?:p|li)>',keep[0],re.S)]
        allx=[clean(x) for x in re.findall(r'<(?:p|li)\b[^>]*>(.*?)</(?:p|li)>',''.join(keep),re.S)]
        texts=pre if any(t and not AR.search(t) and len(t.split())>=8 for t in pre) else allx
        ar=[t for t in texts if AR.search(t) and len(t.split())>6]
        en=[t for t in texts if t and not AR.search(t) and len(t.split())>=8]
        def rank(t):
            low=t.lower()
            if low.startswith(('"','“','the text says','✗','✓')):return 3
            if '=' in t or low.startswith(('use ','when ','we use','the ')):return 0
            if t.endswith(('.',':')):return 1
            return 2
        en.sort(key=rank)
        page=re.search(r'\bp(\d{2,3})\b',hdr)
        out.append({'hdr':hdr,'ar':sentence_cut(ar[0],420) if ar else '','en':sentence_cut(en[0],330) if en else '','page':page[1] if page else ''})
    return out


def intro(b):
    """A Grammar Focus section intro, not one of its numbered rules."""
    h=b['hdr'].lower()
    return 'grammar focus' in h and '(continued)' not in h and not re.search(r'\d+\.',h)


def pick(blocks_list,keys):
    for key in keys:
        hits=[b for b in blocks_list if key.lower() in b['hdr'].lower() and b['en']]
        hits=[b for b in hits if not intro(b)]
        if not hits:continue
        hits.sort(key=lambda b:0 if re.search(r'\d+\.',b['hdr']) else 1)
        return hits[0]
    return None



# The book prints several rules in English only. For those, and only those, we
# add our own short Arabic and say so on the line itself.
OUR_AR=[
 ('11. Preposition + relative pronoun',
  'حرف الجر قد يأتي قبل whom أو which في الرسمية، أو يبقى في نهاية الجملة في غير الرسمية. ومع that و who يبقى حرف الجر في النهاية، ولا نحذف الضمير بعد حرف الجر.'),
 ('10. Quantifier + of + whom',
  'بعد فاصلة نستخدم كلمة كمية مثل some أو many أو all أو most + of whom للعاقل، أو of which لغير العاقل. هذه صيغة رسمية.'),
 ('3. Do not repeat the pronoun',
  'لا نعيد الضمير بعد who أو which أو that، لأن الضمير الموصول يحل مكانه: نقول the book that I read، ولا نقول the book that I read it.'),
 ('4. Which verb agrees with which noun',
  'الفعل في الجملة الموصولة يتبع الاسم الذي قبل الضمير: the students who study، و the student who studies.'),
 ('Mixed conditionals',
  'في الشرط المختلط تكون جملة if في زمن والجملة الرئيسية في زمن آخر، لأن كل واحدة منهما تشير إلى وقت مختلف.'),
 ('The ten if-alternatives',
  'هناك عشر صيغ تحل محل if وتحمل المعنى نفسه، ولكل صيغة شكلها ومعناها ومثالها.'),
]
OUR_AR_LABEL='Our Arabic · the book prints this rule in English only'


def our_arabic(block):
    for key,txt in OUR_AR:
        if key.lower() in block['hdr'].lower():
            return ('<p class="bp" dir="rtl" lang="ar">%s<br>'
                    '<small lang="en" dir="ltr">%s</small></p>' % (escape(txt),escape(OUR_AR_LABEL)))
    return ''


CROSS={1:blocks((OUT/'l1'/'grammar.html').read_text()),2:blocks((OUT/'l2'/'grammar.html').read_text())}


L4_KEYS={'had':'Inversion in conditionals','were':'Inversion in conditionals',
 'should':'Inversion in conditionals','in case':'5. Other words that replace if',
 'as long as':'5. Other words that replace if','unless':'5. Other words that replace if',
 'provided that':'5. Other words that replace if','providing':'5. Other words that replace if',
 'even if':'5. Other words that replace if','otherwise':'5. Other words that replace if',
 'but for':'5. Other words that replace if','without':'5. Other words that replace if'}
REL_KEYS={'whom':'3. whom (formal)','whose':'6. whose (possession)','which':'4. which / that (things and animals)',
 'who':'2. who / that (people)','that':'2. who / that (people)','where':'7. Relative adverbs',
 'when':'7. Relative adverbs','why':'7. Relative adverbs'}


def best_block(bl, name):
    """The rule box on this page that best matches the question group's name."""
    words=set(re.findall(r'[a-z]{4,}',name.lower()))
    cand=[b for b in bl if b['en'] and b['ar']] or [b for b in bl if b['en']]
    if not cand:return None
    best,score=None,0
    for b in cand:
        sc=len(words & set(re.findall(r'[a-z]{4,}',b['hdr'].lower())))
        if sc>score:best,score=b,sc
    return best or cand[0]


def route(body, l, bl):
    """Which printed rule box a card in a mixed group belongs to, from its own
    answer and options. Only the book's own boxes are used."""
    a=re.search(r'data-ans="([^"]*)"',body)
    ans=clean(a.group(1)).lower() if a else ''
    opts=' '.join(clean(o) for o in re.findall(r'<span class="ltr">[a-d]</span><span>(.*?)</span>',body,re.S)).lower()
    stem=clean(re.sub(r'<[^>]+>',' ',body)).lower()
    if l==4:
        if 'inverted' in stem or 'inversion' in stem:return pick(bl,['Inversion in conditionals'])
        for k,box in L4_KEYS.items():
            if ans==k or (not ans and k in stem):return pick(bl,[box])
        if ans in REL_KEYS or 'relative' in stem:return pick(CROSS[1],[REL_KEYS.get(ans,'2. who / that (people)')])
        if 'would have' in opts or 'had' in opts:return pick(bl,['4. Third conditional'])
        if 'will' in opts.split() or 'unless' in opts:return pick(bl,['2. First conditional'])
        if 'would' in opts.split():return pick(bl,['3. Second conditional'])
        return pick(bl,['7. Common mistakes'])
    if l==2:
        if re.match(r'^having\b', ans) or 'having' in opts:return pick(bl,['3. Perfect participial phrases'])
        if ans.endswith('ing') or re.search(r'\b\w+ing\b', ans):return pick(bl,['1. Present participial phrases'])
        if ans.endswith('ed') or ans.endswith('en') or 'passive' in stem:return pick(bl,['2. Past participial phrases'])
        if 'adjective' in stem or '-ing or -ed' in stem:return pick(bl,['8. Participial adjectives'])
        return pick(bl,['5. Common mistakes'])
    if l==1:
        if ans in REL_KEYS:return pick(bl,[REL_KEYS[ans]])
        if 'preposition' in stem or ans in ('in','on','at','to','with','for','about','by'):return pick(bl,['11. Preposition + relative pronoun'])
        return pick(bl,[FALLBACK[1]])
    return None


def card_rule(body, l, bl):
    """Pick the rule box a mixed review card belongs to, from its own wording."""
    opts=' '.join(clean(o) for o in re.findall(r'<span class="ltr">[a-d]</span><span>(.*?)</span>',body,re.S)).lower()
    stem=clean(re.sub(r'<[^>]+>',' ',body)).lower()
    if any(w in opts.split() for w in ('who','whom','whose','which','that','where','when')) or 'relative' in stem:
        return pick(CROSS[1],['Tricky points in relative clauses'])
    if l==2 and (re.search(r'\b\w+ing\b',opts) and 'having' in (opts+stem) or 'participle' in stem):
        return pick(CROSS[2],['1. Present participial phrases'])
    return pick(bl,[FALLBACK[l]])


  
# The book prints "... in which أو at which." on p25; the word which wrapped to
# the next line and the text extraction left it behind. Restore the printed word.
WRAP_FIX=[('أو</span> at</p>','أو</span> at which.</p>'),
          ('in which أو at</p>','in which أو at which.</p>')]


def main():
    total=0
    for l in range(1,21):
        p=OUT/f'l{l}'/'grammar.html'
        if not p.is_file():continue
        s=p.read_text(); bl=blocks(s)
        for a,b in WRAP_FIX:s=s.replace(a,b)
        for g in list(GROUP.finditer(s))[::-1]:
            head=re.search(r'<div class="qg-h"><span class="ins"[^>]*>([^<]+)</span>',g[1])
            if not head:continue
            name=clean(head[1])
            if re.search(r'printed prompt',name,re.I):continue
            rule=None
            for key,box in MAP.get(l,[]):
                if key in name.lower():rule=pick(bl,[box]);break
            mixed=('review' in name.lower())
            if not rule and not mixed and l in FALLBACK:rule=pick(bl,[FALLBACK[l]])
            fb=best_block(bl,name)
            if rule and not rule['ar'] and not our_arabic(rule):rule='CARD'
            if not rule:rule='CARD'
            if rule=='CARD':
                cite='From the book · rule box'; en=''; ar=''
            else:
                cite=('From the book · rule box · p%s' % rule['page']) if rule['page'] else 'From the book · rule box'
                en='<p class="bp" dir="ltr"><small>%s</small><br>%s</p>' % (escape(cite),escape(rule['en']))
                ar=('<p class="bp" dir="rtl" lang="ar">%s</p>' % escape(rule['ar'])) if rule['ar'] else ''
            def patch(m):
                nonlocal total
                body=m[3]
                if 'lang="ar"' in body or 'Our note · Why' in body:return m[0]
                use=(route(body,l,bl) or fb) if (mixed or rule=='CARD') else rule
                if not use:return m[0]
                cite=('From the book · rule box · p%s' % use['page']) if use['page'] else 'From the book · rule box'
                en='<p class="bp" dir="ltr"><small>%s</small><br>%s</p>' % (escape(cite),escape(use['en']))
                ar=('<p class="bp" dir="rtl" lang="ar">%s</p>' % escape(use['ar'])) if use['ar'] else our_arabic(use)
                stem=re.search(r'<p\b[^>]*class="stem"[^>]*>.*?</p>',body,re.S)
                if not stem:return m[0]
                body=body[:stem.end()]+ar+en+body[stem.end():]
                total+=1
                return m[1]+body+m[4]
            new=ART.sub(patch,g[1]); s=s[:g.start(1)]+new+s[g.end(1):]
        # cards printed straight after a rule box, with no question group
        covered=[(g.start(1),g.end(1)) for g in GROUP.finditer(s)]
        def ingroup(pos):return any(a<=pos<b for a,b in covered)
        for m in list(ART.finditer(s))[::-1]:
            if ingroup(m.start()):continue
            body=m[3]
            if 'lang="ar"' in body or 'Our note · Why' in body:continue
            prev=None
            for b in BLOCK.finditer(s,0,m.start()):prev=b
            use=None
            if prev:
                pb=blocks(prev.group(0))
                if pb and pb[0]['ar'] and pb[0]['en']:use=pb[0]
            use=use or best_block(bl,'')
            if not use or not use['ar']:continue
            stem=re.search(r'<p\b[^>]*class="stem"[^>]*>.*?</p>',body,re.S)
            if not stem:continue
            cite=('From the book · rule box · p%s' % use['page']) if use['page'] else 'From the book · rule box'
            arp='<p class="bp" dir="rtl" lang="ar">%s</p>' % escape(use['ar'])
            enp='<p class="bp" dir="ltr"><small>%s</small><br>%s</p>' % (escape(cite),escape(use['en']))
            s=s[:m.start(3)]+body[:stem.end()]+arp+enp+body[stem.end():]+s[m.end(3):]
            total+=1
        p.write_text(s,encoding='utf-8')
    print('family-support:',total,'grammar cards given their printed rule line')


if __name__=='__main__':main()
