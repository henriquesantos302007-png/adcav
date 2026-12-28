"""Le roteiro.md -> {cena:[(quem,texto)]} e diz em que mp3 esta cada fala. python texto.py intro contexto ...  grava voz/*.json"""
import re,os,sys
D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,D+'/..')
MP3={'intro':'01 02 03','contexto':'05 06 07 08 10','sumico':'11 12 13 14 15 16 18','elevador':'19 20 21 22 23 23b 24 26 27 28','descoberta':'29 30 31 33 34 35','fatos':'35b 35c','conclusao':'36 37 39 40 41 42'}
QUEM={c:m for m,l in MP3.items() for c in l.split()}
CENAS={b.split('\n')[0].strip():re.findall(r'^([NKL]): (.*)$',b,re.M) for b in open(D+'/roteiro.md').read().split('\n### ')[1:]}
FALAS=[({'N':QUEM.get(c),'K':'kenia','L':'lumi'}[w],t,c) for c,L in CENAS.items() for w,t in L]
if __name__=='__main__':
    from falas import alinha
    os.chdir(D+'/voz')
    for n in sys.argv[1:]:alinha(n,[(a,b) for a,b,_ in FALAS])
