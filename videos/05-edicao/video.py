"""Video 05: ele edita o mundo com a mao. Voz: voz.mp3 + ../02-nunca-recebi/tempos.py <modelo> . 51"""
import sys,os,json,subprocess,importlib.util
from math import sin,cos,pi
HERE=os.path.dirname(os.path.abspath(__file__)); sp=importlib.util.spec_from_file_location('v04',HERE+'/../04-estalo/video.py'); v4=importlib.util.module_from_spec(sp); sp.loader.exec_module(v4); v3,v=v4.v3,v4.v
import cv2,numpy as np
c,paste,text,pop,ease,font,img,rot,el,po,rr=v.c,v.paste,v.text,v.pop,v.ease,v.font,v3.img,v3.rot,v4.el,v4.po,v4.rr; AZ,BR,ESC=v.AZ,v.BR,v.ESC
W,H,FPS,V=1080,1920,30,.35; VOZ=HERE+'/voz.mp3'
WT=[(w,e-.12 if w=='e' and e-a>.35 else a,e) for w,a,e in json.load(open(HERE+'/tempos.json'))]      # o "e" vem colado a pausa anterior
T=[a+V for _,a,_ in WT]; F=[e+V for _,_,e in WT]; DUR=round(F[-1]+3.0,1); N=int(DUR*FPS)
GR=[[(0,'EU TÔ'),(2,'NA TERRA.')],[(4,'AGORA,')],[(5,'TÔ'),(6,'NA LUA.')],[(8,'TÁ VENDO')],[(10,'ESSE'),(11,'TANQUE?')],[(12,'EU'),(13,'DESMONTO')],[(14,'E'),(15,'MONTO')],[(16,'DE NOVO.')],[(18,'EU PUXO'),(20,'O SOL')],[(22,'E PUXO'),(24,'A LUA.')],[(26,'TENTOU'),(27,'ME BATER?')],[(29,'EU PARO'),(31,'O TEMPO')],[(33,'DESMONTO'),(34,'ELE')],[(35,'E MONTO')],[(37,'DE NOVO.')],[(39,'PARECE')],[(40,'MÁGICA…')],[(41,'MAS É')],[(43,'EDIÇÃO.')],[(44,'QUER'),(45,'APRENDER')],[(46,'A EDITAR'),(48,'ASSIM?')],[(49,'MANDA')],[(50,'MENSAGEM.')]]
CAP=[[text([(w,AZ if i==j else BR) for i,(_,w) in enumerate(g)],82,11) for j in range(len(g))] for g in GR]
SNAP=[(T[4]-.3,1),(T[8]-.28,3),(T[18]-.28,0),(T[40]-.12,1),(T[40]+.24,2),(T[40]+.6,3),(T[41]-.12,9)]        # mundo 9 = editor
CAI,DES,MON,BUM=T[11]-.05,T[13],T[14]-.05,F[17]-.08; SOL0,LUA0=T[19],T[23]; GELO=T[30]+.05; DE2,MO2,VOLTA=T[33]+.02,T[35]-.02,T[38]+.02; DM=T[49]-.12
POSES=[(0,2),(SNAP[0][0]-.2,1),(SNAP[0][0]+.5,2),(SNAP[1][0]-.2,1),(DES-.1,2),(MON,1),(T[22]-.05,2),(T[26]-.1,0),(GELO-.12,1),(DE2-.08,2),(MO2,1),(VOLTA+.1,3),(SNAP[3][0]-.2,1),(T[41]+.3,2),(T[44]-.1,3),(T[49]-.1,1)]
MAO,MAOD=(322,1335),(758,1335); R=v4.R
# ---------- terra: ceu e chao separados, para o sol e a lua passarem por tras dos montes
DIA=[(70,160,245),(190,230,255),(190,230,255)]; ceu=v4.tela(DIA,lambda d,S:0); CHAO=(np.abs(v4.WD[0]-ceu).max(2)>3).astype('f4')[...,None]; CHAO=cv2.GaussianBlur(CHAO,(0,0),.8)[...,None]
POR=v4.tela([(70,50,130),(240,110,80),(255,196,110)],lambda d,S:0); NOI=v4.tela([(5,8,30),(22,30,84),(52,66,140)],lambda d,S:[el(d,S,a*W,b*930,1+2.2*q**3,1+2.2*q**3,(230,235,255)) for a,b,q in np.random.default_rng(4).random((170,3))])
JAN=np.zeros((H,W),'f4')
for x in(110,270,850):
    for a in(-38,38): cv2.rectangle(JAN,(x+a-14,880),(x+a+14,908),1,-1)
JAN=(JAN+1.1*cv2.GaussianBlur(JAN,(0,0),16))[...,None]
def lua_(d,S):
    el(d,S,130,130,122,122,(238,242,255))
    for x,y,r in((90,90,24),(165,120,30),(110,175,20),(175,190,14),(150,60,12)): el(d,S,x,y,r,r,(200,208,232))
LUA=img(260,260,lua_)
def raio(b,p,q,t,cor=(255,214,130)):                 # fio de energia da mao ate a coisa
    n=14; u=np.linspace(0,1,n); j=sum(np.sin(u*k*pi)*np.sin(t*w+k)*a for k,w,a in((2,17,16),(5,29,9),(9,41,6)))*np.sin(u*pi); L=np.hypot(q[0]-p[0],q[1]-p[1])+1
    pts=np.stack([p[0]+(q[0]-p[0])*u-(q[1]-p[1])/L*j,p[1]+(q[1]-p[1])*u+(q[0]-p[0])/L*j],1); l=np.zeros((H//4,W//4),'f4'); cv2.polylines(l,[np.int32(pts/4)],False,1,4,cv2.LINE_AA); b+=cv2.resize(cv2.GaussianBlur(l,(0,0),4),(W,H))[...,None]*np.array(cor,'f4')*1.5
    cv2.polylines(b,[np.int32(pts)],False,(255,255,255),6,cv2.LINE_AA); paste(b,v.SPK,*q,3.2,1,True)
def terra(t):
    s=ease(SOL0+.12,T[21]+.4,t); m=ease(LUA0+.1,T[25]+.35,t); por=ease(.15,.85,s); noi=ease(T[21]+.1,T[25]+.1,t)
    b=(ceu*(1-por)+POR*por)*(1-noi)+NOI*noi; sx,sy=250+90*sin(pi*s*.5),320+860*s*s; mx,my=820,1060-720*m
    if s<1: paste(b,v4.SOL,sx,sy,1.2,1,True); cv2.circle(b,(int(sx),int(sy)),92,(120-70*s,226-50*s,255),-1,cv2.LINE_AA)
    if m>0: paste(b,v.GL,mx,my,.9,.8,True); paste(b,LUA,mx,my)
    if noi<1:
        for i,(x,y,k) in enumerate(((120,430,1.1),(660,480,1.4),(960,330,.9))): paste(b,v4.NUV,(x+min(t,99)*46*(1+.3*i))%(W+360)-180,y,k,.95*(1-noi))
    g=v4.WD[0]*(1-por*.35*np.array([1,.55,.2],'f4')); g=g*(1-noi)+v4.WD[0]*noi*np.array([.52,.34,.27],'f4')+JAN*noi*np.array([90,190,255],'f4'); b=b*(1-CHAO)+g*CHAO
    if noi>0:
        q=min(t,GELO) if t<VOLTA else t
        for a,h,k,w,_ in R[:26]: paste(b,v.SPK,a*W+30*sin(q*1.3+w*9),1050+h*760+24*sin(q*1.7+a*9),.5+.7*k,noi*(.35+.5*sin(3*q+w*20)),True)
    if SOL0<t<T[21]+.35: raio(b,MAO,(sx,sy+100),t)
    if LUA0<t<T[25]+.4: raio(b,MAOD,(mx,my+122),t,(255,190,150))
    return b
# ---------- tanque
VD,VE,VC=(74,98,58),(52,70,44),(112,140,82)
def ctr(w,h,f): n=int(np.hypot(w,h))+16; return img(n,n,lambda d,S:f(d,S,n/2,n/2))
def esteira(d,S,x,y):
    for g,q in((8,ESC),(0,(58,60,66))): rr(d,S,x-305-g,y-72-g,x+305+g,y+72+g,72+g,q)
    for i in range(17): rr(d,S,x-262+i*32,y-72,x-248+i*32,y-60,2,(92,96,104)); rr(d,S,x-262+i*32,y+60,x-248+i*32,y+72,2,(92,96,104))
    rr(d,S,x-285,y-52,x+285,y+52,52,(30,32,40))
def roda(d,S,x,y): el(d,S,x,y,50,50,ESC); el(d,S,x,y,43,43,VE); el(d,S,x,y,30,30,VC); [el(d,S,x+19*cos(i*pi/3),y+19*sin(i*pi/3),4.5,4.5,ESC) for i in range(6)]; el(d,S,x,y,8,8,ESC)
def casco(d,S,x,y):
    for g,q in((8,ESC),(0,VD)): po(d,S,[(x-330-g,y+58+g),(x-300-g,y-30-g),(x-180,y-62-g),(x+230,y-62-g),(x+335+g*1.4,y+10),(x+290+g,y+58+g)],q)
    po(d,S,[(x-296,y-24),(x-180,y-54),(x+226,y-54),(x+300,y-8)],VC); [el(d,S,x-250+i*90,y+30,6,6,ESC) for i in range(6)]
def torre(d,S,x,y):
    for g,q in((8,ESC),(0,VD)): po(d,S,[(x-160-g,y+62+g),(x-140-g,y-30-g),(x-80,y-62-g),(x+90,y-62-g),(x+160+g,y+14),(x+146+g,y+62+g)],q)
    po(d,S,[(x-132,y-24),(x-78,y-54),(x+86,y-54),(x+130,y-8)],VC); po(d,S,[(x-60+a*.7,y+4+b*.7) for a,b in((0,10),(26,36),(52,0),(78,36),(104,10),(92,66),(12,66))],AZ)
def cano(d,S,x,y): rr(d,S,x-178,y-26,x+130,y+26,8,ESC); rr(d,S,x-170,y-18,x+130,y+18,5,VD); rr(d,S,x-170,y-14,x+130,y-5,3,VC); rr(d,S,x+108,y-40,x+178,y+40,10,ESC); rr(d,S,x+116,y-32,x+170,y+32,6,VE)
def tampa(d,S,x,y): rr(d,S,x-62,y-22,x+62,y+26,16,ESC); rr(d,S,x-54,y-14,x+54,y+20,11,VC)
def antena(d,S,x,y): d.line([x*S,(y+72)*S,x*S,(y-60)*S],fill=ESC,width=10*S); el(d,S,x,y-64,13,13,ESC); el(d,S,x,y-64,8,8,(240,80,90))
def paraf(d,S,x,y): po(d,S,[(x+20*cos(i*pi/3),y+20*sin(i*pi/3)) for i in range(6)],ESC); po(d,S,[(x+14*cos(i*pi/3),y+14*sin(i*pi/3)) for i in range(6)],(206,214,230)); el(d,S,x,y,5,5,ESC)
PF_=ctr(40,40,paraf); RO=ctr(100,100,roda)
TQ=[(ctr(640,170,esteira),(0,115),(0,232),0)]+[(RO,(-228+114*i,115),(-400+200*i,96+26*(i%2)),200+90*i) for i in range(5)]+[(ctr(690,150,casco),(0,10),(-70,-30),-7),(ctr(380,100,cano),(300,-88),(300,-150),-24),(ctr(350,160,torre),(-10,-98),(-90,-190),12),(ctr(140,70,tampa),(-40,-182),(210,-262),-28),(ctr(50,170,antena),(-150,-226),(-400,-190),30)]
def tanque(b,t):
    if t<CAI-.3 or t>SNAP[2][0]+.4: return
    y0=560-900*max(0,(CAI-t)/.3)**2+16*max(0,1-(t-CAI)/.4)*sin(22*(t-CAI))*(t>CAI); x0=505; u=np.clip((t-DES)/.42,0,1); ab=1-(1-u)**3
    paste(b,v.GL,x0+20,y0,1.5,.5+.3*ab,True)
    if t>CAI and t<SNAP[2][0]: raio(b,MAO if not DES<t<MON else (MAO if int(t*8)%2 else MAOD),(x0-60,y0+200),t)
    rec=60*max(0,1-(t-BUM)/.25) if t>BUM else 0
    for i,(s,(hx,hy),(ex,ey),an) in enumerate(TQ):
        w=np.clip((t-MON-i*.062)/.15,0,1)**2; k=ab*(1-w); fl=sin(t*3+i*1.7)*12*k
        paste(b,rot(s,an*k+(fl*.6)),x0+hx+(ex-hx)*k-(rec if i==7 else rec*.3),y0+hy+(ey-hy)*k+fl)
        z=(t-MON-i*.062-.15)/.14
        if 0<z<1: paste(b,v.SPK,x0+hx,y0+hy,7*(1-z)+2,1-z,True)
    if ab and t<MON+.5:
        for i,(a,h,q,g,_) in enumerate(R[:16]): m=ab*(1-ease(MON,MON+.45,t)); paste(b,rot(PF_,t*200+i*40),x0+(a-.5)*980*m,y0+(h-.5)*560*m,(.7+.6*q)*min(1,m*3))
    if t>BUM: paste(b,BUMS,880,440,pop(BUM,BUM+.45,t)*.9)
BUMS=v4.tec('BUM!',(255,150,60))
# ---------- quem tenta bater
CO,CA,PE=(196,52,66),(44,46,64),(226,172,132)
def cabeca(susto):
    def f(d,S,x,y):
        el(d,S,x,y,118,116,ESC); el(d,S,x,y,109,107,CO); el(d,S,x-12,y+12,84,80,ESC); el(d,S,x-12,y+12,77,73,PE)
        for a in(-44,18):
            if susto: el(d,S,x+a,y+2,22,24,BR); el(d,S,x+a,y+2,7,8,ESC)
            else: el(d,S,x+a,y+10,10,13,ESC)
        if susto: el(d,S,x-14,y+52,15,20,(90,20,34))
        else: d.line([(x-70)*S,(y-22)*S,(x-28)*S,(y-4)*S],fill=ESC,width=11*S); d.line([(x+40)*S,(y-22)*S,(x+2)*S,(y-4)*S],fill=ESC,width=11*S); rr(d,S,x-42,y+44,x+14,y+62,6,ESC); rr(d,S,x-37,y+48,x+9,y+58,3,BR)
    return ctr(240,240,f)
def tronco(d,S,x,y): rr(d,S,x-92,y-140,x+92,y+140,50,ESC); rr(d,S,x-84,y-132,x+84,y+132,43,CO); rr(d,S,x-52,y+24,x+52,y+88,16,(162,38,54)); d.line([(x-20)*S,(y-128)*S,(x-24)*S,(y-60)*S],fill=BR,width=6*S); d.line([(x+20)*S,(y-128)*S,(x+24)*S,(y-60)*S],fill=BR,width=6*S)
def braco(d,S,x,y): rr(d,S,x-38,y-122,x+38,y+76,36,ESC); rr(d,S,x-30,y-114,x+30,y+70,29,(214,66,78)); el(d,S,x,y+84,47,45,ESC); el(d,S,x,y+84,39,37,PE); [d.line([(x+a)*S,(y+92)*S,(x+a)*S,(y+114)*S],fill=ESC,width=5*S) for a in(-16,0,16)]
def perna(d,S,x,y): rr(d,S,x-42,y-140,x+42,y+110,30,ESC); rr(d,S,x-34,y-132,x+34,y+104,24,CA); rr(d,S,x-72,y+88,x+46,y+142,24,ESC); rr(d,S,x-64,y+95,x+38,y+126,16,(240,240,248)); rr(d,S,x-64,y+122,x+38,y+134,5,CO)
CB,CS=cabeca(0),cabeca(1); TR,BC,PN=ctr(200,300,tronco),ctr(100,270,braco),ctr(130,300,perna)
cinza=lambda s,k:s if k<=0 else np.dstack([s[...,:3]*(1-k)+(s[...,:3]@np.array([.114,.587,.299],'f4'))[...,None]*np.array([.86,.74,.7],'f4')*k,s[...,3:]])
def inimigo(b,t):
    if t<T[26]-.3 or t>SNAP[3][0]+.05: return
    q=min(t,GELO) if t<VOLTA else GELO+t-VOLTA; foge=max(0,t-VOLTA-.28); X=985+480*(1-ease(T[26]-.3,T[28]-.05,q))+2600*foge**2; and_=1-ease(T[28]-.1,T[28]+.05,q) if t<VOLTA else (foge>0)*1.; sw=sin(q*22)*32*and_; bob=-abs(sin(q*22))*26*and_
    so=ease(T[28]-.02,GELO+.02,q)**2.2; Y=1500+bob; pr=t<MO2
    # nome: sprite, casa(x,y,ang), peca no ar(x,y,ang), casa trocada
    P=[(BC,(X+66,Y-170,26+sw),(850,420,50),(X-52,Y+150,8+sw)),(PN,(X+44,Y+165,-sw),(800,676,-34),(X+100,Y-150,150-sw)),(PN,(X-46,Y+165,sw),(290,676,32),(X+48,Y+165,-sw)),(TR,(X,Y-110,4*so),(540,600,-14),(X,Y-110,0)),
       (CB if t<VOLTA else CS,(X-6-14*so,Y-350,6*so),(540,370,18),(X-6,Y-345,180)),(BC,(X+20-150*so,Y-225+10*so,70-160*so),(250,420,-60),(X-96,Y-170,-150+sw))]
    e=1-(1-np.clip((t-DE2)/.45,0,1))**3; cz=ease(GELO,GELO+.12,t)*(1-e)*.85
    if GELO-.3<t<GELO+.2:
        for i in range(5): x=int(X-60+i*14); y=int(Y-290+i*34); cv2.line(b,(x+60,y),(x+190,y-4),(255,255,255),5,cv2.LINE_AA)
    for i,(s,h,a,z) in enumerate(P):
        k=np.clip((t-MO2-i*.075)/.17,0,1)**2; A=[p+(r-p)*e for p,r in zip(h,a)]; fl=e*(1-k); x,y,g=[p+(r-p)*k for p,r in zip(A,z)]
        if fl>.05: paste(b,v.GL,x,y,.42,.8*fl,True)
        paste(b,cinza(rot(s,g+10*fl*sin(t*2.6+i)),cz),x,y+14*fl*sin(t*3+i*1.3))
        j=(t-MO2-i*.075-.17)/.14
        if 0<j<1: paste(b,v.SPK,x,y,7*(1-j)+2,1-j,True)
    if t>VOLTA: paste(b,SUS,X-30,Y-560,pop(VOLTA,VOLTA+.7,t))
SUS=text([('?!',(255,214,70))],150,14)
def relogio(d,S):
    el(d,S,210,210,204,204,ESC); el(d,S,210,210,192,192,(46,124,246)); el(d,S,210,210,164,164,(246,248,255)); [d.line([(210+cos(i*pi/6)*150)*S,(210+sin(i*pi/6)*150)*S,(210+cos(i*pi/6)*(122 if i%3==0 else 136))*S,(210+sin(i*pi/6)*(122 if i%3==0 else 136))*S],fill=ESC,width=(12 if i%3==0 else 6)*S) for i in range(12)]
REL=img(420,420,relogio)
# ---------- editor de video
def boneco(b,k,t,ps,o=0.,sq=0.,hop=0.,talk=False,bl=0.,pp=0.,w=.5):
    g=c.outline(c.place(c.pose(ps,t,DUR,talk,bl,o,w,pp),sq,hop),True); return g[...,:3]+b*(1-g[...,3:])
def mini(k,ps,t):
    b=terra(t) if k==0 else v4.mundo(k,t)
    if k==3: tanque(b,t)
    b=boneco(b,k,1,ps); inimigo(b,t); return cv2.resize(b[330:1410] if k==3 else b[600:1680],(484,484),interpolation=cv2.INTER_AREA).clip(0,255)
TH=[mini(1,2,1.),mini(3,2,DES+.5),mini(0,1,SOL0+.35),mini(0,1,GELO+.01),mini(2,2,1.)]; NOM=['LUA','TANQUE','SOL','SOCO','MAR']; COR=[(120,110,220),(100,140,80),(236,150,60),(204,70,86),(40,140,200)]
def base(d,S):
    d.rectangle([0,0,W*S,H*S],fill=(20,22,34)); d.rectangle([0,0,W*S,226*S],fill=(30,33,50)); [el(d,S,60+i*44,186,13,13,q) for i,q in enumerate(((255,96,92),(255,190,66),(70,204,96)))]; d.text((W/2*S,186*S),'edição do Rei',font=font(36*S,'Bold'),fill=(170,178,210),anchor='mm')
    d.rectangle([0,948*S,W*S,1012*S],fill=(30,33,50)); [d.line([x*S,(990 if x%200 else 972)*S,x*S,1010*S],fill=(110,118,150),width=3*S) for x in range(0,W,40)]
    for i in range(5): d.rectangle([0,(1030+i*178)*S,W*S,(1192+i*178)*S],fill=(28,31,47))
EDB=v4.tela([(20,22,34)]*2,base)
def pista(r):
    L=2600; g=np.random.default_rng(r+3); a=np.zeros((150,L,3),'f4'); a[:]=(47,31,28); x=0; i=r
    while x<L-160:
        w=int(g.integers(230,470)); w=min(w,L-x-10); k=i%5; q=np.array(COR[k][::-1],'f4') if r<3 else np.array([(150,170,60),(200,110,150)][r-3],'f4'); cv2.rectangle(a,(x+4,4),(x+w-4,146),[float(z) for z in q],-1)
        if r<3:
            m=cv2.resize(TH[k],(96,96)); 
            for j in range(x+10,x+w-104,102): a[46:142,j:j+96]=m
            l=text([(NOM[k],BR)],28,3,'Bold'); paste(a,l,x+20+l.shape[1]/2,24)
        else:
            for j in range(x+14,x+w-12,9): z=int(8+52*abs(sin(j*.031)*sin(j*.17+r)*sin(j*.007+1))+g.random()*10); cv2.line(a,(j,75-z),(j,75+z),(255,255,255),4)
        x+=w; i+=1
    return a
PI=[pista(r) for r in range(5)]; CT=[v3.cartao(i,0,'QUERO EDITAR',46) for i in range(13)]+[v3.cartao(12,1,'QUERO EDITAR',46)]
def editor(t):
    b=EDB.copy(); a=t-SNAP[-1][0]
    for r in range(5):
        x=int(a*150+r*260)%1500; e=1-(1-min(1,max(0,a-.1-r*.06)/.4))**3; o=int(1080*(1-e)); s=PI[r][:,x:x+W-o]; b[1036+r*178:1186+r*178,o:o+s.shape[1]]=s
    i=int(a/.42)%5; m=TH[i]; y0=262; b[y0-8:y0+492,88:992]=(12,10,8); b[y0:y0+484,98:982]=cv2.GaussianBlur(cv2.resize(m,(884,884))[200:684],(0,0),14)*.45; b[y0:y0+484,298:782]=m
    cv2.rectangle(b,(98,y0+500),(982,y0+508),(80,62,56),-1); z=int(884*(a*.13%1)); cv2.rectangle(b,(98,y0+500),(98+z,y0+508),(246,124,46),-1); cv2.circle(b,(98+z,y0+504),13,(255,255,255),-1,cv2.LINE_AA)
    cv2.line(b,(180,1000),(180,1920),(90,84,255),6,cv2.LINE_AA); cv2.fillPoly(b,[np.int32([(156,962),(204,962),(204,990),(180,1014),(156,990)])],(90,84,255),cv2.LINE_AA)
    if t>DM:
        k=pop(DM,99,t); n=min(12,1+int((t-DM-.15)/.055)) if t>DM+.15 else 0; env=t>=T[50]+.5; b*=1-.35*min(1,k); paste(b,v.GL,540,510,1.4*k,.7,True); paste(b,CT[13 if env else n],540,505,k*1.12*(1+.05*max(0,1-abs(t-T[50]-.6)/.12)))
        if env:
            for i,(x,h,s,g,r) in enumerate(R[:24]):
                m=(t-T[50]-.55-g*1.2)/1.4
                if 0<m<1: paste(b,v.HEART,700+(x-.5)*420+20*sin(6*m+i),470-420*m*(.6+.6*h),.08+.13*s,1-m)
    return b
def mundo(k,t):
    if k==0: return terra(t)
    if k==9: return editor(t)
    b=v4.mundo(k,t)
    if k==3: tanque(b,t)
    return b
ENV=c.envelope(VOZ,None); MOUTH,_=c.timeline(ENV); BL=[30,84,140,200,262,318,420,470,560,620,690]; FIMC=text([('Manda',BR),('MENSAGEM',AZ)],82,11)
def frame(f):
    t=f/FPS; fe=[(s,k) for s,k in SNAP if s<=t]; s,k=fe[-1] if fe else (-9,0); ak=fe[-2][1] if len(fe)>1 else 0; a=t-s; b=mundo(k,t)
    if fe: b=v4.troca(b,lambda:mundo(ak,t),a,.34 if len(fe) not in(4,5) else .28,t)
    tr=[(CAI,.35,1),(BUM,.3,.9),(MO2+.6,.2,.6)]; j=max([q*max(0,1-(t-z)/d) for z,d,q in tr if t>=z]+[0])
    if j: b=cv2.warpAffine(b,np.float32([[1,0,9*j*sin(80*t)],[0,1,22*j*cos(62*t)]]),(W,H),borderMode=cv2.BORDER_REFLECT)
    cz=ease(GELO,GELO+.12,t)*(1-ease(VOLTA,VOLTA+.2,t))   # o tempo para
    if cz: b=b*(1-cz)+((b@np.array([.114,.587,.299],'f4'))[...,None]*np.array([1.02,.86,.8],'f4')+12)*cz
    if GELO<=t<GELO+.4: r=2100*((t-GELO)/.4)**1.3+80; b+=np.exp(-((np.hypot(v4.FX-540,v4.FY-1130)-r)/40)**2)[...,None]*np.array([255,225,170],'f4')
    q=pop(T[29]-.12,DE2+.04,t)
    if q:
        paste(b,v.GL,540,520,1.1*q,.8,True); paste(b,REL,540,520,q); z=min(t,GELO)
        for an,l,w in((z*9,86,17),(z*30,132,10)): cv2.line(b,(540,520),(int(540+l*q*sin(an)),int(520-l*q*cos(an))),(28,10,8),w,cv2.LINE_AA)
        cv2.circle(b,(540,520),15,(28,10,8),-1,cv2.LINE_AA)
    x=int(round((t-V)*FPS)); o=float(MOUTH[x]) if 0<=x<len(MOUTH) else 0.
    PF=[(round(p*FPS),i) for p,i in POSES]; ps=[i for p,i in PF if p<=f][-1]; near=min((f-p for p,_ in PF[1:]),key=abs); sq,hop,pp=c.popcurve(near)
    sq+=.035*max(max(0,1-abs(t-z-.04)/.12) for z,_ in SNAP)-.05*max(sin(pi*min(1,max(0,(t-z)/.5)))*(t<z+.5) for z in(SOL0,LUA0)); hop+=26*j; fl=ease(s+.1,s+.7,t) if s>0 else 0
    if s>0: hop+=(95+26*sin(1.9*t))*fl*(k==1)+(34+16*sin(2.2*t))*fl*(k==2)
    if k!=9: b=b*(1-v4.SOMB*(1-min(.6,hop/220)))
    b=boneco(b,k,t,ps,o,sq,hop,0<=x<len(MOUTH)-4,c.blink_at(f,BL),pp,.5+.4*sin(f*.9))
    P=lambda y:1868-hop-(1085-y)*.9*(1+sq); e=pop(s+.1,99,t) if s>0 else 0
    if k==1: paste(b,v4.CAPA,540,P(258),e*.98)
    if k==2: paste(b,v4.MASC,540,P(362),e*.86)
    if k==3: paste(b,v4.OCU,540,P(355)-160*(1-ease(s+.1,s+.4,t)),.8,min(1,e))
    inimigo(b,t)
    for z,_ in SNAP: paste(b,v4.TEC,MAO[0]-40,MAO[1]-130,pop(z-.02,z+.34,t)*.95)
    for n,(g,p) in enumerate(zip(GR,CAP)):
        t0=T[g[0][0]]-.03; pr=GR[n+1][0][0] if n+1<len(GR) else len(T); t1=min(T[pr]-.03 if pr<len(T) else 99,F[pr-1]+.3)
        if t0<=t<t1: i=max(i for i,(w,_) in enumerate(g) if i==0 or T[w]-.03<=t); paste(b,p[i],540,842,float(np.interp(t-t0,[0,.07,.14],[.8,1.06,1])))
    if t>F[-1]+.3: paste(b,FIMC,540,842,pop(F[-1]+.3,99,t)*(1+.03*sin(2*pi*1.2*t)))
    return c.u8(b)
def audio():
    sr=44100; n=int(DUR*sr); tm=np.arange(n)/sr; m=np.zeros(n+sr*2); s=np.zeros(n+sr); r=np.random.default_rng(1); hz=lambda k:440*2**((k-69)/12); L=lambda x:np.arange(int(x*sr))/sr
    def put(a,at,x):
        i=int(at*sr); q=min(len(x),len(a)-i)
        if q>0: a[i:i+q]+=x[:q]
    B=.54; q=L(1.2); d=L(.3); kick=np.sin(2*pi*(48*d+3*(1-np.exp(-d*30))))*np.exp(-d*11); h=np.diff(r.normal(size=int(.05*sr)),append=0)*np.exp(-L(.05)*90); cl=r.normal(size=int(.14*sr))*np.exp(-L(.14)*28)
    pl=lambda k,g,dec=4:g*sum(a*np.sin(2*pi*hz(k)*j*q)*np.exp(-q*dec*j**.7) for j,a in((1,1),(2,.5),(3,.25),(4,.12)))*np.minimum(q/.004,1)
    for i in range(int(DUR/B)+1):
        a=((45,57,60,64),(41,57,60,65),(48,55,60,64),(43,55,59,62))[i//4%4]; put(m,i*B,.8*kick); put(m,i*B,.12*cl*(i%2))
        for j in(0,.5): put(m,(i+j)*B,pl(a[0],.42,3)); put(m,(i+j+.25)*B,.1*h); put(m,(i+j)*B,pl(a[1+(i*2+int(j*2))%3]+12,.2))
    m=m[:n]*(1-.96*np.clip((tm-GELO)/.06,0,1)*np.clip((VOLTA-tm)/.05,0,1))
    sn=np.diff(r.normal(size=int(.09*sr)),append=0)*np.exp(-L(.09)*85)+.7*np.sin(2*pi*2300*L(.09))*np.exp(-L(.09)*120); w=L(.5); wh=np.convolve(r.normal(size=len(w)),np.ones(14)/14,'same')*np.sin(pi*w/.5)**2; boom=np.sin(2*pi*(80*w-55*w*w))*np.exp(-w*7)
    metal=lambda k:(np.sin(2*pi*k*L(.12))+.6*np.sin(2*pi*k*2.76*L(.12))+.3*np.sin(2*pi*k*5.4*L(.12)))*np.exp(-L(.12)*42)
    for a,_ in SNAP: put(s,a,.9*sn); put(s,a,1.3*wh); put(s,a+.02,.7*boom)
    put(s,CAI,1.3*boom); put(s,BUM,1.6*boom); put(s,BUM,.35*r.normal(size=len(w))*np.exp(-w*12))
    for a in(DES,DE2): put(s,a,1.4*wh); [put(s,a+i*.045,.16*metal(1500-i*110)) for i in range(7)]
    for i in range(11): put(s,MON+i*.062+.15,.3*metal(620+40*(i%4)))
    for i in range(6): put(s,MO2+i*.075+.17,.3*np.sin(2*pi*(260+30*i)*L(.08))*np.exp(-L(.08)*50))
    u=L(.8); [put(s,a,.16*np.sin(2*pi*(f0*u+g*u*u))*np.sin(pi*u/.8)) for a,f0,g in((SOL0,520,-230),(LUA0,240,280))]
    put(s,T[28],.9*wh); put(s,GELO,.5*np.sin(2*pi*(420*w-400*w*w))*np.exp(-w*4)); [put(s,T[29]-.05+i*.12,.25*metal(2400)) for i in range(int((GELO-T[29]+.05)/.12)+1)]; put(s,VOLTA,1.2*wh[::-1])
    for i in range(12): put(s,DM+.15+i*.055,.2*np.sin(2*pi*1300*L(.03))*np.exp(-L(.03)*130))
    for ks,a,g in(((76,81,85,88),T[43],.14),((88,93),T[50]+.5,.2)): [put(s,a+i*.07,g*np.sin(2*pi*hz(k)*q)*np.exp(-q*4)) for i,k in enumerate(ks)]
    a=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',VOZ,'-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True,check=True).stdout,'f4'); vz=np.zeros(n); put(vz,V,a*(.85/abs(a).max()))
    x=(vz+m/abs(m).max()*.15+s[:n]*.34)*np.clip(tm/.05,0,1)*np.clip((DUR-tm)/.8,0,1)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-f','f32le','-ar',str(sr),'-ac','1','-i','-','-af','loudnorm=I=-15:TP=-1.5','-ar','48000','/tmp/r5.wav'],input=np.tanh(x).astype('f4').tobytes(),check=True)
if __name__=='__main__':
    if len(sys.argv)==3:
        i=int(sys.argv[2]); p=c.enc(f'/tmp/r5_{i}.mp4',c.X264)
        for f in range(N*i//4,N*(i+1)//4): p.stdin.write(frame(f).tobytes())
        p.stdin.close(); assert p.wait()==0
    else:
        ps=[subprocess.Popen([sys.executable,__file__,'parte',str(i)]) for i in range(4)]; audio(); assert all(p.wait()==0 for p in ps)
        open('/tmp/r5.txt','w').write(''.join(f"file '/tmp/r5_{i}.mp4'\n" for i in range(4)))
        subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i','/tmp/r5.txt','-i','/tmp/r5.wav','-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart',HERE+'/edicao.mp4'],check=True)
