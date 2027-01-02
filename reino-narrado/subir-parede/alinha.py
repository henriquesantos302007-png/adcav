import json,re,difflib,unicodedata,numpy as np,soundfile as sf,librosa
from faster_whisper import WhisperModel
nz=lambda s:re.sub(r'[^a-z0-9%]','',unicodedata.normalize('NFD',s.lower()))
L=[l.strip() for l in open('/home/user/adcav/reino-narrado/voz/roteiros/subir-parede.txt') if l.strip()]
x,sr=librosa.load('par/voz.mp3',sr=48000)
W=[w for s in WhisperModel('small',compute_type='int8',cpu_threads=4).transcribe(librosa.resample(x,orig_sr=sr,target_sr=16000),language='pt',word_timestamps=True,beam_size=5)[0] for w in s.words]
print(' '.join(w.word.strip() for w in W))
S=[(i,w) for i,l in enumerate(L) for w in l.split()];t=[None]*len(S)
for o,a,b,c,d in difflib.SequenceMatcher(None,[nz(w) for _,w in S],[nz(w.word) for w in W],autojunk=False).get_opcodes():
    if b>a:
        if o=='equal':
            for k in range(b-a):t[a+k]=[W[c+k].start,W[c+k].end]
        else:
            s=W[c].start if d>c else W[c-1].end;e=W[d-1].end if d>c else W[min(c,len(W)-1)].start;print(o,[w for _,w in S[a:b]],[w.word for w in W[c:d]])
            for k in range(b-a):t[a+k]=[s+(e-s)*k/(b-a),s+(e-s)*(k+1)/(b-a)]
R=[]
for i in range(len(L)):
    w=[dict(w=S[k][1],s=round(t[k][0],3),e=round(t[k][1],3)) for k in range(len(S)) if S[k][0]==i];R.append(dict(words=w,s=w[0]['s'],e=w[-1]['e']))
x=np.concatenate([x,np.zeros(int(.9*sr))]);x*=.11/np.sqrt(np.mean(x[np.abs(x)>.02]**2));sf.write('par/v.wav',np.clip(x,-.98,.98),sr)
d=dict(L=R,cap=[],D=round(len(x)/sr,3));json.dump(d,open('par/l.json','w'));open('par/data.js','w').write('const DATA='+json.dumps(d));print(d['D'],[(l['s'],l['e']) for l in R])
