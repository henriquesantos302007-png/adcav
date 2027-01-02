"""Noticia de 30/12/2026 a 02/01/2027: quem os EUA mandam a posse de Lula (5/1/2027). Conta a Kenia, pergunta a Lumi. Neutro: sem opiniao e sem caras de politicos no desenho.
Fontes: Folha (via Congresso em Foco, Jornal de Brasilia, O Tempo), Radio Senado (EC 111, nova data), ND Mais / O Sul (2003 Zoellick, 2011 Clinton, 2015 Biden, 2019 Pompeo, 2023 Haaland). Ate 02/01 a Casa Branca nao tinha publicado a lista."""
import numpy as np
from falas import monta
FALAS=[('kenia','[excited] O Trump não vem na posse do Lula... e sabe quem ele mandou?'),('lumi','[curious] Mandou quem?!'),
('kenia','[playful] Juan Pablo Segura, que cuida da América Latina no governo dos Estados Unidos. Quem contou foi a Folha de São Paulo!'),('lumi','[curious] Mas a posse não era em primeiro de janeiro?'),
('kenia','[playful] Era! Agora é dia cinco, pela primeira vez!'),('lumi','[curious] E o Trump não vir... é briga?'),
('kenia','[serious] Calma! Os dois países tiveram atritos, sim, e desta vez vem um cargo mais baixo. Mas desde 2003, nenhum presidente americano veio numa posse aqui!'),('lumi','[excited] Nenhum?!'),
('kenia','[playful] Nenhum! Só que em 2015 veio o vice... Joe Biden. Seis anos depois, ele virou presidente!'),
('lumi','[playful] Então fica de olho nesse Segura! Comenta: quem você convidava pra sua posse? E segue a gente, antes que mudem a data de novo!')]
LN,TXT,PO,CLOSE,quando=monta(FALAS)
CLOSE=[0]*10
def cenas(T):
    q=lambda i,p=None:quando(T,i,p)
    c=[(T[0],0),(q(0,'sabe')-.1,1),(T[2],2),(q(2,'quem')-.1,3),(T[3],4),(T[4],5),(T[5],6),(T[6],7),(q(6,'desta')-.1,8),(q(6,'mas')-.1,9),(T[7],10),(T[8]+.35,11),(q(8,'seis')-.1,12),(T[9],13),(q(9,'comenta')-.12,14),(q(9,'segue')-.25,15)];t={b:a for a,b in c}
    return [(a-.08,b,0) for a,b in c],dict(NAO=q(0,'nao')-t[0]-.1,NOME=q(2,'segura')-t[2]-.25,CINCO=q(4,'cinco')-t[5]-.15,PRIM=q(4,'primeira')-t[5]-.1,ZERO=q(6,'nenhum')-t[9]-.1,BIDEN=q(8,'joe')-t[11]-.05,PRES=q(8,'presidente')-t[12]-.15,MUDA=q(9,'mudem')-t[15]-.1)
def MIC(n,T,t):     # movimento novo deste video: reporteres, cada uma com microfone; quem fala traz ao queixo, quem ouve estende a outra
    v=1. if LN[0][0]==n else 0.
    for (w,_,_),a in zip(LN,T):
        k=float(np.clip((t-a+.14)/.3,0,1));k=k*k*(3-2*k);v=v*(1-k)+(w==n)*k
    return v
def som(tt,noise,T):     # vinheta de telejornal original, leve
    b=.25;k=(tt/b).astype(int);f=tt-k*b
    x=noise(4000,9000)*np.exp(-f*50)*.006+np.sin(2*np.pi*np.array([73.4,0,73.4,0,87.3,0,98,0,73.4,0,73.4,0,65.4,0,98,0])[k%16]*tt)*np.exp(-f*6)*.035
    m=np.array([587,0,0,587,698,0,880,0,784,0,0,698,587,0,523,0])[k%16];x+=sum(np.sin(2*np.pi*m*j/2*tt)/j**1.4 for j in(1,2,3))*np.exp(-f*10)*.008
    for a in(T[0]+.05,T[4],T[8]):
        for i,n in enumerate((587,880)):d=np.clip(tt-a-i*.12,0,9);x+=(tt>a+i*.12)*np.sin(2*np.pi*n*tt)*np.exp(-d*6)*.018
    return x
