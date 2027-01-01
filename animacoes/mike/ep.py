"""Mike, o galo que viveu 18 meses sem cabeca (Fruita, Colorado, 1945-47). Conta a Kenia, pergunta a Lumi. Factos: Wikipedia EN. A cabeca nao saiu toda: ficaram uma orelha e quase todo o tronco cerebral."""
import numpy as np
from falas import monta
FALAS=[('kenia','[excited] Este galo viveu dezoito meses sem cabeça!'),('lumi','[excited] Sem O QUÊ?!'),
('kenia','[playful] Sem cabeça! Estados Unidos, 1945. O fazendeiro foi buscar o jantar, deu a machadada... e o jantar saiu andando!'),('lumi','[excited] Eu nunca mais comia frango!'),
('kenia','[playful] E o Mike ainda tentava cantar!'),('lumi','[curious] Calma! Cantar com que boca?!'),
('kenia','[curious] Só saía um gorgolejo. É que o machado errou a veia principal, e sobrou uma orelha e quase todo o tronco do cérebro. Ele comia por um conta-gotas!'),('lumi','[softly] Tadinho! E o que fizeram com ele?'),
('kenia','[excited] Ficou famoso! Saiu em revista, fez turnê, e rendia quatro mil e quinhentos dólares por mês!'),
('lumi','[playful] Sem cabeça, e mais rico do que eu! Agora comenta: você jantava o Mike, ou adotava? E segue a gente, antes de perder a cabeça!')]
LN,TXT,PO,CLOSE,quando=monta(FALAS)
CLOSE=[0]*10     # camara aberta: o movimento novo precisa de espaco para os cotovelos
def cenas(T):
    q=lambda i,p=None:quando(T,i,p)
    c=[(T[0],0),(T[1],1),(T[2],2),(q(2,'deu')-.15,3),(q(2,'saiu')-.35,4),(T[3],5),(T[4],6),(T[5],7),(T[6],8),(q(6,'ele')-.1,9),(T[7],10),(T[8],11),(q(8,'rendia')-.15,12),(T[9],13),(q(9,'agora')-.1,14),(q(9,'segue')-.2,15)];t={b:a for a,b in c}
    return [(a-.08,b,0) for a,b in c],dict(CADE=q(0,'sem')-t[0]-.2,ANO=q(2,'1945')-t[2]-.1,JANTAR=q(2,'jantar')-t[2]-.15,GOLPE=q(2,'machadada')-t[3]+.15,ERROU=q(6,'errou')-t[8]-.1,SOBROU=q(6,'sobrou')-t[8]-.1,ORELHA=q(6,'orelha')-t[8]-.1,TRONCO=q(6,'tronco')-t[8]-.1,REVISTA=q(8,'revista')-t[11]-.3,TURNE=q(8,'turne')-t[11]-.05,JANTAVA=q(9,'jantava')-t[14]-.1,ADOTAVA=q(9,'adotava')-t[14]-.1)
def MOV(n,T,t):     # movimento novo deste video: asas de galinha (maos nas axilas, cotovelos a bater) e, no fim, segurar a cabeca para nao a perder
    sb=lambda a,d=.22:float(np.clip((t-a)/d,0,1));e=lambda a,b:(lambda k:k*k*(3-2*k))(sb(a)*(1-sb(b)))
    asa=e(quando(T,8,'turne')-.15,T[9]-.05)+(e(quando(T,2,'saiu')-.1,T[3]-.05)+e(T[4]+.05,T[5]-.05) if n=='kenia' else e(quando(T,3,'frango')-.25,T[4]+.5))
    cab=e(quando(T,9,'perder')-.35,1e3)+(e(T[1]-.05,T[2]) if n=='lumi' else 0)
    A=((560,500),(742,508)) if n=='kenia' else ((356,540),(594,540));C=((548,350),(770,350)) if n=='kenia' else ((330,352),(572,352))
    k=min(1,asa+cab);return k,(A if asa>=cab else C),min(1,asa),min(1,cab)
def som(tt,noise,T):     # banjo e palmas originais, compasso de quinta; baque na machadada
    b=.24;k=(tt/b).astype(int);f=tt-k*b
    x=noise(1500,6000)*np.exp(-f*40)*(k%2==1)*.010+np.sin(2*np.pi*(60+40*np.exp(-f*35))*tt)*np.exp(-f*12)*(k%4==0)*.035
    m=np.array([196,247,294,247,196,247,294,330,262,330,392,330,294,247,220,185])[k%16]
    x+=sum(np.sin(2*np.pi*m*j*tt)/j for j in(1,2,3,4))*np.exp(-f*13)*.009
    a=quando(T,2,'machadada')+.25;d=np.clip(tt-a,0,9);h=(tt>a)
    return x*~((tt>a-.5)&(tt<a+.6))+h*np.exp(-d*16)*(np.sin(2*np.pi*70*d)*.11+noise(300,2500)*.05)
