import os,json,difflib,re,unicodedata,sys,numpy as np,soundfile as sf
from concurrent.futures import ThreadPoolExecutor
L=[];cap=[]
for l in open('/home/user/adcav/reino-narrado/voz/roteiros/lucifer.txt'):
    l=l.strip()
    if l.startswith('#'):cap.append((len(L),l[2:]))
    elif l:L.append(l)
c=[x for x,_ in cap];B=[(0,c[2]),(c[2],c[4]),(c[4],len(L))]
if os.environ.get('PARTE'):B=B[:1];L=L[:c[2]]
nz=lambda s:re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFD',s.lower()))
if sys.argv[1]=='w':
    from faster_whisper import WhisperModel
    import librosa
    i=sys.argv[2];au_=librosa.load(f'luc/b{i}.wav',sr=16000)[0].astype('float32');m=WhisperModel('small',compute_type='int8',cpu_threads=2)
    W=[dict(w=w.word,s=w.start,e=w.end) for s in m.transcribe(au_,language='pt',word_timestamps=True,beam_size=5)[0] for w in s.words]
    json.dump(W,open(f'luc/w{i}.json','w'));sys.exit()
out=[];au=[];T=0;sr=24000;capt=dict(cap);CP=[]
for i,(a,b) in enumerate(B):
    x,_=sf.read(f'luc/b{i}.wav');x=x if x.ndim==1 else x[:,0];W=json.load(open(f'luc/w{i}.json'))
    S=[(li,w) for li in range(a,b) for w in L[li].split()];n=[nz(w) for _,w in S];h=[nz(w['w']) for w in W]
    t=[None]*len(S)
    for q in difflib.SequenceMatcher(None,n,h,autojunk=False).get_opcodes():
        o,i1,i2,j1,j2=q
        if o=='equal':
            for k in range(i2-i1):t[i1+k]=[W[j1+k]['s'],W[j1+k]['e']]
        else:
            print(i,o,[S[k][1] for k in range(i1,i2)],[W[k]['w'] for k in range(j1,j2)])
            if i2>i1:
                s=W[j1]['s'] if j2>j1 else W[j1-1]['e'];e=W[j2-1]['e'] if j2>j1 else W[min(j1,len(W)-1)]['s']
                for k in range(i2-i1):t[i1+k]=[s+(e-s)*k/(i2-i1),s+(e-s)*(k+1)/(i2-i1)]
    # cortes nas mudanças de capítulo: ponto mais calado antes da linha
    env=np.convolve(np.abs(x),np.ones(480)/480,'same');cut=[];k0=0
    for k,(li,w) in enumerate(S):
        if (k==0 or S[k-1][0]!=li) and li in capt:
            s=t[k][0]
            if k==0:cut.append((0,li));continue
            p=t[k-1][1];lo,hi=int((p-.1)*sr),int((s+.15)*sr);j=lo+int(np.argmin(env[lo:max(hi,lo+10)]));cut.append((j,li))
    if not cut or cut[0][0]>0:cut=[(0,None)]+cut
    cut.append((len(x),None));
    for (p,li),(q,_) in zip(cut,cut[1:]):
        seg=x[p:q];e2=env[p:q];g=np.where(e2>.004)[0];lead=max(0,g[0]-900);tail=min(len(seg),g[-1]+6000);seg=seg[lead:tail]
        if li is not None:
            CP.append([li,capt[li],T+.05]);au.append(np.zeros(int(2.0*sr)));T+=2.0
        for k,(l2,w) in enumerate(S):
            if p/sr-.05<=t[k][0]<q/sr-.05:
                out.append((l2,w,round(T+t[k][0]-(p+lead)/sr,3),round(T+t[k][1]-(p+lead)/sr,3)))
        au.append(seg);T+=len(seg)/sr
au.append(np.zeros(int(1.5*sr)));x=np.concatenate(au);x=x*.11/np.sqrt(np.mean(x[np.abs(x)>.02]**2));sf.write('luc/v.wav',np.clip(x,-.98,.98),sr)
assert len(out)==sum(len(l.split()) for l in L),(len(out),sum(len(l.split()) for l in L))
R=[]
for i in range(len(L)):
    w=[dict(w=a[1],s=max(.02,a[2]),e=a[3]) for a in out if a[0]==i];R.append(dict(words=w,s=w[0]['s'],e=w[-1]['e']))
json.dump(dict(L=R,cap=CP,D=round(len(x)/sr,3)),open('luc/l.json','w'),ensure_ascii=False);print('dur',len(x)/sr,CP)
open('luc/data.js','w').write('const DATA='+open('luc/l.json').read()+';')
open('luc/ts.txt','w').write(' '.join(str(round(l['s']+.6*(l['e']-l['s']),2)) for l in R))
