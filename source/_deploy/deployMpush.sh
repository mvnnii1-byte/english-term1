#!/bin/bash
set -e
cd /tmp/repo
git pull -q origin main
rsync -a --delete /downloads/english/page/out/ /tmp/repo/v3/
# the source travels with every deploy: GitHub is the archive, not this machine
rsync -a --delete --exclude 'out/' --exclude 'audio_cache/' --exclude '__pycache__/' \
      --exclude '*.pdf' --exclude '*.mp3' /downloads/english/page/ /tmp/repo/source/
mkdir -p /tmp/repo/source/_deploy && cp -f /downloads/deployMpush.sh /tmp/repo/source/_deploy/
git add -A
git commit -q -m "units 1-5: revision and exam pages from the printed columns; unit 1 third-review fixes" || echo "nothing to commit"
git push -q origin main
echo pushed
