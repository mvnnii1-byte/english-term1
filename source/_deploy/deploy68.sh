#!/bin/bash
set -e
cd /tmp/repo
git pull -q origin main
rsync -a --delete /downloads/english/page/out/ /tmp/repo/v3/
git add -A
git commit -q -m "one legend line under every lesson vocabulary list" || echo "nothing to commit"
git push -q origin main
echo pushed
sleep 85
for f in l15/vocab.html l6/vocab.html l1/vocab.html; do
  curl -s "https://mvnnii1-byte.github.io/english-term1/v3/$f" -o /tmp/live.html
  if cmp -s /tmp/live.html /downloads/english/page/out/$f; then echo "$f SAME"; else echo "$f DIFF"; fi
done
n=0
for les in l1 l2 l3 l4 l5 l6 l7 l8 l9 l10 l11 l12 l13 l14 l15 l16 l17 l18 l19 l20; do
  c=$(curl -s "https://mvnnii1-byte.github.io/english-term1/v3/$les/vocab.html" | grep -o 'class="srcnote"' | wc -l)
  echo "LIVE $les notes=$c"
  if [ "$c" -ge 1 ]; then n=$((n+1)); fi
done
echo "LIVE lessons with note: $n/20"
