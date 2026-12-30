#!/bin/bash
# ../leve.sh N saida.mp4 : comprime os pedacos (4 de cada vez), junta com o som e deixa o ficheiro leve
set -e; mkdir -p seg-leve
seq 0 $(($1-1)) | xargs -P4 -I{} sh -c '[ seg-leve/{}.mp4 -nt seg{}.mp4 ] || { ffmpeg -v error -y -i seg{}.mp4 -vf hqdn3d=5:4:9:7 -c:v libx264 -preset medium -crf 30 -threads 1 -an seg-leve/t{}.mp4 && mv seg-leve/t{}.mp4 seg-leve/{}.mp4; }'
for i in $(seq 0 $(($1-1))); do echo "file 'seg-leve/$i.mp4'"; done > l.txt
ffmpeg -y -v error -f concat -i l.txt -i mix.wav -c:v copy -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 48000 -c:a aac -b:a 192k -movflags +faststart -shortest "$2"
