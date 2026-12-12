# -*- coding: utf-8 -*-
"""Copy printed table cells to matching cards. Retain unmatched printed rows.

Dictionary additions are separate, and never replace printed values. Work on
HTML spans so the original Arabic, definition, example and audio stay intact.
"""
import json, re
from collections import Counter, defaultdict
from html import escape
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse

HERE = Path(__file__).resolve().parent

class Divs(HTMLParser):
    def __init__(self, source):
        super().__init__(convert_charrefs=False)
        self.starts = [0] + [m.end() for m in re.finditer('\n', source)]
        self.stack, self.cards, self.sections = [], [], []
        self.feed(source)
        self.close()

    def handle_starttag(self, tag, attrs):
        if tag != 'div': return
        attrs = dict(attrs)
        cl = attrs.get('class', '').split()
        row, col = self.getpos()
        start = self.starts[row-1] + col
        section = self.stack[-1]['sec'] if self.stack else None
        if 'tb' in cl:
            section = attrs.get('id')
        self.stack.append(dict(start=start, attrs=attrs, cl=cl, sec=section,
                               is_card='vw' in cl, child_end={}))

    def handle_endtag(self, tag):
        if tag != 'div' or not self.stack: return
        node = self.stack.pop()
        row, col = self.getpos()
        node['close'] = self.starts[row-1] + col
        node['end'] = node['close'] + len('</div>')
        if self.stack:
            for cl in node['cl']:
                self.stack[-1]['child_end'][cl] = node['end']
        if node['is_card']: self.cards.append(node)
        elif 'tb' in node['cl']: self.sections.append(node)


def read(name):
    return json.loads((HERE / name).read_text(encoding='utf-8'))


def valid(v):
    return bool(v.strip() and v.strip() not in {'-', '–', '—'})


def render_field(cl, label, value, source=None):
    url = ''
    if source:
        publisher, url = source
        expected = {'Longman':'www.ldoceonline.com', 'Merriam-Webster':'www.merriam-webster.com', 'Cambridge':'dictionary.cambridge.org'}
        assert urlparse(url).scheme == 'https' and urlparse(url).hostname == expected[publisher]
        label += {'Merriam-Webster':'*','Longman':'†','Cambridge':'‡'}[publisher]
    provenance = '' if not source else f' data-src="dict" data-source-url="{escape(url, quote=True)}"'
    return f'<span class="{cl}"{provenance}><b>{escape(label)}</b> {value}</span>'


def main():
    printed = read('wftables.json')
    definitions = read('vocab-book-definitions.json')
    cross = read('vocab-book-cross.json')
    reviewed = read('vocab-reviewed.json')
    families = read('vocab-longman.json')
    reviewed_families = read('vocab-family-reviewed.json')
    totals, results = Counter(), {}
    for n, t in sorted(printed.items(), key=lambda x: int(x[0])):
        p = HERE / 'out' / f'l{n}' / 'vocab.html'
        s = p.read_text(encoding='utf-8')
        parsed = Divs(s)
        syn = {r[0].strip().lower():r[1:3] for r in t['syn']}
        fam = {r[0].strip().lower():dict(zip(('noun','adj','adv'),r[1:4])) for r in t['wf']}
        by_section = defaultdict(list)
        matched = defaultdict(set)
        updates, stats = [], Counter()
        for card in parsed.cards:
            section = card['sec']
            word = card['attrs'].get('data-w', '').strip().lower()
            if section in {'tsyn','twf'}:
                by_section[section].append(card)
                continue
            if not word: continue
            if 'vtop' not in card['child_end']: continue
            stats['cards'] += 1
            book, dictionary = [], []
            review = reviewed.get(n, {}).get(word, {})
            other = cross.get(n, {}).get(word, {})
            def from_page(markup, row):
                page = int(row['page'])
                return markup.replace('><b>', f' data-book-page="{page}" title="Explanation Book, p{page}"><b>', 1)
            for idx, (label,cl) in enumerate((('syn','vxs'),('ant','vxa'))):
                value = syn.get(word, ('',''))[idx]
                if valid(value):
                    book.append(render_field(cl,label,escape(value)))
                    matched['tsyn'].add(word)
                    stats[label] += 1
                elif (row := other.get('syn')) and valid(row['values'][idx]):
                    heading = label + " (" + row["headword"] + ")" if row.get("label_headword") else label
                    book.append(from_page(render_field(cl,heading,escape(row['values'][idx])),row))
                    stats[label] += 1
                elif review.get(label):
                    entry = review[label]
                    dictionary.append(render_field(cl,label,escape(entry['value']),(entry.get('publisher','Merriam-Webster'),entry['url'])))
                    stats[label] += 1
            data = fam.get(word, {})
            forms = [(k,v) for k,v in data.items() if valid(v)]
            if forms: matched['twf'].add(word)
            familyrow = other.get('wf') if not forms else None
            if familyrow:
                forms = [(k,v) for k,v in zip(('noun','adj','adv'),familyrow['values']) if valid(v)]
            family = reviewed_families.get(n, {}).get(word) or families.get(word, {})
            if not forms:
                forms = [(k,family[k]) for k in ('noun','adj','verb','adv') if family.get(k)]
                familysource = (family.get('publisher','Longman'),family['url']) if forms else None
            else:
                familysource = None
            if forms:
                value = '; '.join(f'<i>{k}</i> {escape(v)}' for k,v in forms)
                label = 'family'
                if familyrow and familyrow.get('label_headword'):
                    label += ' (' + familyrow['headword'] + ')'
                line = render_field('vxf',label,value,familysource)
                (dictionary if familysource else book).append(from_page(line,familyrow) if familyrow else line)
                stats['family'] += 1
            stats['book'] += bool(book)
            stats['dictionary'] += bool(dictionary)
            stats['both'] += bool(book and dictionary)
            stats['empty'] += not (book or dictionary)
            place = card['child_end'].get('dfn', card['close'])
            addition = ''
            if 'dfn' not in card['child_end'] and (item := definitions.get(n, {}).get(word)):
                page = int(item['page'])
                addition += f'<div class="dfn" data-src="book" data-book-page="{page}" title="Explanation Book, p{page}">{escape(item["definition"])}</div>'
                stats['definitions_added'] += 1
            if book or dictionary:
                addition += '<div class="vx">'+''.join(book+dictionary)+'</div>'
            if addition:
                updates.append((place, place, addition))
        for section in parsed.sections:
            sid = section['attrs'].get('id')
            if sid not in {'tsyn','twf'}: continue
            rows = by_section[sid]
            discard = [r for r in rows if r['attrs'].get('data-w','').strip().lower() in matched[sid]]
            if not discard: continue
            stats['folded_rows'] += len(discard)
            count = len(rows)-len(discard)
            chip = re.search(r'<a\b[^>]*href="#'+sid+r'"[^>]*>.*?</a>', s, re.S)
            if chip:
                label = re.sub(r'(<span class="n">)\d+',rf'\g<1>{count}',chip[0],count=1) if count else ''
                updates.append((chip.start(),chip.end(),label))
            if not count:
                updates.append((section['start'],section['end'],''))
            else:
                ins = re.search(r'(?<=<span class="ins">)\d+(?= words ·)',s[section['start']:rows[0]['start']])
                if ins: updates.append((section['start']+ins.start(),section['start']+ins.end(),str(count)))
                updates.extend((r['start'],r['end'],'') for r in discard)
        if stats['dictionary']:
            m = re.search(r'<div class="vlist"[^>]*>',s)
            if m:
                leg='<div class="vxleg">* Merriam-Webster · † Longman · Unmarked: book</div>'
                if any('dictionary.cambridge.org/' in text for _, _, text in updates):
                    leg = leg.replace(' · Unmarked:', ' · ‡ Cambridge · Unmarked:')
                updates.append((m.start(), m.start(), leg))
        right = len(s)
        for start,end,replacement in sorted(updates,reverse=True):
            assert end<=right, (n,start,end,right)
            assert (start==end or s[start:end].startswith(('<a ', '<div ')) or s[start:end].isdigit())
            s=s[:start]+replacement+s[end:]
            right=start
        p.write_text(s,encoding='utf-8')
        totals.update(stats)
        results[n]=dict(stats)
    (HERE/'out'/'vocab-counts.json').write_text(json.dumps({'totals':totals,'lessons':results},indent=2)+'\n')
    print('vocab-line:', dict(totals))

if __name__ == '__main__':
    main()
