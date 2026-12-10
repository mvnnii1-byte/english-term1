#!/bin/sh
set -e
cd /tmp/repo || exit 1
T=$(cat /tmp/tok.txt)
git pull -q --rebase "https://x:$T@github.com/mvnnii1-byte/english-term1.git" main
rsync -a --delete /downloads/english/page/out/ v3/
git add -A
git -c user.email=a@b -c user.name=agent commit -qm "summative options are separate buttons; listening recordings read only the printed text; story and converted reading answers marked ours; l1 synonyms table one row per word; book debris out of stems and passages" || echo nothing
git push -q "https://x:$T@github.com/mvnnii1-byte/english-term1.git" HEAD:main
echo pushed
sleep 85
U="https://mvnnii1-byte.github.io/english-term1/v3"
for f in unit1-summative.html l1/vocab.html l1/listening.html l2/listening.html l3/listening.html l4/listening.html story/ch6.html story/ch1.html l2/reading.html l13/reading.html l17/reading.html l5/reading.html app.js; do
  if curl -s "$U/$f" | cmp -s - v3/$f; then echo "SAME $f"; else echo "DIFF $f"; fi
done
echo "live Q06 buttons: $(curl -s $U/unit1-summative.html | grep -o 'data-q="1.5.1.6"' | wc -l)"
echo "live syn rows: $(curl -s $U/l1/vocab.html | grep -o 'data-l="Word"' | wc -l)"
echo "live l1 dur: $(curl -s $U/l1/listening.html | grep -o 'Full recording · [0-9:]*' | head -1)"
echo "live ours: $(curl -s $U/story/ch1.html | grep -o 'Our answer' | wc -l)"
