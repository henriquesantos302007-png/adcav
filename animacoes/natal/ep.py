"""A Tregua de Natal de 1914 (conta a Lumi). Cenas em world.js."""
import numpy as np
from falas import monta
FALAS=[('lumi','E se eu te contar que o Natal já parou uma guerra de verdade?'),('kenia','Parou uma guerra? Como assim?'),
('lumi','Dezembro de 1914, Primeira Guerra Mundial. Os soldados viviam em trincheiras geladas, cheias de lama.'),('kenia','Que Natal triste!'),
('lumi','Só que, na véspera de Natal, os alemães acenderam velas em arvorezinhas e começaram a cantar Noite Feliz.'),('kenia','E os ingleses? Atiraram?'),
('lumi','Não! Eles cantaram de volta! E no dia seguinte, os inimigos saíram das trincheiras e apertaram as mãos.'),('kenia','Tô arrepiada! E aí?'),
('lumi','Trocaram presentes, comida e até botões do uniforme. E tem relatos de que jogaram bola juntos!'),('kenia','Não acredito! E a guerra acabou?'),
('lumi','Infelizmente, não. Os chefes proibiram, e a luta voltou. Mas naquele Natal, cerca de cem mil soldados escolheram a paz.'),
('kenia','Que história linda! Feliz Natal, gente! E você, já conhecia essa? Comenta aqui!')]
LN,TXT,PO,CLOSE,quando=monta(FALAS)
def cenas(T):
    q=lambda i,p=None:quando(T,i,p)
    c=[(T[0],0),(T[2],1),(T[4],2),(T[5],3),(q(6,'dia')-.35,4),(T[7],5),(q(8,'relatos')-.45,6),(T[9],7),(q(10,'naquele')-.35,8),(T[11],9)]
    return [(a-.08,b,0) for a,b in c],dict(PAROU=q(0,'parou')-T[0],VELAS=q(4,'velas')-T[4]-.3,CANTA=q(4,'cantar')-T[4]-.2,VOLTA=q(6,'cantaram')-T[5]-.1,MAOS=q(6,'apertaram')-c[4][0]-.1,BOTAO=q(8,'botoes')-T[7]-.2,CHEFE=q(10,'chefes')-T[9]-.2,MIL=q(10,'cem')-c[8][0]-.1,FELIZ=q(11,'feliz')-T[11]-.1)
# Noite Feliz (dominio publico) em caixinha de musica: (nota midi, tempos) e um acorde por compasso
MEL=[(67,1.5),(69,.5),(67,1),(64,3)]*2+[(74,2),(74,1),(71,3),(72,2),(72,1),(67,3)]+[(69,2),(69,1),(72,1.5),(71,.5),(69,1),(67,1.5),(69,.5),(67,1),(64,3)]*2+[(74,2),(74,1),(77,1.5),(74,.5),(71,1),(72,3),(76,3),(72,1),(67,1),(64,1),(67,1.5),(65,.5),(62,1),(60,6)]
ACO=[dict(C=(48,55,64),G=(43,59,62),F=(53,57,60))[c] for c in 'CCCCGGCCFFCCFFCCGGCCCGCC']
assert sum(d for _,d in MEL)==3*len(ACO)
def som(tt,noise,T):
    o=np.zeros_like(tt);B=.62
    def nota(m,t,v,q):
        k=(tt>=t)&(tt<t+3.5);x=tt[k]-t;f=2*np.pi*440*2**((m-69)/12);o[k]+=v*np.minimum(x/.005,1)*np.exp(-q*x)*(np.sin(f*x)+.35*np.sin(2*f*x)+.12*np.sin(3*f*x))
    t=.15
    while t<tt[-1]:
        z=t
        for m,d in MEL:nota(m+12,z,.05,1.8);z+=d*B
        for i,a in enumerate(ACO):
            for j,m in enumerate(a):nota(m,t+(i*3+j)*B,.03,1.1)
        t=z
    fala=np.zeros_like(tt)      # a musica baixa enquanto elas falam e sobe nas pausas e no fim
    for (w,a,b),x in zip(LN,T):fala=np.maximum(fala,np.clip((tt-x+.25)/.25,0,1)*np.clip((x+b-a+.35-tt)/.35,0,1))
    return 1.35*o*(1-.4*fala)*np.clip((tt[-1]-tt)/1.2,0,1)+noise(90,500)*(.6+.4*np.sin(2*np.pi*tt/7))*.005
