"""Grava roteiro.txt com Kokoro (pt-BR). Uso: narrar.py PASTA_MODELO SAIDA — escreve voz.wav e cenas.json."""
import sys, json, os, hashlib
import numpy as np, soundfile as sf
from concurrent.futures import ProcessPoolExecutor
from scipy.signal import resample_poly
VOZ = {'S':('pm_alex',1.03,.90), 'C':('pm_santa',1.12,1.16), 'O':('pm_santa',.92,.84), 'L':('pf_dora',1.0,1.0)}  # voz, velocidade, fator de duração (tom)
SR = 24000
def ler(caminho):
    cenas=[]
    for l in open(caminho, encoding='utf8'):
        l=l.strip()
        if not l or l[0]=='#': continue
        if l[0]=='@':
            p=(l[1:].split('|')+['',''])[:3]; cenas.append(dict(img=p[0],cartela=p[1],expr=p[2],falas=[]))
        else: cenas[-1]['falas'].append([l[0], l[3:]])
    return cenas
def ini(m):
    global K, CACHE
    CACHE=m+'/cache'; os.makedirs(CACHE,exist_ok=True)
    import onnxruntime as ort
    from kokoro_onnx import Kokoro
    o=ort.SessionOptions(); o.intra_op_num_threads=1
    K=Kokoro.from_session(ort.InferenceSession(m+'/kokoro-v1.0.onnx',o), m+'/voices-v1.0.bin')
def gravar(f):
    c=f'{CACHE}/{hashlib.md5(repr((f,VOZ[f[0]])).encode()).hexdigest()}.npy'
    if not os.path.exists(c): np.save(c, sintetizar(f))
    return np.load(c)
def sintetizar(f):
    v,vel,tom=VOZ[f[0]]
    a,_=K.create(f[1],voice=v,speed=vel*tom,lang='pt-br')
    if tom!=1: a=resample_poly(a,int(round(tom*100)),100)
    if f[0]=='C':
        e=np.zeros(len(a)+SR//2); e[:len(a)]=a
        for d,g in((.11,.4),(.23,.25),(.37,.13)): n=int(d*SR); e[n:n+len(a)]+=a*g
        a=e
    return (a/np.abs(a).max()*.85).astype('float32')
if __name__=='__main__':
    m,s=sys.argv[1:]; cenas=ler(os.path.dirname(os.path.abspath(__file__))+'/roteiro.txt')
    fs=[f for c in cenas for f in c['falas']]
    with ProcessPoolExecutor(4,initializer=ini,initargs=(m,)) as ex: audios=list(ex.map(gravar,fs))
    out=[];t=0;it=iter(audios)
    for c in cenas:
        c['ini']=t; pre=.9 if c['cartela'] else .12
        out.append(np.zeros(int(pre*SR),'float32')); t+=len(out[-1])/SR; novas=[]
        for q,txt in c['falas']:
            a=next(it); novas.append(dict(quem=q,texto=txt,ini=t,fim=t+len(a)/SR)); out+=[a,np.zeros(int(.56*SR),'float32')]; t+=len(a)/SR+int(.56*SR)/SR
        c['falas']=novas; c['fim']=t
    y=np.concatenate(out); assert abs(len(y)/SR-t)<.05
    sf.write(s+'/voz.wav',y,SR); json.dump(cenas,open(s+'/cenas.json','w'),ensure_ascii=False,indent=1)
    print('duração',round(t/60,2),'min; cenas',len(cenas))
