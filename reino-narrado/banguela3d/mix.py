# usa vid/voz + tempos por palavra; serve para a voz provisória e para a final
import json,sys,re,numpy as np,soundfile as sf,librosa
from scipy.signal import butter,sosfilt
SR=48000;v=librosa.load('drag/v.wav',sr=SR)[0];lines=json.load(open('drag/lines.json'));F=[w for l in lines for w in l['words']]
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
add(.0,rugido(.10,1.5,48));add(.0,boom(.5));add(L(0,4)-.1,click(.5));add(L(0,4)+.05,pio(.10));add(L(0,7),pio(.05,1100,.2));add(L(0,7)+.3,asa(.12));add(L(0,7)+.7,asa(.12))
add(L(1)-.1,noise(.6,1200,7000,.10));add(L(1,11)-.08,click(.7));add(L(1,11),pio(.11,1000,.3));add(L(1,11)-.05,bell(880,.05,1.6));add(L(1,13)-.1,noise(.7,300,2500,.08))
add(L(2),pio(.05,1200,.2));add(L(2,8)-.3,pio(.10,700,.5));add(L(2,8),boom(.4));add(L(2,13),bell(660,.06,1.8))
add(L(3,3),boom(.35));add(L(3,4),click(.5));add(L(4)-.08,boom(.4));add(L(4)-.08,click(.7));add(L(4,10)-.1,noise(.7,900,7000,.14));add(L(4,14),boom(.35))
add(L(5,1),boom(.6));add(L(5,1),sting(.07));add(L(5,2)-.05,noise(.9,400,2600,.10));add(L(5,5)+.1,pio(.07,620,.25));add(L(5,5)+.35,click(.4))
onda(L(6)-.1,L(7)-L(6),.07)
for i in range(6):add(L(6)+.1+i*.7,asa(.22,.5))
add(L(6),rugido(.05,1.4,55));add(L(6),boom(.4))
for i in range(5):add(L(7)+.15+i*.45,click(.22))
add(L(7,10)-.1,noise(.6,900,6000,.10));add(L(7,11),bell(440,.08,3));add(L(7,11),boom(.5))
onda(L(8)-.1,L(11)-L(8),.075);add(L(8,7)-.1,sting(.12));add(L(8,8),boom(.8));add(L(8,8)-.2,rugido(.07,2.0,38));add(L(9,4),boom(.7));add(L(9)+.3,splash(.14));add(L(9)+1.2,splash(.10))
add(L(9,7)+.6,rugido(.20,2.6,44));add(L(9,7)+.6,boom(.8));add(L(9,12),boom(.5));add(L(10,4),pio(.09,950,.3));add(L(10,6),bell(660,.05,1.6));add(L(11,4),click(.6));add(L(11,7),click(.6));add(L(11,7),pio(.12,1050,.32))
f=np.fft.rfftfreq(n,1/SR);x=np.fft.irfft(np.fft.rfft(rng.normal(0,1,n))/(1+(f/350)**2),n);mu+=x/np.abs(x).max()*.05
for k in(55,55.4,82.4,110.3):mu+=.028*np.sin(2*np.pi*k*tt)*(.7+.3*np.sin(2*np.pi*.07*tt+k))
add(0,.018*bp(ns(D),200,900)*(.6+.4*np.sin(2*np.pi*.18*tt[:int(D*SR)])),mu)
A=[293.7,349.2,440,587.3,523.3,440];t=.2;k=0
while t<D-1:add(t,bell(A[k%6],.026),mu);t+=.62;k+=1
quiet=np.interp(tt,[0,L(8,5),L(8,5)+.05,L(8,7)-.05,L(8,7),D],[1,1,.2,.2,1,1])
o=(voz+fx*.7+mu*quiet)*np.clip((D-tt)/.02,0,1);o*=min(1,.95/np.abs(o).max());sf.write('vid/voz19.wav',o,SR)
env=[float(np.sqrt(np.mean(voz[int(i/30*SR):int((i+1.5)/30*SR)+1]**2))) for i in range(int(D*30)-1)];env=np.clip(np.array(env)/np.percentile(env,90),0,1).round(2).tolist()
open('vid/data19.js','w').write('const LINES='+json.dumps(lines,ensure_ascii=False)+f',DUR={D},EV={json.dumps(env)};');print('DUR',D,[round(l['s'],1) for l in lines])
