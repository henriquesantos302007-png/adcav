# recorta poses do narrador e alinha boca/olhos
import numpy as np
from PIL import Image
from comp import matte
L=lambda n:np.asarray(Image.open(f'src/{n:04d}.jpg').convert('RGB')).astype(int)
def patch(dst,dp,src,sp,box,srch=14):
    # desloca src ate casar com dst na cara; ignora a boca ao comparar
    x,y=dp;R=60;best=None
    ref=dst[y-R:y-14,x-R:x+R]
    for dy in range(-srch,srch+1):
        for dx in range(-srch,srch+1):
            c=src[sp[1]+dy-R:sp[1]+dy-14,sp[0]+dx-R:sp[0]+dx+R];e=abs(c-ref).mean()
            if best is None or e<best[0]:best=(e,dx,dy)
    e,dx,dy=best;o=dst.copy();x0,y0,x1,y1=box
    a=np.zeros((y1-y0,x1-x0));a[3:-3,3:-3]=1
    from scipy.ndimage import gaussian_filter as g
    a=g(a,1.5)[...,None]
    o[y+y0:y+y1,x+x0:x+x1]=(o[y+y0:y+y1,x+x0:x+x1]*(1-a)+src[sp[1]+dy+y0:sp[1]+dy+y1,sp[0]+dx+x0:sp[0]+dx+x1]*a)
    print(best);return o
f60,f64=L(60),L(64);M=(-20,-14,20,16)
poses={'n':(64,(540,1188)),'s':(140,(383,1198)),'b':(340,(620,1194)),'c':(390,(567,1222))}
if __name__=='__main__':
    sh=Image.new('RGB',(2000,1000))
    for i,(k,(n,p)) in enumerate(poses.items()):
        a=L(n);m=matte(np.asarray(Image.open(f'src/{n:04d}.jpg').convert('RGB')));print(k,m.mean())
        o=patch(a,p,f60,(535,1192),M);c=patch(a,p,f64,(540,1188),M) if k=='c' else a
        if k=='c':o=a
        for j,im in enumerate((c,o)):
            im=np.dstack([im,m*255]).astype(np.uint8);Image.fromarray(im).save(f'nx/{k}{j}.png')
            q=Image.fromarray(im[...,:3]).crop((p[0]-150,p[1]-150,p[0]+150,p[1]+100)).resize((480,400));sh.paste(q,(i*490,j*410))
    sh.save('t.png')
