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
 **{'elisa-short':('fundo.jpg',0,0,0,0,'A PORTA','NÃO FECHAVA',A,C)})     # quadro real do elevador, vazio
def capa(ep):
    cena,u,cy,zoom,dx,t1,t2,mk,ml=CAPAS[ep];tmp=f'{ep}/capa-fundo.jpg'
    foto=isinstance(cena,str)
    if foto:im=cv2.imread(f'{ep}/{cena}').astype(np.float32)
    else:subprocess.run(['node','capa.js',ep,*map(str,(cena,u,cy,zoom,dx)),tmp],check=True);im=cv2.imread(tmp).astype(np.float32);os.remove(tmp)
    assert im.shape[:2]==(1920,1080)
    medo=foto and not t1
    if not foto and im[:900].mean()<70:im=255*(im/255)**(.48 if ep=='navio' else .68)     # cenas de noite: clareia para se ver no telemovel
    im[1000:]*=np.linspace(1,.55,920)[:,None,None]
    z=dict(mw=.6,mouth=.2 if foto else .8,wide=1.4,blink=0,look=0,lean=0,hip=0,bounce=0,nod=0,hair=1,drag=0,glow=.9);s=.95
    if medo:z.update(mouth=1,mw=0,wide=2.2,glow=.5)
    for n,h,tx,tilt,cor in(('kenia',mk,-290,5 if medo else -5,(255,150,90)),('lumi',ml,400,-5 if medo else 5,(255,95,190))):
        r=Puppet(n).render(.5,{**z,'handL':h[0],'handR':h[1],'tilt':tilt}).astype(np.float32)
        r[...,:3]=255*(r[...,:3]/255)**(.72 if n=='lumi' else .85)*r[...,3:]/255
        r=cv2.warpAffine(r,np.float32([[s,0,tx],[0,s,1130]]),(1080,1920),flags=cv2.INTER_AREA);a=r[...,3:]/255
        for q,c in((cv2.GaussianBlur(a[...,0],(0,0),26)*.9,cor),(cv2.dilate(a[...,0],np.ones((13,13))),(255,255,255))):
            q=q[...,None];im=im*(1-q)+np.array(c,np.float32)*q
        im=im*(1-a)+r[...,:3]
    P=Image.fromarray(np.clip(im,0,255).astype(np.uint8)[...,::-1]);d=ImageDraw.Draw(P)
    if medo:     # boca aberta, sobrancelhas de susto e gotas de suor
        for x,y,w in((337,1413,15),(824,1414,16)):d.ellipse((x-w,y-13,x+w,y+17),fill='#3a1020',outline='#120810',width=4);d.ellipse((x-w*.5,y+3,x+w*.5,y+13),fill='#e0607a')
        for q in((272,1340,314,1322),(362,1324,402,1346),(738,1352,784,1328),(828,1318,876,1328)):d.line(q,fill='#120810',width=9)
        for x,y,k in((150,1330,1.2),(100,1420,.8),(985,1290,1.2),(1030,1390,.8)):d.polygon([(x,y-30*k),(x+15*k,y+4*k),(x-15*k,y+4*k)],fill='#9fdcff');d.ellipse((x-16*k,y-10*k,x+16*k,y+22*k),fill='#9fdcff');d.ellipse((x-8*k,y,x-2*k,y+10*k),fill='#ffffff')
    for t,y,c in((t1,880,'#ffffff'),(t2,1042,'#ffd838')):
        k=165
        while d.textlength(t,f:=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Black.otf',k))>950:k-=2
        for o,w,q in((12,26,'#0a0618'),(0,24,c)):d.text((540,y+o),t,font=f,fill=q,anchor='mm',stroke_width=w,stroke_fill='#0a0618')
    P.save(f'{ep}/capa.jpg',quality=93)
if __name__=='__main__':
    for e in sys.argv[1:]:capa(e)
