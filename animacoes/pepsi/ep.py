"""O erro do numero 349, Filipinas, 1992 (conta a Kenia). Cenas em world.js. Sem logotipo; as mortes tratadas com respeito."""
import numpy as np
from falas import monta
FALAS=[('kenia','A Pepsi errou um número, e milhares de pessoas acharam que tinham ficado ricas!'),('lumi','Como assim?'),
('kenia','Foi nas Filipinas, em 1992. Quem achasse o número certo na tampinha, ganhava um milhão! E o número foi 349.'),('lumi','E quantas tampinhas tinham esse número?'),
('kenia','Era pra ter só duas. Mas fizeram oitocentas mil!'),('lumi','Meu Deus! E pagaram todo mundo?'),
('kenia','Não! Deram só um valor bem pequeno. O povo ficou furioso, teve protesto, caminhão queimado, e até mortes.'),('lumi','Que triste! Você ia aceitar? Comenta a palavra: tampinha!')]
LN,TXT,PO,CLOSE,quando=monta(FALAS)
# na parte das mortes as duas ficam quietas: sem acenar, dancar nem pular
CALMO=[7];_m=quando([0]*8,6,'caminhao')
PO=[(w,i,t,dict(kenia='chest',lumi='rest')[w] if i==6 and t>_m or i==7 and t<1.3 else p,a,b) for w,i,t,p,a,b in PO]
def cenas(T):
    q=lambda i,p=None:quando(T,i,p)
    c=[(T[0],0),(T[1],1),(T[2],2),(q(2,'quem')-.05,3),(q(2,'349')-1.0,4),(T[3],5),(T[4],6),(T[5],7),(T[6],8),(q(6,'povo')-.2,9),(q(6,'ate')-.1,10),(q(7,'voce')-.05,11)];t={b:a for a,b in c}
    return [(a-.08,b,0) for a,b in c],dict(RICAS=q(0,'ricas')-t[0]-.2,ANO=q(2,'filipinas')-t[2]-.2,MILHAO=q(2,'milhao')-t[3]-.3,N349=q(2,'349')-t[4]-.1,DUAS=q(4,'duas')-t[6]-.1,MIL=q(4,'oitocentas')-t[6]-.15,POUCO=q(6,'pequeno')-t[8]-.3,FOGO=q(6,'caminhao')-t[9]-.3,COMENTA=q(7,'comenta')-t[11],PALAVRA=q(7,'tampinha')-t[11]-.1)
def som(tt,noise,T):     # musica leve original; some antes da parte triste e fica so uma nota grave
    b=60/104;k=(tt/b).astype(int);f=tt-k*b;nota=np.array([440,523.25,659.26,523.25,392,493.88,587.33,493.88])[k%8];baixo=np.array([110,110,98,98])[k%4]
    x=((np.sin(2*np.pi*nota*tt)+.3*np.sin(4*np.pi*nota*tt))*np.exp(-f*9)*.010+np.sin(2*np.pi*baixo*tt)*np.exp(-f*5)*.022)*np.minimum(1,f/.006)+noise(2000,7000)*np.exp(-((tt+b/2)%b)*45)*.005
    return x*np.clip((quando(T,6,'povo')-tt)/.8,0,1)+np.sin(2*np.pi*110*tt)*np.clip((tt-quando(T,6,'povo'))/1,0,1)*.012
