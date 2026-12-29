"""Quem e o ladrao? Caso INVENTADO, interativo (conta a Lumi). Resposta C: a cidade estava sem luz e ele diz que via televisao. Nao revelar no video."""
import numpy as np
from falas import monta
FALAS=[('lumi', '[serious] Um desses três é o ladrão. Descubra antes do vídeo acabar!'),
('kenia', '[excited] Eu vou descobrir antes de você!'),
('lumi', '[softly] Uma coroa sumiu de uma mansão. Chovia forte, e a cidade ficou sem luz a noite toda.'),
('kenia', '[curious] E onde eles estavam?'),
('lumi', '[serious] Letra A: o jardineiro, com uma lanterna, procurava o cachorro. Letra B: a cozinheira dormia. Letra C: o mordomo via o jogo na televisão.'),
('kenia', '[playful] Já sei! Um deles mentiu!'),
('lumi', '[excited] Não conta! Você aí, comenta: A, B ou C?'),
('kenia', '[playful] E diz qual foi a pista! Segue a gente, que amanhã tem a resposta!')]
LN,TXT,PO,CLOSE,quando=monta(FALAS)
def cenas(T):
    q=lambda i,p=None:quando(T,i,p)
    c=[(T[0],0),(T[1],1),(T[2],2),(q(2,'chovia')-.15,3),(T[3],4),(T[4],5),(q(4,'cozinheira')-.85,6),(q(4,'mordomo')-.85,7),(T[5],8),(T[6],9),(T[7],10)];t={b:a for a,b in c}
    return [(a-.08,b,0) for a,b in c],dict(LADRAO=q(0,'ladrao')-t[0]-.2,SUMIU=q(2,'sumiu')-t[2]-.1,LUZ=q(2,'sem')-t[3]-.1,LEA=q(6,'b')-t[9]-.55,LEB=q(6,'b')-t[9]-.1,LEC=q(6,'ou')-t[9]+.2,PISTA=q(7,'pista')-t[10]-.4,SEGUE=q(7,'segue')-t[10]-.1)
def som(tt,noise,T):     # passos de detetive em pizzicato, originais; chuva na mansao
    b=.42;k=(tt/b).astype(int);f=tt-k*b;n=np.array([146.8,0,174.6,0,220,207.7,174.6,0,146.8,0,174.6,0,233.1,220,164.8,0])[k%16]
    x=(np.sin(2*np.pi*n*tt)+.4*np.sin(4*np.pi*n*tt))*np.exp(-f*9)*np.minimum(1,f/.004)*(n>0)*.028+noise(3000,7000)*np.exp(-((tt+b)%(2*b))*30)*.006
    a=quando(T,2,'chovia')-.15;z=quando(T,4,'cozinheira')-.85;return x+noise(400,3000)*.012*np.clip((tt-a)/.3,0,1)*np.clip((z-tt)/.3,0,1)
