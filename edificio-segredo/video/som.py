"""Mistura narração, ambiente e efeitos do episódio 1. Uso: python som.py saida.wav (tudo sintetizado aqui, sem áudio de terceiros)"""
import json, subprocess, sys
from pathlib import Path
import numpy as np, soundfile as sf
R=Path(__file__).resolve().parent.parent; sr=44100; rng=np.random.default_rng(3)
T=json.loads((R/'audios/ep1.json').read_text()); FIM=T[-1]['fim']+1.6; N=int(FIM*sr)
b=subprocess.run(['ffmpeg','-v','error','-i',str(R/'audios/ep1.mp3'),'-ar',str(sr),'-ac','1','-f','f32le','-'],capture_output=True,check=True).stdout
v=np.zeros(N); x=np.frombuffer(b,np.float32)[:N]; v[:len(x)]=x
i=int((T[8]['ini']-.05)*sr); seg=v[i:].copy()            # última fala: eco de interfone
S=np.fft.rfft(seg); f=np.fft.rfftfreq(len(seg),1/sr); S*=(f>220)&(f<6500); s2=np.fft.irfft(S,len(seg))*1.35
for d,g in((.16,.16),(.33,.09)): k=int(d*sr); s2[k:]+=g*s2[:-k].copy()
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
put(.05,boom(),.5); put(.35,metal(),.16); put(T[1]['ini'],papel(),.35); put(T[2]['ini']-.1,metal(.7),.18); put(T[2]['fim'],boom(),.35)
put(T[4]['ini']+2.4,boom(),.45); a=T[6]['ini']
put(a+.9,buzz(),.12); put(a+1.9,buzz(),.12); put(T[7]['ini']+.35,clique(),.3); put(T[8]['ini']-.7,boom(1),.25); put(T[8]['fim']+.15,boom(1.4),.6)
t=np.arange(N)/sr
amb=sum(np.sin(2*np.pi*q*t+p+.6*np.sin(2*np.pi*r*t)) for q,p,r in((55,0,.07),(82.4,1,.05),(110.4,2,.09),(130.8,.4,.06)))/4*(.7+.3*np.sin(2*np.pi*.12*t))
amb*=np.minimum(1,t/1.0)*np.minimum(1,(FIM-t)/.6)
m=v+fx+.075*amb; m/=max(1,abs(m).max()/.95); sf.write(sys.argv[1],m,sr); print(round(FIM,2),'s')
