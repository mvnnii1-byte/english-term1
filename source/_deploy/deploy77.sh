#!/bin/bash
set -e
cd /tmp/repo
git pull -q origin main
rsync -a --delete /downloads/english/page/out/ /tmp/repo/v3/
git add -A
git commit -q -m "review 4: section marks scoped to their lesson, english ui labels" || echo "nothing to commit"
git push -q origin main
echo pushed
sleep 85
for f in exam/unit1-assessments.html exam/unit1.html revision/unit1.html index.html unit1.html app.js l1/skills.html l2/skills.html l1/grammar.html l3/index.html unit1-summative.html mistakes.html; do
  curl -s "https://mvnnii1-byte.github.io/english-term1/v3/$f" -o /tmp/live.html
  if cmp -s /tmp/live.html /downloads/english/page/out/$f; then echo "$f SAME"; else echo "$f DIFF"; fi
done
