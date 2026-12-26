"""Cacareco, a rinoceronte votada em Sao Paulo, 1959 (conta a Lumi). Cenas em world.js."""
import numpy as np
from falas import monta
FALAS=[('lumi','Um rinoceronte ganhou uma eleição em São Paulo!'),('kenia','Quê? Um bicho?'),
('lumi','Sério! Em 1959, o povo tava cansado dos políticos. E um jornalista teve a ideia de votar na Cacareco, a rinoceronte do zoológico!'),('kenia','Mas dava pra votar nela?'),
('lumi','Dava! O voto era no papel, era só escrever o nome. Ela teve quase cem mil votos, mais do que qualquer partido!'),('kenia','E ela virou vereadora?'),
('lumi','Não! Anularam tudo. E ela já tinha até voltado pro Rio!'),('kenia','Eu votava nela! Se você também votava, comenta: Cacareco!')]
LN,TXT,PO,CLOSE,quando=monta(FALAS)
def cenas(T):
    q=lambda i,p=None:quando(T,i,p)
    c=[(T[0],0),(T[1],1),(T[2],2),(q(2,'jornalista')-.35,3),(q(2,'cacareco')-.45,4),(T[4],5),(q(4,'ela')-.05,6),(T[5],7),(T[6],8),(q(6,'e')-.05,9),(T[7],10)];t={b:a for a,b in c}
    return [(a-.08,b,0) for a,b in c],dict(RINO=q(0,'rinoceronte')-t[0]+.1,ANO=q(2,'1959')-t[2]-.1,IDEIA=q(2,'ideia')-t[3]-.2,NOME=q(2,'cacareco')-t[4]-.1,ESCREVE=q(4,'escrever')-t[5]-.5,MAIS=q(4,'mais')-t[6]-.1,ANULA=q(6,'anularam')-t[8],RIO=q(6,'rio')-t[9]-.4,COMENTA=q(7,'comenta')-t[10],PALAVRA=q(7,'cacareco')-t[10]-.1)
def som(tt,noise,T):     # musica leve de festa, original e bem baixinha
    b=60/112;k=(tt/b).astype(int);f=tt-k*b;nota=np.array([523.25,659.26,783.99,659.26,587.33,698.46,880,698.46])[k%8];baixo=np.array([130.81,196,146.83,196])[k%4]
    x=(np.sin(2*np.pi*nota*tt)+.3*np.sin(4*np.pi*nota*tt))*np.exp(-f*9)*.011+np.sin(2*np.pi*baixo*tt)*np.exp(-f*5)*.02
    return x*np.minimum(1,f/.006)+noise(2000,7000)*np.exp(-((tt+b/2)%b)*45)*.006
