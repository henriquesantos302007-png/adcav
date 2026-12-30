"""python ../fila.py N  (na pasta do episodio): 4 processos desenham os N pedacos do video longo; um pedaco so comeca quando as fotos dele existem."""
import sys,os,subprocess,time
sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))];n=int(sys.argv[1]);sys.argv=['longo.py','x']
import longo as l
def precisa(i):
    d=int(os.environ.get('DE',0));a,b=(d+(l.NF-d)*i//n)/l.FPS,(d+(l.NF-d)*(i+1)//n)/l.FPS;return {x[1] for j,x in enumerate(l.SH) if x[0]<b and (l.SH[j+1][0] if j+1<len(l.SH) else l.DUR)>a-.6 and not x[1].startswith('map:')}
falta=[i for i in range(n) if not os.path.exists(f'seg{i}.ok')];R={}
while falta or R:
    for i,p in list(R.items()):
        if p.poll() is not None:
            del R[i]
            if p.returncode==0:open(f'seg{i}.ok','w').close();print(i,'ok',flush=True)
            else:falta.append(i);print(i,'ERRO',flush=True);time.sleep(3)
    while len(R)<4:
        i=next((i for i in falta if all(os.path.exists(f'fotos/{f}.jpg') for f in precisa(i))),None)
        if i is None:break
        falta.remove(i);R[i]=subprocess.Popen([sys.executable,'../longo.py','seg',str(i),str(n)])
    time.sleep(1)
print('fim')
