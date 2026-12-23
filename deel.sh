#!/bin/bash
# Zet een video + thumbnail op de aparte tak "videos" (alleen de laatste blijft staan) en toont de links
# gebruik: bash deel.sh video.mp4 thumbnail.png
set -e; V=$(realpath "$1"); T=$(realpath "$2"); cd "$(dirname "$0")"; U=$(git remote get-url origin)
S=$(date +%Y%m%d%H%M); D=$(mktemp -d); cp "$V" $D/ooki_$S.mp4; cp "$T" $D/ooki_$S.png; cd $D
git init -q -b videos; git add .; git -c user.name=Ooki -c user.email=ooki@users.noreply.github.com commit -qm "Ooki $S"
git push -q -f "$U" videos
echo "https://raw.githubusercontent.com/ookitheowl-hue/ooki-videos/videos/ooki_$S.mp4"; echo "https://raw.githubusercontent.com/ookitheowl-hue/ooki-videos/videos/ooki_$S.png"
