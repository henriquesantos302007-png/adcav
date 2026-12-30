"""Alinha o texto das falas com o audio e gera gestos. No ep.py: LN,TXT,PO,CLOSE,quando=monta(FALAS)
Correr uma vez na pasta do episodio: ../falas.py  (transcreve kenia.mp3 e lumi.mp3 e grava os tempos do texto exato)."""
import json,re,sys,os,subprocess,difflib,unicodedata,random
import numpy as np
def limpa(F):return [(w,re.sub(r'\[[^\]]*\]\s*','',t)) for w,t in F]     # tira as marcas de emocao, ex. [sad]
def nrm(w):return re.sub(r'\W','',unicodedata.normalize('NFD',w.lower()).encode('ascii','ignore').decode())
def som16(n):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',n+'.mp3','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32)
def alinha(n,F):
    from faster_whisper import WhisperModel
    F=limpa(F)
    ws=' '.join(t for w,t in F if w==n).split();s,_=WhisperModel('small',compute_type='int8',cpu_threads=int(os.environ.get("CT","4"))).transcribe(som16(n),language='pt',word_timestamps=True)
    q=[(w.start,w.end,w.word) for g in s for w in g.words];o=[None]*len(ws)
    for tag,a,b,c,d in difflib.SequenceMatcher(None,[nrm(x) for x in ws],[nrm(x[2]) for x in q],autojunk=False).get_opcodes():
        if tag=='equal':
            for k in range(b-a):o[a+k]=q[c+k][:2]
        elif b>a:     # palavras ouvidas de outra forma: reparte o intervalo pelo tamanho
            t0=q[c][0] if d>c else (q[c-1][1] if c else 0);t1=q[d-1][1] if d>c else (q[c][0] if c<len(q) else t0+.3);L=[len(x)+1 for x in ws[a:b]];z=t0
            for k,l in enumerate(L):o[a+k]=(z,z+(t1-t0)*l/sum(L));z=o[a+k][1]
    x=som16(n);r=[np.sqrt((x[i:i+320]**2).mean()) for i in range(0,len(x)-320,320)];k=0
    for t in [t for w,t in F if w==n][:-1]:     # pausa entre falas engolida pela palavra seguinte: devolve-a
        k+=len(t.split());a,b=o[k];z=[i for i in range(int(a*50),int(b*50)) if r[i]<.004]
        if len(z)>=10 and a-o[k-1][1]<.1:o[k-1]=(o[k-1][0],z[0]/50);o[k]=(min(z[-1]/50+.02,b-.05),b)
    print(n,len(ws),'palavras |',''.join(x[2] for x in q))
    json.dump([(a,b,' '+w) for (a,b),w in zip(o,ws)],open(n+'.json','w'))
def monta(F):
    F=limpa(F)
    W={n:json.load(open(n+'.json')) for n in('kenia','lumi')};X={n:som16(n) for n in W};k=dict(kenia=0,lumi=0);seg=[]
    for w,t in F:
        c=len(t.split());seg.append((w,W[w][k[w]:k[w]+c]));k[w]+=c
    assert all(k[n]==len(W[n]) for n in W);LN=[]
    for i,(w,g) in enumerate(seg):
        pv=([s[1][-1][1] for s in seg[:i] if s[0]==w] or [0])[-1];nx=([s[1][0][0] for s in seg[i+1:] if s[0]==w] or [len(X[w])/16000])[0];x=X[w]
        a=max(0,g[0][0]-.10,(pv+g[0][0])/2 if pv else 0);b=g[-1][1]
        while b<nx-.12 and np.sqrt((x[int(b*16000):int(b*16000)+480]**2).mean())>.004:b+=.03     # nao corta a cauda da voz
        LN.append((w,round(a,3),round(min(b+.06,max(b,nx-.05)),3)))
    r=random.Random(len(F)*7+len(F[0][1]));last={};PO=[]
    def pose(n,ops):
        p=r.choice([o for o in ops if o not in last.get(n,())]);last[n]=(last.get(n,())+(p,))[-3:];return p
    FA=['a','l','r','chest','both','up','shrug','chin','hairL','hairR','cheer','dance'];OU=['chin','hairL','hairR','both','shrug','chest','cheer','dance']
    for i,(w,a,b) in enumerate(LN):
        o='lumi' if w=='kenia' else 'kenia';ex=dict(lumi=['cheek'],kenia=['hip']);t=0
        while t<max(.1,b-a-.5):PO.append((w,i,round(t,2),pose(w,FA+ex[w]+(['point'] if w=='lumi' else [])),r.choice((-1,1))*r.choice((2,3,4,5)),r.randint(-12,12)));t+=r.uniform(.75,1.15)
        t=.3
        while t<b-a-.4:PO.append((o,i,round(t,2),pose(o,OU+ex[o]),r.choice((-1,1))*r.choice((2,3,4)),r.randint(-6,6)));t+=r.uniform(1.2,1.9)
    CL=[1 if b-a<3.2 else int(i%3==0) for i,(w,a,b) in enumerate(LN)];CL[-1]=0
    def quando(T,i,p=None):   # instante, no video, da palavra p da fala i
        return T[i] if p is None else next(T[i]+x[0]-LN[i][1] for x in seg[i][1] if nrm(x[2]).startswith(nrm(p)))
    return LN,[t for w,t in F],PO,CL,quando
if __name__=='__main__':
    src=open('ep.py').read();ns={};exec(src[src.index('FALAS='):src.index('LN,TXT')],ns)
    for n in('kenia','lumi'):alinha(n,ns['FALAS'])
