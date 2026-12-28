"""As mascaras de chumbo, Niteroi 1966 (conta a Lumi). Cenas em world.js. Mortes reais: nunca mostrar os corpos."""
import numpy as np
from falas import monta
FALAS=[('lumi','Dois homens foram achados mortos num morro. E com eles, máscaras de chumbo!'),('kenia','De chumbo? Pra quê?'),
('lumi','Ninguém sabe! Foi em Niterói, em agosto de 1966. Miguel e Manoel eram técnicos em eletrônica.'),('kenia','E o que eles foram fazer lá?'),
('lumi','Eles compraram capas de chuva, uma garrafa de água, e subiram o Morro do Vintém. Três dias depois, um menino que soltava pipa achou os dois.'),('kenia','Que susto! Tinha alguma pista?'),
('lumi','Um caderno, com um recado estranho: tomar cápsulas, proteger metais, e aguardar o sinal com a máscara.'),('kenia','Sinal? Sinal de quem?'),
('lumi','Um amigo contou que eles queriam falar com espíritos, ou até com extraterrestres!'),('kenia','E do que eles morreram?'),
('lumi','Até hoje, ninguém sabe! Não tinha marca de luta, e o exame demorou demais.'),
('kenia','Tô arrepiada! Se você viu até o fim, comenta a palavra: máscara!')]
LN,TXT,PO,CLOSE,quando=monta(FALAS)
def cenas(T):
    q=lambda i,p=None:quando(T,i,p)
    c=[(T[0],0),(q(2,'foi')-.1,1),(T[4],2),(q(4,'tres')-.15,3),(T[6],4),(T[7],5),(T[9],6),(T[11],7)];t={b:a for a,b in c}
    return [(a-.08,b,0) for a,b in c],dict(CHUMBO=q(0,'mascaras')-T[0]-.2,ANO=q(2,'agosto')-t[1]-.1,MENINO=q(4,'achou')-t[3]-.2,CAPS=q(6,'tomar')-t[4],METAIS=q(6,'proteger')-t[4],SINAL=q(6,'aguardar')-t[4],LUZ=q(8,'espiritos')-t[5]-1,SEM=q(10,'ninguem')-t[6]-.2,COMENTA=q(11,'comenta')-t[7],PALAVRA=q(11,'mascara')-t[7]-.1)
def som(tt,noise,T):
    grilo=(np.sin(2*np.pi*4300*tt)*(np.sin(2*np.pi*22*tt)>0)*(np.sin(2*np.pi*.9*tt)>.2))*.0035
    return noise(80,600)*(.6+.4*np.sin(2*np.pi*tt/7))*.007+np.convolve(grilo,np.ones(9)/9,'same')
