"""Transcreve um áudio com tempo por palavra. Uso: transcreve.py <áudio> <saida.json>"""
import os, sys, json, subprocess, numpy as np
os.environ["HF_HUB_DISABLE_XET"]="1"
from faster_whisper import WhisperModel, BatchedInferencePipeline
a=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",sys.argv[1],"-f","f32le","-ac","1","-ar","16000","-"],capture_output=True).stdout,np.float32)
m=WhisperModel("small",device="cpu",compute_type="int8",cpu_threads=4)
s,_=m.transcribe(a,language="pt",word_timestamps=True,vad_filter=False)
out=[]
for x in s:
    out+=[[w.word.strip(),round(w.start,2),round(w.end,2)] for w in x.words]; print(f"{x.start:.1f} {x.text}",flush=True)
json.dump({"dur":len(a)/16000,"p":out},open(sys.argv[2],"w"),ensure_ascii=False)
