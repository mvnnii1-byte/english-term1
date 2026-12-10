#!/bin/bash
set -e
cd /tmp/repo
git pull -q origin main
rsync -a --delete /downloads/english/page/out/ /tmp/repo/v3/
git add -A
git commit -q -m "unit 1: revision and exam pages rebuilt from the printed columns" || echo "nothing to commit"
git push -q origin main
echo pushed
sleep 85
for f in revision/unit1.html exam/unit1.html exam/unit1-assessments.html unit1.html index.html app.js; do
  curl -s "https://mvnnii1-byte.github.io/english-term1/v3/$f" -o /tmp/live.html
  if cmp -s /tmp/live.html /downloads/english/page/out/$f; then echo "$f SAME"; else echo "$f DIFF"; fi
done
