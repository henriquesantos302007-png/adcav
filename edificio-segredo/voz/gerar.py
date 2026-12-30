"""Gera a narração. Uso: python gerar.py <pasta-dos-modelos> [ep1 ep2 ...]
Cada linha do roteiro é uma fala; "//" no fim pede pausa longa.
Preparar: pip install kokoro-onnx soundfile; baixar kokoro-v1.0.onnx e voices-v1.0.bin de
https://github.com/thewh1teagle/kokoro-onnx/releases/tag/model-files-v1.0 (não vão para o git)."""
import json, subprocess, sys, tempfile
from pathlib import Path
import numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
R = Path(__file__).resolve().parent.parent
C = json.loads((R/'voz/voz.json').read_text())['reserva']
M = Path(sys.argv[1])
k = Kokoro(str(M/'kokoro-v1.0.onnx'), str(M/'voices-v1.0.bin'))
for ep in sys.argv[2:] or sorted(p.stem for p in (R/'roteiros').glob('*.txt')):
    out, tempos, n = [], [], 0
    for l in (R/f'roteiros/{ep}.txt').read_text().splitlines():
        if not l.strip(): continue
        longa = l.rstrip().endswith('//')
        a, sr = k.create(l.replace('//', '').strip(), voice=C['voz'], speed=C['velocidade'], lang=C['idioma'])
        z = np.zeros(int(sr*C['pausa_longa_s' if longa else 'pausa_curta_s']), dtype=np.float32)
        tempos.append({'texto': l.replace('//', '').strip(), 'ini': round(n/sr, 3), 'fim': round((n+len(a))/sr, 3)})
        out += [a, z]; n += len(a)+len(z)
    w = np.concatenate(out)
    with tempfile.NamedTemporaryFile(suffix='.wav') as t:
        sf.write(t.name, w, sr)
        subprocess.run(['ffmpeg','-v','error','-y','-i',t.name,'-af','loudnorm=I=-16:TP=-1.5','-ar','44100','-b:a','160k',str(R/f'audios/alex/{ep}.mp3')], check=True)
    (R/f'audios/alex/{ep}.json').write_text(json.dumps(tempos, ensure_ascii=False, indent=1))
    print(ep, round(len(w)/sr, 1), 's')
