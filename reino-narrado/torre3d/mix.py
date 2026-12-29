# usa vid/voz + tempos por palavra; serve para a voz provisória e para a final
import json,sys,re,numpy as np,soundfile as sf,librosa
from scipy.signal import butter,sosfilt
SR=48000;v=librosa.load('torre/v.wav',sr=SR)[0];lines=json.load(open('torre/lines.json'));F=[w for l in lines for w in l['words']]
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
add(.0,range_(.05));add(.5,range_(.04,80));add(L(0,6),noise(.35,1500,7000,.10));add(L(0,7),boom(.35))
add(L(1)-.1,noise(6.9,150,700,.055));add(L(1,14),range_(.04));add(L(1,17),range_(.035,85))
add(L(2),boom(.3));corrente(L(2,6),1.0);add(L(2,6),boom(.5));add(L(3),click(.4));add(L(3,5)-.05,noise(.3,1500,7000,.12));add(L(3,5),boom(.5));add(L(3,5),bell(294,.07,3))
add(L(4,0)+.05,noise(.6,1200,8000,.14))
for a_,b_ in((7,9),(10,11),(12,12)):add(L(4,a_),noise(lines[4]['words'][b_]['e']-L(4,a_)+.1,2500,7000,.05))
add(L(4,12),boom(.5));add(L(4,12),sting(.05));add(L(5),noise(1.2,200,1200,.07));add(L(5),boom(.45));add(L(5,6),cor(.35));add(L(5,8),cor(.35))
add(L(6,8)-.15,noise(.35,2500,7000,.09));add(L(6,12)-.15,noise(.35,2500,7000,.09))
t=L(7,4)
while t<E(7):add(t,noise(.16,2500,7500,.085));t+=.2
add(L(8,1),click(.6));add(L(8,6),sting(.13));add(L(8,6),boom(.7));add(L(9),cor(.4));add(L(9)+.9,cor(.4))
add(L(10)+.95,boom(.35));add(L(10)+.95,click(.7))
for i in range(5):add(L(10)+1.5+i*.39,click(.22))
add(L(11)-.1,noise(D-L(11),150,800,.085))
for i in range(4):add(L(11)+i*.75,range_(.05,70+i*6))
add(L(11,4),boom(.4))
for i in range(4):add(L(12)+i*.55,cor(.45))
add(L(12,2),sting(.12));add(L(12,2),boom(.7));add(L(13,1),bell(2300,.05,1.2));add(L(13,4),click(.5));add(L(13,6),click(.5))
# lume do forno
for i in range(int(D*7)):
    x=rng.random()*D
    if not(L(1)-.1<x<L(2)-.1 or x>L(11)-.1):add(x,click(.03+.05*rng.random()),mu)
f=np.fft.rfftfreq(n,1/SR);x=np.fft.irfft(np.fft.rfft(rng.normal(0,1,n))/(1+(f/350)**2),n);mu+=x/np.abs(x).max()*.05
for k in(55,55.4,82.4,110.3):mu+=.028*np.sin(2*np.pi*k*tt)*(.7+.3*np.sin(2*np.pi*.07*tt+k))
add(0,.018*bp(ns(D),200,900)*(.6+.4*np.sin(2*np.pi*.18*tt[:int(D*SR)])),mu)
A=[293.7,440,523.3,466.2,440,349.2];t=.2;k=0
while t<D-1:add(t,bell(A[k%6],.026),mu);t+=.62;k+=1
quiet=np.interp(tt,[0,L(8,2),L(8,2)+.05,L(8,6)-.05,L(8,6),L(12)-.1,L(12),L(12,2)-.05,L(12,2),D],[1,1,.2,.2,1,1,.25,.25,1,1])
o=(voz+fx*.7+mu*quiet)*np.clip((D-tt)/.02,0,1);o*=min(1,.95/np.abs(o).max());sf.write('vid/voz18.wav',o,SR)
env=[float(np.sqrt(np.mean(voz[int(i/30*SR):int((i+1.5)/30*SR)+1]**2))) for i in range(int(D*30)-1)];env=np.clip(np.array(env)/np.percentile(env,90),0,1).round(2).tolist()
open('vid/data18.js','w').write('const LINES='+json.dumps(lines,ensure_ascii=False)+f',DUR={D},EV={json.dumps(env)};');print('DUR',D,[round(l['s'],1) for l in lines])
