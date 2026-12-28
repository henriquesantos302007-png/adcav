"""Voz fixa do canal (vozes/vozes.json + gravacoes de referencia). Nao e clone: sao as proprias vozes do ElevenLabs, sempre pelo mesmo voice_id.
python vozes.py texto episodio    pedidos prontos para o conector do ElevenLabs, um por voz (emocao: marcas em ingles no texto, ex. [sad])
python vozes.py confere episodio  compara kenia.mp3 e lumi.mp3 com as referencias; falha se a voz nao for a mesma
Precisa de onnxruntime e kaldi-native-fbank; o modelo de comparacao (26 MB) e descarregado uma vez."""
import json,os,sys,subprocess,urllib.request
import numpy as np
D=os.path.dirname(os.path.abspath(__file__));V=json.load(open(D+'/vozes/vozes.json'))
M=os.path.expanduser('~/.cache/voz-resnet34.onnx');URL='https://huggingface.co/csukuangfj/speaker-embedding-models/resolve/main/wespeaker_en_voxceleb_resnet34_LM.onnx'
MIN=.80   # medido: mesma voz 0,89 a 0,97; vozes diferentes ate 0,75
def falas(ep):
    s=open(f'{D}/{ep}/ep.py').read();ns={};exec(s[s.index('FALAS='):s.index('LN,TXT')],ns);return ns['FALAS']
def pedidos(F):return [dict(quem=n,voice_id=v['voice_id'],model_id=v['modelo'],generations_count=1,prompt='\n\n'.join(t for w,t in F if w==n)) for n,v in V.items() if any(w==n for w,_ in F)]
def marca(mp3):
    import onnxruntime as ort,kaldi_native_fbank as k
    if not os.path.exists(M):os.makedirs(os.path.dirname(M),exist_ok=True);urllib.request.urlretrieve(URL,M+'.tmp');os.replace(M+'.tmp',M)
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',mp3,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32)
    o=k.FbankOptions();o.mel_opts.num_bins=80;o.frame_opts.dither=0;b=k.OnlineFbank(o);b.accept_waveform(16000,(x*32768).tolist());b.input_finished()
    f=np.array([b.get_frame(i) for i in range(b.num_frames_ready)],np.float32);s=ort.InferenceSession(M);e=s.run(None,{s.get_inputs()[0].name:(f-f.mean(0))[None]})[0][0];return e/np.linalg.norm(e)
def confere(ep):
    R={n:marca(f"{D}/vozes/{v['referencia']}") for n,v in V.items()};mau=0
    for n in V:
        e=marca(f'{D}/{ep}/{n}.mp3');q={m:float(e@r) for m,r in R.items()};ok=q[n]>=MIN and max(q,key=q.get)==n;mau+=not ok
        print(f"{n}: semelhanca {q[n]:.2f} {'ok' if ok else 'VOZ ERRADA'}")
    return mau
if __name__=='__main__':
    c,ep=sys.argv[1:3]
    if c=='texto':print(json.dumps(pedidos(falas(ep)),ensure_ascii=False,indent=1))
    elif c=='confere':sys.exit(confere(ep))
    else:sys.exit(__doc__)
