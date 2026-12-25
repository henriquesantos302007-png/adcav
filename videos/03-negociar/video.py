"""Video 03: negociar. O cenario reage a cada frase. Trocar a voz: por voz.mp3 aqui (apagar voz.wav), correr ../02-nunca-recebi/tempos.py <modelo> . 34 e depois video.py."""
import sys,os,glob,json,subprocess,importlib.util
from math import sin,cos,pi
HERE=os.path.dirname(os.path.abspath(__file__)); sp=importlib.util.spec_from_file_location('v01',HERE+'/../01-calado/video.py'); v=importlib.util.module_from_spec(sp); sp.loader.exec_module(v)
import cv2,numpy as np
from PIL import Image,ImageDraw
c,paste,text,spr,pop,ease,font=v.c,v.paste,v.text,v.spr,v.pop,v.ease,v.font; AZ,BR,ESC=v.AZ,v.BR,v.ESC
FPS,V=30,.6; VOZ=glob.glob(HERE+'/voz.*'); assert len(VOZ)==1,VOZ; VOZ=VOZ[0]; WT=json.load(open(HERE+'/tempos.json')); T=[a+V for _,a,_ in WT]; DUR=round(WT[-1][2]+V+3.4,1); N=int(DUR*FPS)
GR=[[(0,'TÁ VENDO')],[(2,'ESSE'),(3,'PREÇO?')],[(4,'A MAIORIA')],[(6,'SÓ'),(7,'PAGA.')],[(8,'QUEM SABE')],[(10,'NEGOCIAR,')],[(11,'FAZ UMA'),(13,'PERGUNTA.')],[(14,'E O PREÇO'),(17,'MUDA.')],[(18,'ISSO NÃO É'),(21,'SORTE.')],[(22,'É'),(23,'TÉCNICA.')],[(24,'E TÉCNICA')],[(26,'SE'),(27,'APRENDE.')],[(28,'QUER'),(29,'APRENDER?')],[(30,'MANDA'),(31,'NEGOCIAR')],[(32,'NO'),(33,'DIRECT.')]]
CAP=[[text([(w,AZ if i==j else BR) for i,(_,w) in enumerate(g)],82,9) for j in range(len(g))] for g in GR]
POSES=[(0,1),(T[4]-.1,2),(T[8]-.1,0),(T[11]-.1,1),(T[18]-.1,2),(T[22]-.1,3),(T[24]-.1,1),(T[28]-.1,3),(T[30]-.1,1)]
CAI=T[3]-.05; GELO=T[8]-.05; MUDA=T[17]; SOME=T[18]-.2; XQ=T[22]-.05; PORTA=T[24]-.15; DM=T[28]-.15      # viragens do cenario
def img(w,h,draw,S=3):
    im=Image.new('RGBA',(w*S,h*S)); draw(ImageDraw.Draw(im),S); return spr(im.resize((w,h),Image.LANCZOS))
def rot(s,a): h,w=s.shape[:2]; return cv2.warpAffine(s,cv2.getRotationMatrix2D((w/2,h/2),a,1),(w,h))
def tag(num,col,racha=0,risco=0):
    def f(d,S):
        P=lambda pts:[(x*S,y*S) for x,y in pts]
        d.line(P([(110,190),(60,110),(130,40),(230,20)]),fill=ESC,width=16*S,joint='curve'); d.line(P([(110,190),(60,110),(130,40),(230,20)]),fill=(214,222,240),width=7*S,joint='curve')
        for g,q in((9,ESC),(0,col)): d.polygon(P([(40-g*1.3,200),(140,70-g),(620+g,70-g),(620+g,330+g),(140,330+g)]),fill=q)
        d.line(P([(150,84),(606,84),(606,316)]),fill=tuple(min(255,x+50) for x in col),width=6*S,joint='curve'); d.ellipse([92*S,182*S,128*S,218*S],fill=ESC)
        d.text((385*S,200*S),num,font=font(158*S),fill=BR,anchor='mm',stroke_width=7*S,stroke_fill=ESC)
        if risco: d.line(P([(210,262),(560,140)]),fill=ESC,width=24*S); d.line(P([(210,262),(560,140)]),fill=BR,width=11*S)
        if racha: d.line(P([(400,66),(372,140),(420,190),(366,246),(402,334)]),fill=ESC,width=13*S,joint='curve'); d.line(P([(420,190),(490,226),(512,290)]),fill=ESC,width=8*S,joint='curve')
    return img(660,400,f)
RED,GRE=(228,62,84),(28,176,118)
TG=[tag('1.000',RED),tag('1.000',RED,1)]; NUM=[tag(str(n),GRE) for n in(960,910,860,810,770,740,720,700)]
def nota(d,S):
    d.rounded_rectangle([24*S,44*S,136*S,106*S],8*S,fill=ESC); d.rounded_rectangle([29*S,49*S,131*S,101*S],6*S,fill=(70,196,120)); d.ellipse([64*S,57*S,96*S,93*S],fill=(196,246,206)); d.rectangle([38*S,56*S,50*S,62*S],fill=(196,246,206)); d.rectangle([110*S,88*S,122*S,94*S],fill=(196,246,206))
NT=[rot(img(160,150,nota),i*24) for i in range(15)]
def gente(col,pele):
    def f(d,S):
        for g,q,p,k in((6,ESC,ESC,ESC),(0,col,pele,(40,36,62))):
            d.rounded_rectangle([(52-g)*S,(215-g)*S,(78+g)*S,(296+g)*S],10*S,fill=k); d.rounded_rectangle([(86-g)*S,(215-g)*S,(112+g)*S,(296+g)*S],10*S,fill=k)
            d.rounded_rectangle([(40-g)*S,(118-g)*S,(124+g)*S,(236+g)*S],30*S,fill=q); d.ellipse([(36-g)*S,(20-g)*S,(128+g)*S,(116+g)*S],fill=p)
        d.pieslice([34*S,14*S,130*S,112*S],180,360,fill=(44,30,40)); d.ellipse([60*S,70*S,70*S,82*S],fill=ESC); d.ellipse([94*S,70*S,104*S,82*S],fill=ESC); d.arc([72*S,88*S,92*S,102*S],190,350,fill=ESC,width=4*S)
    return img(164,306,f)
GEN=[gente(*x) for x in(((206,96,96),(236,190,150)),((222,162,70),(150,100,70)),((120,110,200),(214,160,120)),((80,160,150),(110,74,54)))]
GX=[(90,1240,0),(255,1160,1),(830,1165,2),(995,1245,3)]
def dado(n):
    P={1:[(0,0)],2:[(-1,-1),(1,1)],3:[(-1,-1),(0,0),(1,1)],4:[(-1,-1),(1,1),(-1,1),(1,-1)],5:[(-1,-1),(1,1),(-1,1),(1,-1),(0,0)],6:[(-1,-1),(1,1),(-1,1),(1,-1),(-1,0),(1,0)]}[n]
    def f(d,S):
        d.rounded_rectangle([62*S,62*S,298*S,298*S],46*S,fill=ESC); d.rounded_rectangle([72*S,72*S,288*S,288*S],38*S,fill=(248,248,255))
        for x,y in P: d.ellipse([(180+x*62-22)*S,(180+y*62-22)*S,(180+x*62+22)*S,(180+y*62+22)*S],fill=(226,60,84) if n==1 else (30,34,70))
    return img(360,360,f)
DD=[dado(i) for i in range(1,7)]
def rei(d,S):
    def corpo(g,q):
        R=lambda x0,y0,x1,y1,r:d.rounded_rectangle([(x0-g)*S,(y0-g)*S,(x1+g)*S,(y1+g)*S],r*S,fill=q)
        R(143,20,157,86,3); R(122,38,178,52,3); d.polygon([((150+x*(1+g/80))*S,(y+(g if y>120 else -g))*S) for x,y in((-62,88),(62,88),(40,190),(-40,190))],fill=q); R(92,186,208,208,9); d.polygon([((150+x*(1+g/60))*S,y*S) for x,y in((-34,200),(34,200),(62,390),(-62,390))],fill=q); R(72,384,228,416,12); R(54,412,246,456,14)
    corpo(8,ESC); corpo(0,(236,242,255))
    d.polygon([(x*S,y*S) for x,y in((150,94),(204,94),(184,184),(150,184))],fill=(176,206,250)); d.polygon([(x*S,y*S) for x,y in((150,210),(182,210),(208,382),(150,382))],fill=(176,206,250)); d.rounded_rectangle([54*S,440*S,246*S,456*S],10*S,fill=(102,160,246)); d.rounded_rectangle([92*S,198*S,208*S,208*S],5*S,fill=(102,160,246))
REI=img(300,470,rei)
yy,xx=np.mgrid[0:1920,0:1080].astype('f4'); z=np.clip(yy-985,1,None); XAD=((np.floor((xx-540)/z*1.15)+np.floor(1500/(z+60)))%2)*np.clip(z/110,0,1)*(yy>985); XAD=cv2.GaussianBlur(XAD,(0,0),1.1)[...,None]
FX,FY,FW,FH=360,300,360,686                          # porta: assenta no horizonte
def folha(d,S):
    d.rectangle([0,0,FW*S,FH*S],fill=ESC); d.rectangle([8*S,8*S,(FW-8)*S,(FH-8)*S],fill=(36,86,190))
    for a,b in((40,300),(350,640)): d.rounded_rectangle([44*S,a*S,(FW-44)*S,b*S],10*S,fill=(24,62,150)); d.rounded_rectangle([56*S,(a+12)*S,(FW-56)*S,(b-12)*S],8*S,fill=(46,104,214))
    d.ellipse([(FW-50)*S,322*S,(FW-22)*S,350*S],fill=(255,206,96))
FOL=img(FW,FH,folha); LUZ=np.zeros((480,270),'f4'); cv2.fillPoly(LUZ,[np.array([(92,246),(178,246),(290,480),(-20,480)])],1); LUZ=cv2.resize(cv2.GaussianBlur(LUZ,(0,0),12),(1080,1920))[...,None]
def cartao(n,env,msg='NEGOCIAR',tam=60):
    def f(d,S):
        d.rounded_rectangle([4*S,4*S,756*S,456*S],52*S,fill=ESC); d.rounded_rectangle([12*S,12*S,748*S,448*S],46*S,fill=(24,28,58))
        d.ellipse([44*S,38*S,112*S,106*S],fill=(46,124,246)); d.polygon([((78+x*.42)*S,(72+y*.5)*S) for x,y in((-52,-20),(-26,4),(0,-32),(26,4),(52,-20),(40,28),(-40,28))],fill=BR); d.text((132*S,72*S),'Direct',font=font(42*S,'Bold'),fill=BR,anchor='lm'); d.line([12*S,126*S,748*S,126*S],fill=(48,56,100),width=3*S)
        if env: d.rounded_rectangle([300*S,164*S,716*S,266*S],50*S,fill=(46,124,246)); d.text((508*S,215*S),msg,font=font(tam*S),fill=BR,anchor='mm')
        d.rounded_rectangle([40*S,332*S,720*S,416*S],42*S,fill=(44,50,92)); s='' if env else msg[:n]
        d.text((76*S,374*S),s or 'Mensagem...',font=font(44*S,'Bold'),fill=BR if s else (132,142,186),anchor='lm'); d.ellipse([644*S,340*S,712*S,408*S],fill=(46,124,246)); d.polygon([(664*S,360*S),(700*S,374*S),(664*S,390*S),(672*S,374*S)],fill=BR)
    return img(760,460,f)
CT=[cartao(i,0) for i in range(9)]+[cartao(8,1)]
Q=text([('?',AZ)],400,20); PERG=v.bubble('Qual é o seu melhor preço?',46); FIMC=text([('Manda',BR),('NEGOCIAR',AZ),('no direct',BR)],66,8); NAO=text([('sorte',BR)],70,8)
BG=v.BG; GL,SPK,STAR=v.GL,v.SPK,v.STAR; OURO=v.blob(420,(255,214,130)); R=np.random.default_rng(3).random((90,5))
ENV=c.envelope(VOZ,None); MOUTH,_=c.timeline(ENV); BL=[48,104,170,236,300,372,440,510]
def frame(f):
    t=f/FPS; b=BG.copy(); cz=ease(GELO,GELO+.35,t)*(1-ease(MUDA,MUDA+.4,t)); q=min(t,GELO) if t<MUDA else GELO-(t-MUDA)*1.6
    xa=ease(XQ,XQ+.4,t)*(1-ease(DM,DM+.5,t)); b=b*(1-XAD*xa*.55)+XAD*xa*.55*np.array([255,176,110],'f4')
    if t<SOME+.4:                                       # etiqueta, fila e notas
        sai=ease(SOME,SOME+.35,t)
        for i,(x,y,k) in enumerate(GX):
            e=ease(T[4]-.25+i*.07,T[4]+.3+i*.07,t)
            if e: paste(b,GEN[k],x+(-260 if x<540 else 260)*(1-e+sai),y-10*abs(sin(5*q+i)),1.,1-sai)
        u=max(0,1-t/CAI); y=480-900*u*u; qk=max(0,1-(t-CAI)/.45)*sin(26*(t-CAI)) if t>CAI else 0; tre=sin(75*t)*9*(T[16]-.05<t<MUDA); k=1+.05*sin(2*pi*.5*t)*(cz<.5)-.12*cz+.25*max(0,1-abs(t-MUDA-.1)/.12)
        s=TG[int(t>=T[16]-.05)] if t<MUDA else NUM[min(7,int((t-MUDA)/.09))]
        paste(b,GL,540,480,1.1,.5*(1-sai),True); paste(b,rot(s,-6+3*sin(1.8*q)+8*qk+tre*.4),540+tre,y+26*qk,k*(1-sai),1)
        for i,(a,h,w,g,r) in enumerate(R[:36]):         # notas voam da fila para o preco; quando ele muda, voltam
            t0=T[6]-.25+a*(GELO+.5-T[6]); m=(q-t0)/.95; x,y0,_=GX[i%4]
            if 0<m<1 and t>t0: paste(b,NT[int(q*9+i*4)%15],x+(540-x)*m+(h-.5)*120*sin(pi*m),y0-60+(520-y0+60)*m-130*sin(pi*m),.8*(1-.35*m),min(1,6*m,6*(1-m))*(1-sai))
        if t>MUDA:
            for a,h,w,g,r in R[:40]: m=(t-MUDA)/(.5+.5*g); paste(b,SPK,540+cos(a*2*pi)*(120+480*h)*m**.6,480+sin(a*2*pi)*(80+300*h)*m**.6,1+w*1.3,max(0,1-m),True)
    if cz: b=b*(1-cz)+((b@np.array([.114,.587,.299],'f4'))[...,None]*np.array([.8,.66,.6],'f4'))*cz
    k=pop(T[11]-.05,MUDA-.05,t)                          # a pergunta e a unica coisa com cor no mundo parado
    if k: paste(b,GL,860,430,1.0*k,.9,True); paste(b,rot(Q,8*sin(3*t)),870,410,k*.8); paste(b,PERG,470,690,pop(T[13]-.1,MUDA-.05,t))
    if SOME+.1<t<XQ+.45:                                # sorte: dados
        o=ease(XQ,XQ+.3,t)
        for i,x in enumerate((370,710)):
            z=t-SOME-.15-i*.08
            if z>0: rola=t<T[21]; y=480-260*abs(cos(5.2*z))*np.exp(-1.6*z); paste(b,rot(DD[int(t*11+i*3)%6 if rola else (0,5)[i]],(1-2*i)*520*np.exp(-2.6*z)),x,y,.92*(1+.4*o),1-o)
        k=ease(T[19],T[19]+.25,t)*(1-o); n=int(460*k)     # nao e sorte: risco vermelho
        if n: 
            p1=(540-n,int(480+.42*n)); p2=(540+n,int(480-.42*n)); cv2.line(b,p1,p2,(28,10,8),40,cv2.LINE_AA); cv2.line(b,p1,p2,(84,62,238),24,cv2.LINE_AA)
    k=pop(XQ,PORTA+.12,t)                               # tecnica: xadrez
    if k: paste(b,GL,540,500,1.2*k,1,True); y=505-60*np.exp(-6*(t-XQ))+6*sin(4*t); paste(b,REI,540,y,k*1.12)
    a=ease(PORTA,PORTA+.3,t)*(1-ease(DM-.1,DM+.2,t))      # porta
    if a:
        ab=ease(T[25]-.1,T[27]+.15,t); d=b.copy(); cv2.rectangle(d,(FX-24,FY-24),(FX+FW+24,FY+FH),(28,10,8),-1); cv2.rectangle(d,(FX-16,FY-16),(FX+FW+16,FY+FH),(214,120,62),-1)
        g=np.linspace(1,.72,FH,dtype='f4')[:,None,None]; d[FY:FY+FH,FX:FX+FW]=np.array([176,232,255],'f4')*g
        w=max(6,FW*cos(ab*1.25)); e=70*sin(ab*1.25); M=cv2.getPerspectiveTransform(np.float32([[0,0],[FW,0],[FW,FH],[0,FH]]),np.float32([[FX,FY],[FX+w,FY-e],[FX+w,FY+FH+e*.6],[FX,FY+FH]])); l=cv2.warpPerspective(FOL,M,(1080,1920)); d=l[...,:3]*(1-.35*ab)+d*(1-l[...,3:])
        d+=LUZ*ab*.5*np.array([90,150,175],'f4'); paste(d,OURO,540,620,1.6,.4*ab,True); paste(d,v.CR,598,560,1.7+.08*sin(5*t),ease(.55,.95,ab))
        for x,h,s,g,r in R[:30]: m=(t*.5+h)%1; paste(d,STAR,540+(x-.5)*(300+500*m),900-620*m,.8+1.4*s,ab*sin(pi*m),True)
        b=b*(1-a)+d*a
    if t>DM:                                            # direct
        k=pop(DM,99,t); n=0 if t<T[31] else min(8,1+int((t-T[31])/max(.03,(T[32]-T[31])/8))); env=t>=T[33]+.05; paste(b,GL,540,510,1.4*k,.7,True); paste(b,CT[9 if env else n],540,500,k*(1+.05*max(0,1-abs(t-T[33]-.15)/.12)))
        if env:
            for i,(x,h,s,g,r) in enumerate(R[:24]):
                m=(t-T[33]-.1-g*1.6)/1.5
                if 0<m<1: paste(b,v.HEART,680+(x-.5)*420+20*sin(6*m+i),470-420*m*(.6+.6*h),.08+.13*s,1-m)
    im0=max(0,1-(t-CAI)/.35) if t>CAI else 0; im1=max(0,1-(t-MUDA)/.3) if t>MUDA else 0; j=max(im0,im1*.6)
    if j: b=cv2.warpAffine(b,np.float32([[1,0,9*j*sin(80*t)],[0,1,22*j*cos(62*t)]]),(1080,1920),borderMode=cv2.BORDER_REFLECT)
    x=int(round((t-V)*FPS)); o=float(MOUTH[x]) if 0<=x<len(MOUTH) else 0.
    PF=[(round(p*FPS),k) for p,k in POSES]; k=[q for a,q in PF if a<=f][-1]; near=min((f-a for a,_ in PF[1:]),key=abs); sq,hop,pp=c.popcurve(near)
    im=c.place(c.pose(k,t,DUR,0<=x<len(MOUTH)-4,c.blink_at(f,BL),o,.5+.4*sin(f*.9),pp),sq,hop+26*im0); g=c.outline(im,True); b=g[...,:3]+b*(1-g[...,3:])
    for n,(g,s) in enumerate(zip(GR,CAP)):
        t0=T[g[0][0]]-.03; prox=GR[n+1][0][0] if n+1<len(GR) else len(T); t1=min(T[prox]-.03 if prox<len(T) else 99,WT[prox-1][2]+V+.35)
        if t0<=t<t1: j=max(i for i,(w,_) in enumerate(g) if i==0 or T[w]-.03<=t); paste(b,s[j],540,842,float(np.interp(t-t0,[0,.07,.14],[.8,1.06,1])))
    if t>WT[-1][2]+V+.35: paste(b,FIMC,540,842,pop(WT[-1][2]+V+.35,99,t)*(1+.03*sin(2*pi*1.2*t)))
    return c.u8(b)
def audio():
    sr=44100; n=int(DUR*sr); tm=np.arange(n)/sr; m=np.zeros(n+sr*2); s=np.zeros(n); hz=lambda k:440*2**((k-69)/12); r=np.random.default_rng(1)
    def put(a,at,x):
        i=int(at*sr); q=min(len(x),len(a)-i)
        if q>0: a[i:i+q]+=x[:q]
    B=.6; q=np.arange(int(1.2*sr))/sr; d=np.arange(int(.3*sr))/sr; kick=np.sin(2*pi*(48*d+9*(1-np.exp(-d*30))/3))*np.exp(-d*11); hat=np.diff(r.normal(size=int(.05*sr)),append=0)*np.exp(-np.arange(int(.05*sr))/sr*90)
    pluck=lambda k,g,dec=4:g*sum(a*np.sin(2*pi*hz(k)*h*q)*np.exp(-q*dec*h**.7) for h,a in((1,1),(2,.5),(3,.25),(4,.12)))*np.minimum(q/.004,1)
    for i in range(int(DUR/B)+1):                       # Am F C G, 100 bpm
        a=((45,57,60,64),(41,57,60,65),(48,55,60,64),(43,55,59,62))[i//4%4]; put(m,i*B,.8*kick)
        for j in(0,.5): put(m,(i+j)*B,pluck(a[0],.42,3)); put(m,(i+j+.25)*B,.1*hat); put(m,(i+j)*B,pluck(a[1+(i*2+int(j*2))%3]+12,.2))
    m=m[:n]*(1-.85*np.interp(tm,[GELO,GELO+.15,MUDA-.05,MUDA],[0,1,1,0]))       # o mundo para, a musica tambem
    fx=lambda f0,f1,L,g:g*np.sin(2*pi*(f0*np.arange(int(L*sr))/sr+(f1-f0)/2/L*(np.arange(int(L*sr))/sr)**2))*np.exp(-np.arange(int(L*sr))/sr*4/L)
    ding=lambda ks,at,g=.16:[put(s,at+i*.07,g*np.sin(2*pi*hz(k)*q)*np.exp(-q*4)) for i,k in enumerate(ks)]
    put(s,CAI,fx(110,35,.6,1.3)); put(s,GELO,fx(900,120,.35,.3)); put(s,T[16],.35*r.normal(size=int(.12*sr))*np.exp(-np.arange(int(.12*sr))/sr*40)); put(s,MUDA,fx(120,45,.4,.8)); ding((81,85,88,93),MUDA)
    for i in range(9): ding((96+i%3,),T[6]+i*(GELO-T[6])/9,.07)
    for at in(T[11],T[13],SOME+.15,XQ,DM): put(s,at,fx(380,900,.13,.32))
    for i in range(8): put(s,T[31]+i*(T[32]-T[31])/8,fx(1500,1100,.03,.2))
    ding((76,81,85,88),T[25],.12); ding((88,93),T[33]+.05,.2)
    a=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',VOZ,'-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True,check=True).stdout,'f4'); vz=np.zeros(n); put(vz,V,a*(.85/abs(a).max()))
    x=(vz+m/abs(m).max()*.17+s*.4)*np.clip(tm/.05,0,1)*np.clip((DUR-tm)/.8,0,1)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-f','f32le','-ar',str(sr),'-ac','1','-i','-','-af','loudnorm=I=-15:TP=-1.5','-ar','48000','/tmp/r3.wav'],input=np.tanh(x).astype('f4').tobytes(),check=True)
if __name__=='__main__':
    if len(sys.argv)==2:
        for f in sys.argv[1].split(','): cv2.imwrite(f'/tmp/r3_{f}.png',frame(int(f)))
    elif len(sys.argv)==3:
        i=int(sys.argv[2]); p=c.enc(f'/tmp/r3_{i}.mp4',c.X264)
        for f in range(N*i//4,N*(i+1)//4): p.stdin.write(frame(f).tobytes())
        p.stdin.close(); assert p.wait()==0
    else:
        ps=[subprocess.Popen([sys.executable,__file__,'parte',str(i)]) for i in range(4)]; audio(); assert all(p.wait()==0 for p in ps)
        open('/tmp/r3.txt','w').write(''.join(f"file '/tmp/r3_{i}.mp4'\n" for i in range(4)))
        subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i','/tmp/r3.txt','-i','/tmp/r3.wav','-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart',HERE+'/negociar_story.mp4'],check=True)
