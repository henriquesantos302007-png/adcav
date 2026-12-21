"""Gera a narração (Kokoro) e os tempos de cada palavra (faster-whisper)."""
import sys, os, json, re, difflib, unicodedata, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
from faster_whisper import WhisperModel
from historia import PARTES
S=os.environ['TRABALHO']; k=Kokoro(S+'/voice/kokoro.onnx',S+'/voice/voices.npz')
w=WhisperModel(S+'/whisper',device='cpu',compute_type='int8',cpu_threads=4)
n=lambda s:re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFD',s.lower()))
J=S+'/build/tempos.json'; out=json.load(open(J)) if os.path.exists(J) else {}
for p,d in PARTES.items():
  for cid,plano,txt in d['cenas']:
    if cid in out and [q[0] for q in out[cid]['palavras']]==txt.split(): continue  # sem mudanças
    x,sr=k.create(re.sub('[“”]','',txt),voice='pm_alex',speed=0.97,lang='pt-br')
    x=x*0.8/np.abs(x).max(); sf.write(f'{S}/build/{cid}.wav',x,sr)
    x16=np.interp(np.arange(0,len(x),1.5),np.arange(len(x)),x).astype('float32')
    seg,_=w.transcribe(x16,language='pt',word_timestamps=True,beam_size=3)
    hw=[q for s in seg for q in s.words]
    ws=txt.split(); T=[None]*len(ws); dur=len(x)/sr
    a=[n(q) for q in ws]; b=[n(q.word) for q in hw]
    for i,j,c in difflib.SequenceMatcher(None,a,b,autojunk=False).get_matching_blocks():
      for q in range(c): T[i+q]=float(hw[j+q].start)
    falta=[ws[i] for i in range(len(ws)) if T[i] is None]
    if T[0] is None: T[0]=0.1
    i=1
    while i<len(ws):
      if T[i] is None:
        j=i
        while j<len(ws) and T[j] is None: j+=1
        e=T[j] if j<len(ws) else dur-0.25; L=[len(q)+1 for q in ws[i-1:j]]; t0=T[i-1]
        for q in range(i,j): T[q]=t0+(e-t0)*sum(L[:q-i+1])/sum(L)
        i=j
      else: i+=1
    out[cid]=dict(dur=dur,palavras=list(zip(ws,T)))
    print(cid,round(dur,1),'| ouvido:',''.join(q.word for q in hw),'| nao bateu:',falta)
json.dump(out,open(S+'/build/tempos.json','w'),ensure_ascii=False)
for p,d in PARTES.items(): print(p,sum(out[c[0]]['dur'] for c in d['cenas']))
