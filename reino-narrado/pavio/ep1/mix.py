# usa vid/voz + tempos por palavra; serve para a voz provisória e para a final
import json,sys,re,numpy as np,soundfile as sf,librosa
from scipy.signal import butter,sosfilt
SR=48000;v=librosa.load('pavio/v.wav',sr=SR)[0];lines=json.load(open('pavio/lines.json'));F=[w for l in lines for w in l['words']]
D=round(np.ceil((F[-1]['e']+.12)*30)/30,4);n=int(D*SR);voz=np.zeros(n);c=v[:n];voz[:len(c)]=c;voz*=.13/np.sqrt(np.mean(voz[np.abs(voz)>.02]**2))
rng=np.random.default_rng(7);tt=np.arange(n)/SR;fx=np.zeros(n);mu=np.zeros(n);L=lambda k,j=0:lines[k]['words'][j]['s'];E=lambda k:lines[k]['e']
def add(t,x,o=fx):
    i=max(0,int(t*SR));e=min(n,i+len(x));o[i:e]+=x[:e-i]
bp=lambda x,lo,hi:sosfilt(butter(2,[lo,hi],'band',fs=SR,output='sos'),x)
ns=lambda d:rng.normal(0,1,int(d*SR));q_=lambda d:np.arange(int(d*SR))/SR
def boom(g,d=2.2):q=q_(d);return g*np.sin(2*np.pi*(46*q+9*(1-np.exp(-q*7))))*np.exp(-q*2.1)
def bell(f,g,d=3):q=q_(d);return g*sum(a*np.sin(2*np.pi*f*r*q)*np.exp(-q*k) for r,a,k in[(1,1,1.5),(2.01,.45,2.6),(3.9,.18,5)])*np.clip(q/.004,0,1)
def sting(g,d=1.8):q=q_(d);return g*sum(np.sin(2*np.pi*f*q*(1+.012*np.sin(2*np.pi*6*q))+k) for k,f in enumerate((311,329,466,494,698,740)))*np.clip(q/.015,0,1)*np.exp(-q*2.2)/3
def click(g):q=q_(.09);return g*(bp(ns(.09),900,6000)*np.exp(-q*90)+np.sin(2*np.pi*160*q)*np.exp(-q*60))
def splash(g):q=q_(1.4);return g*bp(ns(1.4),250,3200)*np.clip(q/.05,0,1)*np.exp(-q*3.2)




def noise(d,lo,hi,g):return g*bp(ns(d),lo,hi)*np.sin(np.pi*np.arange(int(d*SR))/(d*SR))**.6
def range_(g,f=95,d=.6):q=q_(d);return g*bp(np.sign(np.sin(2*np.pi*(f*q+14*np.sin(2*np.pi*1.3*q)))),250,1400)*np.sin(np.pi*q/d)**2
def cor(g):q=q_(.5);o=g*np.sin(2*np.pi*52*q)*np.exp(-q*16);k=int(.22*SR);o[k:]+=.7*o[:len(o)-k];return o
def corrente(t,g):
    for i in range(6):add(t+i*.07+rng.random()*.03,g*bell(1900+rng.random()*1500,.05,.25))

def rugido(g,d=2.2,f=62):q=q_(d);w=np.sign(np.sin(2*np.pi*(f*q+5*np.sin(2*np.pi*.6*q)+1.5*np.sin(2*np.pi*23*q)/6)));return g*bp(w+.9*ns(d),70,900)*np.clip(q/.18,0,1)*np.clip((d-q)/.7,0,1)
def pio(g,f=900,d=.28):q=q_(d);return g*np.sin(2*np.pi*(f*q+260*q*q+6*np.sin(2*np.pi*28*q)/28))*np.sin(np.pi*q/d)**1.3
def asa(g,d=.38):return noise(d,90,900,g)
def onda(t,d,g):q=q_(d);add(t,g*bp(ns(d),150,1400)*(.55+.45*np.sin(2*np.pi*.33*q))*np.clip(q/.3,0,1)*np.clip((d-q)/.3,0,1))
T=[float(x) for x in open('pavio/t.txt').read().split()][1:];S=T[:15]
def flauta(t,g,seq=((587,.22),(698,.22),(880,.42),(784,.22),(698,.22),(587,.6))):
    for fq,d in seq:
        q=q_(d+.08);add(t,g*(np.sin(2*np.pi*fq*q+.25*np.sin(2*np.pi*5.5*q))+.18*np.sin(4*np.pi*fq*q)+.05*ns(d+.08)[:len(q)])*np.clip(q/.03,0,1)*np.clip((d+.08-q)/.07,0,1));t+=d
def chama(t,c):add(t-.06,noise(.5,300,3500,.16));add(t,boom(.45,1.4));add(t,bell({'v':220,'d':660,'a':440}[c],.10,2.4));add(t,bell({'v':233,'d':990,'a':523}[c],.05,2))
def ratos(t,d,g):
    for i in range(int(d*9)):add(t+rng.random()*d,pio(g*(.4+.6*rng.random()),1500+900*rng.random(),.07+.06*rng.random()));add(t+rng.random()*d,click(g*1.5))
def passos(t,d,g):
    for i in range(int(d*8)):add(t+i/8+rng.random()*.04,click(g*(.5+.5*rng.random())))
add(0,boom(.45));flauta(.05,.05);ratos(0,2.2,.035);add(T[15],noise(.4,400,5000,.22));add(T[15],boom(.5))
add(S[1],noise(.5,300,3500,.18));add(S[1]+.1,bell(660,.08));add(S[1]+.1,bell(990,.04))
chama(S[2],'v');chama(T[16],'d');chama(T[17],'a')
ratos(S[3],S[4]-S[3],.05);flauta(S[4]+.1,.045);flauta(S[4]+2.0,.04,((587,.2),(698,.2),(587,.3)));ratos(S[4],S[5]-S[4],.03)
chama(T[18],'v');ratos(S[6],1.5,.05);add(T[19],noise(.7,400,5000,.22));add(T[19],boom(.6))
add(S[7],boom(.7));add(S[7],bell(196,.13,4));add(L(6,6),bell(196,.10,4));add(L(6,12),bell(196,.10,3))
passos(S[8],S[9]-S[8],.13);flauta(S[8]+.2,.035,((587,.4),(698,.4),(880,.7),(698,.4),(587,.8)))
add(S[9],click(.6));add(S[9]+.12,click(.4));add(S[9],noise(1.5,200,900,.07));chama(T[20],'d')
passos(S[11],1.6,.10);add(S[12],noise(1.7,200,1000,.09));add(S[12]+.5,sting(.05));chama(S[13],'a')
add(S[14],boom(.6));add(S[14],noise(.8,120,700,.14));chama(T[21],'v');chama(T[22],'d')
f=np.fft.rfftfreq(n,1/SR);x=np.fft.irfft(np.fft.rfft(rng.normal(0,1,n))/(1+(f/350)**2),n);mu+=x/np.abs(x).max()*.05
for k in(55,55.4,82.4,110.3):mu+=.028*np.sin(2*np.pi*k*tt)*(.7+.3*np.sin(2*np.pi*.07*tt+k))
add(0,.018*bp(ns(D),200,900)*(.6+.4*np.sin(2*np.pi*.18*tt[:int(D*SR)])),mu)
A=[293.7,349.2,440,587.3,523.3,440];t=.2;k=0
while t<D-1:add(t,bell(A[k%6],.026),mu);t+=.62;k+=1
quiet=np.interp(tt,[0,S[9]-.05,S[9]+.05,S[10]-.05,S[10]+.05,S[11]+.1,S[11]+.2,S[12],D],[1,1,.15,.15,1,1,.12,.12,1])
o=(voz+fx*.7+mu*quiet)*np.clip((D-tt)/.02,0,1);o*=min(1,.95/np.abs(o).max());sf.write('vid/voz20.wav',o,SR)
env=[float(np.sqrt(np.mean(voz[int(i/30*SR):int((i+1.5)/30*SR)+1]**2))) for i in range(int(D*30)-1)];env=np.clip(np.array(env)/np.percentile(env,90),0,1).round(2).tolist()
open('vid/data20.js','w').write('const LINES='+json.dumps(lines,ensure_ascii=False)+f',DUR={D},EV={json.dumps(env)};');print('DUR',D,[round(l['s'],1) for l in lines])
