"""A historia real que inspirou o Freddy Krueger (conta a Kenia). Cenas em world.js. Sem imagens nem musica do filme.
Factos: mortes durante o sono de refugiados do Sudeste Asiatico nos EUA desde 1977 (117 casos no CDC; PMC5866328), hoje ligadas a sindrome de Brugada (PMC3404490).
So pela palavra de Wes Craven: o rapaz do jornal, o colega Fred Krueger, o homem de chapeu a janela."""
import numpy as np
from falas import monta
FALAS=[('kenia','[mischievously] O Freddy Krueger não existe. Mas a história que inspirou ele, aconteceu de verdade!'),('lumi','[nervous] Quê? Alguém morreu sonhando?'),
('kenia','[serious] Nos anos 70 e 80, refugiados da Ásia começaram a morrer dormindo, nos Estados Unidos. Quase todos homens, e ninguém sabia por quê!'),('lumi','[curious] E o que isso tem a ver com o filme?'),
('kenia','[softly] O diretor contou que leu no jornal sobre um rapaz. Ele tinha tanto pesadelo, que não queria mais dormir. Quando ele dormiu, morreu.'),('lumi','[nervous] Ai, que medo! E o Freddy, veio de onde?'),
('kenia','[mischievously] O nome era de um menino que batia no diretor, na escola! E o chapéu, de um homem que assustou ele na janela, quando era criança.'),('lumi','[curious] Mas por que as pessoas morriam?'),
('kenia','[serious] Hoje os médicos acham que era uma doença rara do coração. Não era o sonho que matava!'),('lumi','[playful] Ufa! Mesmo assim, hoje eu durmo de luz acesa. E você? Comenta a palavra: pesadelo!')]
LN,TXT,PO,CLOSE,quando=monta(FALAS)
CALMO=range(2,9)
_C=dict(up='chest',cheer='both',dance='rest')
PO=[(w,i,t,_C.get(p,p) if i in CALMO else p,a,b) for w,i,t,p,a,b in PO]
def cenas(T):
    q=lambda i,p=None:quando(T,i,p)
    c=[(T[0],0),(q(0,'mas')-.1,1),(T[1],2),(T[2],3),(q(2,'quase')-.1,4),(T[3],5),(T[4],6),(q(4,'ele')-.1,7),(q(4,'quando')-.1,8),(T[5],9),(T[6],10),(q(6,'chapeu')-.3,11),(T[7],2),(T[8],12),(q(8,'nao')-.1,13),(T[9],14)];t={}
    for a,b in c:t.setdefault(b,a)
    return [(a-.08,b,0) for a,b in c],dict(NAO=q(0,'nao')-t[0]-.1,REAL=q(0,'verdade')-t[1]-.4,ROTA=q(2,'morrer')-t[3]-.6,PORQUE=q(2,'ninguem')-t[4],RAPAZ=q(4,'jornal')-t[6]-.2,PESA=q(4,'pesadelo')-t[7]-.2,DORMIR=q(4,'mais')-t[7]-.2,NOME=q(6,'nome')-t[10],BATIA=q(6,'batia')-t[10],JANELA=q(6,'assustou')-t[11]-.1,CORA=q(8,'coracao')-t[12]-.5,COMENTA=q(9,'comenta')-t[14],PALAVRA=q(9,'pesadelo')-t[14]-.1)
def som(tt,noise,T):     # caixinha de musica lenta e original, nota grave; na morte do rapaz fica quase silencio
    b=.62;k=(tt/b).astype(int);f=tt-k*b;n=np.array([659.3,0,622.3,659.3,0,493.9,523.3,0])[k%8]
    x=(np.sin(2*np.pi*n*tt)+.35*np.sin(6*np.pi*n*tt))*np.exp(-f*5)*np.minimum(1,f/.004)*(n>0)*.009
    c=quando(T,4,'quando');x*=1-np.clip((tt-c+.3)/.6,0,1)*np.clip((T[5]-tt)/.3,0,1)
    x+=np.sin(2*np.pi*55*tt)*.014*(.6+.4*np.sin(2*np.pi*tt/7))+noise(60,400)*.003
    h=(tt-T[8])%.9;return x+np.where((tt>T[8])&(tt<T[9]),np.sin(2*np.pi*52*h)*(np.exp(-h*16)+.7*np.exp(-np.maximum(h-.22,0)*18)*(h>.22)),0)*.06
