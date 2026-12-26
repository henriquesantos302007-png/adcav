#!/bin/bash
# Gera navio-short.mp4. Precisa de: python com numpy, opencv e pillow (PY=...), node com playwright, ffmpeg e "npm i" em d3/.
set -e; cd "$(dirname "$0")"; PY=${PY:-python3}; mkdir -p d3/bg d3/girls
curl -s -o /dev/null localhost:8123/ || { python3 -m http.server 8123 --directory d3 >/dev/null 2>&1 & sleep 1; }
$PY short.py audio; $PY short.py bg
par(){ local p=(); for i in 0 1 2 3; do "$@" $i 4 & p+=($!); done; for x in "${p[@]}"; do wait $x; done; }
bgs(){ (cd d3; node cap.js frames.json $1 $2); }; grl(){ (cd d3; node gcap.js $1 $2); }; seg(){ $PY short.py seg $1 $2; }
[ "$(ls d3/bg | wc -l)" -ge 1768 ] || par bgs
par grl; par seg; $PY short.py join 4; echo FIM
