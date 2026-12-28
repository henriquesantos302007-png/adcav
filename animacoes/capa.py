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
 freddy=(0,3,330,1.25,0,'O FREDDY','É REAL?!',A,C),
 **{'elisa-short':('fundo.jpg',0,0,0,0,'A PORTA','NÃO FECHAVA',A,C)})     # quadro real do elevador, vazio
def capa(ep):
    cena,u,cy,zoom,dx,t1,t2,mk,ml=CAPAS[ep];tmp=f'{ep}/capa-fundo.jpg'
    foto=isinstance(cena,str)
    if foto:im=cv2.imread(f'{ep}/{cena}').astype(np.float32)
    else:subprocess.run(['node','capa.js',ep,*map(str,(cena,u,cy,zoom,dx)),tmp],check=True);im=cv2.imread(tmp).astype(np.float32);os.remove(tmp)
    assert im.shape[:2]==(1920,1080)
    if im[:900].mean()<70:im=255*(im/255)**(.48 if ep=='navio' else .68)     # cenas de noite: clareia para se ver no telemovel
    im[1000:]*=np.linspace(1,.55,920)[:,None,None]
    z=dict(mw=.6,mouth=.2 if foto else .8,wide=1.4,blink=0,look=0,lean=0,hip=0,bounce=0,nod=0,hair=1,drag=0,glow=.9);s=.95
    for n,h,tx,tilt,cor in(('kenia',mk,-290,-5,(255,150,90)),('lumi',ml,400,5,(255,95,190))):
        r=Puppet(n).render(.5,{**z,'handL':h[0],'handR':h[1],'tilt':tilt}).astype(np.float32)
        r[...,:3]=255*(r[...,:3]/255)**(.72 if n=='lumi' else .85)*r[...,3:]/255
        r=cv2.warpAffine(r,np.float32([[s,0,tx],[0,s,1130]]),(1080,1920),flags=cv2.INTER_AREA);a=r[...,3:]/255
        for q,c in((cv2.GaussianBlur(a[...,0],(0,0),26)*.9,cor),(cv2.dilate(a[...,0],np.ones((13,13))),(255,255,255))):
            q=q[...,None];im=im*(1-q)+np.array(c,np.float32)*q
        im=im*(1-a)+r[...,:3]
    P=Image.fromarray(np.clip(im,0,255).astype(np.uint8)[...,::-1]);d=ImageDraw.Draw(P)
    for t,y,c in((t1,880,'#ffffff'),(t2,1042,'#ffd838')):
        k=165
        while d.textlength(t,f:=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Black.otf',k))>950:k-=2
        for o,w,q in((12,26,'#0a0618'),(0,24,c)):d.text((540,y+o),t,font=f,fill=q,anchor='mm',stroke_width=w,stroke_fill='#0a0618')
    P.save(f'{ep}/capa.jpg',quality=93)
if __name__=='__main__':
    for e in sys.argv[1:]:capa(e)
