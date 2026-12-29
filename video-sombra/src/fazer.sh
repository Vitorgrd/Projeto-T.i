#!/bin/bash
# fazer.sh <pasta de trabalho> <saida.mp4>   (4 trechos em paralelo)
S=$1; export SOMBRA_TRABALHO=$1; D=$(dirname "$0"); PY=${PY:-$S/v/bin/python}; mkdir -p $S/t2d; : > $S/t2d/lista.txt; pids=()
P=(0 22 44 66 87.4); for i in 0 1 2 3; do $PY $D/render2d.py $S/t2d/$i.mp4 ${P[i]} ${P[i+1]} & pids+=($!); echo "file '$S/t2d/$i.mp4'" >> $S/t2d/lista.txt; done
$PY $D/audio.py $S/audio || exit 1
for p in "${pids[@]}"; do wait $p || exit 1; done
$PY $D/montar.py $S $S/t2d/lista.txt $2
