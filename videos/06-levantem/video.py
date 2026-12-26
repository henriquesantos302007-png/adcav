"""Video 06: levantem-se. Voz: voz.mp3 + ../02-nunca-recebi/tempos.py <modelo> . 24"""
import sys,os,json,subprocess,functools,importlib.util
from math import sin,cos,pi
HERE=os.path.dirname(os.path.abspath(__file__)); sp=importlib.util.spec_from_file_location('v04',HERE+'/../04-estalo/video.py'); v4=importlib.util.module_from_spec(sp); sp.loader.exec_module(v4); v3,v=v4.v3,v4.v
import cv2,numpy as np
c,paste,text,pop,ease,font,img,rot,el,po,rr=v.c,v.paste,v.text,v.pop,v.ease,v.font,v3.img,v3.rot,v4.el,v4.po,v4.rr; AZ,BR,ESC=v.AZ,v.BR,v.ESC
W,H,FPS,V=1080,1920,30,.5; VOZ=HERE+'/voz.mp3'; WT=json.load(open(HERE+'/tempos.json')); T=[a+V for _,a,_ in WT]; F=[e+V for _,_,e in WT]; DUR=round(F[-1]+5.2,1); N=int(DUR*FPS); R=v4.R; FX,FY=v4.FX,v4.FY
GR=[[(0,'EU ERA')],[(2,'O MAIS'),(4,'FRACO')],[(5,'DA SALA.')],[(7,'RIRAM.')],[(8,'E FORAM'),(10,'EMBORA.')],[(11,'NINGUÉM')],[(12,'ME VIU'),(14,'TREINAR.')],[(15,'MAS TODO'),(17,'MUNDO')],[(18,'VAI'),(19,'ME VER')],[(21,'CHEGAR.')],[(22,'LEVANTEM-SE.')]]
CAP=[[text([(w,AZ if i==j else BR) for i,(_,w) in enumerate(g)],118 if g[0][0]==22 else 82,12) for j in range(len(g))] for g in GR]
RI,VAI,FECHA,TRE,SOBE,CHEGA,CALA,LEV=T[7]-.05,T[8]-.05,F[10]+.12,T[11]-.05,T[15]-.05,T[21],F[21]+.08,T[22]
POSES=[(0,0),(T[4]-.1,2),(RI,0),(TRE+.1,0),(SOBE,3),(CHEGA-.05,0),(LEV-.05,2)]
RX=(120,90,255)                                        # azul-violeta das sombras (RGB)
SOM=v.blob(420,RX); FG=v.blob(120,(255,150,60)); FA=v.blob(120,(90,140,255)); OLH=v.blob(60,(130,190,255)); PRE=v.blob(200,(6,6,20)); PRE[...,3]=PRE[...,3]
def pedra(d,S):
    d.rectangle([0,985*S,W*S,H*S],fill=(44,46,74))
    for i in range(-12,13): d.line([(540+i*52)*S,985*S,(540+i*330)*S,H*S],fill=(30,31,54),width=5*S)
    for y in(985,1012,1052,1112,1202,1338,1540,1830): d.line([0,y*S,W*S,y*S],fill=(30,31,54),width=5*S)
    for k in range(13):
        for j in range(-1,9): rr(d,S,j*150+(k%2)*75+3,k*78+3,j*150+(k%2)*75+147,k*78+75,6,(33+(j*7+k*5)%9,34+(j*7+k*5)%9,58+(j*7+k*5)%11))
    for g,q in((40,(58,60,94)),(0,(12,12,26))): po(d,S,[(330-g,985)]+[(540+(210+g)*cos(a),470+(270+g)*sin(a)) for a in np.linspace(pi,2*pi,40)]+[(750+g,985)],q)
    for x0,x1,q in((0,120,(64,66,104)),(960,1080,(64,66,104)),(190,270,(52,54,88)),(810,890,(52,54,88))):
        d.rectangle([x0*S,0,x1*S,1010*S],fill=q); d.rectangle([x0*S,0,(x0+18)*S,1010*S],fill=tuple(a+18 for a in q)); d.rectangle([(x0-16)*S,940*S,(x1+16)*S,1022*S],fill=tuple(a+10 for a in q)); d.rectangle([(x0-16)*S,300*S,(x1+16)*S,340*S],fill=tuple(a+10 for a in q))
SALA=v4.tela([(14,14,30),(26,26,48)],pedra); TOC=[(230,560),(850,560),(60,520),(1020,520)]
SUP=img(70,90,lambda d,S:(po(d,S,[(10,20),(60,20),(44,84),(26,84)],ESC),po(d,S,[(17,26),(53,26),(40,78),(30,78)],(120,124,150))))
RACH=np.zeros((H,W),'f4'); g=np.random.default_rng(5)
for i in range(11):
    a=pi*(i+.5)/11*2; x,y=540.,1868.
    for j in range(9): nx,ny=x+cos(a)*110+g.normal()*46,y+sin(a)*42+g.normal()*22; cv2.line(RACH,(int(x),int(y)),(int(nx),int(ny)),1,max(2,9-j),cv2.LINE_AA); x,y=nx,ny
RACH=RACH+1.2*cv2.GaussianBlur(RACH,(0,0),14); RD=np.hypot(FX-540,(FY-1868)*2.4)
@functools.lru_cache(None)
def painel(nv,fo,tit,mal):
    q=(255,96,110) if mal else (120,200,255)
    def f(d,S):
        d.rectangle([20*S,20*S,640*S,430*S],fill=(10,22,60,215),outline=q+(255,),width=4*S); d.rectangle([32*S,32*S,628*S,418*S],outline=q+(120,),width=2*S)
        for x,y,a,b in((8,8,1,1),(652,8,-1,1),(8,442,1,-1),(652,442,-1,-1)): d.line([(x+70*a)*S,y*S,x*S,y*S,x*S,(y+70*b)*S],fill=q+(255,),width=8*S)
        d.text((330*S,78*S),'STATUS',font=font(46*S),fill=q,anchor='mm'); d.line([150*S,112*S,510*S,112*S],fill=q+(160,),width=3*S)
        for y,a,b in((172,'NÍVEL',str(nv)),(262,'FORÇA',str(fo)),(352,'TÍTULO',tit)): d.text((66*S,y*S),a,font=font(44*S,'Bold'),fill=(176,206,244),anchor='lm'); d.text((596*S,y*S),b,font=font((66 if a!='TÍTULO' else 50)*S),fill=BR,anchor='rm')
    return img(660,450,f)
def riso(col,h):
    def f(d,S):
        for g,q,p in((7,ESC,ESC),(0,col,tuple(int(a*1.5) for a in col))):
            for x in(70,118): rr(d,S,x-19-g,250-g,x+19+g,356+g,12,q)
            rr(d,S,36-g,132-g,152+g,280+g,36,q); el(d,S,94,78,60+g,62+g,p)
        if h: po(d,S,[(34,70),(94,-6),(154,70),(120,44),(68,44)],col)
        else: d.pieslice([32*S,12*S,156*S,130*S],180,360,fill=col)
        for x in(70,118): d.arc([(x-14)*S,66*S,(x+14)*S,92*S],190,350,fill=BR,width=6*S)
        d.pieslice([66*S,78*S,122*S,130*S],0,180,fill=BR)
    return img(188,366,f)
GZ=[(riso((74,70,112),0),150,1300,1.25),(riso((60,84,116),1),270,1180,1.),(riso((92,66,96),0),835,1180,1.),(riso((66,72,124),1),950,1300,1.25)]
HA=[rot(text([('HA HA',BR)],s,8),a) for s,a in((74,0),(96,0),(62,0))]
def soldado(k):                                       # 0 espada, 1 lanca e escudo, 2 capuz
    P,B=(12,12,30),(38,36,84)
    def f(d,S):
        def corpo(g,q):
            E=lambda pts:po(d,S,[(150+(x-150)*(1+g/140),260+(y-260)*(1+g/240)) for x,y in pts],q)
            if k==0: rr(d,S,246-g,30-g,262+g,330+g,6,q); rr(d,S,226-g,250-g,282+g,268+g,6,q)
            if k==1: rr(d,S,250-g,10-g,262+g,470+g,5,q); E([(238,60),(256,-6),(274,60)])
            E([(96,250),(204,250),(226,500),(74,500)]); E([(84,190),(216,190),(204,320),(96,320)]); el(d,S,88,206,38+g,34+g,q); el(d,S,212,206,38+g,34+g,q); rr(d,S,226-g,206-g,268+g,300+g,18,q); rr(d,S,34-g,206-g,76+g,312+g,18,q)
            if k==2: E([(150,40),(214,130),(206,206),(94,206),(86,130)])
            else: rr(d,S,104-g,84-g,196+g,190+g,34,q); E([(108,110),(74,30),(130,86)]); E([(192,110),(226,30),(170,86)])
            if k==1: E([(20,220),(110,220),(104,330),(65,384),(26,330)])
        corpo(9,RX); corpo(3,P)
        po(d,S,[(112,214),(188,214),(178,300),(122,300)],B)
        if k==1: po(d,S,[(34,234),(96,234),(92,322),(65,362),(38,322)],B)
        po(d,S,[(114,132),(142,144),(140,154),(116,148)],(190,226,255)); po(d,S,[(186,132),(158,144),(160,154),(184,148)],(190,226,255))
    return img(300,510,f)
SD=[soldado(i) for i in range(3)]; GIG=cv2.resize(soldado(0),(660,1122),interpolation=cv2.INTER_CUBIC)
SL=[(GIG,540,1000,.76,.55,1)]+[(SD[i%3],20+i*104,1010,.52,.15+.05*abs(i-5),0) for i in range(11)]+[(SD[(i+1)%3],x,1130,.82,.5+.06*i,0) for i,x in enumerate((60,215,865,1020))]+[(SD[(i*2)%3],x,1400,1.2,.85+.1*i,0) for i,x in enumerate((110,975))]
NZ=np.zeros((480,270),'f4')
for s,a in((60,.5),(28,.32),(13,.18)): q=g.random((480//s+3,270//s+3)).astype('f4'); q[-3:]=q[:3]; NZ+=a*cv2.resize(q,(270,480),interpolation=cv2.INTER_CUBIC)
def aura(b,al,k,t,cor=(255,150,80)):                  # chama que sobe da silhueta
    a=cv2.GaussianBlur(cv2.resize(al,(270,480),interpolation=cv2.INTER_AREA),(0,0),4); n=np.roll(NZ,-int(t*300)%480,0); n=n/n.mean(); o=np.zeros_like(a)
    for i in range(9): dx=int(4*sin(t*9+i*1.3)*i/4); m=np.roll(np.roll(a,-int(i*9*k),0),dx,1); o=np.maximum(o,m*(1-i/9.5)*np.clip(n*1.25-.12*i,0,1.4))
    o=cv2.resize(cv2.GaussianBlur(o,(0,0),1.6),(W,H),interpolation=cv2.INTER_LINEAR)[...,None]; b+=o*k*np.array(cor,'f4')*1.05
def portal(b,k,t):
    if k<=.02: return
    y,x=np.mgrid[-1:1:200j,-1:1:150j].astype('f4'); r=np.hypot(x,y); a=np.arctan2(y,x); q=.5+.5*np.sin(3*a+9*r-t*7); m=np.clip((1-r)*7,0,1); s=np.dstack([(q*150+90)*m,(q*110+40)*m,(q*60+20)*m,m]).astype('f4'); s=cv2.resize(s,(400,520))
    paste(b,SOM,540,700,1.1*k,.9*k,True); w=max(4,int(400*k)); paste(b,cv2.resize(s,(w,520)),540,720)
ENV=c.envelope(VOZ,None); MOUTH,_=c.timeline(ENV); BL=[40,96,160]; TIT=text([('O REI',BR),('CALADO',AZ)],96,13)
nivel=lambda t:int(np.interp(t,[TRE+.1,F[14]+.1,CHEGA],[1,72,100]))
def frame(f):
    t=f/FPS; esc=ease(FECHA-.05,FECHA+.2,t); acende=lambda i:pop(SOBE+.15+(1-i//2)*.38,CALA,t)+pop(LEV+.08,99,t); lz=.95*(1-esc)+esc*(.30+.35*ease(SOBE,CHEGA,t)); mudo=ease(CALA,CALA+.12,t)*(1-ease(LEV,LEV+.15,t)); lz=lz*(1-mudo*.88)+.32*ease(LEV,LEV+.2,t)
    b=SALA*lz*np.array([1,.92,.86],'f4')
    k=ease(VAI-.35,VAI+.05,t)*(1-ease(FECHA-.12,FECHA+.08,t)); portal(b,k,t)
    for i,(x,y) in enumerate(TOC):
        paste(b,SUP,x,y+70,1,min(1,lz+.2)); fl=1+.12*sin(t*17+i*2)+.08*sin(t*29+i); z=(1-esc)*.8; w=acende(i)
        if z>.05: paste(b,FG,x,y,2.6*z*fl,.8*z,True); paste(b,FG,x,y+8,.75*fl,z,True); paste(b,v.SPK,x,y+14,1.6*fl,z,True)
        if w>.05: paste(b,FA,x,y-10,4.6*fl*w,.85,True); paste(b,FA,x,y-4,1.15*fl*w,1,True); paste(b,v.SPK,x,y+10,2.6*fl*w,1,True)
    if t<RI+.1:                                       # janela de status
        k=pop(.08,RI+.05,t); mal=t>T[4]; tr=10*sin(70*t)*max(0,1-(t-T[4])/.3) if mal else 0; paste(b,painel(1,3,'o mais fraco' if mal else '???',mal),540+tr,520,k*1.05)
    if RI-.2<t<FECHA+.1:                              # riem e vao embora pelo portal
        for i,(s,x,y,k) in enumerate(GZ):
            e=ease(RI-.2+i*.05,RI+.12+i*.05,t); u=ease(VAI+.05+i*.07,FECHA-.28+i*.07,t); X=x+(540-x)*u+(-260 if x<540 else 260)*(1-e); Y=y+(900-y)*u; K=k*(1-.68*u); r=abs(sin(t*19+i))*16*(1-u)+abs(sin(t*15+i))*12*(0<u<1)
            paste(b,rot(s,4*sin(t*19+i)*(1-u)),X,Y-183*K-r,K,min(1,(1-u)*6)*e)
        for i,(x,y) in enumerate(((210,560),(860,480),(560,370))): paste(b,HA[i],x+6*sin(40*t+i),y-50*(t-RI),pop(RI+.02+i*.13,VAI+.25,t))
    if t>TRE and t<CALA:                              # treina sozinho: o nivel dispara
        k=pop(TRE,CHEGA+.05,t); nv=nivel(t); paste(b,painel(nv,3+nv*nv//10,'...' if t<SOBE else 'REI',False),540,500,k*(1+.03*sin(t*40)*(t<SOBE)))
        if t>=CHEGA:
            for i,(a,h,s,q,_) in enumerate(R[:46]): m=(t-CHEGA)/(.5+.4*q); paste(b,rot(CACO,m*300+i*40),540+(a-.5)*620*(1+2.2*m),500+(h-.5)*420*(1+2.2*m)+260*m*m,.5+s,max(0,1-m))
    forca=ease(TRE,TRE+.4,t)*.35+.65*ease(SOBE,CHEGA+.1,t); forca=forca*(1-mudo*.9)
    rc=ease(SOBE+.2,CHEGA+.2,t)*420+ease(LEV,LEV+.5,t)*1500
    if rc: b+=(RACH*np.clip((rc-RD)/80,0,1))[...,None]*np.array([255,130,80],'f4')*(.75+.25*sin(6*t))*(1-.8*mudo)
    if t>SOBE:                                        # pedras a flutuar
        for a,h,s,q,_ in R[:22]:
            m=((t-SOBE)*(.25+.2*s)+h)%1; paste(b,rot(PED,(a*360+t*40)),a*W,1800-1000*m,.5+.7*s,min(1,(t-SOBE)*2)*sin(pi*m)*(1-mudo))
    if t>LEV:                                         # exercito
        r=2300*(1-(1-min(1,(t-LEV)/.7))**2); an=np.exp(-((RD-r)/60)**2)*(FY>975); b+=an[...,None]*np.array([255,150,130],'f4')
        for s,x,y,k,d0,gi in SL:
            u=ease(LEV+d0,LEV+d0+(1.3 if gi else .75),t)
            if u<=0: continue
            h=s.shape[0]; n=max(2,int(h*u)); q=s[:n]; yy=y-n*k/2+(3*sin(2*t+x)); w=s.shape[1]/300
            paste(b,SOM,x,y-n*k*.55,k*w*.62,.75 if gi else .5,True); paste(b,q,x+(6*sin(30*t+x)*(1-u)),yy,k); paste(b,FA,x,y-4,k*w*1.5*(1-.5*u),.8*(1-u)+.12,True)
            if u>.25:
                e=ease(.25,.6,u)*(1+.2*sin(5*t+x)); ey=y-n*k+146*(h/510)*k
                for dx in(-22,22): paste(b,OLH,x+dx*w*k,ey+3*sin(2*t+x),k*w*.85,e,True)
        for a,h,s,q,_ in R[:50]: m=(h+(t-LEV)*(.25+.3*s))%1; paste(b,v.SPK,a*W+30*sin(3*t+q*9),1900-1500*m,.5+.8*s,sin(pi*m)*.9*min(1,t-LEV),True)
    b=b*(1-v4.SOMB); x=int(round((t-V)*FPS)); o=float(MOUTH[x]) if 0<=x<len(MOUTH) else 0.
    PF=[(round(p*FPS),i) for p,i in POSES]; ps=[i for p,i in PF if p<=f][-1]; near=min((f-p for p,_ in PF[1:]),key=abs); sq,hop,pp=c.popcurve(near)
    tr=ease(TRE+.1,TRE+.3,t)*(1-ease(F[14],SOBE,t)); fase=(t-TRE)*3.2; sq-=.13*tr*(.5-.5*cos(2*pi*fase)); hop+=46*tr*max(0,sin(2*pi*(fase-.5)))      # agachamentos
    hop+=(60+14*sin(2*t))*ease(LEV+.1,LEV+1.2,t); triste=ease(RI,RI+.3,t)*(1-ease(TRE,TRE+.2,t)); sq-=.02*triste
    im=c.place(c.pose(ps,t,DUR,0<=x<len(MOUTH)-4,max(c.blink_at(f,BL),.9*triste*(t>VAI)),o,.5+.4*sin(f*.9),pp),sq,hop); g=c.outline(im,True)
    if forca>.03: aura(b,im[...,3].clip(0,1),forca*(1+.35*ease(LEV,LEV+.4,t)),t)
    esq=1-.42*esc*(1-ease(SOBE,CHEGA,t))-.5*mudo; g=g.copy(); g[...,:3]*=esq; b=g[...,:3]+b*(1-g[...,3:]); Py=lambda y:1868-hop-(1085-y)*.9*(1+sq)
    ol=ease(CALA+.02,CALA+.2,t)
    if ol:
        for dx in(-47,51):
            paste(b,OLH,540+dx,Py(352),.85+.12*sin(9*t),ol,True); paste(b,v.SPK,540+dx,Py(352),1.2,ol,True)
            for j in range(6): paste(b,OLH,540+dx+(dx/8)*j+5*sin(8*t+j),Py(352)-13*j,.55-.075*j,ol*.7,True)
    k=pop(CHEGA+.02,99,t)
    if k: paste(b,SOM,540,Py(24),.45*k,.8*(1-.6*mudo),True); paste(b,COROA,540,Py(26)+5*sin(3*t),k,1-.35*mudo)
    j=max([q*max(0,1-(t-z)/d) for z,d,q in((FECHA,.3,.6),(CHEGA,.35,.8),(LEV,.8,1.3)) if t>=z]+[0]); zz=1+.05*ease(SOBE,CHEGA,t)*(1-ease(LEV,LEV+.25,t))+.09*mudo
    if j or zz!=1: b=cv2.warpAffine(b,np.float32([[zz,0,(1-zz)*540+9*j*sin(80*t)],[0,zz,(1-zz)*1200+22*j*cos(62*t)]]),(W,H),borderMode=cv2.BORDER_REFLECT)
    b=b*VIN
    for n,(g,p) in enumerate(zip(GR,CAP)):
        t0=T[g[0][0]]-.03; pr=GR[n+1][0][0] if n+1<len(GR) else len(T); t1=min(T[pr]-.03,F[pr-1]+.3) if pr<len(T) else LEV+2.2
        if t0<=t<t1: i=max(i for i,(w,_) in enumerate(g) if i==0 or T[w]-.03<=t); paste(b,p[i],540+(8*sin(70*t)*max(0,1-(t-LEV)/.5) if t>LEV else 0),842 if g[0][0]<22 else 700,float(np.interp(t-t0,[0,.07,.14],[.8,1.06,1])))
    if t>LEV+2.4: paste(b,TIT,540,700,pop(LEV+2.4,99,t))
    return c.u8(b)
COROA=img(210,150,lambda d,S:[po(d,S,[(105+(x-105)*k,80+(y-80)*k) for x,y in((22,40),(66,78),(105,16),(144,78),(188,40),(168,132),(42,132))],q) for k,q in((1.13,ESC),(1,(255,206,96)))]+[rr(d,S,44,112,166,130,4,(255,232,160)),el(d,S,105,94,10,12,(90,160,255))])
CACO=img(60,60,lambda d,S:(po(d,S,[(8,14),(52,20),(26,54)],(120,200,255)),po(d,S,[(15,19),(44,23),(26,46)],(24,52,120)))); PED=img(70,70,lambda d,S:(po(d,S,[(14,20),(40,8),(60,30),(48,58),(18,54)],ESC),po(d,S,[(20,24),(40,15),(53,31),(44,51),(22,48)],(74,78,120))))
VIN=(1-.5*np.clip(np.hypot((FX-540)/900,(FY-1000)/1300)-.45,0,1))[...,None]
def audio():
    sr=44100; n=int(DUR*sr); tm=np.arange(n)/sr; m=np.zeros(n+sr*3); s=np.zeros(n+sr*3); r=np.random.default_rng(1); hz=lambda k:440*2**((k-69)/12); L=lambda x:np.arange(int(x*sr))/sr
    def put(a,at,x):
        i=int(at*sr); q=min(len(x),len(a)-i)
        if q>0: a[i:i+q]+=x[:q]
    def pad(k,d,g): q=L(d); return g*sum(np.sin(2*pi*hz(k)*h*(1+e)*q)/h**1.5 for h in(1,2,3,4,5) for e in(-.0025,.0025))*np.clip(q/.25,0,1)*np.clip((d-q)/.4,0,1)
    w=L(.9); boom=np.sin(2*pi*(75*w-38*w*w))*np.exp(-w*4.5); tam=np.sin(2*pi*(70*L(.4)+6*(1-np.exp(-L(.4)*25))))*np.exp(-L(.4)*9)+.15*r.normal(size=int(.4*sr))*np.exp(-L(.4)*30); wh=np.convolve(r.normal(size=len(w)),np.ones(16)/16,'same')*np.sin(pi*w/.9)**2
    for k in(38,45): put(m,0,pad(k,FECHA+.3,.35))
    for i in range(6): put(m,.2+i*.72,.35*tam)
    for i,(k,a) in enumerate(((38,TRE),(41,SOBE))): [put(m,a,pad(k+j,(SOBE if i==0 else CALA)-a+.1,.32)) for j in(0,7,12)]
    x=TRE
    while x<CALA-.1: put(m,x,(.5+.5*(x-TRE)/(CALA-TRE))*tam); x+=.32 if x<SOBE else .24
    for i,ch in enumerate(((38,50,57,62,65),(34,46,58,62,65),(41,53,60,65,69),(36,48,60,64,67))):       # o exercito levanta-se
        a=LEV+.02+i*1.28; [put(m,a,pad(k,1.5,.42)) for k in ch]; [put(m,a+j*.32,(.95 if j in(0,3) else .55)*tam) for j in range(4)]
    m=m[:n]*np.where((tm>CALA)&(tm<LEV),0,1)
    fx=lambda a,b,d,g:g*np.sin(2*pi*(a*L(d)+(b-a)/2/d*L(d)**2))*np.exp(-L(d)*4/d)
    put(s,.08,fx(500,1000,.14,.3)); put(s,T[4],fx(260,120,.25,.35)); [put(s,RI+i*.13,fx(420-30*(i%3),330,.09,.16)) for i in range(6)]; put(s,VAI-.3,.9*wh); put(s,FECHA-.05,1.1*boom)
    x=TRE+.1; i=0
    while x<CHEGA: put(s,x,fx(500+16*i,560+16*i,.05,.13)); x+=.075; i+=1
    put(s,SOBE+.15,.8*wh); put(s,SOBE+.53,.8*wh); put(s,CHEGA,1.1*boom); [put(s,CHEGA+i*.03,fx(2600-190*i,2200-190*i,.1,.12)) for i in range(8)]
    put(s,CALA+.05,fx(60,58,.2,.7)); put(s,CALA+.32,fx(60,58,.2,.6)); put(s,LEV,1.9*boom); put(s,LEV+.05,1.3*wh); put(s,LEV+.55,1.2*boom); put(s,LEV+2.4,.8*boom)
    a=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',VOZ,'-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True,check=True).stdout,'f4'); vz=np.zeros(n); put(vz,V,a*(.85/abs(a).max()))
    k=np.ones(int(.16*sr)); du=np.clip(np.convolve(np.abs(vz),k/len(k),'same')*9,0,1); du=1-np.where(tm>LEV-.1,.88,.72)*du            # musica e efeitos baixam enquanto a voz fala
    for d,g in((.24,.16),(.48,.08)): k=int(d*sr); vz[k:]+=g*np.where(tm[k:]>LEV,vz[:-k],0)           # eco no "levantem-se"
    x=(vz+(m/abs(m).max()*np.where(tm>LEV+.75,.34,.16)+s[:n]*.33)*du)*np.clip(tm/.05,0,1)*np.clip((DUR-tm)/1.,0,1)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-f','f32le','-ar',str(sr),'-ac','1','-i','-','-af','loudnorm=I=-15:TP=-1.5','-ar','48000','/tmp/r6.wav'],input=np.tanh(x).astype('f4').tobytes(),check=True)
if __name__=='__main__':
    if len(sys.argv)==3:
        i=int(sys.argv[2]); p=c.enc(f'/tmp/r6_{i}.mp4',c.X264)
        for f in range(N*i//4,N*(i+1)//4): p.stdin.write(frame(f).tobytes())
        p.stdin.close(); assert p.wait()==0
    else:
        ps=[subprocess.Popen([sys.executable,__file__,'parte',str(i)]) for i in range(4)]; audio(); assert all(p.wait()==0 for p in ps)
        open('/tmp/r6.txt','w').write(''.join(f"file '/tmp/r6_{i}.mp4'\n" for i in range(4)))
        subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i','/tmp/r6.txt','-i','/tmp/r6.wav','-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart',HERE+'/levantem.mp4'],check=True)
