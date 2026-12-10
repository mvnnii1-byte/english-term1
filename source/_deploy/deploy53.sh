#!/bin/bash
set -e
cd /tmp/repo
git pull -q origin main
rsync -a --delete /downloads/english/page/out/ /tmp/repo/v3/
git add -A
git commit -q -m "l9-l20+l19 arabic audited against the printed cells; full book cells restored" || echo "nothing to commit"
git push -q origin main
echo pushed
sleep 85
for f in l1/vocab.html l5/vocab.html l9/vocab.html l13/vocab.html l17/vocab.html l20/vocab.html l19/vocab.html; do
  curl -s "https://mvnnii1-byte.github.io/english-term1/v3/$f" -o /tmp/live.html
  if cmp -s /tmp/live.html /downloads/english/page/out/$f; then echo "$f SAME"; else echo "$f DIFF"; fi
done
curl -s "https://mvnnii1-byte.github.io/english-term1/v3/l9/vocab.html" > /tmp/live9.html
python3 - <<'PY'
import re
s=open('/tmp/live9.html',encoding='utf-8').read()
for w in ['carry forward','devotion','impress','significant','tourist']:
    i=s.find('data-w="%s"'%w); seg=s[i:i+900]
    a=re.search(r'<span class="arv">([^<]*)</span>',seg)
    print('LIVE',w,'|',(a.group(1) if a else '?'),'|','Our Arabic' if '>Our Arabic<' in seg else 'From the book')
PY
