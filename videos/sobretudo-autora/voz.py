#!/usr/bin/env python3
"""Narração com o Kokoro (voz aberta, roda local). Uma geração por frase, com pausas medidas. Grava narracao.wav."""
import re, sys, numpy as np, soundfile as sf
from pathlib import Path
from kokoro_onnx import Kokoro
D=Path(__file__).resolve().parent; M=Path(sys.argv[1]); voz=sys.argv[2] if len(sys.argv)>2 else "pm_alex"; so=int(sys.argv[3]) if len(sys.argv)>3 else None
# nomes ingleses escritos como se falam
FALA=[("Harry Potter","Réri Póter"),("Potter","Póter"),("King's Cross","Quins Cróss"),("Bloomsbury","Blúmsberi"),("New York Times","Niu Iórc Táimes"),("Joanne","Djoéne"),("Anne","Éne"),("Jessica","Jéssica"),("Manchester","Mántchester"),("Bristol","Brístol"),("Oxford","Óxford"),("Ford Anglia","Fórde Ânglia"),("J. K.","jóta, cá."),("o like","o láique"),
 ("69 libras","sessenta e nove libras"),("600 libras","seiscentas libras"),("31 de julho de 1965","trinta e um de julho de mil novecentos e sessenta e cinco"),("26 de junho de 1997","vinte e seis de junho de mil novecentos e noventa e sete"),("de 1990","de mil novecentos e noventa"),("de 1993","de mil novecentos e noventa e três"),("de 1995","de mil novecentos e noventa e cinco"),("de 2007","de dois mil e sete"),("Em 2021","Em dois mil e vinte e um"),("105 mil","cento e cinco mil"),("471 mil","quatrocentos e setenta e um mil"),("600 milhões","seiscentos milhões"),("80 línguas","oitenta línguas"),("24 horas","vinte e quatro horas"),
 ("6 anos","seis anos"),("9 anos","nove anos"),("15 anos","quinze anos"),("17 anos","dezessete anos"),("24 anos","vinte e quatro anos"),("25 anos","vinte e cinco anos"),("26 anos","vinte e seis anos"),("28 anos","vinte e oito anos"),("29 anos","vinte e nove anos"),("30 anos","trinta anos"),("31 anos","trinta e um anos"),("34 anos","trinta e quatro anos"),("41 anos","quarenta e um anos"),("35 anos","trinta e cinco anos"),("45 anos","quarenta e cinco anos")]
FALA.sort(key=lambda a:-len(a[0]))
k=Kokoro(str(M/"kokoro-v1.0.onnx"),str(M/"voices-v1.0.bin")); SR=24000; out=[]; n=0
sil=lambda s: np.zeros(int(s*SR),np.float32)
linhas=(D/"roteiro.txt").read_text(encoding="utf-8").splitlines(); bloco=False
for l in linhas:
    if l.startswith("=="): bloco=True; continue
    if "|" not in l: continue
    i,f=[x.strip() for x in l.split("|",1)]
    if so is not None and n>=so: break
    n+=1
    if out: out.append(sil(.75 if bloco else .12))
    bloco=False
    for a,b in FALA: f=f.replace(a,b)
    for fr in re.findall(r"[^.!?]+[.!?]*",f):
        if not fr.strip(): continue
        x,sr=k.create(fr.strip(),voice=voz,speed=1.0,lang="pt-br"); assert sr==SR
        e=np.where(np.abs(x)>.012)[0]; x=x[max(0,e[0]-600):e[-1]+1500]; x=x*(.11/max(1e-4,np.sqrt(np.mean(x[np.abs(x)>.01]**2))))
        out+=[x.astype(np.float32),sil(.3 if fr.strip()[-1] in ".!?" else .05)]
y=np.concatenate(out); y=np.clip(y,-1,1); s=sys.argv[4] if len(sys.argv)>4 else str(D/"narracao.wav"); sf.write(s,y,SR); print(s,round(len(y)/SR,1),"s")
