"""O ET de Varginha: falas, legendas, gestos, som e ordem das cenas."""
import numpy as np
LN=[('kenia',0,5.72),('lumi',0,2.95),('kenia',5.82,10.6),('lumi',3.2,5.75),('kenia',10.98,17.42),('lumi',5.92,8.25),
    ('kenia',17.78,22.15),('lumi',8.45,9.85),('kenia',22.32,28.7),('lumi',9.95,13.2),('kenia',28.9,36.43),('lumi',13.42,18.59)]
TXT=["Três jovens viram uma criatura em um terreno baldio, e o Exército teve que investigar!","Criatura? Tipo... um ET?","Foi em Varginha, Minas Gerais, em janeiro de 1996.","Tá, mas como era essa coisa?",
"Pequena, agachada, pele marrom, olhos vermelhos e três calombos na cabeça.","Ai, não! Eu saía correndo!","Logo se espalhou que caminhões do Exército tinham levado a criatura embora.","E levaram mesmo?",
"O inquérito disse que não. Para os militares, elas confundiram um morador agachado com um ET.","Pera aí. Confundiram uma pessoa com um ET?","Essa é a versão oficial. Mas, trinta anos depois, as três ainda dizem que viram a criatura.","Gente, tô toda arrepiada! E você, acredita em quem? Comenta aqui!"]
# gestos: (quem, fala, segundos dentro da fala, pose, inclinacao da cabeca, corpo)
PO=[('kenia',0,0,'up',-2,-6),('kenia',0,1.0,'a',3,8),('kenia',0,2.2,'l',-3,10),('kenia',0,3.3,'chest',2,-4),('kenia',0,4.6,'r',4,10),('lumi',0,0,'hairL',2,4),('lumi',0,3.2,'rest',-2,0),
('lumi',1,0,'cheek',-5,-14),('lumi',1,1.6,'point',4,8),('kenia',1,.2,'hairR',-3,0),
('kenia',2,0,'r',3,6),('kenia',2,1.2,'both',-2,-4),('kenia',2,2.3,'up',3,4),('lumi',2,.3,'chin',2,0),('lumi',2,2.4,'hairR',-3,-4),
('lumi',3,0,'shrug',-4,-12),('lumi',3,1.2,'both',3,6),('kenia',3,.1,'hip',2,2),
('kenia',4,0,'both',-3,-8),('kenia',4,1.2,'chest',4,10),('kenia',4,2.3,'l',-2,4),('kenia',4,3.4,'chin',3,-6),('kenia',4,4.7,'hairR',-4,6),('kenia',4,5.8,'a',2,4),('lumi',4,.3,'hairL',2,0),('lumi',4,3.3,'cheek',5,8),
('lumi',5,0,'a',-5,-16),('lumi',5,1.0,'up',4,10),('kenia',5,.2,'hairL',2,0),
('kenia',6,0,'chin',-2,-6),('kenia',6,1.2,'r',3,10),('kenia',6,2.9,'a',-3,6),('lumi',6,.3,'chin',-3,4),('lumi',6,2.6,'hairL',4,0),
('lumi',7,0,'point',-4,-16),('kenia',7,.1,'hip',-2,0),
('kenia',8,0,'shrug',-3,-6),('kenia',8,1.1,'rest',2,0),('kenia',8,2.2,'up',3,8),('kenia',8,3.5,'both',-3,-6),('kenia',8,4.9,'shrug',4,8),('lumi',8,.4,'hairR',3,4),('lumi',8,3.2,'chin',-4,-6),
('lumi',9,0,'up',-4,-14),('lumi',9,.9,'shrug',5,8),('lumi',9,2.1,'point',-3,-6),('kenia',9,.3,'hairL',2,0),
('kenia',10,0,'hip',-2,-4),('kenia',10,2.3,'r',3,8),('kenia',10,3.6,'hairR',-3,0),('kenia',10,4.8,'chest',2,-4),('kenia',10,6.1,'a',-4,6),('lumi',10,.3,'rest',2,0),('lumi',10,2.6,'hairL',-3,4),('lumi',10,5.0,'cheek',4,8),
('lumi',11,0,'hairR',5,10),('lumi',11,1.4,'cheek',-4,-4),('lumi',11,2.4,'point',-3,-8),('lumi',11,3.2,'shrug',4,6),('lumi',11,4.3,'l',-3,0),('kenia',11,.3,'hairR',3,4),('kenia',11,2.4,'hip',-2,0),('kenia',11,4.2,'l',-3,6)]
CLOSE=[1,1,0,1,0,1,0,1,0,1,0,0]     # 1 = grande plano de quem fala, 0 = as duas
# cenas em d3/world.js: 0 terreno | 1 camioes | 2 mapa | 3 vulto | 4 criatura | 5 fuga | 6 inquerito | 7 confusao | 8 trinta anos
def cenas(T):
    c=[(T[0],0,0),(T[0]+3.2,1,0),(T[1],3,0),(T[2],2,0),(T[3],3,1.5),(T[4],4,0),(T[5],5,0),(T[6],1,3),(T[8],6,0),(T[8]+2.1,7,0),(T[10],6,1.6),(T[10]+2.3,8,0)]
    return [(a-.08,b,u) for a,b,u in c],dict(PELE=2.3,OLHOS=3.4,CALOMBOS=4.6,LEVADO=5.5,TROCA=2.1,PERG=T[9]-T[8]-2.1,FIM=T[11]-T[10]-2.3)
def som(tt,noise,T):
    cr=noise(3500,5200)*(.5+.5*np.sign(np.sin(2*np.pi*17*tt)))*np.clip(np.sin(2*np.pi*tt/1.3)+.3,0,1)*.0035     # grilos
    vento=noise(80,500)*(.5+.5*np.sin(2*np.pi*tt/7))*.007
    def env(a,b):return np.clip((tt-a)/.5,0,1)*np.clip((b-tt)/.6,0,1)
    motor=noise(25,130)*(.8+.2*np.sin(2*np.pi*11*tt))*.032*(env(T[0]+3.0,T[1])+env(T[6]-.1,T[8]+.2))
    drone=np.sin(2*np.pi*(146+4*np.sin(2*np.pi*tt*.7))*tt)*.004*(env(T[1],T[2])+env(T[3],T[5])+env(T[11]-1,T[11]+5))
    return cr+vento+motor+drone
