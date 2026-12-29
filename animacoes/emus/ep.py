"""Guerra dos emus, Australia 1932. Serie "Uma de nos esta mentindo" 1. Factos: Wikipedia (Emu War). MENTIRA: os soldados vestidos de emu (Lumi), desmentida no fim com aviso na tela."""
import numpy as np
from falas import monta
FALAS=[('lumi','[excited] O exército da Austrália foi à guerra contra aves, e levou a pior! Mas uma de nós vai mentir!'),('kenia','[playful] Descobre quem!'),
('lumi','[serious] Foi em 1932. Vinte mil emus invadiram as plantações, e mandaram soldados com metralhadoras!'),('kenia','[excited] Eles botaram uma arma num caminhão, mas os emus correram mais!'),
('lumi','[serious] E os soldados se vestiram de emu, pra chegar perto!'),('kenia','[curious] Quem mentiu? Comenta: Kenia ou Lumi! Três, dois, um!'),
('lumi','[playful] Fui eu! Ninguém se vestiu de emu!'),('kenia','[excited] O caminhão foi verdade! E segue a gente, que a próxima mentira é minha!')]
LN,TXT,PO,CLOSE,quando=monta(FALAS)
CLOSE=[0]*6+[1,0]     # sentadas, a camara fica aberta para se ver
def cenas(T):
    q=lambda i,p=None:quando(T,i,p)
    c=[(T[0],0),(q(0,'mas')-.15,1),(T[2],2),(q(2,'mandaram')-.2,3),(T[3],4),(T[4],5),(T[5],6),(T[6],7),(T[7],8),(q(7,'segue')-.2,9)];t={b:a for a,b in c}
    return [(a-.08,b,0) for a,b in c],dict(AVES=.3,MENTE=q(0,'mentir')-t[1]-.3,ANO=q(2,'1932')-t[2],MIL=q(2,'vinte')-t[2]-.1,METR=q(2,'metralhadoras')-t[3]-.1,CORRE=q(3,'correram')-t[4]-.1,VEST=q(4,'vestiram')-t[5]-.1,COM=q(5,'comenta')-t[6]-.1,DK=q(5,'kenia')-t[6],DL=q(5,'lumi')-t[6],N3=q(5,'tres')-t[6]-.05,N2=q(5,'dois')-t[6]-.05,N1=q(5,'um')-t[6]-.05,FUI=q(6,'eu')-t[7]-.1,NING=q(6,'ninguem')-t[7]-.1,VERD=q(7,'verdade')-t[8]-.15,PROX=q(7,'proxima')-t[9]-.1)
def SENTA(T,t):     # movimento novo deste video: sentadas no fardo, de pe num pulo na revelacao
    k=np.clip((t-quando(T,6)+.05)/.32,0,1);return float(1-k*k*(3-2*k))
def som(tt,noise,T):     # marcha de caixa e assobio, originais; rufo na contagem e silencio antes da revelacao
    b=.25;k=(tt/b).astype(int);f=tt-k*b
    x=noise(1200,6000)*np.exp(-f*22)*np.isin(k%8,(0,2,3,4,6,7))*(.010+.008*(k%4==0))+np.sin(2*np.pi*(58+34*np.exp(-f*35))*tt)*np.exp(-f*11)*(k%4==0)*.04
    m=np.array([392,0,392,440,493.9,0,392,0,440,0,440,493.9,523.3,0,440,0,493.9,0,493.9,523.3,587.3,0,493.9,392,440,493.9,440,370,392,0,0,0])[k%32]
    v=np.sin(2*np.pi*2*m*tt+.5*np.sin(2*np.pi*6*tt))*np.minimum(1,f/.02)*np.exp(-f*5)*(m>0)*.010
    a=quando(T,5,'tres')-.1;z=T[6];r=((tt>a)&(tt<z-.1));h=(tt/.055)%1
    return (x+v)*~((tt>a)&(tt<z+.3))+noise(900,5000)*np.exp(-h*4)*r*.013*np.clip((tt-a)/(z-a),.3,1)
