"""Boneco chibi animado (1080x1920, 30 fps).
  chibi.py loop <parado|falando|mostrar|explicar|peito>   -> <nome>_fundo_verde.mp4 e <nome>_transparente.webm (loop de 5 s)
  chibi.py voz <audio> [segundos]                         -> boca segue o audio, poses trocam nas pausas (+ versao com cenario)
"""
import cv2,numpy as np,subprocess,sys,os
from math import sin,cos,pi
HERE=os.path.dirname(os.path.abspath(__file__)); FPS=30; VW,VH=1080,1920
cv2.setNumThreads(1)
W,H,OX=800,1152,152                       # tela do boneco; OX = margem esquerda
OFF=[0,512,1025,1537]; POSE=dict(parado=0,falando=0,mostrar=1,explicar=2,peito=3)
YY,XX=np.mgrid[0:H,0:W].astype('f4'); BX=XX-OX
def ss(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)

def load():
    im=cv2.imread(f'{HERE}/poses.png',-1).astype('f4')
    n,lab,st,_=cv2.connectedComponentsWithStats((im[...,3]>40).astype('u1'))
    ids=sorted((i for i in range(1,n) if st[i][4]>50000),key=lambda i:st[i][0]); assert len(ids)==4
    out=[]
    for o,i in zip(OFF,ids):
        a=np.clip((im[...,3]/255-.12)/.8,0,1)*cv2.dilate((lab==i).astype('u1'),np.ones((5,5)))
        f=np.dstack([im[...,:3]*a[...,None],a])
        out.append(cv2.warpAffine(f,np.float32([[1,0,OX-o],[0,1,0]]),(W,H)))
    return out
CH=load(); X=np.arange(W)-OX
EYES=[(136,222,[(140,0),(150,1),(160,13),(172,20),(180,23),(205,21),(213,10),(218,0)]),
      (276,362,[(279,0),(283,8),(288,16),(296,21),(310,23),(320,22),(335,15),(345,5),(352,0)])]
SKIN=np.array([106,135,176,1.],'f4')
def eyes(im,c):
    if c<=0: return
    for x0,x1,pts in EYES:
        sl=np.s_[330:390,x0+OX:x1+OX]; r=im[sl].copy(); y=YY[sl]
        d=cv2.GaussianBlur(np.interp(X,*zip(*pts)).astype('f4')[None],(0,0),2)[0][x0+OX:x1+OX]*c; top=342.
        mv=cv2.remap(r,XX[sl]-x0-OX,(y-d-330).astype('f4'),1)
        fill=(np.clip(y-top+.5,0,1)*np.clip(top+d-y+.5,0,1))[...,None]
        lid=(np.clip(y-top-d+.5,0,1)*np.clip(top+d+12.5-y+.5,0,1)*(d>.3))[...,None]
        rest=(np.clip(y-top-d-10,0,1)*(1-ss(380,384,y))*ss(3,7,d))[...,None]*float(ss(.7,1,c))   # cobre o resto do olho quando fecha
        r=r*(1-rest)+SKIN*rest
        im[sl]=(r*(1-fill)+SKIN*fill)*(1-lid)+mv*lid
def mouth(im,o,w):
    if o<.08: return
    sl=np.s_[396:440,220+OX:278+OX]; x,y=BX[sl]-248.5,YY[sl]
    def put(a,c): im[sl]=im[sl]*(1-a[...,None])+np.array([*c,1.],'f4')*a[...,None]
    put(np.clip(1.6-np.hypot(x/9,(y-414)/5)**4,0,1),SKIN[:3])
    rx,ry=5+4.5*w,1.5+8.5*o; cy=412+ry*.75
    def ell(rx,ry,cy): return np.clip((1-np.hypot(x/rx,(y-cy)/ry))*min(rx,ry)+.5,0,1)
    m=ell(rx,ry,cy); put(ell(rx+1.7,ry+1.7,cy),(22,20,34)); put(m,(40,28,96)); put(m*ell(rx*.8,ry*.55,cy+ry*.65),(96,90,190))

NECK=(248,446)
HEAD=1-ss(425,475,YY+.02*np.abs(BX-248)); r=np.hypot((BX-248)/1.05,YY-300)
HAIR=ss(130,235,r)*(1-ss(400,450,YY)); AHOGE=ss(120,45,YY)*np.exp(-((BX-255)/60)**4)
FACE=np.exp(-((BX-248)/95)**4-((YY-370)/65)**4)
def cord(cx): return np.exp(-((BX-cx)/17)**4)*np.clip((YY-492)/140,0,1.05)**1.4*(YY<665)
CORDS=cord(221)+cord(273)
ARML=ss(168,60,BX)*np.exp(-((YY-560)/105)**4); ARMR=ss(328,436,BX)*np.exp(-((YY-560)/105)**4)
CHEST=np.exp(-((BX-248)/170)**4)*np.exp(-((YY-590)/130)**2)

def pose(k,t,T,talk,blink,o,w,pop):
    """t em segundos, T=duracao do loop: toda onda usa ciclos inteiros em T. pop 0..1 = troca de pose"""
    s=lambda hz,ph=0: sin(2*pi*(round(hz*T)/T*t+ph))
    im=CH[k].copy(); eyes(im,blink); mouth(im,o,w)
    br=.5-.5*cos(2*pi*round(.4*T)/T*t)
    ang=np.radians(1.7*s(.2)+(1.3*s(.8,.2) if talk else 0)); nod=(2.2*s(1.2,.1)+3.0*o) if talk else 1.5*s(.4,.3)
    dx=HEAD*(-(YY-NECK[1])*ang); dy=HEAD*((BX-NECK[0])*ang+nod)-5*br*(1-ss(480,1000,YY))
    dx=dx+CHEST*(BX-248)*.018*br+FACE*2.5*s(.2,.07)
    ph=BX/110+YY/90
    dx=dx+HAIR*(3.4*np.sin(2*pi*round(.6*T)/T*t-ph)+1.4*np.sin(2*pi*round(1.2*T)/T*t-1.6*ph)); dy=dy+HAIR*2*np.sin(2*pi*round(.8*T)/T*t-ph)
    dx=dx+AHOGE*(7*s(.6,-.1)+16*pop); dx=dx+CORDS*(5*s(.4,-.15)+5*pop)
    if k in(1,2): dy=dy-ARML*(7*s(.6)+(5*o))
    if k==2: dy=dy-ARMR*(7*s(.6,.12)+(5*o))
    lean=.010*s(.2,-.1); dx=dx+(1085-YY)*lean                           # corpo balanca com os pes presos
    im=cv2.remap(im,XX-dx.astype('f4'),YY-dy.astype('f4'),cv2.INTER_CUBIC).clip(0,255)
    return im

SC=.9; FEET=1868
def place(im,sq,hop):
    """sq = esmaga/estica (volume constante); devolve quadro 1080x1920 premultiplicado"""
    sx,sy=SC*(1-sq*.6),SC*(1+sq)
    return cv2.warpAffine(im,np.float32([[sx,0,VW/2-(248+OX)*sx],[0,sy,FEET-hop-1085*sy]]),(VW,VH),flags=cv2.INTER_AREA if SC<.7 else cv2.INTER_LINEAR)
GLOW=np.array([255,150,40],'f4')
EL=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(11,11))
def over(top,bot): return top+bot*(1-top[...,3:])
def outline(c,halo):
    a=c[...,3].clip(0,1); e=cv2.GaussianBlur(cv2.dilate(a,EL),(0,0),.8)
    if halo:
        h=cv2.resize(cv2.GaussianBlur(cv2.resize(e,None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA),(0,0),5),(VW,VH))
        e=np.maximum(e,np.clip(h*.95,0,1))
    g=np.dstack([e[...,None]*GLOW,e]); return over(c,g)

def popcurve(f):                                                        # f = quadros desde a troca
    if f<-3 or f>9: return 0.,0.,0.
    keys=[(-3,0,0),(-1,-.045,0),(0,-.03,2),(2,.035,16),(4,.02,10),(6,-.02,0),(8,.006,0),(9,0,0)]
    fx=[k[0] for k in keys]; return float(np.interp(f,fx,[k[1] for k in keys])),float(np.interp(f,fx,[k[2] for k in keys])),float(np.interp(f,[-3,0,3,9],[0,1,-.6,0]))
def blinks(N,seed):
    r=np.random.default_rng(seed); out=[]; f=int(r.integers(22,45))
    while f<N-10: out.append(f); f+=int(r.integers(55,110))
    return out
def blink_at(f,B): return max([float(np.interp(f-b,[0,2,4,7],[0,1,1,0])) for b in B if 0<=f-b<=7] or [0.])

def enc(name,args,pix='bgr24',extra=()):
    return subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt',pix,'-s',f'{VW}x{VH}','-r',str(FPS),'-i','-',*extra,*args,name],stdin=subprocess.PIPE)
X264=['-vf','scale=out_color_matrix=bt709','-c:v','libx264','-crf','16','-preset','veryfast','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-movflags','+faststart']
VP9=['-c:v','libvpx-vp9','-pix_fmt','yuva420p','-crf','24','-b:v','0','-row-mt','1','-cpu-used','8','-deadline','realtime','-auto-alt-ref','0']
u8=lambda a:a.clip(0,255).astype('u1')
def green(c): g=outline(c,False); return u8(g[...,:3]+np.array([0,255,0],'f4')*(1-g[...,3:]))
def alpha(c): g=outline(c,True); a=g[...,3:]; return u8(np.dstack([g[...,:3]/np.maximum(a,1e-3),a*255]))

def scenery():
    rng=np.random.default_rng(3); y=np.arange(VH)[:,None,None]/1000.
    b=(np.array([58,16,8])*(1-y)+np.array([150,62,40])*y).clip(0,255)*np.ones((1,VW,1)); b=b.astype('f4')
    for _ in range(150): cv2.circle(b,(int(rng.integers(VW)),int(rng.integers(760))),int(rng.integers(1,3)),(255,235,220) if rng.random()>.4 else (190,150,130),-1,cv2.LINE_AA)
    g=np.zeros((VH,VW),'f4'); cv2.circle(g,(230,250),118,1,-1,cv2.LINE_AA); b+=cv2.GaussianBlur(g,(0,0),70)[...,None]*np.array([170,110,70])
    cv2.circle(b,(230,250),112,(250,236,226),-1,cv2.LINE_AA)
    for x,yy,q in((190,215,22),(262,280,30),(215,305,14),(275,205,13)): cv2.circle(b,(x,yy),q,(232,208,192),-1,cv2.LINE_AA)
    for col,lo,hi,step in(((112,44,26),430,640,130),((70,26,18),560,790,165)):
        x=-40
        while x<VW:
            w=int(step*rng.uniform(.7,1.15)); t=int(rng.integers(lo,hi)); cv2.rectangle(b,(x,t),(x+w,1000),col,-1)
            for wy in range(t+28,960,48):
                for wx in range(x+18,x+w-22,38):
                    if rng.random()<.2: cv2.rectangle(b,(wx,wy),(wx+15,wy+22),(130,205,255) if rng.random()<.75 else (255,190,120),-1)
            x+=w+int(rng.integers(4,22))
    fy=((np.arange(1000,VH)-1000)/920.)[:,None,None]; b[1000:]=np.array([92,38,28])*(1-fy)+np.array([140,66,46])*fy
    for i in range(-14,15): cv2.line(b,(540+i*46,1000),(540+i*260,VH),(112,50,36),3,cv2.LINE_AA)
    for i in range(1,12): cv2.line(b,(0,1000+int(7.2*i*i)),(VW,1000+int(7.2*i*i)),(112,50,36),3,cv2.LINE_AA)
    cv2.rectangle(b,(0,985),(VW,1003),(168,84,58),-1)
    sh=np.zeros((VH,VW),'f4'); cv2.ellipse(sh,(540,FEET-8),(230,34),0,0,360,.6,-1); return b*(1-cv2.GaussianBlur(sh,(0,0),16)[...,None])

def loop(name):
    N=150; T=N/FPS; k=POSE[name]; talk=name!='parado'; r=np.random.default_rng(k+7)
    SY=[]
    if talk:
        for a,b in((6,62),(76,140)):
            f=a
            while f<b: n=int(r.integers(4,8)); SY.append((f,n,r.uniform(.45,1),r.uniform(0,1))); f+=n
    B=blinks(N,k+3); outs=[enc(name+'_fundo_verde.mp4',X264),enc(name+'_transparente.webm',VP9,'bgra')]
    for f in range(N):
        o,w=max([(op*sin(pi*(f-a)/(n+1)),wd) for a,n,op,wd in SY if a<=f<=a+n+1] or [(0,.5)])
        c=place(pose(k,f/FPS,T,talk,blink_at(f,B),o,w,0),0,0)
        for p,d in zip(outs,(green(c),alpha(c))): p.stdin.write(d.tobytes())
    for p in outs: p.stdin.close(); assert p.wait()==0

def envelope(path,secs):
    cut=['-t',str(secs)] if secs else []
    raw=subprocess.run(['ffmpeg','-loglevel','error','-i',path,*cut,'-af','highpass=f=250,lowpass=f=3200','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True,check=True).stdout
    a=np.frombuffer(raw,'f4'); n=16000//FPS; N=len(a)*FPS//16000
    e=np.array([np.sqrt((a[int(i*16000/FPS):int(i*16000/FPS)+n]**2).mean()+1e-12) for i in range(N)])
    lo=np.percentile(e,8); hi=np.array([np.percentile(e[max(0,i-60):i+60],92) for i in range(N)]).clip(e.max()*.12)
    return ((e-lo)/(hi-lo+1e-9)).clip(0,1.2)
def timeline(e):
    """boca por quadro + troca de pose nas pausas da fala (min. 1,7 s por pose)"""
    o=((e-.18)/.72).clip(0,1); o=np.convolve(o,[.25,.5,.25],'same'); loud=np.convolve(e,np.ones(5)/5,'same')
    P=[(0,0)]; order=[1,2,0,3,2,1,0,2,3]; j=0; last=0
    for f in range(len(e)):
        if f-last>=51 and f<len(e)-20 and (loud[f]<.22 or f-last>120): P.append((f,order[j%len(order)])); j+=1; last=f
    return o,P
def voz(path,secs=None):
    e=envelope(path,secs); o,P=timeline(e); N=len(e); T=N/FPS; B=blinks(N,5); bg=scenery(); base=os.path.splitext(os.path.basename(path))[0]
    aud=['-i',path,'-map','0:v','-map','1:a','-shortest']
    outs=[enc(base+'_cenario.mp4',[*X264,'-c:a','aac','-b:a','192k'],extra=aud),enc(base+'_fundo_verde.mp4',[*X264,'-c:a','aac','-b:a','192k'],extra=aud)]
    r=np.random.default_rng(2); wd=np.repeat(r.random(N//5+2),5)
    for f in range(N):
        k=[q for a,q in P if a<=f][-1]; near=min((f-a for a,_ in P[1:]),key=abs,default=99); sq,hop,pp=popcurve(near)
        c=place(pose(k,f/FPS,T,True,blink_at(f,B),float(o[f]),wd[f],pp),sq,hop); g=outline(c,True)
        for p,d in zip(outs,(u8(g[...,:3]+bg*(1-g[...,3:])),green(c))): p.stdin.write(d.tobytes())
    for p in outs: p.stdin.close(); assert p.wait()==0
    print(N,'quadros; poses:',P)

if __name__=='__main__':
    if sys.argv[1]=='loop': loop(sys.argv[2])
    else: voz(sys.argv[2],float(sys.argv[3]) if len(sys.argv)>3 else None)
