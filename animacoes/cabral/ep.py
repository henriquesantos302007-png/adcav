"""Os portugueses chegam ao Brasil, 1500 (conta a Kenia). Cenas em world.js."""
import numpy as np
from falas import monta
FALAS=[('kenia','Eles iam para a Índia, e foram parar no Brasil!'),('lumi','Como assim? Erraram o caminho?'),
('kenia','Em março de 1500, Pedro Álvares Cabral saiu de Lisboa com treze navios e mais de mil homens.'),('lumi','E chegaram todos?'),
('kenia','Não! Um navio sumiu no mar, e nunca mais foi visto.'),('lumi','Que medo! E o Brasil?'),
('kenia','Em vinte e dois de abril, eles viram um monte bem alto: o Monte Pascoal, na Bahia!'),('lumi','Mas já morava gente aqui, né?'),
('kenia','Milhões de indígenas! Eles trocaram um cocar por um chapéu. E quando viram uma galinha, quase tiveram medo!'),('lumi','Medo da galinha? E foi mesmo sem querer?'),
('kenia','Muita gente acha que foi por acaso, mas tem quem diga que Portugal já sabia dessas terras.'),
('lumi','Que mistério! Se você viu até o fim, comenta a palavra: caravela!')]
LN,TXT,PO,CLOSE,quando=monta(FALAS)
def cenas(T):
    q=lambda i,p=None:quando(T,i,p)
    c=[(T[0],0),(T[2],1),(q(2,'treze')-.3,2),(T[4],3),(q(5,'e')-.05,4),(q(6,'eles')-.1,5),(T[8],6),(q(8,'eles')-.1,7),(q(8,'quando')-.2,8),(T[10],9),(T[11],10)]
    t=dict((b,a) for a,b in c)
    return [(a-.08,b,0) for a,b in c],dict(INDIA=q(0,'india')-T[0]-.1,BRASIL=q(0,'brasil')-T[0]-.1,CABRAL=q(2,'pedro')-t[1]-.1,TREZE=q(2,'treze')-t[2],SUMIU=q(4,'sumiu')-t[3],MONTE=q(6,'pascoal')-t[5]-.4,MILHOES=q(8,'milhoes')-t[6],TROCA=q(8,'trocaram')-t[7],GAL=q(8,'galinha')-t[8]-.3,ACASO=q(10,'acaso')-t[9]-.3,SABIA=q(10,'sabia')-t[9]-.4,COMENTA=q(11,'comenta')-t[10],PALAVRA=q(11,'caravela')-t[10]-.1)
def som(tt,noise,T):
    return noise(60,700)*(.55+.45*np.sin(2*np.pi*tt/6.5))*.011+noise(900,3500)*(.5+.5*np.sin(2*np.pi*tt/6.5-.8))**3*.004
