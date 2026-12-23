N=$(node -p "Math.round(require('./tl.json').dur*60)"); K=16; S=$(( (N+K-1)/K ))
seq 0 $((K-1)) | xargs -P 4 -I{} sh -c "node render.mjs \$(({}*$S)) \$((({}+1)*$S)) seg/s\$(printf %02d {}).mp4 || echo FALHA {}"
ls seg/s*.mp4 | sed "s/.*\//file '/;s/$/'/" > seg/l.txt
ffmpeg -v error -y -f concat -safe 0 -i seg/l.txt -i ../final.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -movflags +faststart -shortest ../video.mp4 && echo PRONTO
