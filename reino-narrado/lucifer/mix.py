import json,re,unicodedata,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,resample_poly
d=json.load(open('luc/l.json'));L=d['L'];SR=48000;N=int(d['D']*SR);r=np.random.default_rng(4)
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
c=c+[d['D']]*(5-len(c));D=d['D'];fim=at(27,'comecou') if len(L)>27 else D
ATO=[(0,c[0],[[45,52,57,60],[41,53,57,60]],.4,4),(c[0],c[1],[[45,57,60,64],[41,57,60,65],[48,55,60,64],[43,55,59,62]],.6,3.4),(c[1],c[2],[[38,50,53,57],[41,53,57,60],[36,48,52,55]],.9,2.7),(c[2],c[3],[[45,57,60,64],[43,55,59,64],[41,53,57,60]],.4,4),(c[3],c[4],[[38,50,53,57],[36,50,53,56],[34,50,53,58]],.9,2.6),(c[4],fim,[[40,52,55,59],[45,52,57,60]],.35,4),(fim,D,[[48,60,64,67],[43,59,62,67],[45,60,64,69],[41,57,60,65]],.7,3.2)]
ATO=[q for q in ATO if q[1]-q[0]>.5]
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
for l in range(1,len(L)):
    if l not in [x[0] for x in d['cap']]:put(S,L[l]['s']-.3,whoosh(.35),.25)
def em(l,w,f,g=1,dt=-.1,n=0):
    if l<len(L):put(S,at(l,w,n)+dt,f(),g)
B1=lambda:boom();B2=lambda:boom(1.2);S1=lambda:sino(988,2.5);S2=lambda:sino(660,3);S3=lambda:sino(784,3)
trovao=lambda:bp(r.normal(size=SR*3),50,900)*np.exp(-tt(3)*1.8)*(1+.6*np.sin(tt(3)*23))
for q in((0,'rebelar',B1,.8),(0,'cair',trovao,1.1),(1,'nao',B2,.9),(2,'nome',S1,.3),(3,'ponto',S1,.35),(4,'venus',S2,.4),(5,'lucifer',S3,.35),(5,'aquele',S1,.25),(6,'chifre',B2,.6),(6,'inferno',B2,.6),(7,'isaias',B1,.6),(8,'derrubado',trovao,1),(9,'diabo',B1,.9),(9,'versiculos',S2,.25),(10,'rei',B1,.9),(11,'achava',S1,.3),(11,'jogado',B1,1),(12,'jeronimo',S2,.25),(13,'lucifer',B1,.8),(14,'demonio',B2,.9),(15,'luz',S1,.4),(16,'bispo',S2,.3),(16,'sao',S3,.35),(17,'duas',B2,.6),(18,'queda',whoosh,.9),(18,'satanas',B1,.9),(19,'caindo',trovao,1.5),(20,'virou',B1,.9),(21,'dante',B1,.7),(21,'gelo',vidro,.7),(21,'tres',B2,.6),(22,'guerra',B1,1),(23,'vem',S2,.3),(24,'diabo',B1,1),(25,'sim',S3,.35),(26,'ignorancia',B1,.9),(27,'comecou',S3,.5),(27,'luz',S1,.35),(28,'sim',S1,.3),(28,'nao',S2,.3)):em(*q)
v,sv=sf.read('luc/v.wav');v=resample_poly(v,2,1)[:N];v=np.pad(v,(0,N-len(v)))
e=sosfilt(butter(1,2.5,fs=SR,output='sos'),np.abs(v));duck=1/(1+np.clip(e,0,None)*16)
M/=np.abs(M).max();S=np.tanh(S[:N]*.8)
x=v*1.0+M*.20*duck+S*.20*(.55+.45*duck);f=int(1.3*SR);x[-f:]*=np.linspace(1,0,f)
sf.write('luc/mix.wav',x/np.abs(x).max()*.95,SR);print('ok',len(x)/SR)
