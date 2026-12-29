"""python banco.py episodio cena : cena 3D (fundo preto em u=0 e branco em u=1) recortada para episodio/banco.png, o assento das meninas."""
import sys,cv2,numpy as np
from capa import cena3d
ep,c=sys.argv[1:3];p,b=(cena3d(ep,int(c),v,900,1.0,0) for v in(0,1));a=1-((b-p)/(b[0,0]-p[0,0])).mean(2,keepdims=True).clip(0,1);p=p-p[0,0]*(1-a)
y,x=np.where(a[...,0]>.5);cv2.imwrite(f'{ep}/banco.png',np.dstack([p,a*255])[y.min()-8:y.max()+9,max(0,x.min()-2):x.max()+3].clip(0,255).astype(np.uint8));print(y.min(),y.max(),x.min(),x.max())
