"""Depois do 3D: poe o video verdadeiro do elevador (sem mexer na imagem nem na velocidade) e as etiquetas VIDEO REAL / ILUSTRACAO."""
import json,cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
c=cv2.VideoCapture('../elisa/elev.webm');V=[]
while 1:
    ok,f=c.read()
    if not ok:break
    V.append(f)
fps=c.get(5) or 15;fps=len(V)/149.6;m=np.max(V[::40],0).max(2);y=np.flatnonzero(m.mean(1)>25);x=np.flatnonzero(m.mean(0)>25);Y0,Y1,X0,X1=y[0],y[-1]+1,x[0],x[-1]+1
FT=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf',21)
def etiqueta(p,t,cor):
    d=ImageDraw.Draw(p,'RGBA');w=d.textlength(t,FT);d.rounded_rectangle((62,92,86+w,128),8,(0,0,0,175),cor,2);d.text((74,98),t,font=FT,fill=cor)
for i,s,u in json.load(open('frames.json'))['f']:
    n=f'bg/{i}.jpg'
    if s=='real':
        f=V[min(len(V)-1,int(u*fps))][Y0:Y1,X0:X1];h=int(720*f.shape[0]/f.shape[1]);k=np.zeros((1280,720,3),np.uint8)
        k[:]=cv2.GaussianBlur(cv2.resize(f,(720,1280)),(0,0),40)//4;k[70:70+h]=cv2.resize(f,(720,h),interpolation=cv2.INTER_CUBIC);p=Image.fromarray(k[...,::-1])
    else:p=Image.open(n)
    etiqueta(p,'VÍDEO REAL' if s=='real' else 'ILUSTRAÇÃO',(255,210,90) if s=='real' else (225,225,235));p.save(n,quality=93)
print('real',(X0,X1,Y0,Y1),len(V),round(fps,2))
