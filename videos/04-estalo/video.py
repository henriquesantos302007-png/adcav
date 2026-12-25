"""Video 04: estala o dedo e o mundo inteiro muda. Trocar a voz: por voz.mp3 aqui (apagar voz.wav), correr ../02-nunca-recebi/tempos.py <modelo> . 42 e depois video.py."""
import sys,os,glob,json,subprocess,importlib.util
from math import sin,cos,pi
HERE=os.path.dirname(os.path.abspath(__file__)); sp=importlib.util.spec_from_file_location('v03',HERE+'/../03-negociar/video.py'); v3=importlib.util.module_from_spec(sp); sp.loader.exec_module(v3); v=v3.v
import cv2,numpy as np
from PIL import Image,ImageDraw
c,paste,text,spr,pop,ease,font,img,rot=v.c,v.paste,v.text,v.spr,v.pop,v.ease,v.font,v3.img,v3.rot; AZ,BR,ESC=v.AZ,v.BR,v.ESC
FPS,V=30,.35; VOZ=glob.glob(HERE+'/voz.*'); assert len(VOZ)==1,VOZ; VOZ=VOZ[0]; WT=json.load(open(HERE+'/tempos.json')); T=[a+V for _,a,_ in WT]; F=[e+V for _,_,e in WT]; DUR=round(F[-1]+3.2,1); N=int(DUR*FPS)
GR=[[(0,'EU TÔ'),(2,'NA TERRA.')],[(4,'AGORA,')],[(5,'TÔ'),(6,'NA LUA.')],[(8,'NO FUNDO'),(10,'DO MAR.')],[(12,'NO'),(13,'DESERTO.')],[(14,'MUDAR'),(15,'DE LUGAR')],[(17,'É'),(18,'FÁCIL.')],[(19,'DIFÍCIL')],[(20,'É MUDAR'),(22,'UM PREÇO.')],[(24,'E PRA ISSO,')],[(27,'NÃO'),(28,'ADIANTA')],[(29,'ESTALAR'),(30,'O DEDO.')],[(32,'TEM QUE'),(34,'SABER')],[(35,'NEGOCIAR.')],[(36,'QUER'),(37,'APRENDER?')],[(38,'MANDA'),(39,'NEGOCIAR')],[(40,'NO'),(41,'DIRECT.')]]
CAP=[[text([(w,AZ if i==j else BR) for i,(_,w) in enumerate(g)],82,11) for j in range(len(g))] for g in GR]
ant=lambda i,d=.3:max(F[i-1]+.05,T[i]-d)              # estalo cai na pausa antes da palavra i
S0=T[17]; LOJA_T=ant(19,.4); r3=(LOJA_T-S0)/3
SNAP=[(ant(4),1),(ant(8),2),(ant(12),3),(S0,0),(S0+r3,1),(S0+2*r3,2),(LOJA_T,4),(ant(36,.4),5)]   # (tempo, mundo)
FALHA=[T[29]+.05,F[31]+.12,F[31]+.42]; MUDA=T[35]; DM=SNAP[-1][0]+.35
POSES=sorted([(0,2)]+[(s-.2,1) for s,_ in SNAP[:4]]+[(FALHA[0]-.2,1),(SNAP[-1][0]-.2,1)]+[(SNAP[0][0]+.5,2),(SNAP[1][0]+.5,2),(T[14]-.1,3),(T[19],2),(T[32]-.1,3),(T[36]+.1,3),(T[38]-.1,1)])
MAO=(322,1335); W,H=1080,1920
def tela(cs,draw):                                     # ceu em degrade + desenho
    y=np.linspace(0,1,H*2)[:,None]; p=np.linspace(0,1,len(cs)); a=np.stack([np.interp(y[:,0],p,[q[i] for q in cs]) for i in range(3)],1)[:,None].repeat(W*2,1)
    im=Image.fromarray(a.astype('u1')); draw(ImageDraw.Draw(im),2); return np.asarray(im.resize((W,H),Image.LANCZOS))[...,::-1].astype('f4')
el=lambda d,S,x,y,rx,ry,q:d.ellipse([(x-rx)*S,(y-ry)*S,(x+rx)*S,(y+ry)*S],fill=q); po=lambda d,S,pts,q:d.polygon([(x*S,y*S) for x,y in pts],fill=q); rr=lambda d,S,x0,y0,x1,y1,r,q:d.rounded_rectangle([x0*S,y0*S,x1*S,y1*S],r*S,fill=q)
G=np.random.default_rng(8); R=G.random((90,5))
def terra(d,S):
    for x,rx,ry,q in((150,420,190,(120,200,130)),(860,520,250,(104,188,120)),(480,380,130,(88,174,108))): el(d,S,x,1010,rx,ry,q)
    d.rectangle([0,985*S,W*S,H*S],fill=(92,184,96)); po(d,S,[(500,985),(580,985),(1000,1920),(80,1920)],(226,204,160))
    for x,q in((110,(240,120,100)),(270,(250,206,110)),(850,(130,170,240))): rr(d,S,x-66,845,x+66,1000,4,q); po(d,S,[(x-86,848),(x+86,848),(x,770)],(150,70,70)); rr(d,S,x-18,930,x+18,1000,4,(90,60,50)); rr(d,S,x-52,880,x-24,908,3,(220,244,255)); rr(d,S,x+24,880,x+52,908,3,(220,244,255))
    for x,y,k in((985,1040,1.2),(70,1150,1.5),(960,1330,1.9)): rr(d,S,x-14*k,y-70*k,x+14*k,y+30*k,5,(130,86,54)); el(d,S,x,y-120*k,72*k,82*k,(46,142,78)); el(d,S,x-18*k,y-140*k,40*k,44*k,(72,170,96))
    for a,b,q in R[:70,:3]: y=1030+b*860; x=a*W; el(d,S,x,y,5+b*6,5+b*5,((255,240,120),(255,170,190),(255,255,255))[int(q*3)])
def lua(d,S):
    for a,b,q,e,_ in G.random((230,5)): el(d,S,a*W,b*980,1+2.4*q**3,1+2.4*q**3,(210+int(45*e),)*2+(255,))
    el(d,S,540,1500,1300,520,(150,154,172)); d.rectangle([0,1500*S,W*S,H*S],fill=(150,154,172))
    for x,y,r in((150,1130,90),(900,1190,120),(700,1050,46),(330,1040,40),(120,1480,150),(980,1600,170),(560,1880,130)): el(d,S,x,y,r,r*.34,(104,108,130)); el(d,S,x+r*.06,y+r*.06,r*.86,r*.25,(126,130,150))
    d.line([900*S,1010*S,900*S,760*S],fill=(230,234,245),width=9*S); po(d,S,[(904,764),(1040,776),(1036,860),(904,850)],(46,124,246)); po(d,S,[(944+x*.55,792+y*.6) for x,y in((0,8),(28,34),(54,0),(80,34),(106,8),(94,58),(12,58))],BR)
def mar(d,S):
    po(d,S,[(0,900),(180,820),(330,960),(420,1100),(0,1100)],(14,70,110)); po(d,S,[(1080,840),(900,790),(760,950),(640,1100),(1080,1100)],(12,62,102))
    d.polygon([(0,H*S)]+[(x*S,(1060+26*sin(x/140))*S) for x in range(0,W+20,20)]+[(W*S,H*S)],fill=(206,184,132))
    for a,b,q in R[:60,:3]: el(d,S,a*W,1120+b*780,16+b*26,4+b*5,(188,164,112))
    for x,y,k,q in((90,1190,1.3,(240,96,120)),(990,1160,1.2,(250,150,80)),(940,1420,1.7,(200,100,210)),(120,1560,1.7,(250,130,90))):
        for ax,ay,w in((0,-170,24),(-60,-120,20),(58,-130,20),(-30,-80,18),(34,-70,18)): d.line([x*S,y*S,(x+ax*k*.55)*S,(y+ay*k*.5)*S,(x+ax*k)*S,(y+ay*k)*S],fill=q,width=int(w*k*S),joint='curve'); el(d,S,x+ax*k,y+ay*k,w*k*.62,w*k*.62,q)
def deserto(d,S):
    for r,q in((300,(255,190,110)),(230,(255,210,130)),(170,(255,242,196))): el(d,S,540,560,r,r,q)
    for x,w,h in((250,330,330),(820,420,420),(560,200,190)): po(d,S,[(x-w/2,1000),(x,1000-h),(x+w*.12,1000)],(226,150,82)); po(d,S,[(x+w/2,1000),(x,1000-h),(x+w*.12,1000)],(170,96,62))
    for y0,am,fr,ph,q in((985,22,260,0,(238,178,104)),(1150,40,330,1.2,(230,164,90)),(1400,54,400,2.6,(218,148,78)),(1690,50,360,4,(204,132,68))): d.polygon([(0,H*S)]+[(x*S,(y0+am*sin(x/fr*pi+ph))*S) for x in range(0,W+20,20)]+[(W*S,H*S)],fill=q)
    for x,y,k in((110,1180,1.3),(980,1130,1.)):
        q=(66,140,86); rr(d,S,x-24*k,y-230*k,x+24*k,y,24*k,q); rr(d,S,x-88*k,y-120*k,x,y-84*k,17*k,q); rr(d,S,x-88*k,y-180*k,x-54*k,y-90*k,17*k,q); rr(d,S,x,y-150*k,x+82*k,y-116*k,17*k,q); rr(d,S,x+48*k,y-215*k,x+82*k,y-120*k,17*k,q)
def loja(d,S):
    d.rectangle([0,1000*S,W*S,H*S],fill=(120,78,58))
    for i in range(-9,10): d.line([(540+i*70)*S,1000*S,(540+i*330)*S,H*S],fill=(98,62,46),width=5*S)
    for y in(1000,1050,1130,1260,1470,1790): d.line([0,y*S,W*S,y*S],fill=(98,62,46),width=5*S)
    cor=((240,110,110),(250,196,90),(110,190,240),(130,210,150),(200,140,230))
    for lado in(0,760):
        for y in(470,650,830,1000):
            i=0; x=lado+10
            while x<lado+290: w=34+int(R[(i+y)%90,0]*40); h=60+int(R[(i*3+y)%90,1]*70); rr(d,S,x,y-h,x+w,y,7,cor[(i+y//10)%5]); rr(d,S,x+6,y-h*.6,x+w-6,y-h*.35,3,(255,250,240)); x+=w+9; i+=1
            rr(d,S,lado,y,lado+320,y+18,4,(150,100,70))
    for i in range(9): q=(236,76,92) if i%2==0 else (255,250,245); d.rectangle([i*120*S,0,(i+1)*120*S,230*S],fill=q); el(d,S,i*120+60,230,60,42,q)
WD=[tela([(70,160,245),(190,230,255),(190,230,255)],terra),tela([(4,5,18),(10,12,34),(20,22,50)],lua),tela([(40,170,220),(10,96,160),(6,50,104)],mar),tela([(236,96,72),(255,176,96),(255,214,140)],deserto),tela([(92,66,120),(66,48,92),(60,44,80)],loja),v.BG]
NUV=img(320,150,lambda d,S:[el(d,S,x,y,r,r*.8,BR) for x,y,r in((80,95,58),(150,70,66),(225,88,60),(275,108,36),(38,112,32))]); SOL=v.blob(420,(255,236,150))
def globo(d,S):
    el(d,S,240,240,226,226,(38,120,226))
    for p in([(96,120),(190,70),(236,110),(200,170),(214,214),(160,240),(120,190)],[(180,262),(244,270),(262,322),(214,420),(182,350)],[(300,90),(420,130),(446,220),(380,250),(330,190),(290,160)],[(330,270),(396,280),(400,350),(350,376),(316,320)]): po(d,S,p,(76,186,108)); d.line([(x*S,y*S) for x,y in p+p[:1]],fill=(76,186,108),width=22*S,joint='curve')
    for x,y,w in((150,180,90),(330,250,100),(250,380,80),(260,60,60)): rr(d,S,x-w,y-11,x+w,y+11,11,(240,248,255))
GLOBO=img(480,480,globo); m=np.zeros((480,480),'f4'); cv2.circle(m,(240,240),226,1,-1,cv2.LINE_AA); GLOBO=GLOBO*m[...,None]; yy,xx=np.mgrid[0:480,0:480]/480.; GLOBO[...,:3]*=np.clip(1.25-1.0*np.hypot(xx-.32,yy-.3),.25,1.08)[...,None]
def peixe(q,q2): return img(170,100,lambda d,S:(po(d,S,[(40,50),(4,16),(4,84)],q2),el(d,S,92,50,64,36,q),po(d,S,[(80,20),(120,20),(96,2)],q2),el(d,S,128,42,10,10,BR),el(d,S,131,42,5,5,ESC),d.arc([60*S,24*S,92*S,76*S],270,90,fill=q2,width=6*S)))
PX=[peixe((255,150,60),(255,220,130)),peixe((250,214,80),(240,150,60)),peixe((236,110,170),(255,190,220))]
def baleia(d,S):
    q=(60,110,190); po(d,S,[(70,170),(10,70),(80,96),(120,60),(130,150)],q); el(d,S,330,180,250,110,q); d.pieslice([90*S,80*S,570*S,290*S],8,150,fill=(190,216,244)); po(d,S,[(330,230),(270,310),(400,250)],(46,92,168)); el(d,S,486,158,13,13,ESC); el(d,S,490,154,4,4,BR)
BAL=img(600,330,baleia); BOLHA=img(60,60,lambda d,S:(d.ellipse([5*S,5*S,55*S,55*S],outline=(214,244,255),width=5*S),el(d,S,21,20,6,6,BR)))
def capacete(d,S):
    d.ellipse([10*S,10*S,510*S,490*S],fill=(150,205,255,38),outline=(228,240,255,255),width=12*S); d.arc([52*S,52*S,468*S,448*S],195,250,fill=(255,255,255,220),width=16*S); d.arc([52*S,52*S,468*S,448*S],262,272,fill=(255,255,255,220),width=16*S); d.rounded_rectangle([150*S,456*S,370*S,498*S],20*S,fill=(228,240,255,255),outline=ESC+(255,),width=5*S)
def mascara(d,S):
    d.line([4*S,66*S,60*S,66*S],fill=(30,34,60),width=16*S); d.line([300*S,66*S,356*S,66*S],fill=(30,34,60),width=16*S); d.rounded_rectangle([44*S,8*S,316*S,130*S],52*S,fill=(150,225,255,70),outline=(255,196,60,255),width=15*S); d.line([84*S,52*S,122*S,28*S],fill=(255,255,255,230),width=9*S)
    d.line([(330*S,150*S),(352*S,120*S),(352*S,-20*S)],fill=(255,110,90),width=20*S)
def oculos(d,S):
    for x in(52,196): d.rounded_rectangle([x*S,14*S,(x+112)*S,92*S],26*S,fill=ESC); d.line([(x+22)*S,60*S,(x+50)*S,28*S],fill=(110,140,220),width=9*S)
    d.line([20*S,34*S,340*S,34*S],fill=ESC,width=13*S)
CAPA,MASC,OCU=img(520,510,capacete),img(360,170,mascara),img(360,110,oculos)
def tec(s,q,k=1.):                                   # onomatopeia do estalo
    def f(d,S):
        for g,z in((14,ESC),(0,q)): po(d,S,[(200+cos(i*pi/12)*((186 if i%2==0 else 122)+g),160+sin(i*pi/12)*((146 if i%2==0 else 96)+g)) for i in range(24)],z)
        d.text((200*S,160*S),s,font=font(int(96*k)*S),fill=ESC,anchor='mm')
    return img(400,320,f)
TEC,PFF=tec('TEC!',(255,214,70)),tec('pff…',(190,196,214),.86); ONDA=np.hypot(np.arange(W)[None]-MAO[0],np.arange(H)[:,None]-MAO[1]).astype('f4'); OLHO=text([('?',BR)],150,14)
SOMB=np.zeros((H,W),'f4'); cv2.ellipse(SOMB,(540,1862),(215,30),0,0,360,.55,-1); SOMB=cv2.GaussianBlur(SOMB,(0,0),14)[...,None]
FY,FX=np.mgrid[0:H,0:W].astype('f4')
def mundo(k,t):
    b=WD[k].copy()
    if k==0:
        paste(b,SOL,850,300,1.2,1,True); cv2.circle(b,(850,300),92,(120,226,255),-1,cv2.LINE_AA)
        for i,(x,y,s) in enumerate(((120,330,1.1),(560,480,1.4),(900,610,.9),(330,640,.8))): paste(b,NUV,(x+t*46*(1+.3*i))%(W+360)-180,y,s,.95)
    elif k==1:
        paste(b,v.GL,540,490,1.5,.6,True); paste(b,rot(GLOBO,-8+t*3),540,490+8*sin(t),1.)
        for a,h,s,g,_ in R[:40]: paste(b,v.STAR,a*W,h*900,.3+.6*s,.5+.5*sin(5*t+g*9),True)
        m=(t*.55)%1.6; paste(b,v.SPK,980-700*m,120+330*m,2,max(0,1-abs(m-.4)*2.4),True)
    elif k==2:
        lay=np.zeros((H//4,W//4),'f4')
        for i in range(6): x=i*56-20+14*sin(.8*t+i); q=.13+.07*sin(1.3*t+i*2); cv2.fillPoly(lay,[np.int32([(x,0),(x+26,0),(x+90,340),(x+10,340)])],q)
        b+=cv2.resize(cv2.GaussianBlur(lay,(0,0),7),(W,H))[...,None]*np.linspace(1,.1,H)[:,None,None]*np.array([255,240,190],'f4')
        paste(b,BAL,(t*105+380)%1700-300,440+18*sin(1.4*t),1.15)
        for i,(a,h,s,g,_) in enumerate(R[:11]): x=(a*1500+t*(130+150*s)*(1 if i%2 else -1))%1400-160; p=PX[i%3]; paste(b,p if i%2 else p[:,::-1],x,280+h*620+10*sin(4*t+i),.5+.6*s)
        for a,h,s,g,_ in R[:34]: m=(h+t*(.14+.2*s))%1; paste(b,BOLHA,a*W+14*sin(4*t+g*9),1500-1500*m,.3+.8*s,.8)
    elif k==3:                                          # ar quente a tremer + areia
        dx=5*np.sin(FY/17+t*9)*np.clip((FY-600)/300,0,1)*np.clip((1250-FY)/200,0,1); b=cv2.remap(b,FX+dx,FY,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
        for a,h,s,g,_ in R[:46]: x=int((a*W+t*(500+500*s))%(W+80)-40); y=int(900+h*980+12*sin(6*t+g*9)); cv2.line(b,(x,y),(x+20+int(26*s),y-3),(170,214,250),2,cv2.LINE_AA)
    elif k==4:
        paste(b,SOL,540,430,1.5,.55,True); t0=LOJA_T+.12; z=t-t0
        if z>0:
            y=490-900*max(0,1-z/.3)**2; q=max(0,1-(z-.3)/.5)*sin(24*(z-.3)) if z>.3 else 0; tr=sum(sin(70*t)*10*(0<t-f<.22) for f in FALHA); s=v3.TG[0] if t<MUDA else v3.NUM[min(7,int((t-MUDA)/.09))]
            paste(b,rot(s,-6+3*sin(1.8*t)+8*q+tr*.4),540+tr,y+20*q,1.08+.3*max(0,1-abs(t-MUDA-.1)/.12))
            if t>MUDA:
                for a,h,w,g,_ in R[:44]: m=(t-MUDA)/(.6+.6*g); paste(b,v.SPK,540+cos(a*2*pi)*(140+520*h)*max(m,0)**.6,490+sin(a*2*pi)*(90+320*h)*max(m,0)**.6,1+w*1.4,max(0,1-m),True)
    else:
        for i,(a,h,s,g,_) in enumerate(R[:26]): m=(h+(t-DM)*(.16+.12*s))%1; paste(b,v3.NT[int(t*8+i*4)%15],a*W+30*sin(3*t+i),-80+2050*m,.7+.6*s,.9)
        k=pop(DM,99,t); n=0 if t<T[39] else min(8,1+int((t-T[39])/max(.03,(T[40]-T[39])/8))); env=t>=T[41]+.05; paste(b,v.GL,540,510,1.4*k,.7,True); paste(b,v3.CT[9 if env else n],540,500,k*(1+.05*max(0,1-abs(t-T[41]-.15)/.12)))
    return b
ENV=c.envelope(VOZ,None); MOUTH,_=c.timeline(ENV); BL=[34,100,168,232,300,372,440,510,570]
def troca(b,velho,a,vel,t):                          # a = segundos desde o estalo
    if a<vel:                                           # onda de choque sai da mao e troca o mundo
        r=2100*(a/vel)**1.5+60; old=velho(); mk=np.clip((r-ONDA)/26+.5,0,1)[...,None]; an=np.exp(-((ONDA-r)/46)**2)[...,None]
        z=1+.10*a/vel; old=cv2.warpAffine(old,np.float32([[z,0,(1-z)*MAO[0]],[0,z,(1-z)*MAO[1]]]),(W,H),borderMode=cv2.BORDER_REFLECT); b=old*(1-mk)+b*mk+an*np.array([255,225,150],'f4')*1.2
    p=max(0,1-a/.42)
    if p:                                    # soco de zoom, tremor e separacao de cor
        z=1+.16*p*p; b=cv2.warpAffine(b,np.float32([[z,0,(1-z)*540+8*p*sin(90*t)],[0,z,(1-z)*900+12*p*cos(70*t)]]),(W,H),borderMode=cv2.BORDER_REFLECT); n=int(16*p)
        if n: b[...,0]=np.roll(b[...,0],n,1); b[...,2]=np.roll(b[...,2],-n,1); b[:,:n]=b[:,n:n+1]; b[:,-n:]=b[:,-n-1:-n]
        b=b+45*max(0,1-a/.1)
    return b
def frame(f):
    t=f/FPS; feitos=[(s,k) for s,k in SNAP if s<=t]; s,k=feitos[-1] if feitos else (-9,0); a=t-s; b=mundo(k,t); ant_k=feitos[-2][1] if len(feitos)>1 else 0
    vel=.34 if s not in(S0,S0+r3) else min(.3,r3*.8)
    if feitos: b=troca(b,lambda:mundo(ant_k,t),a,vel,t)
    x=int(round((t-V)*FPS)); o=float(MOUTH[x]) if 0<=x<len(MOUTH) else 0.
    PF=[(round(q*FPS),j) for q,j in POSES]; ps=[j for q,j in PF if q<=f][-1]; near=min((f-q for q,_ in PF[1:]),key=abs); sq,hop,pp=c.popcurve(near)
    jj=max([max(0,1-abs(t-s2-.04)/.12) for s2,_ in SNAP]+[max(0,1-abs(t-f2-.04)/.1)*.6 for f2 in FALHA]); sq+=.035*jj
    fl=ease(s+.1,s+.7,t) if s>0 else 0; hop+=(95+26*sin(1.9*t))*fl*(k==1)+(34+16*sin(2.2*t))*fl*(k==2)       # flutua na lua e no mar
    if k<5: b=b*(1-SOMB*(1-min(.6,hop/220)))
    im=c.place(c.pose(ps,t,DUR,0<=x<len(MOUTH)-4,c.blink_at(f,BL),o,.5+.4*sin(f*.9),pp),sq,hop); g=c.outline(im,True); g[...,:3]*=np.array([(1,1,1),(1.0,.96,.94),(1.0,.93,.78),(.86,.95,1.0),(.96,.98,1),(1,1,1)][k],'f4'); b=g[...,:3]+b*(1-g[...,3:])
    P=lambda yc:1868-hop-(1085-yc)*.9*(1+sq); e=pop(s+.1,99,t) if s>0 else 0                                     # acessorio de cada mundo
    if k==1: paste(b,CAPA,540,P(258),e*.98)
    if k==2:
        paste(b,MASC,540,P(362),e*.86)
        for i in range(5): m=(t*.7+i*.2)%1; paste(b,BOLHA,575+30*sin(5*m+i),P(420)-420*m,.35+.5*m,(1-m)*e)
    if k==3: paste(b,OCU,540,P(355)-160*(1-ease(s+.1,s+.4,t)),.8,min(1,e))
    for s2,_ in SNAP:
        q=pop(s2-.02,s2+.36,t); paste(b,TEC,MAO[0]-40,MAO[1]-130,q*.95)
    for i,f2 in enumerate(FALHA): paste(b,PFF,MAO[0]-40+30*i,MAO[1]-130-24*i,pop(f2,f2+.34,t)*.75)
    if FALHA[-1]+.1<t<T[32]: paste(b,OLHO,760,960,pop(FALHA[-1]+.1,T[32],t))
    for n,(g,q) in enumerate(zip(GR,CAP)):
        t0=T[g[0][0]]-.03; pr=GR[n+1][0][0] if n+1<len(GR) else len(T); t1=min(T[pr]-.03 if pr<len(T) else 99,F[pr-1]+.3)
        if t0<=t<t1: j=max(i for i,(w,_) in enumerate(g) if i==0 or T[w]-.03<=t); paste(b,q[j],540,842,float(np.interp(t-t0,[0,.07,.14],[.8,1.06,1])))
    if t>F[-1]+.3: paste(b,v3.FIMC,540,842,pop(F[-1]+.3,99,t)*(1+.03*sin(2*pi*1.2*t)))
    return c.u8(b)
def audio():
    sr=44100; n=int(DUR*sr); tm=np.arange(n)/sr; m=np.zeros(n+sr*2); s=np.zeros(n+sr); r=np.random.default_rng(1); hz=lambda k:440*2**((k-69)/12); L=lambda x:np.arange(int(x*sr))/sr
    def put(a,at,x):
        i=int(at*sr); q=min(len(x),len(a)-i)
        if q>0: a[i:i+q]+=x[:q]
    B=.56; q=L(1.2); d=L(.3); kick=np.sin(2*pi*(48*d+3*(1-np.exp(-d*30))))*np.exp(-d*11); h=np.diff(r.normal(size=int(.05*sr)),append=0)*np.exp(-L(.05)*90); cl=r.normal(size=int(.14*sr))*np.exp(-L(.14)*28)
    pl=lambda k,g,dec=4:g*sum(a*np.sin(2*pi*hz(k)*j*q)*np.exp(-q*dec*j**.7) for j,a in((1,1),(2,.5),(3,.25),(4,.12)))*np.minimum(q/.004,1)
    for i in range(int(DUR/B)+1):
        a=((45,57,60,64),(41,57,60,65),(48,55,60,64),(43,55,59,62))[i//4%4]; put(m,i*B,.8*kick); put(m,i*B,.12*cl*(i%2))
        for j in(0,.5): put(m,(i+j)*B,pl(a[0],.42,3)); put(m,(i+j+.25)*B,.1*h); put(m,(i+j)*B,pl(a[1+(i*2+int(j*2))%3]+12,.2))
    m=m[:n]; ab=np.convolve(m,np.hanning(90)/np.hanning(90).sum(),'same')*1.5; e=np.zeros(n)            # lua e mar: musica abafada
    for (a,k),z in zip(SNAP,[x for x,_ in SNAP[1:]]+[DUR]):
        if k in(1,2): e+=np.clip((tm-a)/.05,0,1)*np.clip((z-tm)/.05,0,1)
    m=m*(1-e)+ab*e; m*=1-.95*np.clip((tm-FALHA[0])/.05,0,1)*np.clip((T[32]-tm)/.05,0,1)               # silencio comico quando o estalo falha
    sn=np.diff(r.normal(size=int(.09*sr)),append=0)*np.exp(-L(.09)*85)+.7*np.sin(2*pi*2300*L(.09))*np.exp(-L(.09)*120); w=L(.5); wh=np.convolve(r.normal(size=len(w)),np.ones(14)/14,'same')*np.sin(pi*w/.5)**2
    for a,_ in SNAP: put(s,a,.9*sn); put(s,a+.09,.25*sn); put(s,a,1.3*wh); put(s,a+.02,.9*np.sin(2*pi*(70*w-50*w*w))*np.exp(-w*7))
    for a in FALHA: put(s,a,.35*sn)
    put(s,FALHA[-1]+.25,.3*np.sin(2*pi*(330*w-240*w*w))*np.exp(-w*5)); put(s,LOJA_T+.4,.8*np.sin(2*pi*(90*w-60*w*w))*np.exp(-w*9))
    for ks,a,g in(((81,85,88,93),MUDA,.17),((88,93),T[41]+.05,.2)): [put(s,a+i*.07,g*np.sin(2*pi*hz(k)*q)*np.exp(-q*4)) for i,k in enumerate(ks)]
    for i in range(8): put(s,T[39]+i*(T[40]-T[39])/8,.2*np.sin(2*pi*1300*L(.03))*np.exp(-L(.03)*130))
    a=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',VOZ,'-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True,check=True).stdout,'f4'); vz=np.zeros(n); put(vz,V,a*(.85/abs(a).max()))
    x=(vz+m/abs(m).max()*.17+s[:n]*.42)*np.clip(tm/.05,0,1)*np.clip((DUR-tm)/.8,0,1)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-f','f32le','-ar',str(sr),'-ac','1','-i','-','-af','loudnorm=I=-15:TP=-1.5','-ar','48000','/tmp/r4.wav'],input=np.tanh(x).astype('f4').tobytes(),check=True)
if __name__=='__main__':
    if len(sys.argv)==2:
        for f in sys.argv[1].split(','): cv2.imwrite(f'/tmp/r4_{f}.png',frame(int(f)))
    elif len(sys.argv)==3:
        i=int(sys.argv[2]); p=c.enc(f'/tmp/r4_{i}.mp4',c.X264)
        for f in range(N*i//4,N*(i+1)//4): p.stdin.write(frame(f).tobytes())
        p.stdin.close(); assert p.wait()==0
    else:
        ps=[subprocess.Popen([sys.executable,__file__,'parte',str(i)]) for i in range(4)]; audio(); assert all(p.wait()==0 for p in ps)
        open('/tmp/r4.txt','w').write(''.join(f"file '/tmp/r4_{i}.mp4'\n" for i in range(4)))
        subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i','/tmp/r4.txt','-i','/tmp/r4.wav','-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart',HERE+'/estalo.mp4'],check=True)
