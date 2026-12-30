"""Acha o tempo de cada fala num áudio pronto (voz da ElevenLabs) e grava audios/<ep>.json.
Uso: python alinhar.py <modelo-whisper> ep1 [ep2 ...]   (pip install faster-whisper)"""
import difflib, json, re, subprocess, sys, unicodedata
from pathlib import Path
import numpy as np
from faster_whisper import WhisperModel
R = Path(__file__).resolve().parent.parent
NUM = {'301': 'trezentoseum', '302': 'trezentosedois', '303': 'trezentosetres', '304': 'trezentosequatro', '24': 'vinteequatro'}
def norm(s):
    s = unicodedata.normalize('NFD', s.lower())
    for a, b in NUM.items(): s = s.replace(a, b)
    return re.sub('[^a-z]', '', s)
m = WhisperModel(sys.argv[1], device='cpu', cpu_threads=4, compute_type='int8')
for ep in sys.argv[2:]:
    b = subprocess.run(['ffmpeg','-v','error','-i',str(R/f'audios/{ep}.mp3'),'-ar','16000','-ac','1','-f','f32le','-'], capture_output=True, check=True).stdout
    x = np.frombuffer(b, np.float32)
    segs, _ = m.transcribe(x, language='pt', beam_size=3, word_timestamps=True)
    ws = [w for s in segs for w in s.words]
    print(ep, round(len(x)/16000, 1), 's |', ''.join(w.word for w in ws).strip())
    dito, dono, quando = '', [], []
    for i, w in enumerate(ws):
        n = norm(w.word); dito += n; dono += [i]*len(n); quando += [w.start+(w.end-w.start)*j/max(1,len(n)) for j in range(len(n))]
    linhas = [l.replace('//', '').strip() for l in (R/f'roteiros/{ep}.txt').read_text().splitlines() if l.strip()]
    rot = ''.join(map(norm, linhas)); mapa, hora = {}, {}
    sm = difflib.SequenceMatcher(None, rot, dito, autojunk=False)
    for a, c, n in sm.get_matching_blocks():
        for j in range(n): mapa[a+j] = dono[c+j]; hora[a+j] = quando[c+j]
    print('   igual ao roteiro:', f'{sm.ratio():.1%}')
    out, p = [], 0
    for l in linhas:
        n = len(norm(l)); k = [mapa[i] for i in range(p, p+n) if i in mapa]
        pal, c = [], p                      # começo de cada palavra do roteiro
        for w in l.split(): pal.append(next((round(hora[i], 2) for i in range(c, p+n) if i in hora), pal[-1] if pal else 0)); c += len(norm(w))
        p += n
        out.append({'texto': l, 'ini': round(ws[min(k)].start, 3), 'fim': round(ws[max(k)].end, 3), 'pal': pal})
    # ajusta as bordas ao silêncio real
    q = 160; e = np.array([np.sqrt((x[i:i+q]**2).mean()) for i in range(0, len(x)-q, q)]); som = e > max(.006, e.max()*.03)
    for a, c in zip(out, out[1:]):
        i0, i1 = int((a['fim']-.35)*100), int((c['ini']+.35)*100); best = (0, 0, 0); s = None
        for i in range(max(0, i0), min(i1, len(som))+1):
            if i < min(i1, len(som)) and not som[i]: s = i if s is None else s
            elif s is not None:
                if i-s > best[0]: best = (i-s, s, i)
                s = None
        if best[0] >= 12: a['fim'], c['ini'] = best[1]/100, best[2]/100
    nz = np.flatnonzero(som); out[0]['ini'] = 0.0; out[-1]['fim'] = round(nz[-1]/100+.05, 2)
    (R/f'audios/{ep}.json').write_text(json.dumps(out, ensure_ascii=False, indent=1))
    for o in out: print(f"   {o['ini']:6.2f} {o['fim']:6.2f} {o['texto'][:60]}")
