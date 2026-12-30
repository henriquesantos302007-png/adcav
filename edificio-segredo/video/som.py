"""Mistura narração, ambiente e efeitos. Uso: python som.py ep1 saida.wav (efeitos sintetizados aqui, sem áudio de terceiros)"""
import json, subprocess, sys
from pathlib import Path
import numpy as np, soundfile as sf
R=Path(__file__).resolve().parent.parent; sr=44100; rng=np.random.default_rng(3); EP=sys.argv[1]
T=json.loads((R/f'audios/{EP}.json').read_text()); FIM=T[-1]['fim']+1.6; N=int(FIM*sr)
b=subprocess.run(['ffmpeg','-v','error','-i',str(R/f'audios/{EP}.mp3'),'-ar',str(sr),'-ac','1','-f','f32le','-'],capture_output=True,check=True).stdout
v=np.zeros(N); x=np.frombuffer(b,np.float32)[:N]; v[:len(x)]=x
if EP=='ep1':                                             # última fala: leve som de interfone
    i=int((T[8]['ini']-.05)*sr); seg=v[i:].copy()
    S=np.fft.rfft(seg); f=np.fft.rfftfreq(len(seg),1/sr); S*=(f>200)&(f<6500); s2=np.fft.irfft(S,len(seg))*1.3
    for d,g in((.17,.12),(.34,.06)): k=int(d*sr); s2[k:]+=g*s2[:-k].copy()
    v[i:]=s2
fx=np.zeros(N)
def put(t,y,g=1):
    a=int(t*sr); e=min(N,a+len(y)); fx[a:e]+=g*y[:e-a]
def tt(d): return np.arange(int(d*sr))/sr
def metal(d=.5):
    t=tt(d); return sum(np.sin(2*np.pi*q*t+p)*np.exp(-t*k) for q,p,k in((3120,0,14),(4310,1,18),(5270,2,22),(7050,.5,30)))/4
def papel(d=.35):
    t=tt(d); n=rng.normal(size=len(t)); return np.diff(n,prepend=0)*np.sin(np.pi*t/d)**2*.4
def buzz(d=.75):
    t=tt(d); return np.tanh(3*np.sin(2*np.pi*430*t)*(np.sin(2*np.pi*24*t)>0))*np.minimum(1,np.minimum(t,d-t)/.02)
def boom(d=1.6):
    t=tt(d); return np.sin(2*np.pi*(46*t+18*(1-np.exp(-t*7))/7))*np.exp(-t*3)
def clique():
    t=tt(.08); return rng.normal(size=len(t))*np.exp(-t*90)
def passos(n,p=.32):
    y=np.zeros(int((n*p+.4)*sr))
    for i in range(n): t=tt(.16); q=(np.sin(2*np.pi*(95-10*(i%2))*t)+.25*rng.normal(size=len(t)))*np.exp(-t*34); a=int(i*p*sr); y[a:a+len(q)]+=q
    return y
def arrasta(d):
    t=tt(d); n=np.convolve(rng.normal(size=len(t)),np.ones(60)/60,'same')*4; return n*(.6+.4*np.sin(2*np.pi*9*t+3*np.sin(2*np.pi*1.3*t)))*np.minimum(1,np.minimum(t,d-t)/.15)
def range_(d=1.3):
    t=tt(d); f=260+130*t/d+25*np.sin(2*np.pi*5*t); return np.sign(np.sin(2*np.pi*np.cumsum(f)/sr))*(.5+.5*np.sin(2*np.pi*31*t))*np.minimum(1,np.minimum(t,d-t)/.2)*.5
def toque(): t=tt(.25); return np.sin(2*np.pi*170*t)*np.exp(-t*22)
I=lambda k:T[k]['ini']; F_=lambda k:T[k]['fim']; put(.05,boom(),.45)
if EP=='ep1':
    put(.35,metal(),.16); put(I(1),papel(),.3); put(I(2)-.1,metal(.7),.18); put(F_(2),boom(),.35); put(I(4)+2.4,boom(),.4)
    put(I(6)+.9,buzz(),.1); put(I(6)+1.9,buzz(),.1); put(I(7)+.35,clique(),.3); put(I(8)-.5,boom(1),.2)
if EP=='ep2':
    put(.2,passos(12),.35)
    for w,h in zip(T[1]['texto'].split(),T[1]['pal']):
        if w.startswith('Trezentos'): put(h+.45,toque(),.45)
    put(I(2)+.5,boom(),.4); put(T[4]['pal'][T[4]['texto'].split().index('madeira')],arrasta(1.5),.2); put(I(4)+2.5,boom(.8),.4); put(I(5)+.1,boom(),.4); put(I(6)+2.3,metal(.5),.1)
    put(I(7)+.35,metal(.6),.18); put(I(7)+1.55,clique(),.5); put(I(7)+1.85,clique(),.6); put(I(8)+.02,range_(),.05)
if EP=='ep3':
    put(I(2)+.1,boom(),.35); put(I(3),boom(),.5)
    for i in range(5): put(I(3)+.7+i*.62,toque(),.4); put(I(3)+.86+i*.62,toque(),.28)
    put(I(5)+.2,passos(2,.55),.5); put(I(5)+3.4,papel(.25),.4); put(I(5)+3.95,toque(),.35); put(I(6)+1.9,arrasta(1.2)*.5,.2); put(I(6)+3.3,boom(),.5); put(I(7),boom(1),.3)
put(T[-1]['fim']+.55,boom(1),.6)
t=np.arange(N)/sr
amb=sum(np.sin(2*np.pi*q*t+p+.6*np.sin(2*np.pi*r*t)) for q,p,r in((55,0,.07),(82.4,1,.05),(110.4,2,.09),(130.8,.4,.06)))/4*(.7+.3*np.sin(2*np.pi*.12*t))
amb*=np.minimum(1,t/1.0)*np.minimum(1,(FIM-t)/.6)
m=v+fx+.075*amb; m/=max(1,abs(m).max()/.95); sf.write(sys.argv[2],m,sr); print(round(FIM,2),'s')
