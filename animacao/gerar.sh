#!/bin/bash
# gera luta-tiktok.mp4 (4 partes em paralelo + áudio)
set -e; cd "$(dirname "$0")"; T=$(mktemp -d); python3 audio.py $T/a.wav; P=()
for i in 0 1 2 3; do node render.js $T/$i.mp4 seg $i 4 & P+=($!); echo "file '$T/$i.mp4'" >> $T/l; done
for p in ${P[@]}; do wait $p; done
ffmpeg -y -loglevel error -f concat -safe 0 -i $T/l -i $T/a.wav -c:v copy -c:a aac -b:a 192k -movflags +faststart luta-tiktok.mp4; rm -r $T
