#!/bin/bash
# Gera o Short de um episodio: ./render.sh bermudas  -> bermudas/bermudas-short.mp4
# Precisa de python com numpy, opencv e pillow (PY=...), node com playwright, ffmpeg e "npm i" em d3/.
set -e; cd "$(dirname "$0")"; E=$1; PY=${PY:-python3}; mkdir -p $E/bg
curl -sf -o /dev/null localhost:8123/d3/kit.js || { python3 -m http.server 8123 >/dev/null 2>&1 & S=$!; trap 'kill $S' EXIT; sleep 1; }
m(){ (cd $E; $PY ../motor.py "$@"); }
par(){ local p=(); for i in 0 1 2 3; do "$@" $i 4 & p+=($!); done; for x in "${p[@]}"; do wait $x; done; }
bgs(){ node d3/cap.js $E $1 $2; }; seg(){ m seg $1 $2; }
$PY vozes.py confere $E   # para aqui se a voz nao for a fixa do canal
m audio; m bg; rm -f $E/bg/*; par bgs; [ ! -f $E/pos.py ] || (cd $E; $PY pos.py); par seg; m join 4 bruto.mp4
ffmpeg -y -v error -i $E/bruto.mp4 -c:v libx264 -crf 22 -preset fast -pix_fmt yuv420p -c:a copy -movflags +faststart $E/$E-short.mp4; rm $E/bruto.mp4 $E/seg*.mp4 $E/bg/*; echo FIM
