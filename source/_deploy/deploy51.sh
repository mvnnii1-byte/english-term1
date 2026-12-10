#!/bin/bash
set -e
TOK=$(cat /tmp/tok.txt)
cd /tmp/repo
git pull -q origin main
rsync -a --delete /downloads/english/page/out/ /tmp/repo/v3/
git add -A
git commit -q -m "vocab note reworded; l5 arabic labels audited against the printed cells" || echo "nothing to commit"
git push -q origin main
echo pushed
sleep 85
for f in l1/vocab.html l5/vocab.html; do
  curl -s "https://mvnnii1-byte.github.io/english-term1/v3/$f" -o /tmp/live.html
  if cmp -s /tmp/live.html /downloads/english/page/out/$f; then echo "$f SAME"; else echo "$f DIFF"; fi
done
curl -s "https://mvnnii1-byte.github.io/english-term1/v3/l1/vocab.html" | grep -c "our own translation" || true
curl -s "https://mvnnii1-byte.github.io/english-term1/v3/l5/vocab.html" | grep -o 'data-w="online"[^§]\{0,600\}' | grep -o '>Our Arabic<\|>From the book<\|عبر منصات الإنترنت' | head -5
