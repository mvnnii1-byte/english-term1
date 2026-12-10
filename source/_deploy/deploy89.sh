#!/bin/bash
set -e
cd /tmp/repo
git pull -q origin main
rsync -a --delete /downloads/english/page/out/ /tmp/repo/v3/
git add -A
git commit -q -m "units 1-5: revision and exam pages from the printed columns; final by-eye answer pass: units 2-5 assessments" || echo "nothing to commit"
git push -q origin main
echo pushed
sleep 85
for f in revision/unit1.html revision/unit2.html revision/unit3.html revision/unit4.html revision/unit5.html \
         exam/unit1.html exam/unit2.html exam/unit3.html exam/unit4.html exam/unit5.html \
         exam/unit1-assessments.html exam/unit2-assessments.html exam/unit3-assessments.html exam/unit4-assessments.html exam/unit5-assessments.html unit1.html unit2.html unit3.html unit4.html unit5.html index.html app.js; do
  curl -s "https://mvnnii1-byte.github.io/english-term1/v3/$f" -o /tmp/live.html
  if cmp -s /tmp/live.html /downloads/english/page/out/$f; then echo "$f SAME"; else echo "$f DIFF"; fi
done
