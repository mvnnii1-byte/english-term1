#!/bin/sh
set -e
cd /tmp/repo || exit 1
T=$(cat /tmp/tok.txt)
git pull -q --rebase "https://x:$T@github.com/mvnnii1-byte/english-term1.git" main
rsync -a --delete /downloads/english/page/out/ v3/
git add -A
git -c user.email=a@b -c user.name=agent commit -qm "l1 vocab: celebrity, feed, highlight carry our own Arabic; every vocab table explains the two marks" || echo nothing
git push -q "https://x:$T@github.com/mvnnii1-byte/english-term1.git" HEAD:main
echo pushed
sleep 85
U="https://mvnnii1-byte.github.io/english-term1/v3"
curl -s "$U/l1/vocab.html" | cmp -s - v3/l1/vocab.html && echo "SAME l1/vocab.html" || echo "DIFF l1/vocab.html"
echo "live Our Arabic cards: $(curl -s $U/l1/vocab.html | grep -o '>Our Arabic<' | wc -l)"
echo "live note: $(curl -s $U/l1/vocab.html | grep -c 'Our Arabic = our own translation')"
