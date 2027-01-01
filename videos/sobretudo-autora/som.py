#!/usr/bin/env python3
"""Trilha e efeitos originais, sintetizados aqui. Lê tempo.json, grava som.wav (48 kHz estéreo)."""
import json, re, unicodedata, numpy as np, wave
from pathlib import Path
D=Path(__file__).resolve().parent; T=json.load(open(D/"tempo.json")); SR=48000; N=int((T["duracao"]+.5)*SR)
M=np.zeros((N,2),np.float32); F=np.zeros((N,2),np.float32); R=np.random.default_rng(7)
limpo=lambda s:re.sub(r"[^a-z0-9]","",unicodedata.normalize("NFD",s.lower()))
P={p["id"]:p for p in T["planos"]}; ini=lambda i:P[i]["ini"]
def quando(i,w): return next(a[1] for a in P[i]["palavras"] if limpo(a[0])==limpo(w))
hz=lambda n:440*2**((n-69)/12)
def soma(B,x,t,g=1,pan=0):
    i=int(t*SR)
    if i<0 or i>=N: return
    x=x[:N-i]; B[i:i+len(x),0]+=x*g*np.sqrt((1-pan)/2); B[i:i+len(x),1]+=x*g*np.sqrt((1+pan)/2)
tt=lambda d:np.arange(int(d*SR))/SR
cacheP={}
def piano(n,d=2.6):
    if n not in cacheP:
        t=tt(d); f=hz(n); cacheP[n]=(sum(a*np.sin(2*np.pi*f*h*(1+.0003*h*h)*t)*np.exp(-t*(1.1+.7*h)) for h,a in [(1,1),(2,.42),(3,.18),(4,.08)])*np.minimum(1,t/.006)*np.minimum(1,(d-t)/.2)).astype(np.float32)
    return cacheP[n]
def corda(n,d):
    t=tt(d); f=hz(n); x=sum(np.sin(2*np.pi*f*h*(1+dt)*t+np.sin(2*np.pi*4.8*t+h)*.05*h)/h**1.7 for h in (1,2,3,4) for dt in (-.0017,.0019))
    return (x*.3*np.minimum(1,t/1.1)*np.minimum(1,(d-t)/1.3).clip(0)).astype(np.float32)
def baixo(n,d=.9): t=tt(d); return (np.sin(2*np.pi*hz(n)*t)*np.exp(-t*2.4)*np.minimum(1,t/.008)).astype(np.float32)
def ruido(d,corte=.2):
    x=R.standard_normal(int(d*SR)).astype(np.float32); k=max(1,int(1/corte)); return np.convolve(x,np.ones(k)/np.sqrt(k),"same").astype(np.float32)
# climas: (bpm, acordes em MIDI, padrão, força do pad, ritmo)
C=lambda *a:[list(x) for x in a]
CL={"misterio":(76,C((57,60,64),(53,57,60),(55,59,62),(52,55,59)),.8,0),"doce":(92,C((60,64,67),(57,60,64),(53,57,60),(55,59,62)),.5,1),"triste":(58,C((57,60,64),(52,55,59),(53,57,60),(52,56,59)),1,0),
 "viagem":(104,C((62,66,69),(59,62,66),(55,59,62),(57,61,64)),.55,2),"tenso":(84,C((52,55,59),(53,57,60),(50,53,57),(51,54,59)),.8,1),"alegre":(112,C((60,64,67),(55,59,62),(57,60,64),(53,57,60)),.5,2),"vitoria":(100,C((62,66,69),(57,61,64),(59,62,66),(55,59,62)),.85,2),"terno":(70,C((65,69,72),(60,64,67),(62,65,69),(58,62,65)),.9,0)}
TR=[("i1","misterio"),("a1","doce"),("c1","tenso"),("c2","doce"),("d1","triste"),("d2","viagem"),("e1","tenso"),("f1","misterio"),("f5","viagem"),("g1","triste"),("h1","tenso"),("h2","viagem"),("j1","terno"),("j2","triste"),("j7","terno"),("p1","alegre"),("k1","viagem"),("l1","tenso"),("m1","misterio"),("m2","doce"),("m4","vitoria"),("m5","tenso"),("n1","doce"),("n3","viagem"),("n5","vitoria"),("o2","doce"),("q1","vitoria"),("q3","terno"),("r1","vitoria"),("r4","doce"),("r5","terno"),("r7","vitoria"),("s1","alegre")]
for j,(i,c) in enumerate(TR):
    a=max(0,ini(i)-.15); b=ini(TR[j+1][0])+.5 if j+1<len(TR) else T["duracao"]; bpm,ac,pad,rit=CL[c]; q=60/bpm; comp=q*4; n=0; t=a
    while t<b-.4:
        A=ac[n%4]; d=min(comp+1.2,b-t+.9)
        for k,x in enumerate(A): soma(M,corda(x,d),t,.085*pad,[-.5,0,.5][k])
        soma(M,corda(A[0]-12,d),t,.09*pad)
        # melodia arpejada, com desenho próprio que varia a cada volta
        S=[A[0]+12,A[2]+12,A[1]+12,A[2]+12,A[0]+24,A[2]+12,A[1]+12,A[2]+12]; passo=q/2 if rit else q
        for k in range(8 if rit else 4):
            u=t+k*passo
            if u>b-.3 or R.random()<(.18 if rit else .3): continue
            v=S[(k+(n//4)*3)%8]; soma(M,piano(v),u,(.085 if k%4==0 else .055)*(1+.15*R.random()),(-.35 if k%2 else .35))
        if n%4==3 and not rit: soma(M,piano(A[1]+24),t+q*2.5,.04,.2)
        if rit:
            for k in range(4):
                if t+k*q<b-.3 and (rit==2 or k%2==0): soma(M,baixo(A[0]-24 if A[0]>54 else A[0]-12),t+k*q,.13)
        if rit==2:
            for k in range(8):
                u=t+k*q/2
                if u<b-.3: x=ruido(.05,1)*np.exp(-tt(.05)*90); soma(M,x,u,.012 if k%2 else .006,.3)
        t+=comp; n+=1
# ---- efeitos
def sopro(d=.55,g=1): x=ruido(d,.12); e=np.sin(np.pi*np.linspace(0,1,len(x))**1.6)**2; return x*e*g
def batida(f=70,d=.5): t=tt(d); return (np.sin(2*np.pi*(f*t+18*np.exp(-t*18)/18*3))*np.exp(-t*9)).astype(np.float32)
def sino(n,d=2.4): t=tt(d); f=hz(n); return (sum(a*np.sin(2*np.pi*f*r*t)*np.exp(-t*k) for r,a,k in [(1,1,2),(2.76,.5,3.4),(5.4,.22,6)])*np.minimum(1,t/.003)).astype(np.float32)
def clique(d=.03,g=1): return ruido(d,1)*np.exp(-tt(d)*160)*g
def carimbo(): x=batida(95,.28); y=clique(.04); x[:len(y)]+=y*.35; return x
def papel(d=.35): x=ruido(d,1); return x*(R.random(len(x)//400+1).repeat(400)[:len(x)]**2)*np.sin(np.pi*np.linspace(0,1,len(x)))
def moeda(): return sino(97+R.integers(0,5),.5)
def caixa(t): soma(F,clique(.04),t,.2); soma(F,sino(88,1.2),t+.06,.11); soma(F,sino(93,1.4),t+.12,.1)
for b in T["blocos"][1:]:
    t=T["planos"][b["de"]]["ini"]; soma(F,sopro(.7),max(0,t-.45),.09); soma(F,batida(58,.8),t,.34); soma(F,sino(76,2.2),t+.02,.045)
for a,p in zip(T["planos"],T["planos"][1:]): soma(F,sopro(.38),p["ini"]-.2,.03)
d=P["i3"]["fim"]-ini("i3")
for i in range(12): soma(F,carimbo(),ini("i3")+.72+i*(d-1.6)/12,.3,(i%4-1.5)*.3)
for i in range(7): soma(F,moeda(),ini("i2")+3.1+i*.13,.03,.2)
for a in ("i4","f1"): 
    for k in range(3): soma(F,sino(50+k*7,1.6),quando(a,"trem")+.1,.02)
t0=ini("f1"); x=ruido(5,.06); x*=np.linspace(1,0,len(x))**1.2*(.6+.4*np.sign(np.sin(2*np.pi*3.3*tt(5)))); soma(F,x.astype(np.float32),t0,.06); soma(F,sopro(1.3),t0+4.6,.1)
for i,g in (("f1",6.2),("k1",5.2)):
    for k in range(7): soma(F,clique(.02),ini(i)+g+k*.5,.2,.2)
for k in range(6): soma(F,batida(120,.12),ini("b1")+4.6+k*.35,.1)
x=ruido(3.8,.03); soma(F,x*np.minimum(1,tt(3.8)).clip(0,1)*(.8+.2*np.sin(2*np.pi*23*tt(3.8))),ini("d3"),.09)
for k in range(13): soma(F,batida(62,.25),ini("d2")+k*.476,.22)
soma(F,batida(48,1.1),ini("e1")+P["e1"]["fim"]*0+.59*(P["e1"]["fim"]-ini("e1")),.6)
for c,g in (("f2",[76,79,83,88]),("f4",[71,76,79]),("q3",[88,83,79,76]),("g4",[71,74]),("r6",[79,84,88])):
    u=quando("f2","menino") if c=="f2" else ini(c)+(2 if c!="q3" else 1.8)
    for k,n in enumerate(g): soma(F,sino(n,2.6),u+k*.16,.05,(-1)**k*.4)
for c,a,dd in (("g1",0,7),("g2",0,3.8),("h1",.3,4.5),("j6",0,6),("d1",5.3,4)):
    x=ruido(dd,.5); soma(F,x*np.minimum(1,np.minimum(tt(dd),dd-tt(dd)).clip(0)),ini(c)+a,.011)
def teclas(i,dd,r=8):
    n=0; t=ini(i)+.2
    while t<ini(i)+dd: soma(F,clique(.025),t,.14*(.6+.4*R.random()),.1); n+=1; t+=1/r*(.6+.8*R.random()); (n%17==0) and soma(F,sino(95,.9),t,.03)
teclas("e3",3.5); teclas("k4",3.1,9); teclas("p1",3,5)
for k in range(6): soma(F,papel(),ini("f5")+.3+k*.45,.035); soma(F,papel(),ini("i1")+.05+k*.38,.045,(-1)**k*.5)
for c,w in (("i2","69"),("j4","69")): caixa(quando(c,w)+.1)
for w in ("recusa","Outra"): soma(F,carimbo(),quando("l2",w),.4)
d=P["l3"]["fim"]-ini("l3")
for k in range(12): soma(F,papel(.2),ini("l3")+k*(d-1)/12+.25,.07); soma(F,batida(110,.1),ini("l3")+k*(d-1)/12+.5,.1)
for k in range(14): soma(F,papel(.25),ini("p3")+3.1+k*.11,.04)
for c,w,a in (("p1","like",0),("s3","like",0),("p1","inscreve",0),("s3","segue",0)): soma(F,sino(84,.7),quando(c,w)+.1,.07); soma(F,sino(91,.7),quando(c,w)+.18,.06)
soma(F,batida(90,.35),ini("m1")+2.8,.4)
for k in range(9): soma(F,batida(150,.08),quando("m2","some")+.1+k*.13,.14,-.1*k); soma(F,batida(150,.08),ini("m3")+.05+k*.12,.14,-.8+.08*k)
for k,n in enumerate((72,76,79,84)): soma(F,sino(n,2),quando("m4","Uma")+.1+k*.09,.06)
for k in range(6): soma(F,clique(.03),quando("m7","desaparece")+k*.13,.2); 
soma(F,batida(70,.6),quando("m7","letras")-.45,.35); soma(F,sino(81,2),quando("m7","letras")-.45,.06)
u=ini("n3")+.45*(P["n3"]["fim"]-ini("n3")); dd=P["n3"]["fim"]-u
for k in range(6): soma(F,sino(76+k*2,.6),u+k*dd/6.5,.05)
for c,w in (("n4","105"),("r2","471")):
    u=quando(c,w); soma(F,carimbo(),u-.02,.6); caixa(u+.1); x=ruido(2.6,.9); e=(R.random(len(x)//900+1).repeat(900)[:len(x)]>.55)*np.minimum(1,tt(2.6)*3)*np.exp(-tt(2.6)*.9); soma(F,x*e,u+.25,.02)
for k in range(8): soma(F,moeda(),ini("n5")+4.3+k*.09,.02)
for w in ("primeiro","segundo","terceiro"): soma(F,batida(80,.4),quando("o1",w)+.1,.35); soma(F,sino(79,1.5),quando("o1",w)+.15,.05)
for k in range(12): soma(F,sino(55,2.2),ini("q1")+3.2+k*.62,.018)
for k in range(30): soma(F,batida(100+R.integers(0,60),.1),ini("q2")+.9+k*.1,.09,R.random()*1.2-.6)
for k in range(30): soma(F,clique(.03),ini("r3")+k*.085,.12,.4)
f0=ini("r4")+.45*(P["r4"]["fim"]-ini("r4"))
for k in range(7): soma(F,clique(.05),f0+.3+k*.91,.22,.4)
for w in ("astronauta","faraó","jogador"): soma(F,sopro(.3),quando("s2",w)-.2,.1); soma(F,sino(76,.9),quando("s2",w)-.1,.06)
# ---- sala (reverberação por convolução em blocos)
L=int(2.2*SR); ir=np.stack([R.standard_normal(L)*np.exp(-np.arange(L)/SR*3.1) for _ in (0,1)],1).astype(np.float32); ir[:int(.012*SR)]=0; ir/=np.sqrt((ir**2).sum(0))
def conv(x,h):
    n=1<<20; H=np.fft.rfft(h,n); b=n-len(h); y=np.zeros(len(x)+n,np.float32)
    for i in range(0,len(x),b): y[i:i+n]+=np.fft.irfft(np.fft.rfft(x[i:i+b],n)*H,n).astype(np.float32)
    return y[:len(x)]
rev=lambda B:np.stack([conv(B[:,c],ir[:,c]) for c in (0,1)],1)
M=M+rev(M)*.38; F=F+rev(F)*.2
e=np.minimum(1,np.arange(N)/SR/.4)*np.minimum(1,(N-np.arange(N))/SR/2.2); M*=e[:,None]
for nome,B,alvo in (("musica",M,.075),("efeitos",F,None)):
    if alvo: B=B*(alvo/np.sqrt((B**2).mean()))
    B=np.tanh(B*1.0); w=wave.open(str(D/f"{nome}.wav"),"wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((B*32000).astype("<i2").tobytes()); w.close(); print(nome,"rms",round(float(np.sqrt((B**2).mean())),3),"pico",round(float(np.abs(B).max()),2))
