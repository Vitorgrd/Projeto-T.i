#!/bin/bash
# render.sh PASTA_QUADROS [episodios...]  -> retoma de onde parou
cd "$(dirname "$0")"; PY=${PY:-python3}; D=$1; shift; mkdir -p "$D" ../videos
for e in "${@:-1 2 3}"; do for ep in $e; do
  N=$($PY -c "import json;print(json.load(open('../audio/ep$ep.json'))['frames'])")
  PCT=90 $PY film.py $ep "$D/$ep" all > "$D/log$ep" 2>&1
  echo "ep$ep quadros: $(ls "$D/$ep" | wc -l)/$N"; $PY pos.py $ep "$D/$ep" ../videos/ep$ep.mp4
done; done
