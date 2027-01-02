"""Short 1080x1920 com Kenia e Lumi em 2D. Correr na pasta do episodio (ep.py + mp3 + json + d3/):
../motor.py audio | bg | frame t1,t2.. f.png | seg i n | join n saida.mp4   (tudo de uma vez: ./render.sh episodio)"""
import cv2,numpy as np,json,subprocess,sys,os,wave
from PIL import Image,ImageDraw,ImageFont
sys.path.append(os.getcwd())
from ep import LN,TXT,PO,CLOSE,som,cenas
import ep;SENTA=getattr(ep,'SENTA',None);CEL=getattr(ep,'CEL',None);MOV=getattr(ep,'MOV',None);BALAO=getattr(ep,'BALAO',None);MIC=getattr(ep,'MIC',None);CALMO=getattr(ep,'CALMO',())     # falas em que ninguem pula
from puppet import Puppet,REST,SENTA as ANCA
FPS,SR=30,44100;GAP=.14
T0=[];t=.05
for w,a,b in LN:T0.append(t);t+=b-a+GAP
DUR=t+.7;NF=int(DUR*FPS)
def pcm(n):
    r=subprocess.run(['ffmpeg','-v','error','-i',f'{n}.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True)
    return np.frombuffer(r.stdout,np.float32)
def track():
    out={k:np.zeros(int(DUR*SR)+SR,np.float32) for k in('kenia','lumi')};src={k:pcm(k) for k in out}
    for k in src:
        a=src[k];src[k]=a*(.11/np.sqrt((a[np.abs(a)>.02]**2).mean()))     # iguala o volume das duas
    for (w,a,b),t in zip(LN,T0):
        s=src[w][int(a*SR):int(b*SR)].copy();f=int(.012*SR);s[:f]*=np.linspace(0,1,f);s[-f:]*=np.linspace(1,0,f)
        i=int(t*SR);out[w][i:i+len(s)]+=s
    return out
def audio():
    v=track();mix=v['kenia']+v['lumi'];n=len(mix);r=np.random.default_rng(0)
    fq=np.fft.rfftfreq(n,1/SR);tt=np.arange(n)/SR
    def noise(lo,hi):
        z=np.fft.rfft(r.standard_normal(n));z*=1/np.sqrt(np.maximum(fq,20))*np.exp(-(fq/hi)**2)*(1-np.exp(-(fq/lo)**2));x=np.fft.irfft(z,n);return x/x.std()
    pad=sum(np.sin(2*np.pi*f*tt+p)*(.6+.4*np.sin(2*np.pi*tt/q)) for f,p,q in((55,0,11),(82.4,1,9),(110.5,2,13),(130.8,.5,17)))*.0055
    amb=som(tt,noise,T0)
    x=(mix+amb+pad)*np.minimum(1,np.maximum(0,(DUR-tt)/.6));x=x[:int(NF/FPS*SR)]
    x=x*(.89/np.abs(x).max())
    with wave.open('mix.wav','wb') as f:f.setnchannels(1);f.setsampwidth(2);f.setframerate(SR);f.writeframes((x*32767).astype('<i2').tobytes())
def lips():
    o={}
    for k,x in track().items():
        h=SR/FPS;E=[];C=[]
        for i in range(NF):
            s=x[int(i*h-300):int(i*h+h+300)] if i else x[:1770]
            E.append(np.sqrt((s**2).mean()));z=np.abs(np.fft.rfft(s*np.hanning(len(s))));q=np.fft.rfftfreq(len(s),1/SR);b=(q>250)&(q<3500)
            C.append((z[b]*q[b]).sum()/max(z[b].sum(),1e-6))
        E=np.clip((np.array(E)-.012)/.15,0,1)**.7;E=np.convolve(E,[.2,.6,.2],'same')
        o[k]=(E,np.clip((np.array(C)-600)/900,0,1))
    return o
# legendas: texto exacto do roteiro, tempos vindos da transcricao
def captions():
    W={k:json.load(open(k+'.json')) for k in('kenia','lumi')};out=[]
    for (w,a,b),t,s in zip(LN,T0,TXT):
        q=[x for x in W[w] if a-.15<=(x[0]+x[1])/2<=b+.1]
        # "salva-vidas" e "1.700" podem vir partidos em varios tokens
        m=[]
        for x in q:
            if m and not x[2].startswith(' '):m[-1][1]=x[1]
            else:m.append([x[0],x[1]])
        ws=s.split();assert len(ws)==len(m),(s,len(ws),len(m),[x[2] for x in q])
        items=[(t+x[0]-a,t+x[1]-a,v) for x,v in zip(m,ws)];g=[]
        for it in items:
            g.append(it)
            if len(g)==4 or it[2][-1] in '.,!?' or sum(len(z[2])+1 for z in g)>19:out.append((w,g));g=[]
        if g:out.append((w,g))
    return [(w,g,max(0,g[0][0]-.04),(out[i+1][1][0][0]-.04 if i+1<len(out) else g[-1][1]+.6)) for i,(w,g) in enumerate(out)]
FT=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf',74)
COL={'kenia':(90,150,255),'lumi':(190,95,255)}
def caption(im,t,caps):
    for w,g,a,b in caps:
        if a<=t<b:
            k=min(1,(t-a)/.12);s=.82+.18*k+.05*np.sin(k*np.pi);L=Image.new('RGBA',(1080,220));d=ImageDraw.Draw(L)
            ws=[x[2].upper() for x in g];sp=20;wd=[d.textlength(x,FT) for x in ws];tot=sum(wd)+sp*(len(ws)-1);lines=[list(range(len(ws)))]
            if tot>960:
                h=min(range(1,len(ws)),key=lambda c:abs(sum(wd[:c])-sum(wd[c:]))) if len(ws)>1 else 1;lines=[lines[0][:h],lines[0][h:]]
            for li,l in enumerate(lines):
                x=540-(sum(wd[i] for i in l)+sp*(len(l)-1))/2;y=60+(li-(len(lines)-1)/2)*84+4
                for i in l:
                    on=g[i][0]-.05<=t;d.text((x,y),ws[i],font=FT,fill=COL[w] if on and (i+1==len(g) or t<g[i+1][0]-.05) else (255,255,255),stroke_width=9,stroke_fill=(6,4,14));x+=wd[i]+sp
            if s!=1:L=L.resize((int(1080*s),int(220*s)),2)
            im.paste(L,(540-L.width//2,745-L.height//2),L);return
# gestos: (fala, segundos dentro da fala, mao esq, mao dir, inclinacao cabeca, corpo)
G={'kenia':dict(rest=REST['kenia'],a=((300,570),(998,570)),l=((290,520),(806,735)),r=((492,735),(1000,500)),chest=((560,590),(850,700)),both=((585,560),(715,570)),up=((492,735),(930,300)),hairL=((425,335),(806,735)),hairR=((492,735),(868,335)),chin=((492,735),(735,330)),shrug=((290,470),(1010,470)),hip=((590,600),(806,735)),cheer=((375,300),(925,300)),dance=((330,430),(970,640))),
   'lumi':dict(rest=REST['lumi'],a=((80,590),(870,590)),l=((70,540),(688,815)),r=((262,815),(880,520)),chest=((470,570),(690,800)),both=((400,560),(540,570)),up=((262,815),(800,300)),hairL=((190,335),(688,815)),hairR=((262,815),(650,330)),cheek=((345,350),(575,350)),chin=((262,815),(560,350)),shrug=((70,490),(880,490)),point=((262,815),(500,610)),cheer=((150,300),(800,300)),dance=((90,450),(850,680)))}
def ease(x):x=np.clip(x,0,1);return 1+2.2*(x-1)**3+1.2*(x-1)**2
class Act:
    def __init__(s,n,L):
        s.n=n;s.E,s.C=L[n];s.K=sorted((T0[l]+t,p,a,b) for m,l,t,p,a,b in PO if m==n)
        s.talk=np.convolve(s.E>.08,np.ones(9)/9,'same');r=np.random.default_rng(len(n));t=1.1;s.B=[]
        while t<DUR:s.B.append(t);t+=r.uniform(2.1,4.3)
    def tgt(s,i,t):
        _,p,a,b=s.K[i];h=np.float32(G[s.n][p])
        if 'hair' in p:   # passa a mao pelo cabelo, de cima para baixo
            j=0 if p[-1]=='L' else 1;c=.5-.5*np.cos((t-s.K[i][0])*2.7);h[j]+=np.float32([(-22 if j==0 else 22)*c,(170 if s.n=='lumi' else 150)*c])
        elif p in('up','cheer'):c=np.sin(t*11);h[1]+=np.float32([42*c,14*abs(c)]);h[0]+=np.float32([-42*c,14*abs(c)])*(p=='cheer')     # acena
        elif p=='dance':c=np.sin(t*7);h[0,1]+=90*c;h[1,1]-=90*c
        return h,a,b,('hair' in p)
    def at(s,f):
        t=f/FPS;i=max(0,sum(k[0]<=t for k in s.K)-1);h,a,b,hr=s.tgt(i,t);hr=float(hr)
        if i:
            e=float(ease((t-s.K[i][0])/.42));H,A,B,R=s.tgt(i-1,t);h=H+(h-H)*e;a=A+(a-A)*e;b=B+(b-B)*e;hr=R+(hr-R)*min(1,max(0,e))
        E=float(s.E[f]);tk=float(s.talk[f]);w=1 if s.n=='kenia' else 1.35;h=h.copy()
        bt=np.sin(t*7.2*w);h[0]+=np.float32([14*np.sin(t*5.1),26*bt])*tk*(1-hr)+np.float32([3*np.sin(t*1.3),4*np.sin(t*1.9)]);h[1]+=np.float32([14*np.sin(t*4.7+1),26*np.sin(t*7.2*w+1.3)])*tk*(1-hr)+np.float32([3*np.sin(t*1.5),4*np.sin(t*1.7)])
        bl=max(float(np.interp(abs(t-q),(0,.05,.15),(1,1,0))) for q in s.B);side=1 if s.n=='kenia' else -1
        spk=[w_ for (w_,_,_),t0 in zip(LN,T0) if t0-.1<=t]or['kenia'];me=spk[-1]==s.n
        # corpo inteiro: passinho a cada gesto, pulo ao comecar a falar (e de susto quando a outra comeca), balanco
        lado=lambda j:side*(12+3.4*s.K[j][3]);q=min(1,(t-s.K[i][0])/.36) if i else 1;v=q*q*(3-2*q);px=lado(i)*v+lado(max(0,i-1))*(1-v);hop=36*np.sin(np.pi*q);sq=0
        for l,((m,_,_),t0) in enumerate(zip(LN,T0)):
            if l in CALMO:continue
            d=t-t0+.04;A=(1. if m==s.n else .5)
            if 0<=d<.12:sq-=.055*A*np.sin(np.pi*d/.12)
            elif .12<=d<.5:c=np.sin(np.pi*(d-.12)/.38);hop=max(hop,62*A*c);sq+=.045*A*c
            elif .5<=d<.68:sq-=.05*A*np.sin(np.pi*(d-.5)/.18)
        rot=(1.6+2.2*tk)*np.sin(t*(3.1 if me else 2.1)+w)
        si=SENTA(T0,t) if SENTA else 0;px*=1-.6*si;hop*=1-.72*si;rot*=1-.6*si
        ce=None
        if CEL:     # celular na mao: CEL(nome,T0,t) -> (presenca, vira 0-1, (cor,texto), alvo da mao)
            k,v,tx,al=CEL(s.n,T0,t);h[1]=h[1]*(1-k)+(np.float32(al)+np.float32([4*np.sin(t*2.1),5*np.sin(t*2.9)]))*k;ce=(k,v,tx)
        am=None;asa=cab=0
        if MOV:     # MOV(nome,T0,t) -> (presenca, alvo das maos, asas 0-1, segurar a cabeca 0-1)
            k,al,asa,cab=MOV(s.n,T0,t);h=h*(1-k)+(np.float32(al)+np.float32([[0,10*asa*np.sin(t*17)]]))*k;am=(asa,.25+.95*np.sin(t*17));a+=cab*5*np.sin(t*13)
        ba=None
        if BALAO:     # BALAO(nome,T0,t) -> (mao no balao 0-1, altura 0-1, segundos desde o estouro)
            k,v,ex=BALAO(s.n,T0,t);al=(905,255) if s.n=='kenia' else (700,245);h[1]=h[1]*(1-k)+np.float32(al)*k;hop=hop*(1-v)+v*(105+14*np.sin(t*3.1+w));rot=rot*(1-v)+v*6*np.sin(t*2.3+w);px+=v*8*np.sin(t*1.7+w);ba=(k,ex,h[1])
        mi=None
        if MIC:     # MIC(nome,T0,t) -> 1 quando fala (microfone ao queixo), 0 quando ouve (estende-o a outra)
            v=MIC(s.n,T0,t);ken=s.n=='kenia';A,B=(((1000,470),(40,),),((790,500),(-38,))) if ken else (((90,470),(-40,)),((325,500),(38,)));j=1 if ken else 0
            h[j]=np.float32(A[0])*(1-v)+np.float32(B[0])*v+np.float32([5*np.sin(t*2.3+w),6*np.sin(t*3.1)+8*tk*np.sin(t*7)]);mi=(h[j].copy(),A[1][0]*(1-v)+B[1][0]*v)
        return dict(mic=mi,balao=ba,asa=am,cel=ce,sit=si,px=px,hop=hop,sq=sq,rot=rot,handL=h[0],handR=h[1],mouth=E,mw=float(s.C[f]),blink=bl,wide=.9*max(0,E-.75)*3+(.5 if abs(a)>=4 else 0),look=side*(1.5+3.5*np.sin(t*.9)*.4) if me else side*5,
          tilt=a+1.8*np.sin(t*1.1+w)+tk*2*np.sin(t*4.1*w),lean=b+5*np.sin(t*.8+w)+tk*6*np.sin(t*2.6*w),hip=8*np.sin(t*1.25*w)+tk*8*np.sin(t*2.6*w+1),
          bounce=tk*7*abs(np.sin(t*3.6*w)),nod=asa*13*max(0,np.sin(t*8.5))+E*7+(0 if me else 4*np.sin(t*2.2)**8*2),hair=1+.5*tk+.5*hr,drag=hr*6*np.sin(t*2.7),glow=.3+E if me else .15,me=me)
CX={'kenia':655,'lumi':452};PX={'kenia':268,'lumi':800};SZ=.80
def cam(t):
    def g(i):
        if i<0:return np.array([540,1240,1.])
        k=(t-T0[i])*.012
        return np.array([540+(PX[LN[i][0]]-540)*.36,1120,1.26+k]) if CLOSE[i] else np.array([540,1240,1.+k])
    i=max(0,sum(x-.08<=t for x in T0)-1);e=float(np.clip((t-T0[i]+.08)/.45,0,1));e=e*e*(3-2*e)
    return g(i-1)*(1-e)+g(i)*e if i else g(0)
BG='d3' if os.path.exists('d3/world.js') else '.'    # varginha tem o seu proprio d3/
BANCO=cv2.imread('banco.png',-1).astype(np.float32) if SENTA else None
SCN,CUE=cenas(T0)    # [(instante, cena 3D, segundo inicial dentro da cena)]
def cena(t):return max(0,sum(x[0]<=t for x in SCN)-1)
def scene(t):
    i=cena(t);return Image.open(f'{BG}/bg/{int(round(t*FPS)):05d}.jpg'),(max(0,1-(t-SCN[i][0])/.16) if i else 0)
def balao(im,x,y,k,ex,cor,t,z):
    """balao com fio, da mao (x,y) para cima; rebenta quando ex>0"""
    L=Image.new('RGBA',(1080*2,1920*2));d=ImageDraw.Draw(L);e=lambda X,Y,a,b,c:d.ellipse([2*(X-a),2*(Y-b),2*(X+a),2*(Y+b)],fill=c);R=62*k*z;cx,cy=x+14*np.sin(t*2.6),y-(70+62*k)*z
    if ex<0:
        d.line([2*x,2*(y+10),2*(x+6),2*(y-35),2*cx,2*(cy+R)],fill=(255,255,255,255),width=7);e(cx,cy,R+7,R*1.14+7,(14,6,22,255));d.polygon([(2*(cx-14),2*(cy+R*1.14+16)),(2*(cx+14),2*(cy+R*1.14+16)),(2*cx,2*(cy+R))],fill=(*cor,255));e(cx,cy,R,R*1.14,(*cor,255));e(cx-R*.36,cy-R*.45,R*.2,R*.3,(255,255,255,210))
    elif ex<.35:
        for i in range(12):
            a=i*np.pi/6;q=30+ex*420;X,Y=cx+np.cos(a)*q,cy+np.sin(a)*q+ex*ex*300;w=15*(1-ex/.35);d.line([2*(X-np.cos(a)*w),2*(Y-np.sin(a)*w),2*(X+np.cos(a)*w),2*(Y+np.sin(a)*w)],fill=(255,255,255,255) if i%2 else (*cor,255),width=18)
    x0,y0,x1,y1=(max(0,int(cx-240)),max(0,int(cy-240)),min(1080,int(cx+240)),min(1920,int(y+60)));p=np.asarray(L.crop((2*x0,2*y0,2*x1,2*y1)).resize((x1-x0,y1-y0),1)).astype(np.float32);a=p[...,3:]/255;im[y0:y1,x0:x1]=im[y0:y1,x0:x1]*(1-a)+p[...,2::-1]*a;return im
def microfone(im,x,y,an,s,cor):
    """microfone de reporter com cubo da cor dela, seguro na mao (x,y), inclinado an graus"""
    K=3;R=190;L=Image.new('RGBA',(2*R*K,2*R*K));d=ImageDraw.Draw(L);b=lambda x0,y0,x1,y1:[(R+x0)*K,(R+y0)*K,(R+x1)*K,(R+y1)*K];P=(12,8,20,255)
    d.rounded_rectangle(b(-15,-78,15,62),12*K,fill=P);d.rounded_rectangle(b(-10,-74,10,57),9*K,fill=(58,56,74,255))
    d.ellipse(b(-36,-150,36,-78),fill=P);d.ellipse(b(-31,-145,31,-83),fill=(150,152,170,255));d.ellipse(b(-20,-138,2,-116),fill=(215,218,232,255))
    d.rounded_rectangle(b(-33,-84,33,-40),8*K,fill=P);d.rounded_rectangle(b(-28,-79,28,-45),5*K,fill=(*cor,255));S=[((R+14*np.cos(i*np.pi/5-np.pi/2)*(1 if i%2==0 else .45))*K,(R-62+14*np.sin(i*np.pi/5-np.pi/2)*(1 if i%2==0 else .45))*K) for i in range(10)];d.polygon(S,fill=(255,255,255,255))
    d.rounded_rectangle(b(-27,-22,27,24),16*K,fill=P);d.rounded_rectangle(b(-22,-17,22,19),12*K,fill=(226,180,172,255) if cor[0]<100 else (196,140,148,255))
    for i in(-6,7):d.line(b(-14,i,18,i),fill=(150,96,100,255),width=3*K)
    e=s*1.5;W=int(2*R*e)|1;L=L.rotate(-an,Image.BICUBIC).resize((W,W),1);X,Y=int(x-W/2),int(y-W/2);x0,y0,x1,y1=max(0,X),max(0,Y),min(1080,X+W),min(1920,Y+W);p=np.asarray(L).astype(np.float32)[y0-Y:y1-Y,x0-X:x1-X];a=p[...,3:]/255;im[y0:y1,x0:x1]=im[y0:y1,x0:x1]*(1-a)+p[...,2::-1]*a;return im
def frame(f,A,caps):
    t=f/FPS;bg,fl=scene(t);cx,cy,z=cam(t);bz=1+(z-1)*.25;im=np.asarray(bg)[...,::-1]
    im=cv2.resize(im,(1080,1920),interpolation=cv2.INTER_NEAREST)
    im=cv2.warpAffine(im,np.float32([[bz,0,540-(540+(cx-540)*.15)*bz],[0,bz,300*(1-bz)]]),(1080,1920),flags=1,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
    im[1000:]*=np.linspace(1,.72,920)[:,None,None]
    st={n:a.at(f) for n,a in A.items()}
    if SENTA:     # banco.png: fardo em 3D onde elas se sentam, com o topo a altura das ancas
        h,w=BANCO.shape[:2];q=1180/w;b=cv2.warpAffine(BANCO,np.float32([[q*z,0,540+(540-cx-590)*z],[0,q*z,1290+(1812-cy-h*q)*z]]),(1080,1920),flags=cv2.INTER_AREA);im=im*(1-b[...,3:]/255)+b[...,:3]
    for n in sorted(A,key=lambda n:st[n]['me']):
        o=st[n];r=P[n].render(t,o);s=SZ*z;tx=540+(PX[n]-cx)*z-CX[n]*s;ty=1290+(1822-cy)*z-1225*s+((ANCA[1]-ANCA[0])*ANCA[2]-105)*o['sit']*s
        r[...,:3]=255*(r[...,:3]/255)**(.80 if n=='lumi' else .92);r[...,:3]*=r[...,3:]/255
        c,q=np.cos(np.radians(o['rot'])),np.sin(np.radians(o['rot']));q_=q;sx,sy=s*(1-o['sq']*.7),s*(1+o['sq']);fx=tx+CX[n]*s+o['px']*z;fy=ty+1225*s;tx=fx-CX[n]*s;gy=fy-o['hop']*z
        r=cv2.warpAffine(r,np.float32([[sx*c,-sy*q,fx-sx*c*CX[n]+sy*q*1225],[sx*q,sy*c,gy-sx*q*CX[n]-sy*c*1225]]),(1080,1920),flags=cv2.INTER_AREA);a=r[...,3:]/255
        sh=np.zeros((480,270),np.float32);cv2.ellipse(sh,(int((tx+CX[n]*s)/4),int((ty+1226*s)/4)),(int(76*s*(1-o['hop']/220)),int(9*s)),0,0,360,.6*(1-o['sit']),-1);im*=1-cv2.resize(cv2.GaussianBlur(sh,(0,0),3),(1080,1920))[...,None]
        if o['me']:   # halo de quem fala
            q=cv2.resize(cv2.GaussianBlur(cv2.resize(a[...,0],(270,480),interpolation=3),(0,0),8),(1080,1920))[...,None];im+=q*np.array(COL[n][::-1],np.float32)*(.16+.22*o['mouth'])
        if o['balao'] and o['balao'][0]>.02:
            k,ex,hd=o['balao'];vx,vy=(hd[0]-CX[n])*sx,(hd[1]-1225)*sy;X=fx+vx*c-vy*q_;Y=gy+vx*q_+vy*c;im=im*(1-a)+r[...,:3]*(1 if o['me'] else .80);a=0;r=np.zeros((1,1,3))
            im=balao(im,X,Y,k,ex,(70,150,255) if n=='kenia' else (185,80,255),t,z)
            continue
        im=im*(1-a)+r[...,:3]*(1 if o['me'] else .80)
        if o['mic']:
            hd,an=o['mic'];vx,vy=(hd[0]-CX[n])*sx,(hd[1]-1225)*sy;im=microfone(im,fx+vx*c-vy*q_,gy+vx*q_+vy*c,an+o['rot'],s,(70,130,255) if n=='kenia' else (175,70,255))
    im=im*(1-fl*.7)+255*fl*.35
    pil=Image.fromarray(np.clip(im,0,255).astype(np.uint8)[...,::-1]);caption(pil,t,caps)
    return np.asarray(pil)[...,::-1]
if __name__=='__main__':
    c=sys.argv[1];cv2.setNumThreads(1)
    if c=='audio':audio();print('dur',NF/FPS,[round(x,2) for x in T0])
    elif c=='bg':   # lista de fotogramas para as cenas 3D (d3/cap.js)
        fr=[]
        for f in range(NF):
            q=SCN[cena(f/FPS)];fr.append([f'{f:05d}',q[1],round(f/FPS-q[0]+q[2],4)])
        json.dump(dict(out='bg',cue=CUE,f=fr),open(f'{BG}/frames.json','w'))
    elif c=='join':
        open('l.txt','w').write(''.join(f"file 'seg{i}.mp4'\n" for i in range(int(sys.argv[2]))))
        subprocess.run('ffmpeg -y -v error -f concat -i l.txt -i mix.wav -c:v copy -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 48000 -c:a aac -b:a 192k -movflags +faststart -shortest'.split()+[sys.argv[3]],check=True)
    else:
        L=lips();caps=captions();P={n:Puppet(n) for n in('kenia','lumi')};A={n:Act(n,L) for n in P}
        if c=='frame':
            r=[cv2.resize(frame(int(float(x)*FPS),A,caps),(432,768),interpolation=3) for x in sys.argv[2].split(',')];cv2.imwrite(sys.argv[3],np.hstack(r))
        else:
            i,n=int(sys.argv[2]),int(sys.argv[3]);a,b=NF*i//n,NF*(i+1)//n
            p=subprocess.Popen(f'ffmpeg -y -v error -f rawvideo -pix_fmt bgr24 -s 1080x1920 -r {FPS} -i - -c:v libx264 -crf 18 -preset fast -threads 1 -pix_fmt yuv420p seg{i}.mp4'.split(),stdin=subprocess.PIPE)
            for f in range(a,b):p.stdin.write(frame(f,A,caps).tobytes())
            p.stdin.close();assert p.wait()==0
