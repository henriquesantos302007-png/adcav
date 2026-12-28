"""Loop de 6 s a partir da arte original: warp (respirar/cabeca/cabelo), piscar, neon, particulas."""
import cv2,numpy as np,subprocess,sys
N,FPS,S=180,30,1254
Y,X=np.mgrid[0:S,0:S].astype(np.float32)
sm=lambda v,a,b:(lambda t:t*t*(3-2*t))(np.clip((v-a)/(b-a),0,1))
def poly(p,b=13):
    m=np.zeros((S,S),np.float32); cv2.fillPoly(m,[np.array(p,np.int32)],1.); return cv2.GaussianBlur(m,(0,0),b)
def xr(a,b,f): return sm(X,a-f,a)*(1-sm(X,b,b+f))
sin=lambda t,k=1,ph=0:np.sin(2*np.pi*(k*t+ph))
# hair: (poligono, amplitude, y raiz, y ponta, fase)
# figs: x0,x1,fade, y topo cheio, y pescoco, y cintura, y pes, pivot, graus, respiracao, ritmo da cabeca, balanco
CFG={
'lumi':dict(
 hair=[([(190,300),(90,470),(45,690),(110,900),(190,950),(285,900),(280,835),(190,790),(185,680),(228,540),(265,460),(265,330)],13,300,800,0),
       ([(300,340),(365,340),(415,590),(390,620),(345,500)],5,330,560,.2),
       ([(700,490),(745,540),(795,700),(745,835),(690,850),(690,740),(640,650),(630,610),(705,570)],12,480,760,.35),
       ([(800,850),(735,1000),(735,1200),(820,1225),(872,1180),(860,1040),(875,960),(840,920)],7,850,1130,.6),
       ([(1035,390),(980,520),(1045,560),(1045,640),(1185,640),(1240,590),(1185,390)],6,380,600,.8)],
 figs=[dict(x=(150,590,50),y=(0,300,430,620,1200),p=(440,350),deg=1.1,br=5,k=1,sway=0),
       dict(x=(800,1060,35),y=(770,945,1010,1110,1200),p=(970,960),deg=1.6,br=3,k=3,sway=0)],
 eyes=[((360,418),(243,238),(264,251),(284,273)),((464,515),(236,224),(247,240),(266,261)),
       ((924,965),(892,892),(904,903),(918,917)),((991,1020),(894,892),(904,903),(918,917))],
 lid=(112,92,160),blinks=(.22,.70,.755),glow=(255,60,165)),
'kenia':dict(
 hair=[([(430,250),(335,450),(340,660),(450,770),(530,755),(540,695),(450,630),(442,560),(475,480),(490,390),(525,330),(510,250)],14,260,640,0),
       ([(750,260),(800,250),(835,350),(895,500),(895,720),(820,720),(830,610),(790,520),(765,430),(745,380)],13,260,640,.3)],
 figs=[dict(x=(400,860,70),y=(0,300,400,560,1150),p=(655,330),deg=1.4,br=5,k=1,sway=5)],
 eyes=[((588,641),(233,233),(247,248),(271,270)),((681,719),(234,234),(252,252),(273,272))],
 lid=(182,178,222),blinks=(.30,.355,.80),glow=(255,90,50))}
def blink(im,eyes,p,lid):
    if p<=.02:return im
    im=im.astype(np.float32); K=8
    for (a,b),top,op,bot in eyes:
        w=b-a; u=np.linspace(0,1,40); xs=a-3+u*(w+6)
        T,O,B=[np.interp(u,(0,1),v) for v in(top,op,bot)]
        T=T+(O-T)*.45; arc=np.sin(np.pi*u)          # metade de cima da pestana original fica como vinco
        low=O+(B-3-O)*p+arc*4*p; th=(O-T)*(1-p)+(1.5+w*.075*arc**.5)*p; hi=low-th
        def fill(y0,y1,sg):
            m=np.zeros(im.shape[:2],np.float32)
            q=np.r_[np.c_[xs,y0],np.c_[xs,y1][::-1]]
            cv2.fillPoly(m,[np.int32(q*16)],1.,cv2.LINE_8,4)
            return cv2.GaussianBlur(m,(0,0),sg)[...,None]
        y=int(max(B))+7; x=(a+b)//2
        skin=np.median(im[y:y+5,x-8:x+9].reshape(-1,3),0)
        g=np.clip((Y-T.mean())/(B.mean()-T.mean()),0,1)[...,None]
        col=(np.array(lid)*.55+skin*.45)*(1-g)+skin*g               # sombra em cima -> pele em baixo
        m=fill(T,np.maximum(hi,T)+1,.7); im=im*(1-m)+col*m
        m=fill(hi,low,.7); im=im*(1-m)+np.array((10,3,8))*m
    return np.clip(im,0,255).astype(np.uint8)
def star(ov,x,y,r,a,col):
    for d in((1,0),(0,1)):
        e=np.array([[x+d[0]*r,y+d[1]*r],[x+d[1]*r*.16,y+d[0]*r*.16],[x-d[0]*r,y-d[1]*r],[x-d[1]*r*.16,y-d[0]*r*.16]])
        cv2.fillPoly(ov,[np.int32(e*16)],[c*a for c in col],cv2.LINE_AA,4)
def render(name,only=None):
    c=CFG[name]; im=cv2.imread(name+'.png'); f=im.astype(np.float32)
    B_,R_=f[...,0],f[...,2]
    neon=sm(B_-f[...,1],90,170)[...,None]
    face=np.zeros((S,S),np.float32)
    for (a,b),T,O,B in c['eyes']:
        neon[min(T)-4:max(B)+5,a-6:b+7]=0
        cv2.circle(face,((a+b)//2,int(max(B))),int((b-a)*1.5),1.,-1)
    face=cv2.GaussianBlur(face,(0,0),8)[...,None]
    hair=[(poly(p)*sm(Y,y0,y1),A,ph) for p,A,y0,y1,ph in c['hair']]
    front=np.zeros((S,S),np.float32)
    if name=='kenia':   # silhueta fechada pelo contorno azul: particulas passam por tras
        o=((B_>150)&(R_<130)).astype(np.uint8); o[:,:340]=0; o[:,905:]=0
        o=cv2.morphologyEx(o,cv2.MORPH_CLOSE,np.ones((21,21)))
        cs,_=cv2.findContours(o,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)
        cv2.drawContours(front,[max(cs,key=cv2.contourArea)],-1,1.,-1)
    if name=='kenia': assert .2<front.mean()<.4,'silhueta falhou'
    rng=np.random.default_rng(4); P=rng.random((34,5))
    def frame(i):
        t=i/N; dx=np.zeros((S,S),np.float32); dy=dx.copy()
        for g in c['figs']:
            y0,h,n,w,ft=g['y']; m=xr(*g['x'])*(sm(Y,y0-30,y0) if y0 else 1)
            br=.5-.5*np.cos(2*np.pi*2*t)
            dy-=m*(1-sm(Y,n-40,w))*g['br']*br
            dx+=m*(1-sm(Y,w-150,ft))*g['sway']*sin(t)
            a=np.radians(g['deg'])*sin(t,g['k'],.1); wh=m*(1-sm(Y,h,n))
            dx-=wh*a*(Y-g['p'][1]); dy+=wh*a*(X-g['p'][0])
        for m,A,ph in hair:
            dx+=m*A*(np.sin(2*np.pi*(2*t+ph)-Y/115)*.75+np.sin(2*np.pi*(t+ph)-Y/260)*.5)
            dy+=m*A*.25*np.sin(2*np.pi*(2*t+ph)-Y/115+1)
        p=max(float(np.interp(abs(t-b)*N,(0,1.5,5),(1,1,0))) for b in c['blinks'])
        src=blink(im,c['eyes'],p,c['lid'])
        mx,my=X-dx,Y-dy
        out=cv2.remap(src,mx,my,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT).astype(np.float32)
        ne=cv2.remap(neon.astype(np.float32),mx,my,cv2.INTER_LINEAR)
        pulse=.5+.5*sin(t,3)
        if name=='lumi' and i%90 in(40,41,45): pulse=-.6   # tremor de neon
        lit=out*ne[...,None]
        sml=cv2.resize(lit,(S//4,S//4),interpolation=cv2.INTER_AREA)
        bloom=cv2.resize(cv2.GaussianBlur(sml,(0,0),7),(S,S))
        out=out*(1+ne[...,None]*(.22*pulse-.08))+bloom*(.25+.35*pulse)
        ov=np.zeros((S,S,3),np.float32)
        for q in P:
            k=1+int(q[3]*2); u=(q[2]+k*t)%1; al=np.sin(np.pi*u)**1.2
            if name=='kenia':
                s=int(6+q[4]*9); L=420
                x=int((q[0]*(S+300)-250+L*u)//5*5); y=int((q[1]*(S+300)-0-L*u)//5*5)
                cv2.rectangle(ov,(x,y),(x+s,y+s),[v*al*.75 for v in c['glow']],-1)
            else:
                star(ov,q[0]*S+14*sin(u,1,q[4]),q[1]*(S+100)-170*u,4+q[4]*11,al*.8,c['glow'])
        if name=='kenia': ov*=1-cv2.remap(front,mx,my,cv2.INTER_LINEAR)[...,None]
        ov*=1-face
        ov+=cv2.GaussianBlur(ov,(0,0),5)*.8
        out+=ov; out*=np.minimum(1,255/np.maximum(out.max(2,keepdims=True),1))  # satura sem mudar a cor
        return np.clip(out,0,255).astype(np.uint8)
    if only is not None:return [frame(i) for i in only]
    pr=subprocess.Popen(f'ffmpeg -y -loglevel error -f rawvideo -pix_fmt bgr24 -s {S}x{S} -r {FPS} -i - -vf scale=1080:1080:flags=lanczos -c:v libx264 -crf 16 -preset slow -pix_fmt yuv420p -movflags +faststart {name}.mp4'.split(),stdin=subprocess.PIPE)
    for i in range(N):pr.stdin.write(frame(i).tobytes())
    pr.stdin.close();assert pr.wait()==0
if __name__=='__main__':
    n=sys.argv[1]
    if len(sys.argv)>2:
        fr=render(n,[int(v) for v in sys.argv[2].split(',')])
        cv2.imwrite(n+'_t.png',np.hstack(fr))
        z={'lumi':(330,190,240,150),'kenia':(560,200,200,120)}[n];x,y,w,h=z
        cv2.imwrite(n+'_z.png',np.vstack([cv2.resize(q[y:y+h,x:x+w],None,fx=3,fy=3) for q in fr]))
    else: render(n)
