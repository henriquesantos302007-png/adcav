"""Rig 2D: anima src.png + mask.png. Uso: rig.py idle|talk [quadro,...]  (sem quadros = renderiza os videos)"""
import cv2,numpy as np,subprocess,sys
from math import sin,cos,pi
P,W=110,1254; H=W+P; FPS,N=30,240            # 8 s; todo movimento usa ciclos inteiros -> loop perfeito
YY,XX=np.mgrid[0:H,0:W].astype('f4')
def ss(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def smooth(p,x): return cv2.GaussianBlur(np.interp(x,*zip(*p)).astype('f4')[None],(0,0),3)[0]

src=cv2.imread('src.png'); m=cv2.imread('mask.png',0)
for poly in ([(1080,1254),(1112,1180),(1155,1072),(1205,1140),(1235,1200),(1254,1235),(1254,1254)],
             [(0,1075),(50,1000),(220,1000),(220,1254),(0,1254)]):
    cv2.fillPoly(m,[np.array(poly)],255)     # mangas que a segmentacao perdeu
moon=np.zeros((W,W),'u1'); moon[35:85,345:405]=src[35:85,345:405,2]>95       # resto da lua preso entre duas mechas
m=(m*(1-cv2.GaussianBlur(cv2.dilate(moon,np.ones((5,5))).astype('f4'),(0,0),1))).astype('u1')

def build_bg():
    big=cv2.dilate(m,np.ones((15,15)))
    s=cv2.resize(src,(627,627),interpolation=cv2.INTER_AREA); mk=(cv2.resize(big,(627,627))>8).astype('u1')*255
    s=cv2.resize(cv2.inpaint(s,mk,6,cv2.INPAINT_TELEA),(W,W),interpolation=cv2.INTER_CUBIC)
    a=cv2.GaussianBlur(big,(0,0),4)[...,None]/255.
    b=(s*a+src*(1-a)).astype('f4'); row=cv2.GaussianBlur(b[2:3],(0,0),130)       # ceu extra: cor da 1a linha
    k=np.linspace(0,1,40)[:,None,None]; b[:40]=b[:40]*k+row*(1-k)
    return np.vstack([np.repeat(row,P,0),b]).astype('f4')

def build_char():
    a=np.clip((m/255.-.25)/.6,0,1).astype('f4')
    # cor dos pixels de borda = pixel opaco mais proximo (tira o halo do ceu)
    solid=(a>.6).astype('u1'); _,lab=cv2.distanceTransformWithLabels(1-solid,cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL)
    ys,xs=np.where(solid); lut=np.zeros((lab.max()+1,2),int); lut[lab[ys,xs]]=np.c_[ys,xs]
    n=lut[lab]; near=src[n[...,0],n[...,1]].astype('f4')
    rgb=np.where(solid[...,None]>0,src,cv2.GaussianBlur(near,(0,0),1.6))
    # topo do cabelo que a imagem original cortava
    # textura = o proprio cabelo espelhado (emenda continua), recortada numa silhueta de mechas
    k=4; q=[(474,4),(468,-22),(434,-38),(480,-42),(514,-36),(506,-58),(474,-74),(548,-78),(592,-60),(602,-72),(586,-87),(664,-88),
            (716,-62),(748,-64),(786,-84),(778,-58),(794,-42),(832,-42),(884,-60),(862,-30),(852,4)]
    t=np.linspace(0,1,30)[:,None]; q=np.array(q,float)
    path=np.vstack([(1-t)**2*q[n]+2*t*(1-t)*q[n+1]+t*t*q[n+2] for n in range(0,len(q)-2,2)])
    pts=((np.vstack([path,[(852,40),(474,40)]])+[0,P])*k).astype(int)
    sil=np.zeros(((P+40)*k,W*k),'u1'); ink=sil.copy()
    cv2.fillPoly(sil,[pts],255); cv2.polylines(ink,[pts[:-2]],False,255,5*k,cv2.LINE_AA)
    sil,ink=(cv2.resize(z,(W,P+40),interpolation=cv2.INTER_AREA).astype('f4')[...,None]/255 for z in (sil,ink))
    tex=np.vstack([src[P-1::-1],src[:40]]).astype('f4')
    top=np.dstack([(tex*(1-ink)+np.array([5,2,2])*ink)*sil,sil])
    out=np.zeros((H,W,4),'f4'); out[:P+40]=top
    o=np.dstack([rgb*a[...,None],a]); out[P:]=o+out[P:]*(1-a[...,None])
    return out

BG=build_bg(); CH=build_char(); X=np.arange(W)
EYES=[dict(x0=596,x1=702,lash=[(596,270),(615,266),(637,267),(660,272),(683,283),(702,298)],
           d=[(596,0),(600,6),(612,25),(630,29),(657,26),(681,21),(693,8),(702,0)]),
      dict(x0=766,x1=856,lash=[(766,327),(772,325),(782,317),(800,316),(823,321),(843,330),(856,340)],
           d=[(766,0),(773,13),(778,17),(786,22),(800,26),(815,28),(832,27),(842,17),(856,0)])]
def eyes(im,c):
    if c<=0: return
    for e in EYES:
        sl=np.s_[P+240:P+380,e['x0']:e['x1']]; x=X[sl[1]]
        L=np.interp(x,*zip(*e['lash']))-2; d=smooth(e['d'],X)[sl[1]]*c
        y=YY[sl]-P; r=im[sl]; xx=XX[sl]-e['x0']
        moved=cv2.remap(r,xx,(y-d-240).astype('f4'),1)
        skin=np.array([100,117,160,1.]); skin[:3]*=.97                  # palpebra
        fill=np.clip(y-L+.5,0,1)*np.clip(L+d-y+.5,0,1)
        lid=np.clip(y-L-d+.5,0,1)*np.clip(L+d+11.5-y+.5,0,1)             # faixa dos cilios desce rigida
        fill,lid=fill[...,None],lid[...,None]
        im[sl]=(r*(1-fill)+skin*fill)*(1-lid)+moved*lid
def mouth(im,o,w):
    """o=abertura 0..1, w=largura 0..1"""
    if o<=.02: return
    sl=np.s_[P+400:P+580,600:830]; r=im[sl].copy(); y=YY[sl]-P; x=XX[sl]
    c,hw=712,37+8*w; u=np.clip((x-c)/hw,-1,1)
    line=np.interp(x[0],[667,690,720,735,747,757],[437,435,434,438,442,452])+1.5
    g=o*27*np.sqrt(np.clip(1-u*u,0,1)); gs=cv2.GaussianBlur(g,(0,0),6)
    t=np.clip((y-line)/105,0,1); side=ss(600,640,x)*(1-ss(790,828,x))
    mv=cv2.remap(r,x-600,(y-400-(gs*.8+3*o*side)*(1-t)**1.5*(y>line)).astype('f4'),1)
    im[sl]=mv
    dn=np.clip(y-line+.5,0,1); inside=dn*np.clip(line+g-y+.5,0,1)
    outl=dn*np.clip(line+g+2.6-y+.5,0,1)*(np.abs(u)<1)
    def put(a,col): im[sl]=im[sl]*(1-a[...,None])+np.array([*col,1.])*a[...,None]
    put(outl,(18,14,22)); put(inside,(38,26,66))
    put(inside*np.clip(1.5-((x-c-2)/(hw*.62))**2-((y-line-g-1)/(4+7*o))**2,0,1).clip(0,1)*(g>7),(88,82,168))   # lingua
    put(inside*np.clip(line+min(6,o*9)-y+.5,0,1)*(np.abs(u)<.82),(226,226,232))                             # dentes

hy=YY-P
HEAD=1-ss(455,690,hy+.10*np.abs(XX-640))
r=np.hypot((XX-650)/1.05,hy-270); HAIR=ss(170,390,r)*(1-ss(430,560,hy))
BANG=np.exp(-((XX-700)/190)**2-((hy-215)/60)**2)
FACE=np.exp(-((XX-690)/150)**2-((hy-380)/130)**2)
BREATH=1-ss(560,1250,hy)
def string(x0,x1,y0,y1): 
    cx=x0+(x1-x0)*(hy-y0)/(y1-y0); return np.exp(-((XX-cx)/30)**4)*np.clip((hy-y0)/(y1-y0),0,1.1)**1.4
S1,S2=string(608,638,745,1155),string(838,866,805,1254)

def warp(ch,t,talk):
    s=lambda k,ph=0: sin(2*pi*(k*t+ph))
    br=.5-.5*cos(2*pi*2*t)
    ang=np.radians(1.1*s(1)+(.7*s(3,.2)+.45*s(5,.6) if talk else .25*s(2,.3)))
    nod=(2.6*s(4,.1)+1.6*s(7,.4)) if talk else 1.2*s(2,.35)
    px,py=610,600
    dx=HEAD*(-(hy-py)*ang)+HEAD*3*s(1,.05); dy=HEAD*((XX-px)*ang+nod)-7*br*BREATH
    dx+=BREATH*(XX-627)*.006*br
    dx+=FACE*4*s(1,.08); dy+=FACE*(1.5*s(2,.1))                      # rosto desliza sobre o cabelo: volume 2.5D
    ph=XX/210+hy/150
    dx+=HAIR*(6*np.sin(2*pi*3*t-ph)+3*np.sin(2*pi*5*t-1.7*ph)); dy+=HAIR*3.5*np.sin(2*pi*4*t-1.3*ph)
    dx+=BANG*2.6*np.sin(2*pi*3*t-ph*.8)
    dx+=S1*13*s(2,-.12)+S2*12*s(2,-.2)
    return cv2.remap(ch,XX-dx.astype('f4'),YY-dy.astype('f4'),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).clip(0,255)

rng=np.random.default_rng(4); PT=rng.random((46,6))
GLOW=np.exp(-(np.hypot(XX-328,hy-243)/290)**2)[...,None]*np.array([70,42,22],'f4')
SKY=ss(230,330,np.hypot(XX-328,hy-243))*(1-ss(900,1010,XX))*(1-ss(380,470,hy))
def scene(t):
    d=(SKY*9*sin(2*pi*t)).astype('f4')                                # nuvens derivam
    b=cv2.remap(BG,XX-d,YY,1,borderMode=cv2.BORDER_REFLECT)
    return b+GLOW*(.35+.35*sin(2*pi*2*t))
def sparks(im,t):
    lay=np.zeros((H,W),'f4')
    for x,y,sz,v,ph,b in PT:
        yy=((y-(1+int(v*2))*t)%1)*(H+60)-30; xx=x*W+22*sin(2*pi*(2*t+ph))
        cv2.circle(lay,(int(xx*16),int(yy*16)),int((1.5+3*sz)*16),(.35+.65*b)*(.7+.3*sin(2*pi*(4*t+ph))),-1,cv2.LINE_AA,4)
    lay=cv2.GaussianBlur(lay,(0,0),1)+1.6*cv2.GaussianBlur(lay,(0,0),9); return im+lay[...,None]*np.array([255,165,70.])*.75

def bump(f,c,up,hold,dn):
    x=f-c; return float(ss(0,up,x)*(1-ss(up+hold,up+hold+dn,x))) if x>=0 else 0.
BL={'idle':(38,118,130,205),'talk':(22,95,160,214)}
# silabas: (inicio, duracao, abertura, largura) em quadros; pausas entre frases
r2=np.random.default_rng(11); SY=[]
for a,b in ((6,72),(84,150),(162,228)):
    f=a
    while f<b-4:
        n=int(r2.integers(4,8)); SY.append((f,n,r2.uniform(.4,1),r2.uniform(0,1))); f+=n
def frame(f,mode):
    t=f/N; ch=CH.copy()
    eyes(ch,max(bump(f,c,3,1,5) for c in BL[mode]))
    if mode=='talk':
        o=0;w=.5
        for a,n,op,wd in SY:
            if a<=f<=a+n+1: 
                v=op*sin(pi*(f-a)/(n+1))
                if v>o:o,w=v,wd
        mouth(ch,o,w)
    return warp(ch,t,mode=='talk')
def comp(ch,b): return b*(1-ch[...,3:].clip(0,1))+ch[...,:3]

def enc(name,w,h,args,pix='bgr24'):
    return subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt',pix,'-s',f'{w}x{h}','-r',str(FPS),'-i','-',*args,name],stdin=subprocess.PIPE)
X264=['-c:v','libx264','-crf','15','-preset','veryfast','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-movflags','+faststart']
if __name__=='__main__':
    mode=sys.argv[1]; u8=lambda a:a.clip(0,255).astype('u1')
    if len(sys.argv)>2:
        for f in map(int,sys.argv[2].split(',')):
            c=frame(f,mode); cv2.imwrite(f'f_{mode}_{f}.png',u8(comp(c,sparks(scene(f/N),f/N))))
            cv2.imwrite(f'g_{mode}_{f}.png',u8(comp(c,np.array([0,255,0.]))))
        sys.exit()
    n={'idle':'parado','talk':'falando'}[mode]; cw=768; x0=272
    V='scale=out_color_matrix=bt709'
    out=[enc(f'{n}_vertical.mp4',cw,H,['-vf','scale=1080:1920:flags=lanczos:out_color_matrix=bt709,setsar=1',*X264]),
         enc(f'{n}_quadrado.mp4',W,W,['-vf','scale=1080:1080:flags=lanczos:out_color_matrix=bt709',*X264]),
         enc(f'{n}_fundo_verde.mp4',W,H,['-vf',V,*X264]),
         enc(f'{n}_transparente.webm',W,H,['-c:v','libvpx-vp9','-pix_fmt','yuva420p','-crf','24','-b:v','0','-row-mt','1','-cpu-used','8','-auto-alt-ref','0'],'bgra')]
    for f in range(N):
        c=frame(f,mode); im=u8(comp(c,sparks(scene(f/N),f/N)))
        a=c[...,3:].clip(0,1); st=np.dstack([c[...,:3]/np.maximum(a,1e-3),a*255])
        for p,d in zip(out,(im[:,x0:x0+cw],im[6:6+W],u8(comp(c,np.array([0,255,0.]))),u8(st))): p.stdin.write(np.ascontiguousarray(d).tobytes())
    for p in out: p.stdin.close(); assert p.wait()==0
