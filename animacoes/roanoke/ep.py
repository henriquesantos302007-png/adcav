"""A colonia perdida de Roanoke (conta a Lumi). Fonte: Wikipedia (Roanoke Colony): White partiu em 1587, voltou em 1590, sem corpos nem sinal de luta, CROATOAN num poste da cerca, mar bravo e ancora perdida."""
import numpy as np
from falas import monta
FALAS=[('lumi', '[serious] Mais de cem pessoas sumiram, e só deixaram uma palavra!'),
('kenia', '[curious] Que palavra?'),
('lumi', '[softly] Em 1587, elas foram morar numa ilha, na América do Norte. O chefe viajou pra buscar ajuda. Quando voltou, três anos depois, não tinha ninguém!'),
('kenia', '[nervous] Será que foram atacadas?'),
('lumi', '[serious] Não acharam nem corpos! Só uma palavra, gravada na madeira: Croatoan. Era o nome de uma ilha ali perto!'),
('kenia', '[curious] Então era só ir lá procurar!'),
('lumi', '[sad] Uma tempestade não deixou. E elas nunca mais foram vistas!'),
('kenia', '[serious] Fugiram, ou foram atacadas? Comenta! E segue a gente, que tem mais mistério real!')]
LN,TXT,PO,CLOSE,quando=monta(FALAS)
def cenas(T):
    q=lambda i,p=None:quando(T,i,p)
    c=[(T[0],0),(q(0,'so')-.1,1),(T[2],2),(q(2,'chefe')-.25,3),(q(2,'quando')-.1,4),(T[3],5),(T[4],6),(q(4,'so')-.1,7),(q(4,'era')-.1,8),(T[5],9),(T[6],10),(q(6,'nunca')-.3,11),(T[7],12)];t={b:a for a,b in c}
    return [(a-.08,b,0) for a,b in c],dict(CEM=q(0,'cem')-t[0]-.2,QUE=T[1]-t[1],ANO=q(2,'1587')-t[2]-.1,NORTE=q(2,'america')-t[2]-.2,TRES=q(2,'tres')-t[4]-.1,VAZIA=q(2,'ninguem')-t[4]-.3,CORPOS=q(4,'corpos')-t[6]-.2,GRAVA=q(4,'gravada')-t[7],CROA=q(4,'croatoan')-t[7]-.15,ILHA=q(4,'ilha')-t[8]-.3,TEMP=q(6,'tempestade')-t[10]-.1,NUNCA=q(6,'nunca')-t[11],ATACA=q(7,'atacadas')-t[12]-.2,COMENTA=q(7,'comenta')-t[12]-.1,SEGUE=q(7,'segue')-t[12]-.1)
def som(tt,noise,T):     # notas graves e lentas, originais; vento; a tempestade cresce na penultima fala
    b=.8;k=(tt/b).astype(int);f=tt-k*b;n=np.array([293.7,0,349.2,0,329.6,0,220,0])[k%8]
    x=(np.sin(2*np.pi*n*tt)+.3*np.sin(4*np.pi*n*tt))*np.exp(-f*3.5)*np.minimum(1,f/.006)*(n>0)*.011+np.sin(2*np.pi*73.4*tt)*.013*(.6+.4*np.sin(2*np.pi*tt/6))
    a=T[6];z=quando(T,6,'nunca')-.3;e=np.clip((tt-a)/.4,0,1)*np.clip((z+.5-tt)/.5,0,1);d=tt-a-.35
    return x+noise(150,700)*(.004+.012*e)+np.where(d>0,np.exp(-np.maximum(d,0)*1.8),0)*noise(30,180)*.05
