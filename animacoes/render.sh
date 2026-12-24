#!/bin/bash
# Gera o Short de um episodio: ../render.sh saida.mp4 (dentro da pasta do episodio; "npm i" em d3/ antes).
# Precisa de python com numpy, opencv e pillow (PY=...), node com playwright e ffmpeg.
set -e; PY=${PY:-python3}; M="$(dirname "$0")/motor.py"; mkdir -p d3/bg; P=${PORT:-8123}
curl -sf -o /dev/null localhost:$P/world.js || { python3 -m http.server $P --directory d3 >/dev/null 2>&1 & S=$!; trap 'kill $S' EXIT; sleep 1; }
par(){ local p=(); for i in 0 1 2 3; do "$@" $i 4 & p+=($!); done; for x in "${p[@]}"; do wait $x; done; }
bgs(){ (cd d3; node cap.js frames.json $1 $2); }; seg(){ $PY $M seg $1 $2; }
$PY $M audio; $PY $M bg; par bgs; par seg; $PY $M join 4 $1; echo FIM
