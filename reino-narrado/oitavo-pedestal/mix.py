import json,re,unicodedata,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,resample_poly
d=json.load(open('gs/l.json'));L=d['L'];SR=48000;N=int(d['D']*SR);r=np.random.default_rng(4)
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
c=[x[2] for x in d['cap']]
ATO=[(0,c[0],[[45,57,60,64],[41,57,60,65]],.5,3.8),(c[0],c[1],[[48,55,60,64],[43,55,59,62],[45,57,60,64],[41,53,57,60]],.9,2.7),(c[1],c[2],[[45,52,57,60],[41,53,57,60],[43,55,58,62]],.3,4),(c[2],c[3],[[38,50,53,57],[36,50,53,56],[34,50,53,58]],1,2.2),(c[3],c[4],[[45,57,60,64],[43,55,59,64],[41,53,57,64],[40,52,56,59]],.35,4),(c[4],c[5],[[38,53,57,62],[41,53,57,60],[45,57,60,64]],.45,3.6),(c[5],at(38,'de'),[[41,57,60,65],[43,55,59,67],[45,57,60,69]],.9,2.6),(at(38,'de'),d['D'],[[48,60,64,67],[43,59,62,67],[45,60,64,69],[41,57,60,65]],.6,3.2)]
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
for i,_,t in d['cap']:put(S,t,whoosh(.6),.9);put(S,t+.25,boom(1.4),.5)
for l in range(1,46):
    if l not in [x[0] for x in d['cap']]:put(S,L[l]['s']-.3,whoosh(.3),.22)
put(S,at(2,'oito')-.1,boom(),.8);put(S,at(4,'oitavo')-.1,boom(),.9);put(S,at(5,'quebra')-.1,vidro(),.9)
put(S,at(6,'vidro')-.1,vidro(2.2),1.4);put(S,at(6,'vidro')-.1,boom(),1);put(S,at(7,'rei')-.1,boom(),.9)
for l,ws in((8,['farol','mare','bigorna']),(9,['pipa','compasso','raiz','eco'])):
    for w in ws:put(S,at(l,w)-.1,boom(.9),.5)
for i in range(3):put(S,at(14,'tres')+i*.22,sino(1300+i*180,.8),.22)
put(S,L[17]['s']+.45,vidro(2.4),1.3);put(S,L[17]['s']+.45,boom(),1)
for w in('farol','mare','bigorna'):put(S,at(18,w)+.35,boom(),.8);put(S,at(18,w)+.35,vidro(),.6)
for i in range(7):put(S,L[19]['s']+.1+i*.24,vidro(.9),.5)
put(S,at(20,'perdeu')-.1,boom(),1);put(S,at(22,'aparece')-.1,boom(),.8);put(S,at(24,'vespera')-.1,sino(660,3),.35)
put(S,at(29,'era')+.3,sino(784,3),.35);put(S,at(28,'entendeu'),sino(988,2.5),.25)
t=tt(3.2);put(S,L[37]['s']-.2,bp(r.normal(size=len(t)),300,5000)*np.sin(np.pi*t/3.2)**2,.7);put(S,L[37]['s'],sino(523,4),.4)
for i in range(3):put(S,at(43,'bateu')-.05+i*.28,toc(),1.6)
put(S,at(43,'porta',1),sino(1046,3),.35);put(S,at(44,'oito'),sino(784,3),.3);put(S,at(45,'comenta'),sino(988,2),.3)
# chuva só nas cenas com chuva
for a,b in((21,21),(23,24),(27,28),(33,33),(35,36)):
    s0,s1=L[a]['s']-.2,L[b]['e'];n=int((s1-s0)*SR);e=np.minimum(1,np.minimum(np.arange(n),np.arange(n)[::-1])/(.4*SR));put(S,s0,bp(r.normal(size=n),900,7000)*e,.07)
v,sv=sf.read('gs/v.wav');v=resample_poly(v,2,1)[:N];v=np.pad(v,(0,N-len(v)))
e=sosfilt(butter(1,2.5,fs=SR,output='sos'),np.abs(v));duck=1/(1+np.clip(e,0,None)*16)
M/=np.abs(M).max();S=np.tanh(S[:N]*.8)
x=v*1.0+M*.20*duck+S*.20*(.55+.45*duck);f=int(1.3*SR);x[-f:]*=np.linspace(1,0,f)
sf.write('gs/mix.wav',x/np.abs(x).max()*.95,SR);print('ok',len(x)/SR)
