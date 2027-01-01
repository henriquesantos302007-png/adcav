"""Larry Walters, 2 de julho de 1982, Los Angeles: voou numa cadeira de quintal presa a 42 baloes. Conta a Lumi, pergunta a Kenia. Factos: Wikipedia EN, "Lawnchair Larry flight". Morreu em 1993 (suicidio): nada de piada com isso; o video fica no voo."""
import numpy as np
from falas import monta
FALAS=[('lumi','[excited] Este homem subiu quase cinco mil metros... numa cadeira de quintal!'),('kenia','[curious] Como assim?! Dentro de um avião?'),
('lumi','[playful] Não! Só a cadeira! Estados Unidos, 1982. O Larry amarrou nela quarenta e dois balões, e levou sanduíche e refrigerante!'),('kenia','[playful] Ele foi fazer piquenique no céu?!'),
('lumi','[excited] Só que a corda arrebentou antes da hora, e ele disparou pra cima! Dois aviões viram ele passar!'),('kenia','[playful] Imagina o piloto contando isso! E como ele desceu?'),
('lumi','[playful] Estourando balão, com uma espingarda de chumbinho. Aí... ele deixou a espingarda cair!'),('kenia','[excited] Não acredito!'),
('lumi','[playful] Ficou preso nos fios, deixou o bairro sem luz, e a polícia já estava esperando! E ele levou uma câmera... e não tirou nenhuma foto!'),
('kenia','[excited] Cinco mil metros, e nenhuma selfie?! Comenta: você subia nessa cadeira? E segue a gente, antes que a corda arrebente!')]
LN,TXT,PO,CLOSE,quando=monta(FALAS)
CLOSE=[0]*10
def cenas(T):
    q=lambda i,p=None:quando(T,i,p)
    c=[(T[0],0),(T[1],1),(T[2],2),(q(2,'estados')-.15,3),(q(2,'levou')-.1,4),(T[3],5),(T[4],6),(q(4,'dois')-.1,7),(T[5],8),(T[6],9),(q(6,'ai')-.1,10),(T[7],11),(T[8],12),(q(8,'policia')-.25,13),(q(8,'levou')-.3,14),(T[9],15),(q(9,'comenta')-.15,16),(q(9,'segue')-.25,17)];t={b:a for a,b in c}
    return [(a-.08,b,0) for a,b in c],dict(METROS=q(0,'cinco')-t[0]-.1,ANO=q(2,'1982')-t[3]-.15,BALOES=q(2,'quarenta')-t[3]-.1,REFRI=q(2,'refrigerante')-t[4]-.2,PLEC=q(4,'arrebentou')-t[6]-.05,DISP=q(4,'disparou')-t[6]-.05,CAIR=q(6,'cair')-t[10]-.25,LUZ=q(8,'sem')-t[12]-.05,FOTO=q(8,'nenhuma')-t[14]-.1,SUBIA=q(9,'subia')-t[16],FIM=q(9,'arrebente')-t[17]+.15)
def BALAO(n,T,t):     # movimento novo deste video: cada uma agarra um balao e levanta voo; o balao rebenta e ela cai
    sb=lambda a,d:float(np.clip((t-a)/d,0,1));e=lambda x:x*x*(3-2*x);d=.18*(n=='kenia')
    r=0
    for a,b in((quando(T,4,'disparou')-.1+d,quando(T,6,'estourando')+.28+d*1.6),(quando(T,9,'subia')-.35+d,1e3)):
        if t>=a-.35 and t<b+.5:r=(e(sb(a-.35,.3)),e(sb(a,.7)) if t<b else max(0,1-((t-b)/.3)**2),t-b)
    return r or (0,0,-9)     # mao no balao, altura, segundos desde que rebentou
def som(tt,noise,T):     # valsa leve original de ukulele, assobio a subir, estouros
    b=.30;k=(tt/b).astype(int);f=tt-k*b
    x=noise(3000,8000)*np.exp(-f*45)*(k%3>0)*.006+np.sin(2*np.pi*np.array([65.4,0,0,98,0,0,87.3,0,0,98,0,0])[k%12]*tt)*np.exp(-f*5)*(k%3==0)*.035
    m=np.array([523,659,784,587,698,784,523,698,880,587,784,988])[k%12];x+=sum(np.sin(2*np.pi*m*j/2*tt)/j**1.3 for j in(1,2,3))*np.exp(-f*12)*.008
    a=quando(T,4,'disparou');d=np.clip(tt-a,0,1.3);x+=np.sin(2*np.pi*(380*d+330*d*d))*((tt>a)&(tt<a+1.3))*np.sin(np.pi*d/1.3)*.014
    for a in(quando(T,4,'arrebentou'),T[6]+.28,T[6]+.9,T[6]+1.5,quando(T,6,'estourando')+.28):d=np.clip(tt-a,0,9);x+=(tt>a)*np.exp(-d*38)*noise(600,5000)*.05
    return x
