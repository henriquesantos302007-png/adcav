"""Epidemia de danca de Estrasburgo, 1518 (conta a Lumi). Factos: Wikipedia. Nao falar em mortes: os registos da cidade nao as mencionam."""
import numpy as np
from falas import monta
FALAS=[('lumi', '[serious] Em 1518, uma mulher começou a dançar na rua, e não conseguia parar!'),
('kenia', '[curious] Era festa?'),
('lumi', '[softly] Não tinha nem música! Foi em Estrasburgo, na França de hoje. Em poucos dias, já eram mais de trinta!'),
('kenia', '[nervous] E os médicos?'),
('lumi', '[excited] Mandaram dançar mais! Contam que teve até músicos.'),
('kenia', '[curious] Dançar pra parar de dançar?'),
('lumi', '[serious] Deu errado! Podem ter sido quatrocentas pessoas, com os pés sangrando.'),
('kenia', '[nervous] Tô arrepiada! E por quê?'),
('lumi', '[softly] Ninguém tem certeza. Talvez o desespero, numa época de fome.'),
('kenia', '[playful] Se a Lumi dançar, eu corro! E você? Comenta! E segue a gente, antes que a música comece!')]
LN,TXT,PO,CLOSE,quando=monta(FALAS)
def cenas(T):
    q=lambda i,p=None:quando(T,i,p)
    c=[(T[0],0),(T[1],1),(T[2],2),(q(2,'foi')-.15,3),(q(2,'em poucos'.split()[1])-.2,4),(T[3],5),(T[4],6),(q(4,'contam')-.2,7),(T[5],8),(T[6],9),(q(6,'com')-.1,10),(T[7],11),(T[8],12),(T[9],13)];t={b:a for a,b in c}
    return [(a-.08,b,0) for a,b in c],dict(ANO=.25,PARAR=q(0,'nao')-t[0]-.1,MUSICA=q(2,'musica')-t[2],CIDADE=q(2,'estrasburgo')-t[3]-.1,TRINTA=q(2,'mais')-t[4]-.1,MAIS=q(4,'mais')-t[6],MUSICOS=q(4,'musicos')-t[7],QUATRO=q(6,'quatrocentas')-t[9]-.1,PORQUE=q(7,'por')-t[11]-.15,FOME=q(8,'numa')-t[12],VOCE=q(9,'voce')-t[13]-.15,COMENTA=q(9,'comenta')-t[13]-.1,SEGUE=q(9,'segue')-t[13]-.1,MUS=q(9,'antes')-t[13])
def som(tt,noise,T):     # so tambor abafado ate aos musicos; depois danca antiga original (alaude e flauta), que para de repente e volta no fim
    b=.436/2;k=(tt/b).astype(int);f=tt-k*b     # 2 colcheias por passo de danca
    x=np.sin(2*np.pi*(62+30*np.exp(-f*40))*tt)*np.exp(-f*13)*np.isin(k%8,(0,3,6))*.045
    m=np.array([293.7,349.2,440,349.2,392,349.2,329.6,261.6,293.7,349.2,440,523.3,440,392,349.2,329.6])[k%16]
    v=(np.sin(2*np.pi*m*tt)+.5*np.sin(4*np.pi*m*tt)+.25*np.sin(6*np.pi*m*tt))*np.exp(-f*8)*np.minimum(1,f/.004)*.02+np.sin(2*np.pi*2*m*tt+.12*np.sin(2*np.pi*5.5*tt)*4)*np.minimum(1,f/.03)*np.exp(-f*3)*.007
    r=lambda a,z:np.clip((tt-a)/.15,0,1)*np.clip((z-tt)/.15,0,1)
    a=quando(T,4,'contam')-.2;z=quando(T,6,'errado')
    return x*(1-.8*r(T[7],T[9]))+v*(r(a,z)+.55*r(quando(T,9,'segue'),1e3))+noise(150,600)*.005*r(T[7],T[9])
