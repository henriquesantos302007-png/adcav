import json,re,unicodedata,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,resample_poly
d=json.load(open('par/l.json'));L=d['L'];SR=48000;N=int(d['D']*SR);r=np.random.default_rng(4)
nz=lambda s:re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFD',s.lower()))
at=lambda l,w,n=0:[x['s'] for x in L[l]['words'] if nz(x['w'])==w][n]
M=np.zeros(N+SR*8);S=np.zeros(N+SR*8)
def put(B,t,a,g=1):
    i=max(0,int(t*SR));n=min(len(a),len(B)-i);B[i:i+n]+=a[:n]*g
tt=lambda s:np.arange(int(s*SR))/SR
bp=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=SR,output='sos'),x)
def boom(s=2):t=tt(s);return np.sin(2*np.pi*(38*t+18*(1-np.exp(-t*9))))*np.exp(-t*2.4)+bp(r.normal(size=len(t)),60,500)*np.exp(-t*6)*.8
def vidro(s=1.6):
    t=tt(s);o=np.zeros(len(t))
    for _ in range(38):
        k=int(r.random()**2*len(t)*.6);u=t[:len(t)-k];o[k:]+=np.sin(2*np.pi*r.uniform(1900,7500)*u)*np.exp(-u*r.uniform(12,40))*r.uniform(.04,.16)
    return o+bp(r.normal(size=len(t)),2500,9000)*np.exp(-t*14)*.5
def whoosh(s=.45):t=tt(s);return bp(r.normal(size=len(t)),400,2600)*np.sin(np.pi*t/s)**2
def sino(f=880,s=2.5):t=tt(s);return sum(np.sin(2*np.pi*f*m*t)*np.exp(-t*(1.6+m))*g for m,g in((1,1),(2.01,.4),(3.02,.2)))
def toc():t=tt(.25);return np.sin(2*np.pi*150*t)*np.exp(-t*34)+bp(r.normal(size=len(t)),300,1500)*np.exp(-t*60)
# música original: acordes lentos por ato
n2=lambda m:440*2**((m-69)/12)
def pad(ms,s,br):
    t=tt(s+1.2);o=np.zeros(len(t))
    for m in ms:
        for dt in(-.12,.1):
            f=n2(m+dt);o+=sum(np.sin(2*np.pi*f*h*t+r.random()*6)/h**(2.2-br) for h in range(1,6))
    return o*np.minimum(1,t/1.1)*np.minimum(1,(s+1.2-t)/1.2)/len(ms)
s0=lambda i:L[i]['s'];D=d['D']
ATO=[(0,s0(7),[[45,57,60,64],[41,57,60,65],[48,55,60,64],[43,55,59,62]],1,2.0),(s0(7),s0(8),[[40,52,56,59]],.3,2.4),(s0(8),D,[[48,60,64,67],[43,59,62,67],[45,60,64,69],[41,57,60,65]],1,2.0)]
for a,b,A,br,s in ATO:
    t=a;k=0
    while t<b-.3:
        q=min(s,b-t);ch=A[k%len(A)];put(M,t,pad(ch,q,br*.5),.30)
        arp=ch[1:]+[ch[1]+12];st=s/8
        for j in range(int(q/st)):
            f=n2(arp[(j*2)%len(arp)]+12);u=tt(1.1);put(M,t+j*st,(np.sin(2*np.pi*f*u)+.3*np.sin(4*np.pi*f*u))*np.exp(-u*4.5),.07+.05*br)
        if br>=.9:
            for j in range(0,int(q/st),2):u=tt(.3);put(M,t+j*st,np.sin(2*np.pi*(48*u+4*(1-np.exp(-u*30))))*np.exp(-u*12),.5)
        t+=q;k+=1
M=M[:N]

t=0;j=0
while t<D-.5:
    if not s0(7)<=t<s0(8):
        u=tt(.12);put(M,t,bp(r.normal(size=len(u)),5000,12000)*np.exp(-u*50),.35)
        if j%4==2:u=tt(.25);put(M,t,bp(r.normal(size=len(u)),800,5000)*np.exp(-u*22),.8)
    t+=.25;j+=1
for i,l in enumerate(L):
    if i:put(S,l['s']-.3,whoosh(.35),.7)
    for w in l['words']:put(S,w['s'],toc(),.28)
def sobe(s):t=tt(s);f=300+700*t/s;return np.sin(2*np.pi*np.cumsum(f)/SR)*np.sin(np.pi*t/s)*.5
put(S,s0(0)+2.2,sobe(1)[::-1],.5);put(S,s0(2)+.4,sobe(1.8),.35);put(S,s0(2)+2.2,sino(988,2),.4)
for i in range(3):put(S,s0(3)+.2+i*.55,sino(520+i*160,.8),.35)
put(S,s0(4)+.9,boom(),1);put(S,s0(5)+1.2,boom(1.2),.9);put(S,s0(6)+.6,boom(),1.1);put(S,s0(7),boom(),.9);put(S,s0(8)+.8,sino(784,3),.6)
put(S,s0(9)+1.2,boom(1.2),.7);put(S,s0(10)+.8,toc(),2);put(S,s0(10)+.8,boom(1),.7);put(S,s0(11),sobe(2.6),.5);put(S,s0(11)+2.6,sino(1046,3),.6);put(S,s0(12)+1.3,sino(988,2),.5);put(S,s0(13)+.9,toc(),2);put(S,s0(13)+1.15,toc(),2)
M=M[:N]/np.abs(M).max();S=np.tanh(S[:N]*.8);x=M*.5+S*.5;f=int(.4*SR);x[-f:]*=np.linspace(1,0,f);sf.write('par/mix.wav',x/np.abs(x).max()*.9,SR);print('ok',len(x)/SR)
