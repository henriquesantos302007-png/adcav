#!/bin/bash
# quadros + audio.m4a -> video.mp4 (brilho suave, vinheta, leve granulado)
cd "$(dirname "$0")"; EXTRA=("${@:2}")
ffmpeg -v error -y -framerate 24 -i quadros/%05d.jpg -i audio.m4a "${EXTRA[@]}" -filter_complex "[0:v]format=gbrp,split[a][b];[b]scale=480:-2,colorlevels=rimin=.62:gimin=.62:bimin=.62,gblur=sigma=9,scale=1920:1080[g];[a][g]blend=all_mode=screen:all_opacity=.28,eq=saturation=1.06:contrast=1.03,vignette=PI/5.5,noise=alls=1:allf=t,format=yuv420p[v]" -map "[v]" -map 1:a -c:v libx264 -preset medium -crf 24 -maxrate 5M -bufsize 10M -g 96 -c:a copy -movflags +faststart -shortest "${1:-video.mp4}"
