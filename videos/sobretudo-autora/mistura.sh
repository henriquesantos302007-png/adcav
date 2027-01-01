#!/bin/bash
# voz + música (baixa sob a voz) + efeitos -> audio.m4a em -14 LUFS
cd "$(dirname "$0")"; G='[0:a]aresample=48000,highpass=f=70,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=140:makeup=1.5,volume=3dB,pan=stereo|c0=c0|c1=c0,apad=pad_dur=1.5,asplit[v][k];[1:a]volume=-3dB[m];[m][k]sidechaincompress=threshold=0.03:ratio=5:attack=40:release=450[md];[2:a]volume=-2dB[f];[v][md][f]amix=inputs=3:normalize=0,alimiter=limit=0.9'
J=$(ffmpeg -hide_banner -i narracao.mp3 -i musica.wav -i efeitos.wav -filter_complex "$G,loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json" -t "$(python3 -c "import json;print(json.load(open('tempo.json'))['duracao'])")" -f null - 2>&1 | sed -n '/^{/,/^}/p')
L=$(python3 -c "import json,sys;j=json.loads(sys.argv[1]);print(f\"measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}\")" "$J"); echo "$L"
ffmpeg -v error -y -i narracao.mp3 -i musica.wav -i efeitos.wav -filter_complex "$G,loudnorm=I=-14:TP=-1.5:LRA=11:$L,aresample=48000" -t "$(python3 -c "import json;print(json.load(open('tempo.json'))['duracao'])")" -c:a aac -b:a 192k audio.m4a
ffmpeg -hide_banner -i audio.m4a -af ebur128=peak=true -f null - 2>&1 | tail -12 | grep -E "I:|LRA:|Peak:"
