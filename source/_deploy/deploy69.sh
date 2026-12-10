#!/bin/bash
set -e
cd /tmp/repo
git pull -q origin main
rsync -a --delete /downloads/english/page/out/ /tmp/repo/v3/
git add -A
git commit -q -m "review 4: grades, section done, next section/lesson, contrast, mobile type, titles" || echo "nothing to commit"
git push -q origin main
echo pushed
sleep 85
for f in l1/grammar.html l2/grammar.html l3/index.html l1/skills.html unit1-summative.html app.js; do
  curl -s "https://mvnnii1-byte.github.io/english-term1/v3/$f" -o /tmp/live.html
  if cmp -s /tmp/live.html /downloads/english/page/out/$f; then echo "$f SAME"; else echo "$f DIFF"; fi
done
