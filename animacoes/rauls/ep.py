"""Rauls, a serie da Netflix (estreia 09/12/2026). Conta a Kenia, pergunta a Lumi. Factos vindos de resumos de pesquisa (as paginas nao abrem daqui): Netflix (giria, ficcao, 8 episodios), Forum Bras. de Seguranca Publica/Datafolha 2026 (26,3 milhoes de vitimas em 12 meses, 15,8% dos 16+), Alexandre De Maio (HQ-reportagem "Raul", 2018; origem da giria = hipotese dele). Sem imagens da serie, sem ensinar golpe."""
import numpy as np
from falas import monta
FALAS=[('kenia','[serious] A série Rauls é ficção, mas o golpe é real: foram vinte e seis milhões de vítimas em um ano, só no Brasil!'),('lumi','[curious] Meu Deus! E quem é Raul?'),
('kenia','[playful] Ninguém! Raul é gíria pra golpista digital. Na série, o Biel tá cheio de dívida, e entra pra um grupo que vive de golpe.'),('lumi','[curious] E por que justo Raul?'),
('kenia','[serious] Ninguém tem certeza! Um jornalista acha que era o apelido do chupa-cabra, o aparelho que copiava cartão no caixa eletrônico.'),('lumi','[excited] Então o Raul era uma máquina?'),
('kenia','[softly] Pode ser! E ele conheceu um Raul de verdade: um rapper, que cantava e dava golpe. Virou livro, anos antes da série!'),
('lumi','[playful] Calma, deixa eu ver o meu Pix! Já tentaram te enganar? Comenta: Raul! E segue a gente, que aqui não tem golpe!')]
LN,TXT,PO,CLOSE,quando=monta(FALAS)
CLOSE=[0,1,0,0,0,1,0,0]
def cenas(T):
    q=lambda i,p=None:quando(T,i,p)
    c=[(T[0],0),(T[1],1),(q(2,'raul')-.15,2),(q(2,'na')-.15,3),(T[3],4),(q(4,'um')-.1,5),(T[5],6),(q(6,'e')-.1,7),(q(6,'virou')-.15,8),(T[7],9),(q(7,'segue')-.25,10)];t={b:a for a,b in c}
    return [(a-.08,b,0) for a,b in c],dict(FIC=q(0,'ficcao')-t[0]-.3,MILHOES=q(0,'vinte')-t[0]-.1,GOLP=q(2,'golpista')-t[2]-.1,ENTRA=q(2,'entra')-t[3]-.1,CHUPA=q(4,'chupa')-t[5]-.1,RAPPER=q(6,'rapper')-t[7]-.15,JATENT=q(7,'ja')-t[9]-.1,COMENTA=q(7,'comenta')-t[9]-.1)
def CEL(n,T,t):     # movimento novo deste video: cada uma com o seu celular, a mexer nele, e a virar o ecra para nos
    sb=lambda a:float(np.clip((t-a)/.28,0,1));e=lambda a,b:(lambda k:k*k*(3-2*k))(sb(a)*(1-sb(b)))
    base,alto=((800,560),(905,455)) if n=='kenia' else ((610,600),(735,430))
    if n=='kenia':v=e(quando(T,0,'vinte')-.15,T[1]-.1)+e(quando(T,4,'chupa')-.1,T[5]-.1);tx=((214,30,52),'26|MI') if t<T[2] else ((120,40,170),'RAUL|= ?')
    else:v=e(quando(T,7,'pix')-.1,quando(T,7,'comenta')-.1)+e(quando(T,7,'comenta')+.1,quando(T,7,'segue')-.1);tx=((23,152,90),'PIX|OK!') if t<quando(T,7,'comenta') else ((214,30,52),'RAUL')
    v=min(1,v);return 1.,v,tx,np.float32(base)*(1-v)+np.float32(alto)*v
def som(tt,noise,T):     # batida leve original: bumbo, caixa, chimbal e baixo; toques de mensagem
    b=.325;k=(tt/b).astype(int);f=tt-k*b;h=tt%(b/2)
    x=noise(5000,9000)*np.exp(-h*60)*.006+noise(1200,5000)*np.exp(-f*20)*(k%4==2)*.016+np.sin(2*np.pi*(48+50*np.exp(-f*30))*tt)*np.exp(-f*8)*np.isin(k%8,(0,3,4))*.045
    m=np.array([55,55,0,55,65.4,0,49,49])[k%8];x+=np.sin(2*np.pi*m*tt)*(m>0)*np.exp(-f*3)*.022
    for a in(quando(T,0,'vinte'),T[1],T[3],T[5],quando(T,7,'pix')):
        for j,fr in enumerate((988,1319)):d=tt-a-j*.09;x+=np.sin(2*np.pi*fr*d)*np.exp(-np.clip(d,0,9)*14)*(d>0)*.014
    return x
