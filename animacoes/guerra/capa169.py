"""Capa 16:9 sem palavras: relogio gigante as 10h59, silhueta do soldado a correr, Kenia tapa a boca e Lumi poe a mao na testa."""
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
from puppet import Puppet
W,H=1920,1080;K=2
y,x=np.mgrid[:H,:W].astype(np.float32);r=np.hypot(x-960,y-450)
t=np.clip(r/1150,0,1)[...,None];im=np.float32([70,190,255])*(1-t)**1.5+np.float32([26,30,190])*(t*(1-t)*2.4)+np.float32([18,6,46])*t**1.4
rng=np.random.default_rng(4);fum=sum(cv2.resize(rng.random((h,h*2)).astype(np.float32),(W,H),interpolation=2)/2**i for i,h in enumerate((4,9,20,44)))/1.9
im*=(.62+.62*fum)[...,None]
R=Image.new('RGBA',(W*K,H*K));d=ImageDraw.Draw(R);C=(960*K,440*K);e=lambda q,**o:d.ellipse([C[0]-q*K,C[1]-q*K,C[0]+q*K,C[1]+q*K],**o)
e(432,fill=(58,30,14));e(420,fill=(232,170,60));e(396,fill=(120,72,20));e(384,fill=(255,247,222))
f=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Black.otf',92*K)
for i in range(60):
    a=np.radians(i*6);c,s=np.sin(a),-np.cos(a);q=350 if i%5 else 338;d.line([C[0]+c*q*K,C[1]+s*q*K,C[0]+c*372*K,C[1]+s*372*K],fill=(40,20,20),width=(5 if i%5 else 13)*K)
    if i%5==0:d.text((C[0]+c*284*K,C[1]+s*284*K),str(i//5 or 12),font=f,fill=(40,20,20),anchor='mm')
def pont(g,l,w,cor):
    a=np.radians(g);c,s=np.sin(a),-np.cos(a);p,q=-s,c;d.polygon([(C[0]+(c*u+p*v)*K,C[1]+(s*u+q*v)*K) for u,v in((-50,-w),(l*.8,-w*.8),(l,0),(l*.8,w*.8),(-50,w))],fill=cor)
pont(329.5,215,17,(30,14,16));pont(354,335,13,(215,20,30));e(28,fill=(215,20,30))
R=np.asarray(R.resize((W,H),1)).astype(np.float32);a=R[...,3:]/255;im+=cv2.GaussianBlur(a[...,0],(0,0),70)[...,None]*np.float32([40,120,200])*.8;im=im*(1-a)+R[...,2::-1]*a
# soldado a correr (desenhado): capacete largo, mochila e espingarda; pequeno e em baixo para nao tapar os ponteiros
S=np.zeros((H,W),np.float32);q4=Image.new('L',(500*4,460*4));g=ImageDraw.Draw(q4)
def lin(P,w):
    P=[(a*4,b*4) for a,b in P];g.line(P,fill=255,width=int(w*4),joint='curve');[g.ellipse([a-w*2,b-w*2,a+w*2,b+w*2],fill=255) for a,b in P]
pl=lambda P:g.polygon([(a*4,b*4) for a,b in P],fill=255)
lin([(262,112),(232,215)],74);lin([(268,104),(262,120)],70);pl([(196,82),(238,76),(224,190),(168,176)]);lin([(178,92),(208,84)],24)      # tronco e mochila
lin([(238,222),(312,262)],50);lin([(312,262),(300,352)],36);lin([(298,352),(336,362)],26)      # perna da frente
lin([(228,226),(188,302)],50);lin([(188,302),(98,318)],34);lin([(98,316),(84,352)],26)      # perna de tras
pl([(196,196),(268,206),(300,262),(170,268)])      # casaco
g.ellipse([262*4,34*4,316*4,98*4],fill=255);lin([(272,92),(272,110)],30);g.pieslice([248*4,14*4,326*4,92*4],186,366,fill=255);lin([(240,60),(336,66)],9)      # cabeca e capacete
lin([(258,118),(286,178)],32);lin([(286,178),(340,160)],26);lin([(272,112),(330,150)],28)      # bracos
lin([(196,206),(300,172)],15);lin([(300,172),(398,140)],9);lin([(398,138),(452,121)],4)      # espingarda e baioneta
m=np.asarray(q4.resize((500,460),1)).astype(np.float32)/255;k=1.02;m=cv2.resize(m,None,fx=k,fy=k);yy,xx=528,720;S[yy:yy+m.shape[0],xx:xx+m.shape[1]]=m
chao=870+26*np.sin(x[0]/170)+14*np.sin(x[0]/61+1);S=np.maximum(S,np.clip(y-chao,0,1));d2=Image.new('L',(W,H));dd=ImageDraw.Draw(d2)
for px in(600,700,1270,1350):dd.line([px,780,px+rng.integers(-14,14),920],fill=255,width=13)
for b in range(3):dd.line([(q,800+b*34+16*np.sin(q/33+b*2)) for q in range(420,1500,6)],fill=255,width=4)
S=np.maximum(S,np.asarray(d2)/255);im=im*(1-S[...,None])+np.float32([22,8,20])*S[...,None]
Z=dict(mw=.3,mouth=.9,wide=2.,blink=0,look=0,lean=0,hip=0,bounce=0,nod=0,hair=1,drag=0,glow=.4)
for n,hd,e_,X,Y,til,look,cor in(('kenia',((625,318),(690,322)),1.14,320,510,-6,3,(255,150,90)),('lumi',((262,815),(560,215)),1.1,1610,520,6,-3,(255,95,190))):
    r=Puppet(n).render(.5,{**Z,'handL':hd[0],'handR':hd[1],'tilt':til,'look':look}).astype(np.float32);r[...,:3]=255*(r[...,:3]/255)**(.68 if n=='lumi' else .8)*r[...,3:]/255
    cx,cy=dict(kenia=(656,292),lumi=(450,297))[n];r=cv2.warpAffine(r,np.float32([[e_,0,X-cx*e_],[0,e_,Y-cy*e_]]),(W,H),flags=cv2.INTER_AREA);a=r[...,3:]/255
    for q,co in((cv2.GaussianBlur(a[...,0],(0,0),26)*.9,cor),(cv2.dilate(a[...,0],np.ones((13,13))),(255,255,255))):q=q[...,None];im=im*(1-q)+np.float32(co)*q
    im=im*(1-a)+r[...,:3]
o=cv2.resize(np.clip(im,0,255).astype(np.uint8),(1280,720),interpolation=cv2.INTER_AREA);cv2.imwrite(sys.argv[1],o,[1,93])
