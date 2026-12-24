"""Triangulo das Bermudas (conta a Lumi). Cenas em world.js."""
import numpy as np
from falas import monta
FALAS=[('lumi','Seis aviões sumiram no mesmo dia, no Triângulo das Bermudas!'),('kenia','Seis? No mesmo dia?'),
('lumi','Cinco de dezembro de 1945. Cinco aviões militares saíram da Flórida para um treino.'),('kenia','E o que deu errado?'),
('lumi','O líder achou que as bússolas tinham quebrado. Eles se perderam sobre o mar, e já estava escurecendo.'),('kenia','Mas ninguém foi ajudar?'),
('lumi','Foi! Um avião de resgate, com treze homens. E ele também sumiu.'),('kenia','Tá brincando! E acharam alguma coisa?'),
('lumi','Nada. Vinte e sete homens, e nenhum destroço até hoje.'),('kenia','Então o triângulo é amaldiçoado!'),
('lumi','Calma! Um navio viu fogo no céu naquela noite. E a Guarda Costeira americana não considera essa área mais perigosa que as outras.'),
('kenia','Sei não, eu não passava lá! E você, teria coragem? Comenta aqui!')]
LN,TXT,PO,CLOSE,quando=monta(FALAS)
def cenas(T):
    q=lambda i,p=None:quando(T,i,p)
    c=[(T[0],0),(q(0,'triangulo')-.2,1),(T[2],2),(T[3],3),(q(4,'eles'),4),(T[5],5),(T[7],6),(T[9],7),(T[10],8),(q(10,'guarda')-.25,9),(T[11],10)]
    return [(a-.08,b,0) for a,b in c],dict(SOME=q(0,'sumiram')-T[0],SOME2=q(6,'sumiu')-T[5]-.2,N27=q(8,'vinte')-T[7],FOGO=q(10,'fogo')-T[10]-.3,NAO=q(10,'nao')-q(10,'guarda')+.2)
def som(tt,noise,T):
    env=lambda a,b:np.clip((tt-a)/.5,0,1)*np.clip((b-tt)/.6,0,1)
    mar=noise(60,700)*(.55+.45*np.sin(2*np.pi*tt/6.5))*.009
    motor=noise(40,170)*(.75+.25*np.sin(2*np.pi*23*tt))*.022*(env(T[0],T[1]+.3)+env(T[2],T[3]+.3)+env(quando(T,4,'eles'),T[7]-.6))
    return mar+motor
