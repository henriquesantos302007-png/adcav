"""Elisa Lam, Hotel Cecil, 2013 (conta a Lumi). Versao curta do documentario em ../elisa. Tom calmo: ninguem pula. Elisa so aparece no video verdadeiro, sem alteracao."""
import numpy as np
from falas import monta
FALAS=[('lumi','[serious] Uma jovem sumiu num hotel. E a última imagem dela foi num elevador!'),('kenia','[nervous] E o que aparece no vídeo?'),
('lumi','[serious] Foi em Los Angeles, em 2013. Elisa Lam entra sozinha, aperta vários botões, e olha pro corredor. E a porta não fecha!'),('kenia','[whispers] Tinha alguém lá fora?'),
('lumi','[softly] No vídeo, não aparece ninguém. Dezenove dias depois de sumir, ela foi achada morta, na caixa d\'água do telhado.'),('kenia','[sad] Que triste! E como ela foi parar lá?'),
('lumi','[serious] Ninguém contou ter visto. Mas dava pra subir pela escada de incêndio. E quem achou ela, disse que a tampa tava aberta.'),('kenia','[curious] Então não foi fantasma?'),
('lumi','[softly] Não. O legista concluiu que foi um afogamento acidental. Ela tinha transtorno bipolar, e podia tá precisando de ajuda.'),('kenia','[sad] Muita gente procurou um monstro, e esqueceu da pessoa. Comenta a palavra: respeito!')]
LN,TXT,PO,CLOSE,quando=monta(FALAS)
CALMO=range(len(FALAS));_C=dict(up='chest',cheer='both',dance='rest',shrug='both',a='chest')
PO=[(w,i,t,_C.get(p,p),a,b) for w,i,t,p,a,b in PO]
def cenas(T):
    q=lambda i,p=None:quando(T,i,p)
    c=[(T[0],'real',3.6),(T[1],'monitor',1.3),(T[2],'centro',1),(q(2,'elisa'),'real',4.3),(q(2,'aperta'),'real',7),(q(2,'olha')-.1,'real',21.6),(q(2,'porta')-.2,'real',37.5),(T[3],'corredor',1),
       (T[4],'real',65),(q(4,'dezenove')-.1,'telhadoManha',1),(T[5],'telhadoAlto',1),(T[6],'janela',2),(q(6,'mas')-.1,'rota',0),(q(6,'quem')-.1,'tampas',2),(T[7],'muralTeoria',1),
       (T[8],'laudo',1),(q(8,'ela')-.1,'chuva',2),(T[9],'poste',2),(q(9,'comenta')-.1,'quarto',3)]
    return [(a-.08,b,s) for a,b,s in c],dict(ROTA=-3,ABERTA=q(6,'aberta')-q(6,'quem')+1.6,CALIF=0,ESTUDA=0,DEPR=99,FECHA=99,DUV=[0,0,0])
def som(tt,noise,T):     # nota grave, zumbido de elevador no video real e batida lenta; sem musica alegre
    x=(np.sin(2*np.pi*55*tt)+.6*np.sin(2*np.pi*58.3*tt))*.012*(.6+.4*np.sin(2*np.pi*tt/7))+noise(60,500)*.004
    b=tt%2.4;x+=np.sin(2*np.pi*48*b)*np.exp(-b*7)*.05
    n=np.array([220,261.6,207.7,246.9])[(tt/2.4).astype(int)%4];x+=np.sin(2*np.pi*n*tt)*np.exp(-b*1.6)*np.minimum(1,b/.02)*.007
    for a,s,_ in cenas(T)[0]:
        d=tt-a;x+=np.where(d>0,np.exp(-np.maximum(d,0)*9),0)*noise(40,300)*.02
    return x
