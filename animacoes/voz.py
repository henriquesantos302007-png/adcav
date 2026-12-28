"""Vozes gratuitas quando nao ha creditos: python voz.py episodio pasta_do_modelo -> episodio/kenia.mp3 e lumi.mp3
Precisa de kokoro-onnx e, na pasta, model.onnx + pf_dora.bin, af_heart.bin, af_bella.bin (huggingface onnx-community/Kokoro-82M-v1.0-ONNX, Apache 2.0)."""
import sys,re,subprocess,tempfile
import numpy as np
from kokoro_onnx import Kokoro
# voz: (timbre misturado com a pf_dora, parte, tom, velocidade)
VOZ=dict(kenia=('af_heart',.6,1.34,1.06),lumi=('af_bella',.75,1.1,1.0))
def sobe(a,sr,dur=.42,k=1.45):     # o modelo nao entoa perguntas: sobe o tom no fim da frase
    n=int(dur*sr);e=np.flatnonzero(np.abs(a)>.02)[-1]+1;i=max(0,e-n);r=np.ones(len(a));r[i:e]=1+(k-1)*np.linspace(0,1,e-i)**1.5;r[e:]=k
    t=np.cumsum(r);return np.interp(t[t<len(a)-1],np.arange(len(a)),a).astype(np.float32)
def main(ep,D):
    s=open(f'{ep}/ep.py').read();ns={};exec(s[s.index('FALAS='):s.index('LN,TXT')],ns)
    V={n:np.fromfile(f'{D}/{n}.bin',np.float32).reshape(-1,1,256) for n in('pf_dora','af_heart','af_bella')}
    with tempfile.TemporaryDirectory() as t:
        np.savez(t+'/v.npz',**V);K=Kokoro(D+'/model.onnx',t+'/v.npz')
    for n,(o,m,tom,vel) in VOZ.items():
        v=V['pf_dora'].copy();v[...,:128]=(1-m)*v[...,:128]+m*V[o][...,:128];q=[]     # timbre misturado, entoacao brasileira
        for w,x in ns['FALAS']:
            if w!=n:continue
            for f in re.findall(r'[^.!?]+[.!?]+',x):
                a,sr=K.create(f.strip(),voice=v,speed=vel,lang='pt-br');q+=[sobe(a,sr) if '?' in f else a,np.zeros(int(.12*sr),np.float32)]
            q.append(np.zeros(int(.5*sr),np.float32))
        subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(sr),'-ac','1','-i','-','-af',f'rubberband=pitch={tom}:formant=shifted,treble=g=2:f=5000,loudnorm=I=-17:TP=-2','-ar','44100','-b:a','160k',f'{ep}/{n}.mp3'],input=np.concatenate(q).astype(np.float32).tobytes(),check=True)
if __name__=='__main__':main(*sys.argv[1:])
