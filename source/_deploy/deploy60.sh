#!/bin/bash
set -e
cd /tmp/repo
git pull -q origin main
rsync -a --delete /downloads/english/page/out/ /tmp/repo/v3/
git add -A
git commit -q -m "l7 arabic audited against the printed cells" || echo "nothing to commit"
git push -q origin main
echo pushed
sleep 85
for f in l7/vocab.html l6/vocab.html l1/vocab.html; do
  curl -s "https://mvnnii1-byte.github.io/english-term1/v3/$f" -o /tmp/live.html
  if cmp -s /tmp/live.html /downloads/english/page/out/$f; then echo "$f SAME"; else echo "$f DIFF"; fi
done
curl -s "https://mvnnii1-byte.github.io/english-term1/v3/l7/vocab.html" > /tmp/live7.html
python3 - <<'PY'
import re
s=open('/tmp/live7.html',encoding='utf-8').read()
for w in ['cardiovascular','emotional regulation','predictor','driven by screen time','allow ... to']:
    i=s.find('data-w="%s"'%w); seg=s[i:i+900]
    a=re.search(r'<span class="arv">([^<]*)</span>',seg)
    print('LIVE',w,'|',(a.group(1) if a else '?'))
PY
