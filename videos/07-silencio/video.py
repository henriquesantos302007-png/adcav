"""Video 07: todo mundo percebeu o silencio. Voz: voz.mp3 + ../02-nunca-recebi/tempos.py <modelo> . 17"""
import sys,os,json,subprocess,importlib.util
from math import sin,cos,pi
HERE=os.path.dirname(os.path.abspath(__file__)); sp=importlib.util.spec_from_file_location('v06',HERE+'/../06-levantem/video.py'); v6=importlib.util.module_from_spec(sp); sp.loader.exec_module(v6); v4,v=v6.v4,v6.v
import cv2,numpy as np
c,paste,text,pop,ease,img,rot,el,po,rr=v.c,v.paste,v.text,v.pop,v.ease,v6.img,v6.rot,v4.el,v4.po,v4.rr; AZ,BR,ESC=v.AZ,v.BR,v.ESC
W,H,FPS,V=1080,1920,30,.7; VOZ=HERE+'/voz.mp3'; WT=json.load(open(HERE+'/tempos.json')); T=[a+V for _,a,_ in WT]; F=[e+V for _,_,e in WT]; R=v6.R; FX,FY=v6.FX,v6.FY
FORA=F[-1]+.75; DUR=round(FORA+4.6,1); N=int(DUR*FPS); SAI,FIMS,CALA=T[9]-.05,F[11]+.35,T[12]          # comeca a desfazer-se, acabou, a sala repara
GR=[[(0,'EU AVISEI')],[(2,'QUE TAVA'),(4,'CANSADO.')],[(5,'NINGUÉM'),(6,'OUVIU.')],[(7,'AGORA')],[(8,'QUE EU'),(10,'FUI')],[(11,'EMBORA…')],[(12,'TODO'),(13,'MUNDO')],[(14,'PERCEBEU')],[(15,'O'),(16,'SILÊNCIO.')]]
CAP=[[text([(w,AZ if i==j else BR) for i,(_,w) in enumerate(g)],82,12) for j in range(len(g))] for g in GR]
POSES=[(0,0),(T[1]-.1,3),(T[5]-.1,2),(T[7]-.1,0)]
def sala(d,S):
    for i in range(0,W,90): d.rectangle([i*S,0,(i+45)*S,985*S],fill=(150,84,80))
    d.rectangle([0,985*S,W*S,H*S],fill=(134,84,60))
    for i in range(-10,11): d.line([(540+i*62)*S,985*S,(540+i*330)*S,H*S],fill=(112,68,50),width=5*S)
    d.rectangle([0,940*S,W*S,990*S],fill=(104,56,58)); d.rectangle([0,940*S,W*S,950*S],fill=(180,112,100))
    rr(d,S,330,420,750,820,14,(98,56,52)); rr(d,S,350,440,730,800,6,(20,28,74)); el(d,S,650,520,38,38,(240,240,250)); [el(d,S,360+a*360,450+b*200,2+q*2,2+q*2,(230,236,255)) for a,b,q in R[:40,:3]]
    for i in range(7): h=70+int(R[i,3]*110); d.rectangle([(350+i*55)*S,(800-h)*S,(398+i*55)*S,800*S],fill=(12,16,46)); d.rectangle([(364+i*55)*S,(815-h)*S,(376+i*55)*S,(829-h)*S],fill=(255,206,120))
    d.rectangle([534*S,440*S,546*S,800*S],fill=(98,56,52)); d.rectangle([350*S,614*S,730*S,626*S],fill=(98,56,52))
    for x,y,q in((130,520,(240,190,90)),(930,560,(120,190,220))): rr(d,S,x-88,y-108,x+88,y+108,6,(98,56,52)); rr(d,S,x-74,y-94,x+74,y+94,3,(246,236,220)); po(d,S,[(x-74,y+94),(x-20,y-10),(x+16,y+40),(x+40,y+6),(x+74,y+94)],q); el(d,S,x+36,y-48,17,17,(236,110,90))
SALA=v4.tela([(166,96,88),(166,96,88)],sala)
LUZ=[(60+i*160,300+int(70*sin(pi*(i+.5)/7))) for i in range(7)]; CORL=[(255,214,120),(255,150,130),(150,220,255),(255,214,120),(190,240,150),(255,170,210),(255,214,120)]; GLZ=[v.blob(120,q) for q in CORL]
LAMP=[[img(44,60,lambda d,S,q=q:(rr(d,S,15,2,29,18,3,(40,40,60)),el(d,S,22,36,17,20,ESC),el(d,S,22,36,13,16,q))) for q in(cor,(84,76,84))] for cor in CORL]
def pessoa(col,pele,cab,longo,st,dx):                 # st 0/1 a falar, 2 parou e olha para o lugar vazio
    def f(d,S):
        if longo:
            for g,q in((7,ESC),(0,cab)): rr(d,S,30-g,40-g,160+g,196+g,46,q)
        for g,q,p,k in((7,ESC,ESC,ESC),(0,col,pele,(46,42,66))):
            rr(d,S,54-g,270-g,88+g,372+g,12,k); rr(d,S,102-g,270-g,136+g,372+g,12,k); rr(d,S,36-g,146-g,154+g,300+g,38,q); el(d,S,95,86,58+g,60+g,p)
        d.pieslice([34*S,14*S,156*S,130*S],180,360,fill=cab); rr(d,S,36,64,154,80,8,cab)
        for x in(72,118):
            if st==2: el(d,S,x,98,13,15,BR); el(d,S,x+dx*6,101,6,7,ESC); d.line([(x-13)*S,(76 if x==72 else 70)*S,(x+13)*S,(70 if x==72 else 76)*S],fill=ESC,width=5*S)
            else: d.arc([(x-13)*S,86*S,(x+13)*S,110*S],190,350,fill=ESC,width=6*S)
        if st==2: el(d,S,95,126,6,7,(110,40,50))
        elif st==1: d.pieslice([72*S,96*S,118*S,142*S],0,180,fill=(120,30,44))
        else: d.arc([76*S,104*S,114*S,130*S],10,170,fill=ESC,width=6*S)
    return img(190,384,f)
QUEM=[(455,1130,.86,(90,150,210),(236,190,150),(70,44,36),0),(640,1130,.86,(226,120,150),(150,100,70),(30,24,34),1),(250,1170,1.,(240,170,70),(214,160,120),(110,60,36),1),(830,1170,1.,(110,180,130),(110,74,54),(24,22,30),0),(95,1300,1.2,(160,110,210),(236,196,160),(204,140,70),0),(985,1300,1.2,(230,90,90),(222,170,130),(60,34,30),1)]
GEN=[[pessoa(q,p,h,l,s,1 if x<540 else -1) for s in range(3)] for x,_,_,q,p,h,l in QUEM]
PARA=[CALA+.05+i*.2 for i in(2,3,1,4,0,5)]              # quando cada um se cala
FALA_=[(v.bubble(s,k),x,y,i) for i,(s,k,x,y) in enumerate((('blá blá blá',46,215,700),('kkkkk',58,860,680),('nossa!',50,190,460),('e aí?!',54,900,440),('blá blá',62,400,420),('kkkk',48,720,540)))]
BUB=v.bubble('tô cansado…',56)
def desfaz(b,s,cx,cy,u):                               # o balao vira po antes de chegar a alguem
    if u<=0: return paste(b,s,cx,cy,1)
    h,w=s.shape[:2]; k=26
    for i in range(0,h,k):
        for j in range(0,w,k):
            a,e,q=R[(i//k*7+j//k)%90,:3]; m=np.clip((u*1.7-(j/w)*.7),0,1)
            if m<1: paste(b,s[i:i+k,j:j+k],cx-w/2+j+k/2+(60+90*a)*m*m,cy-h/2+i+k/2-(e*120-20)*m,1-.6*m,1-m)
n=v6.NZ/v6.NZ.max(); NG=cv2.resize(n,(W,H),interpolation=cv2.INTER_CUBIC); LIM=.72*(1-(FY-900)/980)+.45*NG            # desfaz-se da cabeca para os pes
LIM=1.02-LIM; LIM=(LIM-LIM[900:1880,300:780].min())/np.ptp(LIM[900:1880,300:780])
base=c.place(c.pose(0,0,DUR,False,0,0,.5,0),0,0)[...,3]; ys,xs=np.where(base>.5); q=np.random.default_rng(2).integers(0,len(ys),260); PO=[(xs[i],ys[i],LIM[ys[i],xs[i]]) for i in q]
CON=max(cv2.findContours((base>.5).astype('u1'),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0],key=len)[:,0]; VAZ=np.zeros((H,W),'f4')
for i in range(0,len(CON)-22,40): cv2.polylines(VAZ,[CON[i:i+22]],False,1,7,cv2.LINE_AA)
VAZ=(VAZ+1.1*cv2.GaussianBlur(VAZ,(0,0),12))[...,None]
FOCO=np.zeros((480,270),'f4'); cv2.fillPoly(FOCO,[np.int32([(118,0),(152,0),(222,462),(48,462)])],.55); cv2.ellipse(FOCO,(135,462),(88,13),0,0,360,1.,-1); FOCO=cv2.resize(cv2.GaussianBlur(FOCO,(0,0),6),(W,H))[...,None]
ENV=c.envelope(VOZ,None); MOUTH,_=c.timeline(ENV); TIT=text([('O REI',BR),('CALADO',AZ)],96,13); BG=v.BG; NEVOA=v.blob(420,(90,140,255))
def boneco(f,t,talk,o,bl,sq=0.,hop=0.,pp=0.,ps=0): return c.place(c.pose(ps,t,DUR,talk,bl,o,.5+.4*sin(f*.9),pp),sq,hop)
def dentro(f,t):
    lig=[1-ease(CALA+.12+i*.17,CALA+.2+i*.17,t) for i in(3,2,4,1,5,0,6)]; lz=.16+.84*sum(lig)/7; b=SALA*lz*np.array([1+.35*(1-lz),1,1],'f4')
    cv2.polylines(b,[np.int32([(x,y-26) for x,y in[(-60,260)]+LUZ+[(1140,260)]])],False,(40,26,30),6,cv2.LINE_AA)
    for i,(x,y) in enumerate(LUZ):
        paste(b,LAMP[i][0 if lig[i]>.5 else 1],x,y)
        if lig[i]>.05: paste(b,GLZ[i],x,y+4,1.6*(1+.06*sin(5*t+i)),.8*lig[i],True)
    u=np.clip((t-SAI)/(FIMS-SAI),0,1); alto=ease(T[5]-.1,T[5]+.4,t)
    for i,(x,y,k,*_) in enumerate(QUEM):
        fala=t<PARA[i]; st=(int(t*7+i*1.7)%2) if fala else 2; p=GEN[i][st]; s=np.dstack([p[...,:3]*(.25+.75*lz),p[...,3:]]); salto=abs(sin(t*6+i*1.4))*9*fala+22*max(0,sin(pi*min(1,max(0,(t-PARA[i])/.2))))
        paste(b,s,x,y-192*k-salto,k)
    foco=ease(T[16]-.1,T[16]+.4,t); b+=FOCO*foco*np.array([120,112,96],'f4')
    if t>SAI: b+=VAZ*np.array([255,170,80],'f4')*ease(FIMS-.3,FIMS+.1,t)*(.75+.25*sin(5*t))*(1-.55*foco)
    for i,(s,x,y,_) in enumerate(FALA_):
        a=.1+i*.16; paste(b,s,x+4*sin(3*t+i),y+7*sin(2.4*t+i*2),pop(a,PARA[i],t)*(.88+.34*alto+.05*sin(9*t+i)),.96)
    if T[1]+.25<t<T[5]+.6: k=pop(T[1]+.25,99,t); u2=np.clip((t-F[4]+.15)/1.0,0,1); desfaz(b,BUB if k>=1 or u2>0 else cv2.resize(BUB,None,fx=max(.1,k),fy=max(.1,k)),540,725,u2)
    b=b*(1-v4.SOMB*(1-u)); x=int(round((t-V)*FPS)); o=float(MOUTH[x]) if 0<=x<len(MOUTH) else 0.
    Py=lambda y:1868-hop-(1085-y)*.9*(1+sq); PF=[(round(p*FPS),i) for p,i in POSES]; ps=[i for p,i in PF if p<=f][-1]; near=min((f-p for p,_ in PF[1:]),key=abs); sq,hop,pp=c.popcurve(near); can=ease(F[4],F[4]+.4,t); sq-=.02*can
    if u<1:
        im=boneco(f,t,0<=x<len(MOUTH)-4 and u==0,o if u==0 else 0,max(c.blink_at(f,[24]),.45*can,.95*ease(T[7],T[7]+.3,t)),sq,hop,pp,ps); g=c.outline(im,True)
        if u>0: m=np.clip((LIM-u*1.12+.06)*16,0,1)[...,None]; ed=(np.exp(-((LIM-u*1.12+.06)*22)**2)*im[...,3])[...,None]; g=g*m; b=b*(1-g[...,3:])+g[...,:3]+ed*np.array([255,200,120],'f4')
        else: b=g[...,:3]+b*(1-g[...,3:])
    for j,(px,py,l) in enumerate(PO):
        z=t-SAI-(l*(FIMS-SAI)/1.12); vi=1.0+.9*R[j%90,2]
        if t>SAI and 0<z<vi: m=z/vi; paste(b,v.SPK,px+(80+240*R[j%90,0])*m*m+18*sin(5*z+j),py-(220+420*R[j%90,1])*m,.5+.9*R[j%90,3],1-m,True)
    cy=Py(26)+4*sin(3*t); q=t-SAI-.55                       # a coroa cai quando ele deixa de existir ali
    if q>0: ch=.42; cy=cy+(1822-cy)*(min(1,q/ch)**2)-(130*abs(sin(pi*min(1,max(0,(q-ch)/.34))))+38*abs(sin(pi*min(1,max(0,(q-ch-.34)/.2))))); an=26*sin(9*min(q,.96))*(1-min(1,q/1.1))-8*min(1,q)
    else: an=0
    if foco: paste(b,GLZ[0],540,1822,2.2,.55*foco,True)
    paste(b,rot(v6.COROA,an),540,cy,.9); return b
def fora(f,t):
    b=BG.copy(); z=t-FORA; paste(b,NEVOA,230,240,1.6,.15,True)
    for a,h,s,g,_ in R[:70]: paste(b,v.STAR,a*W,h*820,.4+.8*s,.45+.5*sin(2.2*t+g*20),True)
    m=(z-.9)/.7
    if 0<m<1:
        for j in range(14): paste(b,v.SPK,980-760*(m-j*.018),190+300*(m-j*.018),1.6-.1*j,max(0,sin(pi*m))*(1-j/14),True)
    for a,h,s,g,_ in R[:30]: paste(b,v.SPK,a*W+40*sin(.8*t+g*9),1050+h*780+30*sin(1.1*t+a*9),.5+.7*s,.35+.45*sin(2*t+g*20),True)
    b=b*(1-v4.SOMB); u=ease(0,.9,z); im=boneco(f,t,False,0,max(1-ease(1.0,1.35,z),c.blink_at(f,[int((FORA+2.9)*FPS)])),.012*sin(1.9*z),0); g=c.outline(im,True); g=g*u
    b=g[...,:3]+b*(1-g[...,3:])
    for j,(px,py,l) in enumerate(PO[:150]):                 # o po volta a junta-lo ca fora
        m=np.clip(z/.95-.25*R[j%90,3],0,1)
        if m<1: paste(b,v.SPK,px-(200+300*R[j%90,0])*(1-m)**2,py-(300*R[j%90,1]+120)*(1-m)**2,.6+.8*R[j%90,2],.9*sin(pi*(.15+.85*m)),True)
    paste(b,TIT,540,842,pop(FORA+1.7,99,t)); return b
def frame(f):
    t=f/FPS; b=dentro(f,t) if t<FORA else fora(f,t); b=b*v6.VIN**(.8 if t<FORA else .4)*(1-ease(FORA-.3,FORA-.03,t)*(t<FORA))*(ease(FORA-.03,FORA+.35,t) if t>=FORA else 1)
    if t<FORA: k=1+.07*ease(CALA,FORA,t); b=cv2.warpAffine(b,np.float32([[k,0,(1-k)*540],[0,k,(1-k)*1868]]),(W,H),borderMode=cv2.BORDER_REFLECT)
    for n,(g,p) in enumerate(zip(GR,CAP)):
        t0=T[g[0][0]]-.03; pr=GR[n+1][0][0] if n+1<len(GR) else len(T); t1=min(T[pr]-.03 if pr<len(T) else 99,F[pr-1]+.4)
        if t0<=t<t1: i=max(i for i,(w,_) in enumerate(g) if i==0 or T[w]-.03<=t); paste(b,p[i],540,842,float(np.interp(t-t0,[0,.07,.14],[.8,1.06,1])))
    return c.u8(b)
def audio():
    sr=44100; n=int(DUR*sr); tm=np.arange(n)/sr; m=np.zeros(n+sr*4); s=np.zeros(n+sr*3); r=np.random.default_rng(1); hz=lambda k:440*2**((k-69)/12); L=lambda x:np.arange(int(x*sr))/sr
    def put(a,at,x):
        i=int(at*sr); q=min(len(x),len(a)-i)
        if q>0: a[i:i+q]+=x[:q]
    q=L(3); nota=lambda k,g,d=1.3:g*sum(a*np.sin(2*pi*hz(k)*h*q)*np.exp(-q*d*(.6+.5*h)) for h,a in((1,1),(2,.4),(3,.16),(4,.06)))*np.minimum(q/.006,1)
    def pad(k,d,g): z=L(d); return g*sum(np.sin(2*pi*hz(k)*h*(1+e)*z)/h**2 for h in(1,2,3) for e in(-.002,.002))*np.clip(z/.6,0,1)*np.clip((d-z)/.8,0,1)
    for i,(a,ch) in enumerate(((.1,(45,57,60,64)),(2.5,(41,57,60,65)),(4.45,(38,57,62,65)))):             # piano triste ate a sala se calar
        put(m,a,nota(ch[0],.5,.8)); [put(m,a+.3*j,nota(ch[1+j%3]+12*(j==2),.26)) for j in range(6)]
    for i,ch in enumerate(((48,60,64,67),(43,59,62,67),(41,57,60,65),(48,60,64,72))):                    # la fora: paz
        a=FORA+.1+i*1.15; put(m,a,nota(ch[0],.5,.7)); [put(m,a,pad(k,1.9,.12)) for k in ch]; [put(m,a+.28*j,nota(ch[1+j%3]+12,.25)) for j in range(4)]
    m=m[:n]*np.where(tm<FORA,1-np.clip((tm-CALA)/.6,0,1),1)
    for i in range(6):                                     # murmurio: uma voz inventada por pessoa, cala-se com ela
        z=L(PARA[i]); f0=(118,205,190,128,110,220)[i]*(1+.08*np.sin(2*pi*(1.1+.2*i)*z+i)); ph=2*pi*np.cumsum(f0)/sr; x=sum(np.sin(ph*h)*np.exp(-((h*f0-(520+140*np.sin(2*pi*(2.3+.3*i)*z)))/420)**2) for h in range(1,10)); sil=np.repeat(r.random(int(PARA[i]*6.5)+2),int(sr/6.5))[:len(z)]; sil=np.convolve(sil*(sil>.3),np.hanning(2200)/np.hanning(2200).sum(),'same')
        put(s,0,.05*x*sil*(1+.6*np.clip((z-T[5])/.4,0,1)))
    clic=np.diff(r.normal(size=int(.03*sr)),append=0)*np.exp(-L(.03)*160)
    for i in range(7): put(s,CALA+.14+i*.17,.55*clic)
    w=L(.9); wh=np.convolve(r.normal(size=len(w)),np.ones(12)/12,'same')*np.sin(pi*w/.9)**2; put(s,SAI,.8*wh); put(s,SAI+.4,.6*wh); [put(s,SAI+.1+i*.11,.1*np.sin(2*pi*hz(88+(i*5)%12)*L(.5))*np.exp(-L(.5)*9)) for i in range(9)]
    metal=lambda k,g:g*sum(a*np.sin(2*pi*k*h*L(.7)) for h,a in((1,1),(2.76,.6),(5.4,.35)))*np.exp(-L(.7)*8)
    for d,g in((.42,.3),(.76,.17),(.96,.08)): put(s,SAI+.55+d,metal(1250,g))
    put(s,FORA-.1,.6*wh); [put(s,FORA+.9+i*.05,.07*np.sin(2*pi*hz(96+i)*L(.4))*np.exp(-L(.4)*9)) for i in range(8)]
    a=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',VOZ,'-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True,check=True).stdout,'f4'); vz=np.zeros(n); put(vz,V,a*(.85/abs(a).max()))
    k=np.ones(int(.16*sr)); du=1-.7*np.clip(np.convolve(np.abs(vz),k/len(k),'same')*9,0,1)
    x=(vz+(m/abs(m).max()*np.where(tm>FORA,.34,.2)+s[:n]*.36)*du)*np.clip(tm/.05,0,1)*np.clip((DUR-tm)/1.2,0,1)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-f','f32le','-ar',str(sr),'-ac','1','-i','-','-af','loudnorm=I=-15:TP=-1.5','-ar','48000','/tmp/r7.wav'],input=np.tanh(x).astype('f4').tobytes(),check=True)
if __name__=='__main__':
    if len(sys.argv)==3:
        i=int(sys.argv[2]); p=c.enc(f'/tmp/r7_{i}.mp4',c.X264)
        for f in range(N*i//4,N*(i+1)//4): p.stdin.write(frame(f).tobytes())
        p.stdin.close(); assert p.wait()==0
    else:
        ps=[subprocess.Popen([sys.executable,__file__,'parte',str(i)]) for i in range(4)]; audio(); assert all(p.wait()==0 for p in ps)
        open('/tmp/r7.txt','w').write(''.join(f"file '/tmp/r7_{i}.mp4'\n" for i in range(4)))
        subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i','/tmp/r7.txt','-i','/tmp/r7.wav','-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart',HERE+'/silencio.mp4'],check=True)
