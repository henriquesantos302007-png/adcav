"""Video 02 do Rei Calado. Trocar a voz: por voz.mp3/voz.wav aqui, correr tempos.py <modelo> . 17 e depois video.py."""
import sys,os,glob,json,subprocess,importlib.util
from math import sin,cos,pi
HERE=os.path.dirname(os.path.abspath(__file__)); sp=importlib.util.spec_from_file_location('v01',HERE+'/../01-calado/video.py'); v=importlib.util.module_from_spec(sp); sp.loader.exec_module(v)
import cv2,numpy as np
from PIL import Image,ImageDraw
c,paste,text,spr,pop,ease=v.c,v.paste,v.text,v.spr,v.pop,v.ease; AZ,BR,ESC=v.AZ,v.BR,v.ESC
FPS,V=30,.6; VOZ=glob.glob(HERE+'/voz.*')[0]; WT=json.load(open(HERE+'/tempos.json')); T=[a+V for _,a,_ in WT]; FALA=WT[-1][2]+V; DUR=round(FALA+4.6,1); N=int(DUR*FPS); FIMT=FALA+1.0
GR=[[(0,'DOU'),(1,'AOS OUTROS')],[(3,'O QUE'),(5,'NUNCA')],[(6,'RECEBI.')],[(7,'NÃO É'),(9,'FRAQUEZA.')],[(10,'É NÃO'),(12,'DEIXAR')],[(13,'O MUNDO')],[(15,'ME'),(16,'MUDAR.')]]
CAP=[[text([(w,AZ if i==j else BR) for i,(_,w) in enumerate(g)],82,9) for j in range(len(g))] for g in GR]
POSES=[(0,0),(T[1]-.1,1),(T[7]-.1,2),(T[10]-.1,3),(FIMT,0)]
SW,SH=960,540; SX,SY=60,215                         # tela do cinema
def img(w,h,draw,S=3):
    im=Image.new('RGBA',(w*S,h*S)); draw(ImageDraw.Draw(im),S); return spr(im.resize((w,h),Image.LANCZOS))
def guarda(d,S):
    d.line([170*S,40*S,170*S,250*S],fill=ESC,width=13*S); d.line([170*S,40*S,170*S,250*S],fill=(190,205,230),width=6*S); d.arc([170*S-3*S,232*S,204*S,272*S],0,180,fill=(190,205,230),width=7*S)
    for g,q in((6,ESC),(0,(46,124,246))): d.pieslice([(14-g)*S,(16-g)*S,(326+g)*S,(256+g)*S],180,360,fill=q)
    d.pieslice([92*S,16*S,248*S,256*S],180,360,fill=(102,176,255))
    for x in(14,92,170,248): d.ellipse([x*S,122*S,(x+78)*S,150*S],fill=(0,0,0,0))
    d.line([170*S,4*S,170*S,18*S],fill=ESC,width=8*S)
GU=img(340,280,guarda)
def gato(feliz):
    def f(d,S):
        P=lambda *a:[q*S for q in a]; G=(92,98,122)
        for g,q in((5,ESC),(0,G)):
            d.polygon(P(38-g,62,44-g,8-g,84+g,40),fill=q); d.polygon(P(142+g,62,136+g,8-g,96-g,40),fill=q); d.ellipse(P(30-g,28-g,150+g,128+g),fill=q)
        d.polygon(P(48,46,51,22,70,38),fill=(236,150,170)); d.polygon(P(132,46,129,22,110,38),fill=(236,150,170))
        for x in(66,114):
            if feliz: d.arc(P(x-12,64,x+12,90),180,360,fill=ESC,width=5*S)
            else: d.ellipse(P(x-12,60,x+12,90),fill=(255,226,130)); d.ellipse(P(x-6,63,x+6,88),fill=ESC)
        d.polygon(P(84,90,96,90,90,98),fill=(236,150,170)); d.arc(P(74,92,90,106),10,170,fill=ESC,width=3*S); d.arc(P(90,92,106,106),10,170,fill=ESC,width=3*S)
        d.rectangle(P(9,103,171,186),fill=ESC); d.rectangle(P(14,108,166,181),fill=(176,122,74)); d.rectangle(P(14,108,166,122),fill=(204,150,96)); d.rectangle(P(80,122,100,181),fill=(158,106,62))
    return img(180,190,f)
GATO=[gato(0),gato(1)]
def tela():                                         # rua da cidade, so com o que cabe na tela
    b=cv2.resize(c.scenery()[425:1000],(SW,415),interpolation=cv2.INTER_AREA).astype('f4'); g=np.zeros((SH,SW,3),'f4'); g[:415]=b
    y=np.linspace(0,1,SH-415)[:,None,None]; g[415:]=np.array([92,40,30])*(1-y)+np.array([128,58,42])*y; g[411:418]=(168,84,58); return g
RUA=tela(); CINZA=(RUA@np.array([.114,.587,.299],'f4'))[...,None]*np.array([.82,.72,.68],'f4')
def cinema():
    y=np.linspace(0,1,1920)[:,None,None]; b=(np.array([16,8,6])*(1-y)+np.array([44,18,14])*y)*np.ones((1,1080,1)); b=b.astype('f4').copy()
    for i in range(-7,8): cv2.line(b,(540+i*60,SY-20),(540+i*230,-60),(40,24,20),2,cv2.LINE_AA)
    for i in range(1,8): cv2.line(b,(0,int(SY-20-4.2*i*i)),(1080,int(SY-20-4.2*i*i)),(40,24,20),2,cv2.LINE_AA)
    for r in range(7):                                # filas de cadeiras com corredor ao meio
        w=66+r*26; yy=985+int(38*r+13*r*r); k=.75+r*.05
        for q in range(-9,10):
            x=540+q*(w+8)
            if abs(x-540)<150+r*22: continue
            cv2.rectangle(b,(int(x-w/2),yy+w//4),(int(x+w/2),yy+w*2),(46*k,20*k,16*k),-1); cv2.ellipse(b,(int(x),yy+w//4),(w//2,w//4),0,180,360,(46*k,20*k,16*k),-1,cv2.LINE_AA); cv2.ellipse(b,(int(x),yy+w//4),(w//2,w//4),0,180,360,(104*k,50*k,36*k),3,cv2.LINE_AA)
    sh=np.zeros((1920,1080),'f4'); cv2.ellipse(sh,(540,c.FEET-8),(230,34),0,0,360,.7,-1); return b*(1-cv2.GaussianBlur(sh,(0,0),16)[...,None])
CINE=cinema(); halo=np.zeros((480,270),'f4'); cv2.rectangle(halo,(SX//4,SY//4),((SX+SW)//4,(SY+SH)//4),1,-1); HALO=cv2.resize(cv2.GaussianBlur(halo,(0,0),30),(1080,1920))[...,None]
luz=np.zeros((480,270),'f4'); cv2.fillPoly(luz,[np.array([(60,190),(210,190),(260,480),(10,480)])],1); LUZ=cv2.resize(cv2.GaussianBlur(luz,(0,0),28),(1080,1920))[...,None]
R=np.random.default_rng(5).random((190,4)); BUB=[(v.bubble('bobo…',34),470,120,T[7]-.35),(v.bubble('trouxa',34),215,95,T[7])]
HE=cv2.resize(v.HEART,(120,120),interpolation=cv2.INTER_AREA); STAR=v.STAR
def rua(t):
    muda=ease(T[16]-.05,T[16]+.9,t); cz=ease(T[10],T[10]+.6,t)*(1-muda); chuva=1-ease(T[16],T[16]+.5,t)
    b=RUA*(1-cz)+CINZA*cz; b=b*(.62+.5*muda)
    for x,y,s,ph in R[:70]: paste(b,STAR,x*SW,y*y*170+6,.35+.7*s,muda*(.6+.4*sin(2*pi*(t*.7+ph))),True)
    q=ease(T[1]-.15,T[2]+.25,t); ux=372+(640-372)*q; uy=165+62*q-70*sin(pi*q); ang=-14*(1-q)+8*q    # o guarda-chuva passa dele para o gato
    paste(b,GATO[int(q>.95)],650,408,.82)
    k=0 if t<T[1]-.3 or q>.99 and t>T[2]+.7 else 1
    f=c.pose(k,t,DUR,False,c.blink_at(int(t*FPS),[64,150,230]),0,.5,0)[:, ::-1].copy(); a=f[...,3].clip(0,1)
    if cz+muda>0:                                      # ele nao perde a cor
        g=cv2.GaussianBlur(cv2.dilate(a,np.ones((19,19))),(0,0),12); f=f+np.dstack([g[...,None]*np.array([255,150,40],'f4'),g])*(1-a[...,None])*.95*max(cz,muda)
    paste(b,f,330+(248+c.OX-400)*.37,500-(1085-576)*.37,.37)
    M=cv2.getRotationMatrix2D((170,140),-ang,1); paste(b,cv2.warpAffine(GU,M,(340,280)),ux,uy+20,.86)
    if chuva>.02:
        lay=np.zeros((SH,SW),'f4')
        for x,y,s,ph in R:
            z=(y+t*(1.5+s*.7))%1; px=x*(SW+80)-30*z; py=z*(SH+60)-30; dentro=abs(px-ux)<128 and py>uy-40
            if not dentro: cv2.line(lay,(int(px),int(py)),(int(px-6),int(py+26+14*s)),.35+.4*s,2,cv2.LINE_AA)
        b=b+(lay*chuva)[...,None]*np.array([215,185,165],'f4')
    if cz+muda>0: paste(b,HE,330,72,max(cz,muda)*(1+.08*max(0,sin(2*pi*1.25*t))**3)*.8)
    for i in range(3):
        z=t-T[16]-.35-i*.4
        if 0<z<1.6: paste(b,HE,690+22*sin(3*z+i),330-90*z,.28,1-z/1.6)
    for s,x,y,t0 in BUB: paste(b,s,x,y,pop(t0,T[10]+.05,t)*.95)
    return b
FIM=[(text([('Dou aos outros',BR)],58,6,'Bold'),150),(text([('o que',BR),('nunca recebi.',AZ)],58,6,'Bold'),226),(text([('Não é fraqueza.',BR)],58,6,'Bold'),302),(text([('É não deixar o mundo',BR),('me mudar.',AZ)],52,6,'Bold'),378)]
CR=v.crown(.8); AR=text([(v.ARROBA,BR)],38,5,'Bold')
ENV=c.envelope(VOZ,None); MOUTH,_=c.timeline(ENV); BL=[40,112,176,240,300]
def frame(f):
    t=f/FPS; e=ease(FIMT-.3,FIMT+.2,t); s=rua(t); s=s*(1-.62*e)
    if e:
        z=ease(FIMT,FIMT+.4,t); paste(s,CR,480,72,.75+.25*z,z)
        for i,(x,y) in enumerate(FIM): z=ease(FIMT+.1+i*.16,FIMT+.5+i*.16,t); paste(s,x,480,y+18*(1-z),1,z)
        z=ease(FIMT+.9,FIMT+1.3,t); paste(s,AR,480,470,1,z)
    s=s.clip(0,255); liga=ease(0,.18,t)*.6+.4; m=s.mean((0,1)); b=CINE+HALO*(m*.75)*liga+LUZ*m*.42*liga; b[SY-8:SY+SH+8,SX-8:SX+SW+8]=(10,5,4); b[SY:SY+SH,SX:SX+SW]=s*liga
    x=int(round((t-V)*FPS)); o=float(MOUTH[x]) if 0<=x<len(MOUTH) else 0.
    PF=[(round(p*FPS),k) for p,k in POSES]; k=[q for a,q in PF if a<=f][-1]; near=min((f-a for a,_ in PF[1:]),key=abs); sq,hop,pp=c.popcurve(near)
    im=c.place(c.pose(k,t,DUR,0<=x<len(MOUTH)-4,c.blink_at(f,BL),o,.5+.4*sin(f*.9),pp),sq,hop); g=c.outline(im,True); b=g[...,:3]+b*(1-g[...,3:])
    for n,(g,s) in enumerate(zip(GR,CAP)):
        t0=T[g[0][0]]-.03; last=g[-1][0]; prox=T[GR[n+1][0][0]]-.03 if n+1<len(GR) else 99; t1=min(prox,WT[last][2]+V+.35)
        if t0<=t<t1: j=max(i for i,(w,_) in enumerate(g) if i==0 or T[w]-.03<=t); paste(b,s[j],540,842,float(np.interp(t-t0,[0,.07,.14],[.8,1.06,1])))
    return c.u8(b)
def audio():
    sr=44100; n=int(DUR*sr); m=np.zeros(n+sr*3); t=np.arange(sr*3)/sr; hz=lambda k:440*2**((k-69)/12)
    def note(k,at,vol,dec=1.4):
        x=sum(a*np.sin(2*pi*hz(k)*h*t)*np.exp(-t*dec*(.6+.5*h)) for h,a in((1,1),(2,.4),(3,.16),(4,.06)))*np.minimum(t/.006,1); i=int(at*sr); q=min(len(m)-i,len(x))
        if q>0: m[i:i+q]+=vol*x[:q]
    ch=[(50,57,62,65),(46,58,62,65),(41,57,60,65),(48,55,60,64)]; B=.66      # Dm Bb F C
    for i in range(int(DUR/(4*B))+1):
        a=ch[i%4]; note(a[0],i*4*B,.5,.7)
        for j,q in enumerate((1,2,3,2,3,2,1,2)): note(a[q]+12*(j in(2,4)),(i*4+j/2)*B,.24)
    wet=np.zeros_like(m)
    for d,g in((.083,.35),(.137,.28),(.211,.22),(.337,.16),(.49,.1)): k=int(d*sr); wet[k:]+=g*m[:-k]
    m=(m+wet)[:n]; tm=np.arange(n)/sr; s=np.zeros(n)
    r=np.random.default_rng(1).normal(size=n+200); chuva=np.convolve(r,np.ones(9)/9,'same')[:n]-np.convolve(r,np.ones(90)/90,'same')[:n]; chuva*=.16*np.clip((T[16]+.6-tm)/.8,0,1)
    def fx(at,x): i=int(at*sr); q=min(len(x),n-i); s[i:i+q]+=x[:q]
    q=np.arange(int(.12*sr))/sr
    for at in(T[7]-.35,T[7]): fx(at,.3*np.sin(2*pi*(420*q+2200*q*q))*np.exp(-q*38))
    q=np.arange(int(1.5*sr))/sr
    for i,k in enumerate((81,86,89,93,98)): fx(T[16]+.1+i*.08,.14*np.sin(2*pi*hz(k)*q)*np.exp(-q*3.2))
    a=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',VOZ,'-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True,check=True).stdout,'f4'); vz=np.zeros(n); i=int(V*sr); vz[i:i+len(a)]=a*(.85/abs(a).max())
    x=vz+m/abs(m).max()*.2+s*.4+chuva*.1; x*=np.clip(tm/.1,0,1)*np.clip((DUR-tm)/1.2,0,1)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-f','f32le','-ar',str(sr),'-ac','1','-i','-','-af','loudnorm=I=-15:TP=-1.5','-ar','48000','/tmp/r2.wav'],input=np.tanh(x).astype('f4').tobytes(),check=True)
if __name__=='__main__':
    if len(sys.argv)==2:
        for f in sys.argv[1].split(','): cv2.imwrite(f'/tmp/r2_{f}.png',frame(int(f)))
    elif len(sys.argv)==3:
        i=int(sys.argv[2]); p=c.enc(f'/tmp/r2_{i}.mp4',c.X264)
        for f in range(N*i//4,N*(i+1)//4): p.stdin.write(frame(f).tobytes())
        p.stdin.close(); assert p.wait()==0
    else:
        ps=[subprocess.Popen([sys.executable,__file__,'parte',str(i)]) for i in range(4)]; audio(); assert all(p.wait()==0 for p in ps)
        open('/tmp/r2.txt','w').write(''.join(f"file '/tmp/r2_{i}.mp4'\n" for i in range(4)))
        subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i','/tmp/r2.txt','-i','/tmp/r2.wav','-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart',HERE+'/rei_calado_02.mp4'],check=True)
