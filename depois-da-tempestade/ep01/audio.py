"""Gera narração (Piper), música e efeitos. Uso: audio.py <modelo.onnx> <pasta_saida>"""
import sys, json, wave, pathlib, numpy as np
from piper import PiperVoice, SynthesisConfig
here = pathlib.Path(__file__).parent; out = pathlib.Path(sys.argv[2])
voice = PiperVoice.load(sys.argv[1]); SR = voice.config.sample_rate
LEAD = [2.6,.5,.5,1.3,.6,.6,1.0,.5,.7,1.0]; TAIL = [.6,.6,.6,1.4,.7,1.0,.9,.7,1.9,1.4]; END = 4.5
scenes, clips, t = [], [], 0.
for i, frases in enumerate(json.loads((here/'narracao.json').read_text())):
    s = dict(start=t, caps=[]); c = t + LEAD[i]
    for f in frases:
        a = np.concatenate([x.audio_float_array for x in voice.synthesize(f, SynthesisConfig(length_scale=1.12))])
        clips.append((c, a)); s['caps'].append([c - t, c - t + len(a)/SR, f]); c += len(a)/SR + .22
    s['dur'] = c + TAIL[i] - t; t += s['dur']; scenes.append(s)
scenes.append(dict(start=t, dur=END, caps=[])); t += END
(out/'timeline.json').write_text(json.dumps(scenes, ensure_ascii=False))
N = int(t*SR); T = np.arange(N)/SR; rng = np.random.default_rng(7)
S = [s['start'] for s in scenes]
def add(buf, at, a, g=1.):
    i = int(at*SR); a = a[:max(0, N-i)]; buf[i:i+len(a)] += a*g
def low(x, hz):  # passa-baixa por FFT
    f = np.fft.rfft(x); fr = np.fft.rfftfreq(len(x), 1/SR); return np.fft.irfft(f/(1+(fr/hz)**2), len(x))
vo = np.zeros(N)
for c, a in clips: add(vo, c, a)
vo /= abs(vo).max()
def note(m, d=3.2):
    x = np.arange(int(d*SR))/SR; f = 440*2**((m-69)/12)
    return sum(np.sin(2*np.pi*f*k*x)*np.exp(-x*(1.1+k*.9))/k**1.7 for k in range(1, 6))*np.minimum(1, x/.008)
mus = np.zeros(N)
frio = [[45,57,60,64],[41,53,57,60],[38,53,57,62],[40,52,56,59]]
quente = [[41,57,60,65],[43,59,62,67],[48,60,64,67],[45,60,64,69]]
b, k = 0., 0
while b < t-3:
    ac = (quente if b >= S[8] else frio)[k % 4]; hot = b >= S[7]
    add(mus, b, note(ac[0], 4), .8)
    for j, n in enumerate([1,2,3,2,1,3,2,3] if hot else [1,2,3,2]):
        add(mus, b+j*(.4 if hot else .8), note(ac[n]+(12 if j % 4 == 2 else 0)), .42)
    for n in ac[1:]:
        x = np.arange(int(3.6*SR))/SR; add(mus, b, np.sin(2*np.pi*440*2**((n-69)/12)*x)*np.sin(np.pi*x/3.6)**2, .1)
    b += 3.2; k += 1
mus /= abs(mus).max()
fx = np.zeros(N); ruido = rng.standard_normal(N)
chuva = low(ruido, 5000)-low(ruido, 700); chuva /= chuva.std()
fx += chuva*.035*np.interp(T, [0,.5,S[1],S[1]+.3,S[3],S[3]+.2,S[4]-.3,S[4]+.2], [.4,1,1,.4,.4,1.7,1.7,0])
vento = low(ruido, 260); vento /= vento.std()
fx += vento*.09*np.interp(T, [S[3]-.5,S[3]+1,S[4]-.5,S[4]], [0,1,1,0])*(.7+.3*np.sin(T*2.3))
def trovao():
    x = np.arange(int(3*SR))/SR; r = low(rng.standard_normal(len(x)), 130); return r/abs(r).max()*np.exp(-x*1.3)*np.minimum(1, x/.03)
for at in (.5, S[3]+.5, S[3]+2.6): add(fx, at, trovao(), .55)
x = np.arange(int(.12*SR))/SR
for at in np.arange(S[1]+.45, S[2], .9): add(fx, at, np.sin(2*np.pi*(900+3500*x)*x)*np.exp(-x*38), .16)
clk = np.sin(2*np.pi*1900*x)*np.exp(-x*90)
for at in np.arange(S[7]+.5, S[8]-.5, .62): add(fx, at, clk, .1)
giro = scenes[8]['caps'][1][0]+S[8]; at = giro
while at < S[9]: add(fx, at, clk, .07); at += .09
env = low(abs(vo), 3); duck = 1-.5*np.clip(env/.08, 0, 1)
mix = vo*.85 + mus*.34*duck + fx*(.55+.45*duck)
mix *= np.interp(T, [0,.2,t-1.5,t], [0,1,1,0]); mix *= .94/abs(mix).max()
with wave.open(str(out/'mix.wav'), 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix*32767).astype('<i2').tobytes())
print('duração', round(t, 2))
