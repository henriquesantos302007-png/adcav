"""Primeira Guerra Mundial em ~9 min, 16:9. Narra so a Lumi; a Kenia reage. Fotos reais (creditos.md)."""
import json,os
import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
from texto import B as _B
NARRA='lumi';B=_B
DATAS=['','Sarajevo, 28 de junho de 1914','Uma semana em 1914','Frente ocidental, 1914 a 1918','Dezembro de 1914','1915','1916','1917','Outubro de 1918','11 de novembro de 1918','Depois da guerra']
PAUSA={(0,2):.6,(1,3):1.6,(2,2):.6,(3,3):.8,(4,0):1.2,(4,2):.8,(4,3):1.,(5,3):1.8,(6,1):1.4,(6,2):.6,(7,2):.6,(8,1):.6,(8,3):.8,(9,1):.5,(9,2):.4,(9,3):.6,(9,4):1.6,(9,5):2.6,(10,0):.6,(10,1):.9,(10,2):1.2}
PULA=[(1,1),(6,2),(7,2),(8,2)]
C=(.5,.42);FR='Frente ocidental'
def SHOTS(q):
    L=[]
    def s(b,p,w,im,fo=C,z0=1.02,z1=1.12,le='',n=0,d=-.12):L.append((max(0,q(b,p,w,n)+(d if w else -.3)),im,fo,z0,z1,le))
    s(0,0,None,'argonne',(.45,.45),1.02,1.16,'Foto real · soldados americanos na floresta de Argonne, 26/9/1918');s(0,0,'mesmo','verdunataq',(.36,.4,.33,.4),1.0,1.2,'Foto real · soldados franceses no ataque, 1918')
    s(0,1,None,'nomans',(.5,.5),1.04,1.2,'Foto real · Terra de Ninguém, 1917 a 1919');s(0,1,'por','henry',(.5,.36),1.0,1.1,'Foto real · quem é ele? A gente volta nesta foto')
    s(0,2,None,'nyt',(.5,.16),1.0,1.12,'Jornal real · The New York Times, 11/11/1918');s(0,2,'ate','carro',(.6,.35),1.05,1.2,'Foto real · Sarajevo, 28/6/1914')
    s(1,0,None,'map:sarajevo',(.5,.45),1.0,1.25,'Mapa · fronteiras de hoje');s(1,0,'francisco','franz',(.5,.4),1.,1.1,'Foto real · Francisco Ferdinando, por volta de 1896');s(1,0,'passa','carro',(.55,.4),1.02,1.3,'Foto real · o casal em Sarajevo, no próprio dia 28/6/1914');s(1,0,'so','julgamento',(.45,.5),1.04,1.3,'Foto real · o grupo no julgamento, em outubro de 1914')
    s(1,1,None,'mapsar',(.45,.5),1.0,1.25,'Mapa histórico do atentado, arquivo de Sarajevo');s(1,1,'rapaz','prisao',(.45,.45),1.02,1.22,'Foto real · prisão de um suspeito, 28/6/1914');s(1,1,'rio','map:rio',(.5,.45),1.0,1.1,'Ilustração')
    s(1,2,None,'carro',(.72,.3),1.35,1.55,'Foto real · o casal sai da prefeitura, 28/6/1914');s(1,2,'entram','carromuseu',(.5,.5),1.0,1.15,'Foto real · o carro, hoje num museu de Viena');s(1,2,'seguranca','map:curva1',(.5,.45),1.0,1.06,'Esquema simplificado, fora de escala')
    s(1,3,None,'map:curva2',(.5,.45),1.02,1.12,'Esquema simplificado, fora de escala');s(1,3,'tenta','carromuseu',(.3,.5),1.4,1.6,'Foto real · o carro, hoje num museu de Viena');s(1,3,'gavrilo','princip',(.48,.34),1.0,1.14,'Foto real · Gavrilo Princip, 1914');s(1,3,'foram','domenica',(.5,.42),1.0,1.12,'Desenho de jornal · La Domenica del Corriere, 12/7/1914')
    s(2,0,None,'multidao',(.5,.3,.5,.36),1.0,1.15,'Fotos reais · Londres e Paris no dia da declaração de guerra');s(2,0,'europa','map:alianca',(.5,.45),1.0,1.08,'Mapa · fronteiras de hoje')
    for w,m,n in((None,'dom0',0),('culpou','dom1',0),('russia','dom2',0),('alemanha','dom3',0),('franca','dom4',0),('invadiu','dom5',0),('reino','dom6',0)):s(2,1,w,'map:'+m,(.5,.45),1.0,1.012,'Mapa · fronteiras de hoje',n)
    s(2,2,None,'vagaoal',(.62,.42),1.02,1.2,'Foto real · soldados alemães a caminho da guerra, 1914');s(2,2,'japao','japao',C,1.02,1.14,'Foto real · tropas japonesas em Tsingtao, China, 1914');s(2,2,'imperio','otomano',(.5,.6),1.02,1.14,'Foto real · tropas otomanas, 1917');s(2,2,'gente','kamerun',C,1.02,1.12,'Foto real · Camarões, 1915');s(2,2,'da','india',(.6,.5),1.02,1.14,'Foto real · soldados indianos a caminho da frente',1);s(2,2,'por','map:mundo',(.5,.45),1.0,1.05,'Mapa · fronteiras de hoje')
    s(3,0,None,'vagaoal',(.4,.25),1.35,1.6,'Foto real · no vagão, a giz: "passeio a Paris"');s(3,0,'mas','map:marne',(.5,.45),1.0,1.1,'Mapa · fronteiras de hoje');s(3,0,'ai','indiacava',(.5,.5),1.0,1.1,'Foto real · soldados indianos cavando, França, 9/8/1915')
    s(3,1,None,'aerea',(.5,.5),1.0,1.1,'Foto real · trincheiras vistas do céu, França, 22/7/1917');s(3,1,'linha','map:linha',(.5,.45),1.0,1.08,'Mapa · linha aproximada');s(3,1,'meio','nomans',(.5,.5),1.04,1.18,'Foto real · Terra de Ninguém');s(3,1,'lama','chateau',(.5,.5),1.02,1.14,'Foto real · perto de Ypres, 29/10/1917')
    s(3,2,None,'royal',(.45,.5),1.02,1.12,'Foto real · soldados irlandeses no Somme, 1916');s(3,2,'piolho','barbeiro',(.55,.4),1.04,1.16,'Foto real · barbeiro numa trincheira francesa');s(3,2,'tanta','lama',(.5,.5),1.02,1.16,'Foto real · resgate na lama, Bélgica, 1/8/1917');s(3,2,'isso','royal',(.6,.6),1.5,1.7,'Foto real · soldados irlandeses no Somme, 1916');s(3,2,'solucao','pinard',(.5,.4),1.0,1.1,'Foto real · trincheira francesa no inverno')
    s(3,3,None,'chateau',(.5,.6),1.2,1.3,'')
    s(4,0,None,'noite',(.5,.45),1.02,1.1,'Foto real · bombardeio à noite, Ypres');s(4,0,'alemaes','tregua2',(.55,.7),1.05,1.25,'Foto real · a trégua de Natal, 1914')
    s(4,1,None,'tregua2',(.3,.75),1.5,1.7,'Foto real · a trégua de Natal, 1914');s(4,1,'dia','tregua',(.5,.5),1.0,1.12,'Foto real · alemães e ingleses juntos, Natal de 1914')
    s(4,2,None,'tregua',(.35,.5),1.6,1.8,'Foto real · alemães e ingleses juntos, Natal de 1914');s(4,2,'em','tregua',(.68,.5),1.6,1.75,'Foto real · alemães e ingleses juntos, Natal de 1914');s(4,2,'cerca','tregua',(.5,.5),1.3,1.02,'Foto real · alemães e ingleses juntos, Natal de 1914')
    s(4,3,None,'noite',(.5,.4),1.15,1.3,'Foto real · bombardeio à noite, Ypres');s(4,3,'guerra','mina2',C,1.02,1.14,'Foto real · explosão de uma mina, março de 1916')
    s(5,0,None,'map:ypres',(.5,.45),1.0,1.2,'Mapa · fronteiras de hoje');s(5,0,'soldados','gas',(.5,.5),1.02,1.2,'Foto real · ataque de gás visto do céu, 1916');s(5,1,None,'cegos',(.5,.45),1.02,1.14,'Foto real · soldados atingidos por gás, 10/4/1918');s(5,1,'fazer','vickers',(.45,.45),1.02,1.14,'Foto real · as máscaras vieram depois: Somme, 1916');s(5,1,'ideia','mascaras',(.5,.35),1.0,1.1,'Foto real · máscaras em Ypres, 27/9/1917')
    s(5,2,None,'uboat',(.55,.45),1.02,1.14,'Foto real · um submarino alemão, o U-155');s(5,2,'lusitania','lusitania',(.47,.5),1.05,1.4,'Foto real · o Lusitânia deixa Nova York, 1/5/1915');s(5,2,'ele','lusiafunda',(.5,.5),1.02,1.12,'Pintura da época · o naufrágio');s(5,2,'morreram','lusijornal',(.45,.3),1.05,1.2,'Jornal real · The New York Times, 8/5/1915')
    s(5,3,None,'map:otomano',(.5,.45),1.0,1.1,'Mapa · fronteiras de hoje')
    s(6,0,None,'verdunb',(.5,.45),1.02,1.12,'Foto real · soldados franceses em Verdun, 1916');s(6,0,'uma','forte1',(.5,.5),1.0,1.05,'Foto real · forte de Douaumont, início de 1916');s(6,0,'foram','forte2',(.5,.5),1.0,1.05,'Foto real · o MESMO forte, fim de 1916');s(6,0,'contando','verdun',C,1.02,1.12,'Foto real · bateria francesa em Verdun, 1916')
    s(6,1,None,'trincheira',(.5,.5),1.02,1.14,'Foto real · trincheira no Somme, julho de 1916');s(6,1,'exercito','gordon',(.5,.5),1.02,1.2,'Foto real · soldados avançam no Somme, 1/7/1916');s(6,1,'em','eastyork',(.5,.45),1.02,1.14,'Foto real · a caminho da batalha, 28/6/1916');s(6,1,'e','cruzes',C,1.02,1.14,'Foto real · cemitério francês em Ypres',1)
    s(6,2,None,'tanque',(.5,.5),1.25,1.02,'Foto real · um dos primeiros tanques, 25/9/1916');s(6,2,'so','tanquelama',(.5,.5),1.02,1.14,'Foto real · tanque preso numa trincheira, 20/11/1917')
    s(7,0,None,'zimmer',(.5,.36),1.0,1.1,'Foto real · Arthur Zimmermann, ministro alemão');s(7,0,'proposta','telemex',(.5,.4),1.0,1.15,'Documento real · o telegrama em código, janeiro de 1917');s(7,0,'recuperem','map:texas',(.5,.45),1.0,1.1,'Mapa · fronteiras de hoje');s(7,0,'so','telegrama',(.5,.35),1.0,1.15,'Documento real · o telegrama decifrado')
    s(7,1,None,'wilson',(.5,.5),1.02,1.14,'Foto real · o presidente Wilson no Congresso, 2/4/1917');s(7,1,'entraram','unclesam',(.5,.35),1.0,1.1,'Cartaz real de 1917');s(7,1,'enquanto','petro',(.5,.55),1.02,1.14,'Foto real · Petrogrado, julho de 1917');s(7,1,'czar','czar',C,1.02,1.12,'Foto real · o czar Nicolau II')
    s(7,2,None,'map:brasil',(.5,.45),1.0,1.1,'Mapa · fronteiras de hoje');s(7,2,'submarinos','uboat',(.5,.5),1.2,1.35,'Foto real · um submarino alemão, o U-155');s(7,2,'26','brasil',(.5,.4),1.0,1.12,'Foto real · o presidente Venceslau Brás e a guerra, 1917');s(7,2,'nossa','bahia',C,1.02,1.12,'Foto real · cruzador Bahia, da Marinha do Brasil');s(7,2,'caminho','riogrande',C,1.02,1.12,'Foto real · Rio Grande do Norte, da Marinha do Brasil');s(7,2,'gripe','gripe',C,1.02,1.14,'Foto real · hospital da gripe, Estados Unidos, 1918')
    s(8,0,None,'argonne',(.55,.5),1.1,1.25,'Foto real · floresta de Argonne, 26/9/1918');s(8,0,'pior','canhao',C,1.02,1.14,'Foto real · canhão americano, 1918');s(8,1,None,'pombal',C,1.02,1.12,'Foto real · ônibus transformado em pombal, 1916');s(8,1,'voou','cherami2',(.5,.4),1.0,1.12,'Foto real · Cher Ami, conservado num museu em Washington')
    s(8,2,None,'map:voo',(.5,.45),1.0,1.05,'Ilustração');s(8,2,'cento','argonne',(.4,.5),1.3,1.1,'Foto real · floresta de Argonne, 26/9/1918');s(8,3,None,'cherami2',(.5,.36),1.05,1.25,'Foto real · Cher Ami, conservado num museu em Washington')
    N='Foto real · Henry Gunther'
    s(9,0,None,'kaiser',(.5,.4),1.02,1.12,'Foto real · Hindenburg, o imperador Guilherme II e Ludendorff, 1917');s(9,0,'dia','nyt',(.5,.12),1.0,1.1,'Jornal real · The New York Times, 11/11/1918');s(9,0,'vagao','vagao2',C,1.02,1.12,'Foto real · o vagão do armistício, 1918')
    s(9,1,None,'vagao2',(.3,.5),1.3,1.4,'Foto real · o vagão do armistício, 1918');s(9,1,'seis','nyt',(.5,.14),1.2,1.3,'Jornal real · The New York Times, 11/11/1918');s(9,1,'nesse','nomans',C,1.05,1.2,'Foto real · Terra de Ninguém')
    s(9,2,None,'henry',(.5,.3),1.0,1.08,N);s(9,2,'meses','royal',(.45,.5),1.04,1.16,'Foto real · soldados irlandeses no Somme, 1916');s(9,2,'contou','lama',(.5,.5),1.04,1.16,'Foto real · resgate na lama, Bélgica, 1/8/1917');s(9,2,'faz','henry',(.5,.3),1.1,1.16,N)
    s(9,3,None,'trincheira',(.6,.5),1.15,1.3,'Foto real · trincheira no Somme, 1916');s(9,3,'os','henry',(.5,.3),1.16,1.26,N)
    s(9,4,None,'verdunataq',(.36,.4,.33,.4),1.0,1.25,'Foto real · soldados franceses no ataque, 1918');s(9,4,'atira','map:preto',C,1,1,'')
    L.append((q(9,5,'acabou')+1.3,'festa',(.5,.45),1.02,1.12,'Foto real · soldados americanos festejam o fim da guerra, 11/11/1918'))
    s(10,0,None,'cruzes',C,1.02,1.14,'Foto real · cemitério francês em Ypres');s(10,0,'quatro','czar',C,1.02,1.1,'Foto real · o czar Nicolau II');s(10,0,'paises','otomano',(.5,.6),1.02,1.12,'Foto real · tropas otomanas, 1917');s(10,0,'paz','forte2',(.5,.5),1.0,1.08,'Foto real · forte de Douaumont, fim de 1916')
    s(10,1,None,'campa',(.5,.5),1.0,1.08,'Foto real · o túmulo de Henry, em Baltimore');s(10,1,'ele','henry',(.5,.3),1.0,1.12,N)
    s(10,2,None,'chateau',C,1.1,1.2,'')
    return L
def LAY(q):return [(0,'normal'),(q(0,2,'eu')-.2,'duas'),(q(1,0)-4.2,'normal'),(q(3,3)-.2,'duas'),(q(4,0)-4.3,'normal'),(q(10,2)-.2,'duas')]
def REAC(q):
    R=[(q(0,1,'ele'),'boca',2.4),(q(0,2,'essa')-.1,'adeus',2.6),(q(1,1,'bomba')-.15,'ouvidos',2.6),(q(1,1,'vomitar')-.2,'boca',2.2),(q(1,3,'foram')-.1,'olhos',3.4),(q(2,2,'tudo'),'boca',1.8),(q(3,2,'milhoes'),'olhos',3),(q(3,2,'pe')-.2,'boca',3),(q(4,1,'apertaram'),'peito',4),(q(4,3,'tiros')-.2,'ouvidos',3),(q(5,0,'gas'),'boca',4),(q(5,1,'fazer'),'olhos',3),(q(5,2,'morreram'),'peito',4),(q(5,3),'peito',9),(q(6,0,'setecentas'),'boca',3),(q(6,1,'morreram'),'olhos',4),(q(7,0,'texas')-.1,'boca',2.4),(q(7,2,'gripe')-.2,'boca',2.6),(q(8,0,'cair')-.2,'ouvidos',3.2),(q(8,2,'levou'),'olhos',2.6),(q(8,3,'sem')-.1,'peito',4),(q(9,1,'seis'),'boca',2.6),(q(9,1,'morreram'),'olhos',3.4),(q(9,2,'horrivel')-.1,'peito',3.4),(q(9,3,'castigo'),'boca',3),(q(9,4,'atira')-.3,'ouvidos',3.4),(q(9,5),'peito',4.5),(q(10,0,'milhoes')-.3,'olhos',3),(q(10,1,'morto')-.2,'peito',3.5),(q(10,2,'segue')-.1,'adeus',3.4)]
    return [(a,'kenia',g,d) for a,g,d in R]+[(q(5,3),'lumi','peito',10),(q(0,2,'eu')-.1,'lumi','adeus',1.2),(q(1,2,'ninguem')-.1,'lumi','testa',2.2),(q(9,3,'provar')-.1,'lumi','peito',2.2),(q(10,2,'segue')-.1,'lumi','adeus',2.4)]
FIM=[(5.5,'map:preto',C,1,1,'','Fatos e fotos: Wikipédia e Wikimedia Commons.|Autores e licenças na descrição.')]
LAYFIM=[]
# ---------- mapas e esquemas (desenhados; nunca apresentados como foto)
ft=lambda z,k='ExtraBold':ImageFont.truetype(f'/usr/share/fonts/opentype/inter/Inter-{k}.otf',z)
VM,AZ,OC=(226,72,72),(86,150,255),(255,214,120)
K=dict(londres=(-.1,51.5),paris=(2.35,48.85),bruxelas=(4.35,50.85),berlim=(13.4,52.5),viena=(16.4,48.2),belgrado=(20.5,44.8),petro=(29.5,54),sarajevo=(18.4,43.85))
def mapa(n):
    W,H=2300,1294
    if n=='preto':return np.full((H,W,3),(14,8,10),np.uint8)
    J=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../d3/mundo.json')))
    lon,lat,larg=dict(sarajevo=(17,46.5,34),marne=(4,49.2,15),linha=(4.5,49.3,14),ypres=(4,50.6,14),otomano=(36,38,38),mundo=(20,18,290),texas=(-100,26,52),brasil=(-32,2,130)).get(n,(14,51,52));esc=n in('rio','curva1','curva2','voo')
    im=Image.new('RGB',(W,H),(26,38,58));d=ImageDraw.Draw(im);k=W/larg;m=lambda x,y:(W/2+(x-lon)*k,H*.44-(y-lat)*k*(1 if n in('mundo','brasil') else 1/np.cos(np.radians(lat))))
    if not esc:
        for g in range(-180,181,5 if larg<60 else 20):d.line([m(g,-80),m(g,84)],fill=(34,48,70),width=2);d.line([m(-200,g/2),m(200,g/2)],fill=(34,48,70),width=2)
        for p in J:
            P=[m(*a) for a in p]
            if max(x for x,_ in P)>-300 and min(x for x,_ in P)<W+300 and len(P)>2:d.polygon(P,fill=(116,104,86),outline=(216,200,160));d.line(P+P[:1],fill=(216,200,160),width=4)
    def t(x,y,s,c=(255,255,255),z=58,a='mm'):d.text((x,y),s,font=ft(z),fill=c,anchor=a,stroke_width=8,stroke_fill=(12,10,20))
    def pino(c,s,cor=OC,dx=0,dy=-62,z=54):
        x,y=m(*(K[c] if isinstance(c,str) else c));d.ellipse([x-20,y-20,x+20,y+20],fill=cor,outline=(12,10,20),width=6);t(x+dx,y+dy,s,cor,z)
    def seta(a,b,cor):
        (x0,y0),(x1,y1)=m(*K[a]),m(*K[b]);v=np.array([x1-x0,y1-y0]);l=np.hypot(*v);v=v/l;p=np.array([-v[1],v[0]]);A=np.array([x0,y0])+v*34;Z=np.array([x1,y1])-v*30
        d.line([*A,*(Z-v*30)],fill=(12,10,20),width=26);d.line([*A,*(Z-v*30)],fill=cor,width=15);d.polygon([tuple(Z),tuple(Z-v*56+p*32),tuple(Z-v*56-p*32)],fill=cor,outline=(12,10,20))
    N=dict(londres=('REINO UNIDO',-30,-64),paris=('FRANÇA',-60,66),bruxelas=('BÉLGICA',120,54),berlim=('ALEMANHA',60,-64),viena=('ÁUSTRIA-HUNGRIA',250,-50),belgrado=('SÉRVIA',150,40),petro=('RÚSSIA',0,-64))
    def pais(c,cor):s,dx,dy=N[c];pino(c,s,cor,dx,dy,48)
    if n=='sarajevo':pino('sarajevo','SARAJEVO',OC,0,-76,74);pino('viena','Viena',(255,255,255),0,-56,46)
    elif n=='alianca':
        for c in('berlim','viena'):pais(c,VM)
        for c in('londres','paris','petro'):pais(c,AZ)
        pais('belgrado',(255,255,255))
    elif n[:3]=='dom':
        i=int(n[3]);S=[('viena','belgrado',VM),('petro','viena',AZ),('berlim','petro',VM),('berlim','paris',VM),('berlim','bruxelas',VM),('londres','berlim',AZ)]
        for a,b,c in S[:i]:seta(a,b,c)
        for c in('viena','berlim'):pais(c,VM if (i>=1 if c=='viena' else i>=3) else (205,205,215))
        for c,j in(('petro',2),('belgrado',1),('paris',4),('bruxelas',5),('londres',6)):pais(c,AZ if i>=j else (205,205,215))
    elif n=='mundo':
        for c in((139.7,35.7),(35,39),(77,25),(9.7,4),(-95,40),(-47,-15),(13,52),(2,48),(37,57),(134,-25),(-1,53),(25,-29)):pino(c,'',OC)
        t(W/2,120,'GUERRA MUNDIAL',OC,96)
    elif n in('marne','linha','ypres'):
        pino('paris','PARIS',(255,255,255),-20,66,56)
        if n=='marne':pino((3.6,49.05),'MARNE',OC,110,-60,68);seta_=[(6.4,50.7),(4.2,49.4)];K['_a'],K['_b']=seta_;seta('_a','_b',VM);t(*m(7.0,51.0),'ALEMANHA AVANÇA',VM,52)
        if n=='ypres':pino((2.88,50.85),'YPRES',OC,0,-70,76);t(*m(5.0,50.2),'BÉLGICA',(255,255,255),50)
        if n=='linha':
            P=[m(*a) for a in((2.75,51.15),(2.9,50.7),(2.75,50.2),(2.9,49.7),(3.4,49.42),(4.3,49.2),(5.3,49.2),(5.9,48.85),(6.6,48.5),(7.1,47.9),(7.05,47.5))];d.line(P,fill=(12,10,20),width=30,joint='curve');d.line(P,fill=VM,width=16,joint='curve');t(P[0][0]-140,P[0][1]-50,'MAR',OC,64);t(P[-1][0]+210,P[-1][1]+40,'SUÍÇA',OC,64)
    elif n=='otomano':pino((39.5,39.8),'POVO ARMÊNIO',OC,0,-76,66);t(*m(33,37.2),'IMPÉRIO OTOMANO',(235,235,240),56)
    elif n=='texas':pino((-99,31.5),'TEXAS',OC,0,-76,86);pino((-99.1,19.4),'MÉXICO',(255,255,255),0,72,60)
    elif n=='brasil':pino((-43.2,-22.9),'BRASIL',(120,230,130),-150,-80,84);pino((-17.4,14.7),'Dacar',(255,255,255),150,-30,54);pino((-5.35,36.1),'Gibraltar',(255,255,255),-30,-60,54)
    elif n=='rio':
        d.rectangle([0,0,W,H],fill=(44,54,78));d.rectangle([0,640,W,H],fill=(92,74,58));d.rectangle([0,560,W,640],fill=(70,150,200));d.line([0,560,W,560],fill=(190,230,250),width=8);x=W//2;S_=(20,16,28)
        d.ellipse([x-46,90,x+46,182],fill=S_);d.rounded_rectangle([x-58,190,x+58,410],30,fill=S_);d.line([x-26,400,x-34,636],fill=S_,width=40);d.line([x+26,400,x+34,636],fill=S_,width=40);d.line([x-50,215,x-120,340],fill=S_,width=30);d.line([x+50,215,x+120,340],fill=S_,width=30)
        d.line([x+230,560,x+230,640],fill=OC,width=10);t(x+440,600,'13 cm',OC,120);t(x-520,600,'O RIO',(255,255,255),84)
    elif n in('curva1','curva2'):
        d.rectangle([0,0,W,H],fill=(58,64,82));d.rectangle([0,150,W,330],fill=(70,150,200));t(520,240,'RIO MILJACKA',(225,242,250),56);d.rectangle([0,380,W,540],fill=(150,142,130));d.rectangle([1240,540,1400,H],fill=(150,142,130))
        for a in range(0,W,300):
            if not 1100<a<1400:d.rectangle([a+20,570,a+270,900],fill=(92,84,86),outline=(120,110,108),width=6)
        def fl(P,c):d.line(P,fill=(12,10,20),width=34);d.line(P,fill=c,width=20)
        fl([(420,460),(1950,460)],(120,230,130));d.polygon([(2030,460),(1940,410),(1940,510)],fill=(120,230,130));t(860,612,'COMBINADO: seguir reto',(150,245,160),54)
        if n=='curva2':fl([(420,450),(1320,450),(1320,700)],VM);d.polygon([(1320,790),(1265,690),(1375,690)],fill=VM);t(1010,760,'ELE VIROU',VM,92)
    elif n=='voo':
        for y in range(H):d.line([0,y,W,y],fill=(int(40+70*y/H),int(58+80*y/H),int(92+70*y/H)))
        d.rectangle([0,820,W,H],fill=(52,58,48))
        for x in range(60,820,90):d.polygon([(x,560),(x-55,840),(x+55,840)],fill=(30,46,38))
        P=[(560+i*12.5,560-250*np.sin(np.pi*i/100)) for i in range(101)]
        for a in range(0,100,4):d.line([P[a],P[a+2]],fill=OC,width=12)
        x,y=P[62];d.ellipse([x-46,y-24,x+40,y+24],fill=(236,236,244));d.ellipse([x+26,y-44,x+68,y-4],fill=(236,236,244));d.polygon([(x-10,y-8),(x-60,y-110),(x+24,y-14)],fill=(205,208,224));d.polygon([(x-40,y),(x-96,y-18),(x-92,y+22)],fill=(205,208,224));d.polygon([(x+66,y-30),(x+88,y-22),(x+66,y-16)],fill=(240,160,60))
        d.rectangle([1740,640,1960,830],fill=(120,92,66));d.polygon([(1710,650),(1990,650),(1850,540)],fill=(90,60,46));t(1200,170,'40 km em 25 minutos',OC,104);t(440,905,'floresta',(255,255,255),50);t(1850,905,'pombal',(255,255,255),50)
    return np.asarray(im)[...,::-1].copy()
# ---------- musica original (piano lento) + Noite Feliz (dominio publico) na tregua + efeitos
MEL=[(67,1.5),(69,.5),(67,1),(64,3)]*2+[(74,2),(74,1),(71,3),(72,2),(72,1),(67,3)]+[(69,2),(69,1),(72,1.5),(71,.5),(69,1),(67,1.5),(69,.5),(67,1),(64,3)]*2+[(74,2),(74,1),(77,1.5),(74,.5),(71,1),(72,3),(76,3),(72,1),(67,1),(64,1),(67,1.5),(65,.5),(62,1),(60,6)]
def som(tt,noise,L):
    SR=44100;o=np.zeros_like(tt);q,CA,F=L['q'],L['CARDS'],L['FIM'];n=len(tt)
    def nota(m,t,v,k=1.0,d=4.5):
        a=int(t*SR);b=min(n,a+int(d*SR))
        if a<0 or b<=a:return
        x=np.arange(b-a)/SR;f=2*np.pi*440*2**((m-69)/12);o[a:b]+=(v*np.minimum(x/.006,1)*np.exp(-k*x)*np.minimum(1,(d-x)/.3)*(np.sin(f*x)+.4*np.sin(2*f*x)*np.exp(-x)+.14*np.sin(3*f*x)*np.exp(-2*x))).astype(np.float32)
    def boom(t,v=.16,d=2.6):
        a=int(t*SR);b=min(n,a+int(d*SR));x=np.arange(b-a)/SR;r=np.random.default_rng(int(t*10)).standard_normal(b-a);r=np.convolve(r,np.ones(60)/60,'same')*6;o[a:b]+=(v*(np.exp(-2.2*x)*r+np.sin(2*np.pi*(34+40*np.exp(-9*x))*x)*np.exp(-3*x))).astype(np.float32)
    na,nb=q(4,0)-2.5,q(4,3)-.4;AC=[(45,52,57,60,64),(41,48,57,60,65),(48,55,60,64,67),(43,50,59,62,67),(45,52,57,60,64),(38,50,57,62,65),(40,52,56,59,64),(40,47,56,59,62)];t=.2;i=0;P=[0,2,3,4,3,2]
    fs=q(9,4);fe=q(9,5,'acabou')+1.8
    while t<L['DUR']-4:
        if not(na-3<t<nb) and not(fs-2.5<t<fe):
            a=AC[i%8];nota(a[0]-12,t,.030,.5,5.5);cal=t>q(9)
            for j in range(6):
                if not cal or j%2==0:nota(a[P[j]]+12*(j==3 and i%3==1),t+j*.78,.024,.9)
        t+=4.68;i+=1
    z=na
    for m,d in MEL:
        if z<nb:nota(m+12,z,.034,1.4);nota(m-12,z,.012,.8);z+=d*.66
    for a,_,k,_,_ in CA:boom(a+.05,.07,2.2)
    for t in(q(1,1,'bomba')+.3,q(4,3,'voltaram')+.35,q(4,3,'guerra')+.2,q(6,1)-.2,q(8,0,'cair'),q(9,4,'atira')+.45):boom(t)
    for k in(0,.55):boom(q(1,3,'dois')+.9+k,.10,.8)
    for t in np.arange(q(9,4)-.6,q(9,5)-.8,1.):x=int(t*SR);y=np.arange(1500)/SR;o[x:x+1500]+=(.05*np.sin(2*np.pi*2300*y)*np.exp(-90*y)).astype(np.float32)
    for j,t in enumerate((fe-.8,fe+2.,fe+4.8)):
        for h,v in((1,.05),(2.0,.03),(2.76,.022),(5.4,.01)):
            a=int(t*SR);b=min(n,a+6*SR);y=np.arange(b-a)/SR;o[a:b]+=(v*np.sin(2*np.pi*262*h*y)*np.exp(-(.6+.3*h)*y)*np.minimum(1,y/.004)).astype(np.float32)
    return o+(noise(60,420)*(.6+.4*np.sin(2*np.pi*tt/9))*.0035).astype(np.float32)
