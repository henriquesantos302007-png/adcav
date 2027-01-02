"""python capa.py episodio... -> episodio/capa.jpg (1080x1920, texto no centro, Kenia e Lumi em 2D)."""
import sys,os,subprocess,cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
from puppet import Puppet
# episodio: cena, segundo, altura do centro (0-1280), zoom, desvio x, linha branca, linha amarela, maos da Kenia, maos da Lumi
A=((492,735),(735,330));C=((200,340),(575,350));D=((262,815),(560,340))
CAPAS=dict(varginha=(3,2.2,330,1.25,0,'ELAS VIRAM','UM ET?!',A,C),bermudas=(2,2.7,330,1,-45,'6 AVIÕES','SUMIRAM?!',A,C),
 earhart=(1,2,330,1.35,0,'ELA SUMIU','VOANDO?!',A,D),natal=(9,3,330,1.3,0,'O NATAL PAROU','A GUERRA?!',A,C),navio=(0,2,315,1.08,0,'TODOS','SUMIRAM?!',A,C),
 mascaras=(5,5,330,1.35,0,'MÁSCARAS','DE CHUMBO?!',A,C),
 alcatraz=(0,3.6,330,1.3,0,'FUGIRAM COM','COLHERES?!',A,C),
 cacareco=(1,2,330,1.1,0,'100 MIL VOTOS','NUM BICHO?!',A,C),
 pepsi=(0,5,330,1.2,0,'RICOS POR','ENGANO?!',A,C),
 freddy=('fundo.jpg',0,0,0,0,'','',((548,350),(770,350)),((330,352),(572,352))),     # imagem enviada pelo dono do canal, arte assinada L7NC; sem letreiro, as duas com medo
 roanoke=(13,0,455,1.5,0,'','',((548,350),(770,350)),((330,352),(572,352))),
 detetive=(11,0,400,1.5,0,'','',A,D),
 danca=(14,0,430,1.15,0,'','',((492,735),(735,330)),((262,815),(715,95))),
 emus=(11,0,520,1.0,0,'','',((492,735),(960,520)),((75,520),(688,815))),
 rauls=(11,0,640,1.0,0,'','',((492,735),(960,60)),((330,352),(572,352))),
 mike=(16,0,640,1.0,0,'','',((548,350),(770,350)),((330,352),(572,352))),
 larry=(18,0,640,1.0,0,'','',((492,735),(880,70)),((265,70),(688,815))),
 posse=(16,0,640,1.0,0,'','',((548,350),(770,350)),((330,352),(572,352))),
 **{'elisa-short':('fundo.jpg',0,0,0,0,'A PORTA','NÃO FECHAVA',A,C)})     # quadro real do elevador, vazio
# cada capa de um tipo diferente (regra do dono). Tipos: 'susto' (as duas em baixo, apavoradas: freddy, roanoke) e os de MONTA: escala, x e y da cara, inclinacao, olhar; frente = cena recortada a frente delas
MONTA=dict(detetive=dict(kenia=(1.22,262,985,4,1),lumi=(1.22,815,985,-4,-1),frente=(12,1010,1.75)),
 danca=dict(kenia=(1.12,235,930,-5,1),lumi=(1.12,745,850,8,-1),frente=(15,985,1.27),boca=.9),
 emus=dict(kenia=(.98,185,1330,-6,3),lumi=(.98,890,1330,6,-3),boca=.85),
 rauls=dict(kenia=(1.0,310,1090,-5,3),lumi=(1.0,765,1230,6,-3),frente=(12,640,2.62),boca=.95,luz=0),
 mike=dict(kenia=(1.15,262,470,-7,2),lumi=(1.15,822,470,7,-2),frente=(17,890,1.7),boca=1,luz=.5,olhos='novos'),
 larry=dict(kenia=(.88,232,1040,5,2),lumi=(.88,830,1060,-5,-2),agarra=dict(kenia=(410,905,-3.5),lumi=(678,885,3.5)),frente=(19,133,1.66),boca=1,luz=.3,olhos='novos'),
 posse=dict(kenia=(1.2,215,470,16,3),lumi=(1.2,260,1170,12,3),frente=(17,930,1.42),boca=1,luz=.5,olhos='novos'))     # a acusarem-se, com o emu gigante atras
def olhos_novos(p):
    """olhos bem abertos desenhados na propria arte (iguais dos dois lados), em vez de esticar os originais, que deforma as pupilas"""
    K=8;ken=p.n=='kenia';E=((614,252,26,0),(701,252,22,0)) if ken else ((391,254,28,-6),(491,243,26,-6));C=((0,18,110),(20,90,235),(90,180,255)) if ken else ((40,8,90),(125,35,215),(205,130,255))
    for i,(cx,cy,w,ang) in enumerate(E):
        R=56;L=Image.new('RGBA',(2*R*K,2*R*K));d=ImageDraw.Draw(L);b=lambda x,y,a,h:[(R+x-a)*K,(R+y-h)*K,(R+x+a)*K,(R+y+h)*K];h=25;f=1 if i else -1
        pele=(205,205,234)[::-1] if ken else (196,132,140);d.rounded_rectangle(b(0,2,w+1,h-1),15*K,fill=(*pele,255))     # tapa o olho antigo
        forma=[((R+x)*K,(R+y)*K) for x,y in [(w*np.cos(a)*(1.0 if np.sin(a)<0 else .93),(h-2)*np.sign(np.sin(a))*abs(np.sin(a))**.75+1) for a in np.linspace(0,2*np.pi,90)]]
        d.polygon(forma,fill=(250,246,255,255));d.line(forma[4:42],fill=(70,30,60,255),width=int(1.6*K));som=Image.new('L',L.size);ImageDraw.Draw(som).polygon(forma,fill=255)
        I=Image.new('RGBA',L.size);g=ImageDraw.Draw(I);iw,ih=17,22
        for y in range(int((R+1-ih)*K),int((R+1+ih)*K)):
            t=(y/K-(R+1-ih))/(2*ih);a,c,u=(C[0],C[1],t/.55) if t<.55 else (C[1],C[2],(t-.55)/.45);g.line([(0,y),(2*R*K,y)],fill=(*[int(a[j]+(c[j]-a[j])*u) for j in range(3)],255))
        m=Image.new('L',L.size);ImageDraw.Draw(m).ellipse(b(0,1,iw,ih),fill=255);d.ellipse(b(0,1,iw+1.5,ih+1),fill=(14,6,26,255));L.paste(I,(0,0),m);d=ImageDraw.Draw(L)
        d.ellipse(b(0,0,5,9.5),fill=(10,4,20,255));d.ellipse(b(-6,-9,5,5.5),fill=(255,255,255,255));d.ellipse(b(6,10,2.6,3),fill=(255,255,255,235))
        T=[(x,-(h-1)*max(0,1-(x/(w+3))**2)**.38) for x in np.linspace(-w-3,w+3,40)];d.polygon([((R+x)*K,(R+y-6)*K) for x,y in T]+[((R+x)*K,(R+y+4)*K) for x,y in T[::-1]],fill=(14,6,16,255))
        for k in(0,1):d.line([((R+f*(w-1))*K,(R-h+10+k*7)*K),((R+f*(w+9-k*2))*K,(R-h+3+k*8)*K)],fill=(14,6,16,255),width=int((6-k*2)*K))
        L=L.rotate(-ang,Image.BICUBIC).resize((2*R,2*R),1)
        if ken:L=L.resize((2*R//3,2*R//3),1).resize((2*R,2*R),0)
        q=np.asarray(L).astype(np.float32);a=q[...,3:]/255;z=p.base[cy-R:cy+R,cx-R:cx+R].astype(np.float32);z[...,:3]=z[...,:3]*(1-a)+q[...,2::-1]*a;p.base[cy-R:cy+R,cx-R:cx+R]=z.astype(np.uint8)
CARA=dict(kenia=(656,292),lumi=(450,297))
def cena3d(ep,cena,u,cy,zoom,dx):
    tmp=f'{ep}/capa-fundo.png';subprocess.run(['node','capa.js',ep,*map(str,(cena,u,cy,zoom,dx)),tmp],check=True);im=cv2.imread(tmp).astype(np.float32);os.remove(tmp);return im
def capa(ep):
    cena,u,cy,zoom,dx,t1,t2,mk,ml=CAPAS[ep];mt=MONTA.get(ep)
    foto=isinstance(cena,str)
    if foto:im=cv2.imread(f'{ep}/{cena}').astype(np.float32)
    else:im=cena3d(ep,cena,u,cy,zoom,dx)
    assert im.shape[:2]==(1920,1080)
    sem=not t1;medo=sem and not mt
    if not foto and im[:900].mean()<70:im=255*(im/255)**(.48 if ep=='navio' else .68)     # cenas de noite: clareia para se ver no telemovel
    im[1000:]*=np.linspace(1,.55,920)[:,None,None]
    if sem and not foto:     # tratamento: contraste, cor e bordas escuras para o olhar ir ao centro
        im=im+.55*cv2.GaussianBlur(np.clip(im-120,0,None),(0,0),38);g=im.mean(2,keepdims=True);im=np.clip(g+(im-g)*1.2,0,255);im=255*(im/255)**.85;y,x=np.mgrid[:1920,:1080];im*=np.clip(1.18-.62*(((x-540)/760)**2+((y-820)/1150)**2),.25,1)[...,None]
    z=dict(mw=.6,mouth=.2 if foto else .8,wide=1.4,blink=0,look=0,lean=0,hip=0,bounce=0,nod=0,hair=1,drag=0,glow=.9);s=.95;Z=1.2 if medo else 1;TX=dict(kenia=-462,lumi=300)     # sem letreiro as duas ficam maiores
    if medo:z.update(mouth=1,mw=0,wide=2.2,glow=.5)
    maos=[]
    for n,h,tx,tilt,cor in(('kenia',mk,-290,5 if medo else -5,(255,150,90)),('lumi',ml,400,-5 if medo else 5,(255,95,190))):
        r=Puppet(n).render(.5,{**z,'handL':h[0],'handR':h[1],'tilt':tilt}).astype(np.float32)
        if mt:e,x,y,g,o=mt[n];p=Puppet(n);novo=mt.get('olhos')=='novos';novo and olhos_novos(p);r=p.render(.5,{**z,'handL':h[0],'handR':h[1],'tilt':g,'look':0 if novo else o,'wide':0 if novo else 1.4,'mouth':mt.get('boca',.35),'glow':.4}).astype(np.float32)
        r[...,:3]=255*(r[...,:3]/255)**(.72 if n=='lumi' else .85)*r[...,3:]/255
        G=np.float32([[e,0,x-CARA[n][0]*e],[0,e,y-CARA[n][1]*e]]) if mt else np.float32([[s*Z,0,(tx if not medo else TX[n])],[0,s*Z,1080 if medo else 1130]])
        if mt and 'agarra' in mt:     # roda o corpo em volta da mao que agarra, como quem baloica
            hx,hy,an=mt['agarra'][n];G=(np.vstack([cv2.getRotationMatrix2D((hx,hy),an,1),[0,0,1]])@np.vstack([G,[0,0,1]]))[:2].astype(np.float32)
        r=cv2.warpAffine(r,G,(1080,1920),flags=cv2.INTER_AREA);a=r[...,3:]/255
        for q,c in((cv2.GaussianBlur(a[...,0],(0,0),26)*.9,cor),(cv2.dilate(a[...,0],np.ones((13,13))),(255,255,255))):
            q=q[...,None];im=im*(1-q)+np.array(c,np.float32)*q
        im=im*(1-a)+r[...,:3]
        if mt and 'agarra' in mt:maos.append((hx,hy,a,r))
    if mt and 'frente' in mt:     # recorte exato: a mesma cena em preto e em branco da a transparencia
        c,y,k=mt['frente'];p,b=(cena3d(ep,c,v,y,k,0) for v in(0,1));p0,b0=(p[0,0],b[0,0]) if (b[0,0]-p[0,0]).min()>9 else (np.zeros(3),np.full(3,255.));a=1-((b-p)/(b0-p0)).mean(2,keepdims=True).clip(0,1);p=p-p0*(1-a)     # se a moldura tapa o canto, o fundo e preto e branco puros
        im+=mt.get('luz',.8)*cv2.GaussianBlur(a[...,0],(0,0),70)[...,None]*np.float32([40,130,215]);im=im*(1-a)+p
        for hx,hy,a,r in maos:b=np.s_[hy-48:hy+52,hx-52:hx+52];im[b]=im[b]*(1-a[b])+r[b][...,:3]     # os dedos ficam a frente do que agarram
    P=Image.fromarray(np.clip(im,0,255).astype(np.uint8)[...,::-1]);d=ImageDraw.Draw(P)
    if medo:     # olhos arregalados, boca a tremer, lagrimas e suor (a Kenia em pixels de 4, como o desenho dela)
        for px,cor,olhos,(bx,by) in((4,'#2f7dff',((296,1368),(380,1376)),(337,1413)),(1,'#a040ff',((764,1382),(858,1362)),(824,1415))):
            K=4;L=Image.new('RGBA',(1080*K//px,1920*K//px));g=ImageDraw.Draw(L);e=lambda x,y,a,b,**o:g.ellipse([v*K/px for v in(x-a,y-b,x+a,y+b)],**o);ln=lambda q,w,c:g.line([v*K/px for v in q],fill=c,width=int(w*K/px),joint='curve')
            for k,(x,y) in enumerate(olhos):
                f=1 if k else -1
                e(x,y-3,31,31,fill='#120810');e(x,y+2,26,28,fill='#ffffff');e(x-2*f,y+3,14,17,fill='#120810');e(x-2*f,y+3,11.5,14.5,fill=cor);e(x-2*f,y+3,4,6,fill='#0a0612');e(x-6,y-4,4,4.5,fill='#ffffff');ln((x+20*f,y-22,x+38*f,y-30),7,'#120810')
                ln((x-24*f,y-60,x+4*f,y-52,x+30*f,y-38),9,'#120810')     # sobrancelha levantada no meio
                e(x+20*f,y+31,8,10,fill='#8fd8ff');e(x+18*f,y+28,3,3,fill='#ffffff')     # lagrima
            for m in range(5):x=bx-24+m*12;ln((x,by-88+abs(m-2)*3,x,by-62+abs(m-2)*3),3.5,'#5a78c8')     # testa azulada
            t=lambda a:(bx-21+a*42,by-12+3*np.sin(a*4*np.pi));u=lambda a:(bx-17+a*34,by+9+3*np.sin(a*4*np.pi+2));V=[t(a) for a in np.linspace(0,1,25)]+[u(a) for a in np.linspace(1,0,25)]
            g.polygon([v*K/px for q in V for v in q],fill='#4a1020');ln([v for q in V+V[:2] for v in q],4,'#120810');ln([v for a in np.linspace(.12,.88,20) for v in(t(a)[0],t(a)[1]+6)],5,'#ffffff')     # boca a tremer, dentes a mostra
            L=L.resize((1080//px,1920//px),1)
            if px>1:L=L.resize((1080,1920),0)
            X0,X1=(-290,TX['kenia']) if px>1 else (400,TX['lumi']);L=L.transform((1080,1920),Image.AFFINE,(1/Z,0,X0-X1/Z,0,1/Z,1130-1080/Z),Image.NEAREST if px>1 else Image.BICUBIC);P.paste(L,(0,0),L)
        for x,y,k in((80,1300,1.4),(45,1400,.9),(1000,1265,1.4),(1040,1370,.9)):d.polygon([(x,y-30*k),(x+15*k,y+4*k),(x-15*k,y+4*k)],fill='#9fdcff');d.ellipse((x-16*k,y-10*k,x+16*k,y+22*k),fill='#9fdcff');d.ellipse((x-8*k,y,x-2*k,y+10*k),fill='#ffffff')
    for t,y,c in((t1,880,'#ffffff'),(t2,1042,'#ffd838')):
        k=165
        while d.textlength(t,f:=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Black.otf',k))>950:k-=2
        for o,w,q in((12,26,'#0a0618'),(0,24,c)):d.text((540,y+o),t,font=f,fill=q,anchor='mm',stroke_width=w,stroke_fill='#0a0618')
    P.save(f'{ep}/capa.jpg',quality=93)
if __name__=='__main__':
    for e in sys.argv[1:]:capa(e)
