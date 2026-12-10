#!/bin/bash
set -e
cd /tmp/repo
git pull -q origin main
rsync -a --delete /downloads/english/page/out/ /tmp/repo/v3/
git add -A
git commit -q -m "units 1-5: revision and exam pages from the printed columns; unit 1 third-review fixes" || echo "nothing to commit"
git push -q origin main
echo pushed
