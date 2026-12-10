#!/bin/sh
set -e
cd /tmp/repo || exit 1
T=$(cat /tmp/tok.txt)
git pull -q --rebase "https://x:$T@github.com/mvnnii1-byte/english-term1.git" main
rsync -a --delete /downloads/english/page/out/ v3/
git add -A
git -c user.email=a@b -c user.name=agent commit -qm "Arabic we wrote ourselves (footnote glosses, answer meanings) is tagged Our Arabic" || echo nothing
git push -q "https://x:$T@github.com/mvnnii1-byte/english-term1.git" HEAD:main
echo pushed
sleep 85
U="https://mvnnii1-byte.github.io/english-term1/v3"
for f in l9/reading.html l10/reading.html l14/reading.html l1/skills.html l1/vocab.html; do
  if curl -s "$U/$f" | cmp -s - v3/$f; then echo "SAME $f"; else echo "DIFF $f"; fi
done
echo "live tags on l9: $(curl -s $U/l9/reading.html | grep -c '>Our Arabic<')"
echo "live tags on l1/skills: $(curl -s $U/l1/skills.html | grep -o '>Our Arabic<' | wc -l)"
