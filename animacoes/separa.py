"""Separa um dialogo unico (vidiq_voiceover_generate) em kenia.mp3 e lumi.mp3. Na pasta do episodio:
python ../separa.py dialogo.mp3 inicio1,inicio2,...   (startSeconds de cada fala, pela ordem de FALAS)"""
import sys,os,subprocess,numpy as np
sys.path[:0]=['.',os.path.dirname(os.path.abspath(__file__))]
SR=44100;s=open('ep.py').read();ns={};exec(s[s.index('FALAS='):s.index('LN,TXT')],ns);Q=[w for w,_ in ns['FALAS']]
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',sys.argv[1],'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32)
T=[float(a) for a in sys.argv[2].split(',')];assert len(T)==len(Q)
e=lambda t:np.sqrt((x[max(0,int(t*SR)-700):int(t*SR)+700]**2).mean())
C=[0]+[min(np.arange(t-.3,t+.3,.01),key=e) for t in T[1:]]+[len(x)/SR];print([(round(float(c),2),round(float(e(c)),4)) for c in C[1:-1]])
for n in('kenia','lumi'):
    y=np.concatenate([np.r_[x[int(C[i]*SR):int(C[i+1]*SR)],np.zeros(SR//4,np.float32)] for i in range(len(Q)) if Q[i]==n])
    subprocess.run(f'ffmpeg -y -v error -f f32le -ar {SR} -ac 1 -i - -b:a 192k {n}.mp3'.split(),input=y.astype(np.float32).tobytes(),check=True)
