"""Video 01 do Rei Calado. video.py = renderiza tudo | video.py quadros 30,60 = imagens de teste"""
import sys,os,subprocess
from math import sin,cos,pi
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE+'/../../personagem-2d/chibi')
import chibi as c,cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
FPS,DUR,V=30,11.0,.7; N=int(DUR*FPS); ARROBA='@oreicalado'
FT='/usr/share/fonts/opentype/inter/Inter-%s.otf'; font=lambda s,w='ExtraBold':ImageFont.truetype(FT%w,s)
AZ,BR,ESC=(102,186,255),(255,255,255),(8,10,28)
# legenda: grupos de palavras com o inicio de cada uma (tempo da voz)
LEG=[([('ME',.08),('CHAMAM',.24)],.62),([('DE',.64),('CALADO.',.84)],1.9),([('MAS',2.32),('NINGUÉM',2.56)],2.86),
     ([('PERGUNTOU',2.88)],3.98),([('O QUE',4.04),('EU TAVA',4.21)],4.54),([('GUARDANDO.',4.56)],6.3)]
POSES=[(0,0),(2.22,2),(3.96,3),(7.1,0)]            # tempo da voz -> pose
ABRE=5.45                                           # cadeado abre (tempo do video)
def ease(a,b,t): return float(c.ss(a,b,t))
def pop(t0,t1,t):                                   # entra com quique, sai encolhendo
    if t<t0 or t>t1: return 0.
    x=t-t0; return float(np.interp(x,[0,.1,.18,.27],[.3,1.12,.96,1]))*float(np.interp(t1-t,[0,.12],[.2,1]))

def spr(im):
    a=np.asarray(im).astype('f4'); al=a[...,3:]/255; return np.dstack([a[...,2::-1]*al,al])
def paste(f,s,cx,cy,k=1.,op=1.,add=False):
    if k<=.02 or op<=.01: return
    h,w=max(1,round(s.shape[0]*k)),max(1,round(s.shape[1]*k)); r=cv2.resize(s,(w,h),interpolation=cv2.INTER_AREA if k<1 else cv2.INTER_LINEAR)*op
    x,y=round(cx-w/2),round(cy-h/2); x0,y0,x1,y1=max(x,0),max(y,0),min(x+w,f.shape[1]),min(y+h,f.shape[0])
    if x0>=x1 or y0>=y1: return
    r=r[y0-y:y1-y,x0-x:x1-x]; f[y0:y1,x0:x1]=r[...,:3]+f[y0:y1,x0:x1]*(1 if add else 1-r[...,3:])
def text(parts,size,stroke,weight='ExtraBold'):
    f=font(size,weight); sp=f.getlength(' '); w=int(sum(f.getlength(p) for p,_ in parts)+sp*(len(parts)-1))+4*stroke; h=int(size*1.5)+2*stroke
    im=Image.new('RGBA',(w,h)); d=ImageDraw.Draw(im); x=2*stroke
    for p,col in parts: d.text((x,h/2),p,font=f,fill=col,anchor='lm',stroke_width=stroke,stroke_fill=ESC); x+=f.getlength(p)+sp
    return spr(im)
def bubble(t,size,dots=False):
    f=font(size,'Bold'); tw=int(f.getlength(t)); w,h=tw+90,size+66; S=2
    im=Image.new('RGBA',((w+20)*S,(h+60)*S)); d=ImageDraw.Draw(im); o=10
    tail=[(w*.42,h-6),(w*.62,h-6),(w*.46,h+42)]
    for g,col in((7,ESC),(0,BR)):
        d.rounded_rectangle([(o-g)*S,(o-g)*S,(o+w+g-1)*S if g==0 else (o+w+g)*S,(o+h+g)*S],(h//2)*S,fill=col)
        cx=sum(p[0] for p in tail)/3; cy=sum(p[1] for p in tail)/3
        d.polygon([((o+cx+(x-cx)*(1+g/22))*S,(o+cy+(y-cy)*(1+g/22))*S) for x,y in tail],fill=col)
    d.text(((o+w/2)*S,(o+h/2)*S),t,font=font(size*S,'Bold'),fill=(24,28,60),anchor='mm')
    return spr(im.resize((w+20,h+60),Image.LANCZOS))
def heart():
    S,R=3,400; im=Image.new('RGBA',(R*S,R*S)); u=np.linspace(0,2*pi,400)
    def pts(k,dx=0,dy=0): return [((R/2+dx+k*16*sin(a)**3)*S,(R/2-14+dy-k*(13*cos(a)-5*cos(2*a)-2*cos(3*a)-cos(4*a)))*S) for a in u]
    d=ImageDraw.Draw(im); d.polygon(pts(10.9),fill=ESC); d.polygon(pts(10.2),fill=(24,84,214)); d.polygon(pts(9.2,-5,-6),fill=(46,124,246)); d.polygon(pts(7.4,-14,-14),fill=(78,156,255))
    d.ellipse([92*S,98*S,142*S,132*S],fill=(196,226,255)); d.ellipse([84*S,138*S,102*S,156*S],fill=(196,226,255))
    return spr(im.resize((R,R),Image.LANCZOS))
def lock(op):
    S=3; im=Image.new('RGBA',(200*S,240*S)); d=ImageDraw.Draw(im); up=op*26
    def shack(w,col,g):
        x0,x1,y=62,138,72-up; d.arc([(x0-g)*S,(y-38-g)*S,(x1+g)*S,(y+38+g)*S],180,360,fill=col,width=(w+2*g)*S)
        d.rectangle([(x0-g)*S,y*S,(x0+w+g)*S,130*S],fill=col); d.rectangle([(x1-w-g)*S,y*S,(x1+g)*S,(130 if op<.05 else y+22+g)*S],fill=col)
    shack(17,ESC,6); shack(17,(208,220,240),0)
    for g,col in((6,ESC),(0,(255,200,84))): d.rounded_rectangle([(42-g)*S,(112-g)*S,(158+g)*S,(206+g)*S],20*S,fill=col)
    d.rounded_rectangle([50*S,119*S,150*S,133*S],7*S,fill=(255,226,150)); d.ellipse([87*S,142*S,113*S,168*S],fill=(70,44,16)); d.polygon([(95*S,160*S),(105*S,160*S),(110*S,190*S),(90*S,190*S)],fill=(70,44,16))
    return spr(im.resize((200,240),Image.LANCZOS))
def blob(r,col):
    y,x=np.mgrid[-r:r,-r:r]/r; a=np.exp(-(x*x+y*y)*4.5)*np.clip(1-np.hypot(x,y),0,1); return np.dstack([a*v for v in col[::-1]]+[a]).astype('f4')
def crown(s):
    S=4; im=Image.new('RGBA',(120*S,90*S)); d=ImageDraw.Draw(im)
    d.polygon([(x*S,y*S) for x,y in((8,20),(34,44),(60,8),(86,44),(112,20),(100,66),(20,66))],fill=AZ); d.rounded_rectangle([20*S,72*S,100*S,84*S],4*S,fill=AZ); return spr(im.resize((int(120*s),int(90*s)),Image.LANCZOS))

BG=c.scenery().astype('f4'); HEART=heart(); LK=[lock(i/6) for i in range(7)]; GL=blob(420,(70,140,255)); SPK=blob(26,(190,225,255)); STAR=blob(14,(235,242,255))
CAP=[[text([(w,AZ if i==j else BR) for i,(w,_) in enumerate(g)],82,9) for j in range(len(g))] for g,_ in LEG]
BUB=[(bubble('que quieto…',46),330,400,.2),(bubble('estranho',46),770,300,.95),(bubble('calado',62),560,600,V+.84)]; DOTS=[bubble('.'*i or ' ',90) for i in(1,2,3)]
SAI=[('saudade',-300,-190),('amor',285,-230),('medo',-330,30),('fé',325,10),('perdão',20,-330)]
SAIS=[text([(w,AZ if i%2 else BR)],58,6,'Bold') for i,(w,_,_) in enumerate(SAI)]
rng=np.random.default_rng(12); PT=rng.random((70,5)); ST=[(x,y,s,p) for x,y,s,p in rng.random((130,4)) if np.hypot(x*1080-230,y*y*480-240)>135]
FIM=[([('Me chamam de',BR),('calado.',AZ)],430),([('Mas ninguém perguntou',BR)],517),([('o que eu tava',BR)],604),([('guardando.',AZ)],691)]
FIMS=[(text(p,66,7,'Bold'),y) for p,y in FIM]; CR=crown(1.); AR=text([(ARROBA,BR)],46,6,'Bold')

ENV=c.envelope(HERE+'/voz.mp3',None); MOUTH,_=c.timeline(ENV); BL=[20,96,170,226,290]
def frame(f):
    t=f/FPS; b=BG.copy(); lit=ease(ABRE,ABRE+1.6,t)
    for x,y,s,ph in ST: paste(b,STAR,x*1080,y*y*480+10,.5+1.1*s,lit*(.55+.45*sin(2*pi*(t*.7+ph))),True)
    gl=ease(4.6,5.2,t)*(1-ease(7.3,7.9,t)); beat=1+.045*max(0,sin(2*pi*1.25*t))**3
    fl=float(np.interp(t,[ABRE-.02,ABRE+.06,ABRE+.7],[0,1,0]))
    if gl: paste(b,GL,540,520,1+.35*fl,gl*(.55+.5*fl),True)
    # boneco
    v=int(round((t-V)*FPS)); o=float(MOUTH[v]) if 0<=v<len(MOUTH) else 0.
    PF=[(round((p+V)*FPS) if p else 0,k) for p,k in POSES]; k=[q for a,q in PF if a<=f][-1]; near=min((f-a for a,_ in PF[1:]),key=abs); sq,hop,pp=c.popcurve(near)
    im=c.place(c.pose(k,t,DUR,0<=v<len(MOUTH)-4,c.blink_at(f,BL),o,.5+.4*sin(f*.9),pp),sq,hop); g=c.outline(im,True); b=g[...,:3]+b*(1-g[...,3:])
    # cena 1: o que dizem dele
    for s,x,y,t0 in BUB: paste(b,s,x,y+6*sin(2*pi*.5*t+x),pop(t0,2.95,t))
    # cena 2: ninguem perguntou -> balao com reticencias que desiste
    paste(b,DOTS[int(t*4)%3],560,560,pop(3.3,9,t)*(1-.15*ease(4.1,4.55,t)),1-ease(4.1,4.55,t))
    # cena 3: coracao trancado abre
    k=pop(4.66,7.85,t)
    if k:
        sh=7*sin(t*70)*ease(5.05,5.4,t)*(t<ABRE); paste(b,HEART,540+sh,510,k*beat*(1+.1*fl))
        op=ease(ABRE,ABRE+.15,t); fall=max(0,t-ABRE-.45); paste(b,LK[round(op*6)],540+sh+60*fall,535+900*fall*fall,k*.78,1-ease(.25,.55,fall))
    for (w,dx,dy),s,i in zip(SAI,SAIS,range(9)):
        q=t-ABRE-.1-i*.13
        if q>0: e=1-(1-min(q/1.0,1))**3; paste(b,s,540+dx*e,520+dy*e-14*q,.3+.7*e,min(q*5,1)*(1-ease(7.25,7.75,t)))
    for x,sp,sz,ph,d in PT:
        q=t-ABRE-d*1.3; life=1.5+sp
        if 0<q<life: paste(b,SPK,540+(x-.5)*760*(q/life)**.7+18*sin(5*q+ph*6),500-(250+330*sp)*(q/life),.4+sz,(1-q/life)**.8,True)
    # zoom lento ate o cadeado abrir
    z=1+.05*ease(4.6,ABRE,t)*(1-ease(6.9,7.9,t))+.02*fl
    if z>1.0005: b=cv2.warpAffine(b.astype('f4'),np.float32([[z,0,540*(1-z)],[0,z,1000*(1-z)]]),(1080,1920),borderMode=cv2.BORDER_REPLICATE)
    for (g,end),s in zip(LEG,CAP):
        t0,t1=g[0][1]+V-.03,end+V
        if t0<=t<t1: j=max(i for i,(_,a) in enumerate(g) if i==0 or a+V-.03<=t); paste(b,s[j],540,842,float(np.interp(t-t0,[0,.07,.14],[.8,1.06,1])),1)
    for i,(s,y) in enumerate(FIMS): e=ease(7.9+i*.16,8.3+i*.16,t); paste(b,s,540,y+26*(1-e),1,e)
    e=ease(8.7,9.1,t); paste(b,CR,540,318,.75+.25*e,e); paste(b,AR,540,812,1,e)
    return c.u8(b)

def music():
    """trilha original: piano e pad em la menor + efeitos; 44,1 kHz"""
    sr=44100; n=int(DUR*sr); m=np.zeros(n+sr*3); t=np.arange(sr*3)/sr; hz=lambda k:440*2**((k-69)/12)
    def note(k,at,vol,dec=1.5):
        x=sum(a*np.sin(2*pi*hz(k)*h*t*(1+.0003*h*h))*np.exp(-t*dec*(.6+.5*h)) for h,a in((1,1),(2,.42),(3,.18),(4,.07)))*np.minimum(t/.006,1); i=int(at*sr); e=min(len(m)-i,len(x)); m[i:i+e]+=vol*x[:e]
    beat=.6875; ch=[(45,57,60,64),(41,57,60,65),(48,55,60,64),(43,55,59,62)]      # Am F C G, 4 tempos cada
    for i in range(4):
        a=i*beat*4; note(ch[i][0],a,.5,.7)
        for j,q in enumerate((1,2,3,2,1,3,2,1)): note(ch[i][q]+12*(j%2 and i>1),a+j*beat/2,.26)
    tt=np.arange(len(m))/sr; pad=np.zeros(len(m))
    for i in range(4):
        env=np.clip((tt-i*beat*4)/.8,0,1)*np.clip(((i+1)*beat*4+.6-tt)/.8,0,1); pad+=env*sum(np.sin(2*pi*hz(k)*tt)+np.sin(2*pi*hz(k)*1.004*tt) for k in ch[i][1:])*.035
    m+=pad; wet=np.zeros_like(m)
    for d,g in((.083,.35),(.137,.28),(.211,.22),(.337,.16),(.49,.1)): k=int(d*sr); wet[k:]+=g*m[:-k]
    m=m+wet
    s=np.zeros_like(m)
    def fx(at,x): i=int(at*sr); s[i:i+len(x)]+=x[:len(s)-i]
    q=np.arange(int(.12*sr))/sr
    for at in(.2,.95,V+.84,3.3): fx(at,.35*np.sin(2*pi*(420*q+2200*q*q))*np.exp(-q*38))
    fx(ABRE-.02,.5*np.random.default_rng(1).normal(size=len(q))*np.exp(-q*160)+.4*np.sin(2*pi*1900*q)*np.exp(-q*60))
    q=np.arange(int(1.6*sr))/sr
    for i,k in enumerate((81,84,88,91,96)): fx(ABRE+.05+i*.07,.16*np.sin(2*pi*hz(k)*q)*np.exp(-q*3.2))
    return sr,m[:n],s[:n]
def audio():
    sr,m,s=music(); raw=subprocess.run(['ffmpeg','-loglevel','error','-i',HERE+'/voz.mp3','-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True,check=True).stdout
    vz=np.zeros(len(m)); a=np.frombuffer(raw,'f4'); i=int(V*sr); vz[i:i+len(a)]=a*(.85/abs(a).max())
    duck=np.convolve((abs(vz)>.02).astype(float)[::441],np.ones(35)/35,'same'); duck=np.interp(np.arange(len(m)),np.arange(len(duck))*441,duck)
    x=vz+m/abs(m).max()*(.30-.15*duck)+s*.45; tm=np.arange(len(x))/sr; x*=np.clip(tm/.15,0,1)*np.clip((DUR-tm)/1.0,0,1); x=np.tanh(x*1.05)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-f','f32le','-ar',str(sr),'-ac','1','-i','-','-af','loudnorm=I=-15:TP=-1.5','-ar','48000','/tmp/rei_audio.wav'],input=x.astype('f4').tobytes(),check=True)

if __name__=='__main__':
    if len(sys.argv)>1 and sys.argv[1]=='quadros':
        for f in map(int,sys.argv[2].split(',')): cv2.imwrite(f'/tmp/rei_{f}.png',frame(f))
    elif len(sys.argv)>1:
        i=int(sys.argv[2]); p=c.enc(f'/tmp/rei_{i}.mp4',c.X264)
        for f in range(N*i//4,N*(i+1)//4): p.stdin.write(frame(f).tobytes())
        p.stdin.close(); assert p.wait()==0
    else:                                           # 4 processos, um quarto do video cada
        ps=[subprocess.Popen([sys.executable,__file__,'parte',str(i)]) for i in range(4)]; audio(); assert all(p.wait()==0 for p in ps)
        open('/tmp/rei.txt','w').write(''.join(f"file '/tmp/rei_{i}.mp4'\n" for i in range(4)))
        subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i','/tmp/rei.txt','-i','/tmp/rei_audio.wav','-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart',HERE+'/rei_calado_01.mp4'],check=True)
