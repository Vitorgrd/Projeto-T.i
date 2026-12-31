#!/bin/bash
# fazer.sh <pasta de trabalho> <saida.mp4>   (4 trechos em paralelo)
# EP=2 ou EP=3 no ambiente gera o episódio 2 ou 3
export EP=${EP:-1}; if [ $EP = 1 ]; then AU=audio; X=; P=(0.5 22 44 66 87.4); else AU=audio$EP; X=$EP; P=(0.5 24 48 72 96.6); fi; [ $EP = 3 ] && P=(0.5 19 37.5 56 74)
S=$1; export SOMBRA_TRABALHO=$1; D=$(dirname "$0"); PY=${PY:-$S/v/bin/python}; mkdir -p $S/t2d; : > $S/t2d/lista.txt; pids=()
$PY $D/thumb$X.py $S/t2d/thumb.png || exit 1   # capa no primeiro meio segundo, por cima da abertura
ffmpeg -v error -y -loop 1 -framerate 24 -i $S/t2d/thumb.png -frames:v 12 -vf format=yuv444p -c:v libx264 -preset veryfast -crf 12 $S/t2d/capa.mp4 || exit 1
echo "file '$S/t2d/capa.mp4'" >> $S/t2d/lista.txt
for i in 0 1 2 3; do $PY $D/render2d.py $S/t2d/$i.mp4 ${P[i]} ${P[i+1]} & pids+=($!); echo "file '$S/t2d/$i.mp4'" >> $S/t2d/lista.txt; done
$PY $D/audio$X.py $S/$AU || exit 1
for p in "${pids[@]}"; do wait $p || exit 1; done
$PY $D/montar.py $S $S/t2d/lista.txt $2
