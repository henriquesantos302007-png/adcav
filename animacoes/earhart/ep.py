"""O sumico de Amelia Earhart (conta a Kenia). Cenas em world.js."""
import numpy as np
from falas import monta
FALAS=[('kenia','Ela era uma das pilotos mais famosas do mundo, e sumiu sem deixar rastro!'),('lumi','Sumiu? Como assim?'),
('kenia','Amelia Earhart foi a primeira mulher a cruzar o Atlântico pilotando sozinha.'),('lumi','Que corajosa! E depois?'),
('kenia','Em 1937, ela tentou dar a volta ao mundo com o navegador Fred Noonan.'),('lumi','E conseguiu?'),
('kenia','Quase! Eles procuravam uma ilha minúscula no meio do Pacífico, mas nunca chegaram.'),('lumi','O avião caiu no mar?'),
('kenia','É a teoria mais aceita: o combustível acabou. Outros acham que ela pousou em outra ilha e ficou presa lá.'),('lumi','Meu Deus! E ninguém procurou?'),
('kenia','Procuram até hoje! Em outubro de 2026, uma equipe foi ver um objeto que parecia o avião. Provavelmente eram só árvores.'),
('lumi','Quase noventa anos de mistério! E você, o que acha que aconteceu? Comenta aqui!')]
LN,TXT,PO,CLOSE,quando=monta(FALAS)
def cenas(T):
    q=lambda i,p=None:quando(T,i,p);a=q(4,'navegador')-.6;h=q(10,'uma')-.1
    c=[(T[0],0),(T[2],1),(q(2,'cruzar')-.2,2),(T[4],3),(a,4),(T[5],5),(q(6,'mas'),6),(T[7],7),(q(8,'outros')-.2,8),(T[9],9),(h,10),(T[11],11)]
    return [(x-.08,b,0) for x,b in c],dict(SOME=q(0,'sumiu')-T[0],MINUS=q(6,'ilha')-T[5],FIM=q(8,'acabou')-T[7],DATA=q(10,'outubro')-T[9]-.3,OBJ=q(10,'objeto')-h,ARV=q(10,'provavelmente')-h)
def som(tt,noise,T):
    env=lambda a,b:np.clip((tt-a)/.5,0,1)*np.clip((b-tt)/.6,0,1)
    mar=noise(60,700)*(.55+.45*np.sin(2*np.pi*tt/6.5))*.009
    motor=noise(40,170)*(.75+.25*np.sin(2*np.pi*23*tt))*.020*(env(T[0],quando(T,0,'sumiu')+.4)+env(quando(T,6,'mas'),quando(T,8,'acabou')))
    return mar+motor
