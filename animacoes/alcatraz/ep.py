"""A fuga de Alcatraz, 1962 (conta a Kenia). Cenas em world.js. Ninguem sabe se sobreviveram: nao afirmar."""
import numpy as np
from falas import monta
FALAS=[('kenia','Três homens fugiram de uma das prisões mais vigiadas do mundo. E sabe como eles abriram a parede? Com colheres!'),('lumi','Colheres? Como assim?'),
('kenia','Foi em junho de 1962, em Alcatraz, uma prisão numa ilha, cercada de água gelada.'),('lumi','E dava pra sair de lá?'),
('kenia','Por seis meses, eles cavaram a parede da cela. E escondiam o buraco com papelão pintado!'),('lumi','E os guardas não viam nada?'),
('kenia','Eles fizeram cabeças falsas, com cabelo de verdade, e deixaram na cama! O guarda achou que eles estavam dormindo.'),('lumi','Que genial! Mas e o mar?'),
('kenia','Eles juntaram mais de cinquenta capas de chuva, e fizeram um bote! Aí, sumiram no escuro.'),('lumi','E eles conseguiram?'),
('kenia','O FBI acha que eles se afogaram. Mas os corpos nunca foram achados, e o caso continua aberto!'),
('lumi','Eu acho que eles escaparam! Se você também acha, comenta a palavra: fuga!')]
LN,TXT,PO,CLOSE,quando=monta(FALAS)
def cenas(T):
    q=lambda i,p=None:quando(T,i,p)
    c=[(T[0],0),(T[2],1),(T[4],2),(T[6],3),(T[8],4),(q(8,'sumiram')-.35,5),(T[10],6),(T[11],7)];t={b:a for a,b in c}
    return [(a-.08,b,0) for a,b in c],dict(COLHER=q(0,'colheres')-.1,ANO=q(2,'alcatraz')-t[1]-.1,MESES=q(4,'seis')-t[2],PAPEL=q(4,'papelao')-t[2]-.4,FALSA=q(6,'cabecas')-t[3],GUARDA=q(6,'guarda')-t[3]-.4,CAPAS=q(8,'cinquenta')-t[4]-.1,BOTE=q(8,'bote')-t[4]-.5,NUNCA=q(10,'nunca')-t[6]-.1,ABERTO=q(10,'aberto')-t[6]-.2,COMENTA=q(11,'comenta')-t[7],PALAVRA=q(11,'fuga')-t[7]-.1)
def som(tt,noise,T):
    onda=noise(60,700)*(.55+.45*np.sin(2*np.pi*tt/6))*.012
    return onda+np.sin(2*np.pi*98*tt)*(np.sin(2*np.pi*tt/13)>.93)*.008     # sirene de nevoeiro ao longe
