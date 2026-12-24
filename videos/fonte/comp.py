import sys,numpy as np
from PIL import Image,ImageDraw,ImageFont
from scipy import ndimage as N
W,H=1080,1920
def matte(a,it=2):
    r,g,b=[a[...,i].astype(int) for i in range(3)]
    line=(r-g>75)&(r>115)
    line[:905]&=False; line=N.binary_closing(np.pad(line,8,mode='edge'),iterations=it)[8:-8,8:-8]
    free=~line; lab,_=N.label(free)
    ids=np.unique(np.r_[lab[905:,0],lab[905:,-1],lab[904]]); out=np.isin(lab,ids[ids>0])
    m=~out; m[:905]=False
    lab,n=N.label(m)
    if not n: return m
    k=lab==1+np.argmax(N.sum(m,lab,range(1,n+1)))
    return matte(a,it+2) if k.mean()<.1 and it<8 else k
def quote(img,al):
    o=Image.new('RGBA',(W,H),(0,0,0,0));d=ImageDraw.Draw(o)
    def f(s):
        t=ImageFont.truetype('Noto.ttf',s);t.set_variation_by_axes([100,700] if t.get_variation_axes()[0]['name'] in(b'Width','Width') else [700,100]);return t
    w=(255,255,255,255);red=(255,70,95,255);F=f(66)
    d.text((W/2,95),'\u201d',font=f(190),fill=red,anchor='mt',stroke_width=8,stroke_fill=(8,8,16,255))
    for i,(t,c) in enumerate((('Para de deixar a',w),('luz acesa',red),('pra quem s\u00f3 conhece',w),('o caminho da sa\u00edda.',w))):
        d.text((W/2,255+i*87),t,font=F,fill=c,anchor='mm',stroke_width=8,stroke_fill=(8,8,16,255))
    d.text((W/2,625),'@citando._frases_',font=f(36),fill=w,anchor='mm',stroke_width=5,stroke_fill=(8,8,16,255))
    o.putalpha(o.getchannel('A').point(lambda v:int(v*al)));img.paste(o,(0,0),o);return img
def go(n):
    t=(n-1)/30; k=min(n,1115)
    a=np.asarray(Image.open(f'src/{k:04d}.jpg').convert('RGB')); bg=np.asarray(Image.open(f'out/{n:04d}.jpg').convert('RGB')).astype(np.float32)
    m=matte(a); cov=m.mean(); f=m.astype(np.float32)
    # sombra no chao sob os pes
    ys,xs=np.where(m); yy,xx=np.mgrid[0:H,0:W]
    cy=min(ys.max()-14,H+30); sh=np.exp(-(((xx-np.median(xs[ys>ys.max()-120]))/210)**2+((yy-cy)/38)**2)*1.3)
    bg*=1-.55*sh[...,None]
    gl=np.maximum(N.gaussian_filter(f,9),N.gaussian_filter(f,22))*.75
    bg=bg*(1-gl[...,None])+np.float32([235,32,66])*gl[...,None]
    al=np.clip(N.gaussian_filter(N.binary_erosion(m).astype(np.float32),.8),0,1)[...,None]
    o=bg*(1-al)+a*al
    if n<1012:
        c=a[800:930].astype(int); r,g,b=c[...,0],c[...,1],c[...,2]
        T=((c.min(-1)>170)|((r>195)&(g<120)&(b<150)&(r-g>120)))&~N.binary_dilation(m[800:930],iterations=5)
        T[:24]=False; T=N.binary_opening(T)
        lab,k2=N.label(T)
        ta=np.clip(N.gaussian_filter(N.binary_dilation(T,N.generate_binary_structure(2,1),iterations=9).astype(np.float32),1),0,1)
        # nucleo original, contorno preto novo
        core=np.clip(N.gaussian_filter(N.binary_dilation(T,iterations=2).astype(np.float32),.7),0,1)[...,None]
        q=o[800:930]*(1-ta[...,None])+np.float32([8,8,14])*ta[...,None]
        o[800:930]=q*(1-core)+c*core
    im=Image.fromarray(np.clip(o,0,255).astype(np.uint8))
    if t>33.95: im=quote(im,min(1,(t-33.95)/.9))
    if t>37.2: im=Image.eval(im,lambda v:int(v*max(0,1-(t-37.2)/.36)))
    im.save(f'fin/{n:04d}.jpg',quality=95); return cov
if __name__=='__main__':
    from multiprocessing import Pool
    if sys.argv[1]=='list': L=list(map(int,sys.argv[2].split(',')))
    else: L=range(int(sys.argv[1]),int(sys.argv[2]))
    with Pool(4) as p: c=p.map(go,L)
    j=[(n,round(x,3)) for n,x in zip(L,c) if not .1<x<.32]; print('cov',min(c),max(c),'suspeitos',j[:20])
