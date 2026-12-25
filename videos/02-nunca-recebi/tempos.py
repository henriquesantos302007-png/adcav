"""tempos.py <pasta do modelo whisper> <pasta do video> <n. de palavras>: le a voz e grava o inicio de cada palavra em tempos.json"""
import sys,os,glob,json,subprocess,numpy as np
from faster_whisper import WhisperModel
H=sys.argv[2]; voz=glob.glob(H+'/voz.*')[0]
a=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',voz,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True,check=True).stdout,'f4')
w=[(x.word.strip(),round(float(x.start),2),round(float(x.end),2)) for s in WhisperModel(sys.argv[1],compute_type='int8').transcribe(a,language='pt',word_timestamps=True)[0] for x in s.words]
print(w); assert len(w)==int(sys.argv[3]),'a voz nao disse a frase esperada'
json.dump(w,open(H+'/tempos.json','w'),ensure_ascii=False)
