import numpy as np,wave,sys
sr=44100;D=40;o=np.zeros((sr*D+sr*3))
f=lambda m:440*2**((m-69)/12)
def nota(t,m,d,v,tp='caixa'):
    n=int(sr*d);x=np.arange(n)/sr;w=2*np.pi*f(m)*x
    if tp=='caixa': s=(np.sin(w)+.35*np.sin(3*w)*np.exp(-x*7)+.2*np.sin(2*w))*np.exp(-x*3.2)
    elif tp=='baixo': s=(np.sin(w)+.3*np.sin(2*w))*np.exp(-x*2)
    else: s=(np.sin(w)+.3*np.sin(2*w*1.002))*np.sin(np.pi*x/d)**.6
    s*=np.minimum(1,x/.006)*np.minimum(1,(d-x)/.03); i=int(t*sr); o[i:i+n]+=v*s
C=[48,52,55];Gc=[43,47,50];Am=[45,48,52];F=[41,45,48];Em=[40,43,47]
seq=[C,Gc, C,Am,F, Am,F, C,Gc, F,Gc]+[Am,Em,F]+[C,F]+[C,Gc]+[F,C,C]   # 2 s cada
rng=np.random.default_rng(4)
for b,ch in enumerate(seq):
    t=b*2.0
    if t>=D: break
    triste=20<=t<26
    for m in ch: nota(t,m+12,2.2,.05,'pad')
    nota(t,ch[0],1.6,.2,'baixo')
    if not triste: nota(t+1,ch[2],.9,.13,'baixo')
    p=[0,2,1,2,0,2,1,2]
    for k in range(0,8,2 if triste else 1):
        nota(t+k*.25,ch[p[k]]+24+(12 if k in(0,4) and not triste else 0),1.2,.11 if k%4 else .15)
def desl(t,a,b,d,v):
    n=int(sr*d);x=np.linspace(0,1,n);fr=a*(b/a)**x;o[int(t*sr):int(t*sr)+n]+=v*np.sin(2*np.pi*np.cumsum(fr)/sr)*np.sin(np.pi*x)
for t in(5.1,6.1,32.4): desl(t,380,900,.12,.25)
desl(.42,170,70,.18,.45);desl(14.4,520,180,.45,.2);desl(18.3,600,1200,.2,.12)
for i,m in enumerate([72,76,79,84]): nota(23.9+i*.12,m,1.5,.13)
n=sr*6;r=rng.normal(size=n);r=np.convolve(r,np.ones(6)/6,'same');e=np.interp(np.arange(n)/sr,[0,.5,2.4,3.6,6],[0,1,1,0,0]);o[21*sr:27*sr]+=r*e*.035
for d,g in((.19,.22),(.31,.13)): k=int(d*sr);o[k:]+=g*o[:-k].copy()
o=o[:sr*D];o*=np.interp(np.arange(len(o))/sr,[0,38,40],[1,1,0]);o=o/abs(o).max()*.8
w=wave.open(sys.argv[1],'wb');w.setparams((1,2,sr,0,'NONE',''));w.writeframes((o*32767).astype('<i2').tobytes())
