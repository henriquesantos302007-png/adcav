import json,re,unicodedata,numpy as np,soundfile as sf
d=json.load(open('gs/l.json'))['L'];x,sr=sf.read('gs/v.wav')
nz=lambda s:re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFD',s.lower()))
# (linha, frases a manter)
P=[(0,0,9),(1,0,9),(2,0,9),(3,0,9),(20,0,9),(21,0,9),(22,0,9),(23,1,9),(24,1,9),(25,0,1),(26,0,9),(27,1,9),(45,1,9)]
env=np.convolve(np.abs(x),np.ones(480)/480,'same');allw=[(w['s'],w['e']) for l in d for w in l['words']]
out=[];au=[np.zeros(int(.12*sr))];T=.12
for l,a,b in P:
    fr=[[]]
    for w in d[l]['words']:
        fr[-1].append(w)
        if w['w'][-1] in '.?!' and not w['w'].endswith('...'):fr.append([])
    W=[w for f in fr[a:b] for w in f]
    s,e=W[0]['s'],W[-1]['e'];pv=max([q[1] for q in allw if q[1]<=s+.02]+[0]);nx=min([q[0] for q in allw if q[0]>=e-.02]+[len(x)/sr])
    i0=int(max(0,(pv+s)/2-.02)*sr);i1=int(min((e+nx)/2+.1 if nx-e<.6 else e+.4,len(x)/sr)*sr)
    g=np.where(env[i0:i1]>.004)[0];i1=i0+min(i1-i0,g[-1]+2600);i0=i0+max(0,g[0]-1400)
    seg=x[i0:i1].copy();n=240;seg[:n]*=np.linspace(0,1,n);seg[-n:]*=np.linspace(1,0,n)
    ws=[dict(w=w['w'],s=round(T+w['s']-i0/sr,3),e=round(T+w['e']-i0/sr,3)) for w in W]
    out.append(dict(words=ws,s=max(.02,ws[0]['s']),e=ws[-1]['e']));au.append(seg);T+=len(seg)/sr;au.append(np.zeros(int(.2*sr)));T+=.2
au.append(np.zeros(int(.9*sr)));y=np.concatenate(au);sf.write('gs/vs.wav',y,sr)
j=dict(L=out,cap=[],D=round(len(y)/sr,3));json.dump(j,open('gs/ls.json','w'),ensure_ascii=False);open('gs/datas.js','w').write('const DATA='+json.dumps(j,ensure_ascii=False)+';')
print(len(y)/sr);[print(i,round(l['s'],1),' '.join(w['w'] for w in l['words'])) for i,l in enumerate(out)]
