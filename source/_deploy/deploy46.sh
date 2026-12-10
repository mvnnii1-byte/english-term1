#!/bin/sh
set -e
cd /tmp/repo || exit 1
T=$(cat /tmp/tok.txt)
git pull -q --rebase "https://x:$T@github.com/mvnnii1-byte/english-term1.git" main
rsync -a --delete /downloads/english/page/out/ v3/
git add -A
git -c user.email=a@b -c user.name=agent commit -qm "quiz shows the questions available and a review quiz when none are fresh; answered counter repaints after each answer; redo says it leaves the list" || echo nothing
git push -q "https://x:$T@github.com/mvnnii1-byte/english-term1.git" HEAD:main
echo pushed
sleep 85
U="https://mvnnii1-byte.github.io/english-term1/v3"
for f in app.js quiz.html l1/skills.html; do
  if curl -s "$U/$f" | cmp -s - v3/$f; then echo "SAME $f"; else echo "DIFF $f"; fi
done
echo "live sub: $(curl -s $U/quiz.html | grep -o 'dsub\">[^<]*' | head -1)"
echo "live paint: $(curl -s $U/app.js | grep -c __paint)"
echo "live leaves: $(curl -s $U/app.js | grep -c 'leaves the list')"
