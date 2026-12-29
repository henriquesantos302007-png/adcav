#!/bin/bash
# montar.sh <pasta com fin/, letreiros e mix.wav> <saida.mp4>
set -eu
cd "$1"
ffmpeg -v error -y -framerate 24 -i fin/f%04d.ppm -loop 1 -t 14 -framerate 24 -i galo.png -loop 1 -t 14 -framerate 24 -i tatu.png -loop 1 -t 14 -framerate 24 -i empate.png -i mix.wav -filter_complex "
[0][1]overlay=x='-720*pow(max(0,1-(t-2.0)/0.2),2)':y=930:enable='between(t,2.0,2.9)'[a];
[a][2]overlay=x='720*pow(max(0,1-(t-2.9)/0.2),2)':y=930:enable='between(t,2.9,3.8)'[b];
[b][3]overlay=x=0:y='150-420*pow(max(0,1-(t-11.75)/0.2),2)':enable='gte(t,11.75)'[c];
[c]scale=1080:1920:flags=lanczos,format=yuv420p[v]" -map "[v]" -map 4:a -c:v libx264 -crf 17 -preset medium -c:a aac -b:a 192k -af loudnorm=I=-15:TP=-1.5 -ar 44100 -t 14 -movflags +faststart "$2"
