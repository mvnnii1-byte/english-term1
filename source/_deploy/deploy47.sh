#!/bin/sh
set -e
cd /tmp/repo || exit 1
T=$(cat /tmp/tok.txt)
git pull -q --rebase "https://x:$T@github.com/mvnnii1-byte/english-term1.git" main
rsync -a --delete /downloads/english/page/out/ v3/
git add -A
git -c user.email=a@b -c user.name=agent commit -qm "chapter and lesson opener images follow their own ratio (no side bars); questions with identical stems show their group heading" || echo nothing
git push -q "https://x:$T@github.com/mvnnii1-byte/english-term1.git" HEAD:main
echo pushed
sleep 85
U="https://mvnnii1-byte.github.io/english-term1/v3"
for f in story/ch1.html l1/index.html l5/vocab.html qbank.json app.js; do
  if curl -s "$U/$f" | cmp -s - v3/$f; then echo "SAME $f"; else echo "DIFF $f"; fi
done
echo "live figopen rule: $(curl -s $U/css/app.css 2>/dev/null | grep -c 'figopen img{width:100%;max-width:1200px;height:auto;max-height:none')"
echo "live amb count: $(curl -s $U/qbank.json | grep -o '5.vocab.83[^}]*' | head -c 200)"
