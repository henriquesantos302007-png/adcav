"""Monta o Short 1080x1920: audio | bg | frame t1,t2.. f.png | seg i n | join n (ver render.sh)"""
import cv2,numpy as np,json,subprocess,sys,os,wave
from PIL import Image,ImageDraw,ImageFont
REST={'kenia':((492,735),(806,735)),'lumi':((262,815),(688,815))}
FPS,SR=30,44100;GAP=.14
# (quem, inicio, fim) de cada fala nos MP3 originais, por ordem de conversa
LN=[('kenia',0,5.72),('lumi',0,2.88),('kenia',5.98,13.78),('lumi',3.18,4.45),('kenia',14.02,19.2),('lumi',4.88,7.14),('kenia',19.38,25.9),
    ('lumi',7.4,10.45),('kenia',26.28,32.55),('lumi',10.62,14.72),('kenia',32.78,35.98),('lumi',14.98,16.24),('kenia',36.32,38.19),('lumi',16.38,21.23)]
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
    amb=noise(60,700)*(.55+.45*np.sin(2*np.pi*tt/6.5))*.010
    pad=sum(np.sin(2*np.pi*f*tt+p)*(.6+.4*np.sin(2*np.pi*tt/q)) for f,p,q in((55,0,11),(82.4,1,9),(110.5,2,13),(130.8,.5,17)))*.0055
    st=((tt>T0[9])&(tt<T0[11])).astype(float);st=np.convolve(st[::100],np.ones(220)/220,'same').repeat(100)[:n];st=np.pad(st,(0,n-len(st)))
    amb+=noise(700,6000)*.012*st
    for q in(T0[9]+1.25,T0[9]+4.55):
        e=np.where(tt>q,np.exp(-(tt-q)/.9)*np.minimum(1,np.maximum(0,tt-q)/.05),0);amb+=noise(20,140)*e*.05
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
TXT=["Dez pessoas sumiram no meio do oceano, e o navio continuou navegando sozinho.","Sozinho? Isso é história de terror, né?","Não. Aconteceu de verdade, em 1872. O navio se chamava Mary Celeste.","E quem estava a bordo?",
"O capitão, a esposa, a filhinha de dois anos e sete tripulantes.","Tá, e o que encontraram lá dentro?","A carga quase intacta, e comida e água para meses. Só faltava o bote salva-vidas.","Então eles fugiram! Mas fugiram de quê?",
"O navio levava 1.700 barris de álcool. Talvez o capitão tenha achado que ia explodir.","Aí colocou todo mundo no bote, e eles nunca conseguiram voltar?","É só uma teoria. Ninguém nunca conseguiu provar.","E as dez pessoas?","Nunca foram encontradas.","Gente, me arrepiei! E você, o que acha que aconteceu? Comenta aqui!"]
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
G={'kenia':dict(rest=REST['kenia'],a=((300,570),(998,570)),l=((290,520),(806,735)),r=((492,735),(1000,500)),chest=((560,590),(850,700)),both=((585,560),(715,570)),up=((492,735),(930,300)),hairL=((425,335),(806,735)),hairR=((492,735),(868,335)),chin=((492,735),(735,330)),shrug=((290,470),(1010,470)),hip=((590,600),(806,735))),
   'lumi':dict(rest=REST['lumi'],a=((80,590),(870,590)),l=((70,540),(688,815)),r=((262,815),(880,520)),chest=((470,570),(690,800)),both=((400,560),(540,570)),up=((262,815),(800,300)),hairL=((190,335),(688,815)),hairR=((262,815),(650,330)),cheek=((345,350),(575,350)),chin=((262,815),(560,350)),shrug=((70,490),(880,490)),point=((262,815),(500,610)))}
PO=[('kenia',0,0,'chest',-2,-6),('kenia',0,.9,'a',2,8),('kenia',0,2.9,'r',3,14),('kenia',0,4.3,'hairR',-3,4),('lumi',0,0,'hairL',2,4),('lumi',0,3.4,'rest',-2,0),
('lumi',1,0,'cheek',-4,-14),('lumi',1,1.0,'shrug',4,8),('kenia',1,.2,'hairR',-3,0),
('kenia',2,0,'up',3,6),('kenia',2,1.1,'both',-2,-4),('kenia',2,3.3,'a',2,4),('kenia',2,5.4,'l',-3,10),('lumi',2,.3,'rest',2,0),('lumi',2,2.4,'chin',-3,-6),('lumi',2,5.6,'hairL',3,4),
('lumi',3,0,'point',-3,-16),('kenia',3,.1,'hairL',2,2),
('kenia',4,0,'l',-2,-8),('kenia',4,1.0,'r',3,8),('kenia',4,2.0,'chest',2,-4),('kenia',4,3.4,'a',-2,4),('lumi',4,.3,'both',2,0),('lumi',4,2.2,'cheek',5,4),
('lumi',5,0,'shrug',-4,-12),('lumi',5,1.1,'point',3,-6),('kenia',5,.1,'hip',-2,0),
('kenia',6,0,'r',3,8),('kenia',6,1.7,'l',-3,-8),('kenia',6,2.8,'both',1,0),('kenia',6,4.3,'shrug',4,10),('kenia',6,5.7,'hairL',-3,-4),('lumi',6,.3,'hairR',3,4),('lumi',6,3.0,'rest',-2,0),('lumi',6,4.4,'chin',-4,-6),
('lumi',7,0,'up',4,-12),('lumi',7,1.5,'shrug',-4,8),('kenia',7,.4,'hairL',2,0),
('kenia',8,0,'chest',-2,-6),('kenia',8,1.2,'a',2,6),('kenia',8,3.5,'chin',-4,-6),('kenia',8,4.9,'shrug',4,8),('lumi',8,.3,'rest',2,0),('lumi',8,2.0,'hairL',-3,4),('lumi',8,4.9,'cheek',4,8),
('lumi',9,0,'both',-3,-10),('lumi',9,1.1,'a',3,6),('lumi',9,2.4,'hairR',-4,-4),('kenia',9,.2,'hip',2,0),('kenia',9,2.0,'hairR',-3,4),
('kenia',10,0,'shrug',3,8),('kenia',10,1.4,'up',-3,-4),('kenia',10,2.3,'a',2,4),('lumi',10,.4,'chin',3,-4),
('lumi',11,0,'point',-4,-16),('kenia',11,.1,'hairL',2,-2),
('kenia',12,0,'both',-4,-4),('kenia',12,1.0,'rest',-5,0),('lumi',12,.4,'cheek',-4,8),
('lumi',13,0,'cheek',5,10),('lumi',13,1.6,'point',-3,-8),('lumi',13,2.7,'shrug',4,6),('lumi',13,3.9,'l',-3,0),('kenia',13,.3,'hairR',3,4),('kenia',13,2.4,'hip',-2,0),('kenia',13,3.8,'l',-3,6)]
def ease(x):x=np.clip(x,0,1);return 1+2.2*(x-1)**3+1.2*(x-1)**2
class Act:
    def __init__(s,n,L):
        s.n=n;s.E,s.C=L[n];s.K=sorted((T0[l]+t,p,a,b) for m,l,t,p,a,b in PO if m==n)
        q=np.array([[w for (w,_,_),t0 in zip(LN,T0) if t0-.1<=f/FPS or t0==T0[0]][-1]==n for f in range(NF)],float);s.me=np.convolve(np.pad(q,7,'edge'),np.ones(15)/15,'valid')   # vira-se aos poucos
        s.talk=np.convolve(s.E>.08,np.ones(9)/9,'same');r=np.random.default_rng(len(n));t=1.1;s.B=[]
        while t<DUR:s.B.append(t);t+=r.uniform(2.1,4.3)
    def tgt(s,i,t):
        _,p,a,b=s.K[i];h=np.float32(G[s.n][p])
        if 'hair' in p:   # passa a mao pelo cabelo, de cima para baixo
            j=0 if p[-1]=='L' else 1;c=.5-.5*np.cos((t-s.K[i][0])*2.7);h[j]+=np.float32([(-22 if j==0 else 22)*c,(170 if s.n=='lumi' else 150)*c])
        return h,a,b,('hair' in p)
    def at(s,f):
        t=f/FPS;i=max(0,sum(k[0]<=t for k in s.K)-1);h,a,b,hr=s.tgt(i,t);hr=float(hr)
        if i:
            e=float(ease((t-s.K[i][0])/.42));H,A,B,R=s.tgt(i-1,t);h=H+(h-H)*e;a=A+(a-A)*e;b=B+(b-B)*e;hr=R+(hr-R)*min(1,max(0,e))
        E=float(s.E[f]);tk=float(s.talk[f]);w=1 if s.n=='kenia' else 1.35;h=h.copy()
        bt=np.sin(t*7.2*w);h[0]+=np.float32([6*np.sin(t*5.1),12*bt])*tk*(1-hr)+np.float32([3*np.sin(t*1.3),4*np.sin(t*1.9)]);h[1]+=np.float32([6*np.sin(t*4.7+1),12*np.sin(t*7.2*w+1.3)])*tk*(1-hr)+np.float32([3*np.sin(t*1.5),4*np.sin(t*1.7)])
        bl=max(float(np.interp(abs(t-q),(0,.05,.15),(1,1,0))) for q in s.B);side=1 if s.n=='kenia' else -1
        spk=[w_ for (w_,_,_),t0 in zip(LN,T0) if t0-.1<=t]or['kenia'];me=spk[-1]==s.n
        return dict(handL=h[0],handR=h[1],mouth=E,mw=float(s.C[f]),blink=bl,wide=.9*max(0,E-.75)*3+(.5 if a in(5,-4,4) else 0),look=side*(1.5+3.5*np.sin(t*.9)*.4) if me else side*5,
          tilt=a+1.8*np.sin(t*1.1+w)+tk*2*np.sin(t*4.1*w),lean=b+5*np.sin(t*.8+w)+tk*6*np.sin(t*2.6*w),hip=8*np.sin(t*1.25*w)+tk*8*np.sin(t*2.6*w+1),
          bounce=tk*7*abs(np.sin(t*3.6*w)),nod=E*7+(0 if me else 4*np.sin(t*2.2)**8*2),hair=1+.5*tk+.5*hr,drag=hr*6*np.sin(t*2.7),t=t,hr=hr,me=s.me[f])
PX={'kenia':268,'lumi':800}
CLOSE=[1,1,0,1,0,1,0,1,1,0,1,1,1,0]    # grande plano de quem fala / plano com as duas
def cam(t):
    def g(i):
        if i<0:return np.array([540,1280,1.])
        k=(t-T0[i])*.012
        return np.array([540+(PX[LN[i][0]]-540)*.36,1120,1.26+k]) if CLOSE[i] else np.array([540,1280,1.+k])
    i=max(0,sum(x-.08<=t for x in T0)-1);e=float(np.clip((t-T0[i]+.08)/.45,0,1));e=e*e*(3-2*e)
    return g(i-1)*(1-e)+g(i)*e if i else g(0)
HERE=os.path.dirname(os.path.abspath(__file__));SCN=[T0[i]-.08 for i in(0,2,4,6,8,9,11)]
def scene(t):
    s=SCN;i=sum(x<=t for x in s)-1;i=max(i,0);u=t-s[i]
    return Image.open(f'{HERE}/d3/bg/{int(round(t*FPS)):05d}.jpg'),(max(0,1-u/.16) if i else 0)
def frame(f,A,caps):
    t=f/FPS;bg,fl=scene(t);cx,cy,z=cam(t);bz=1+(z-1)*.25;im=np.asarray(bg)[...,::-1]
    im=cv2.resize(im,(1080,1920),interpolation=cv2.INTER_NEAREST)
    im=cv2.warpAffine(im,np.float32([[bz,0,540-(540+(cx-540)*.15)*bz],[0,bz,300*(1-bz)]]),(1080,1920),flags=1,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
    im[1000:]*=np.linspace(1,.72,920)[:,None,None]
    st={n:a.at(f) for n,a in A.items()}
    for n in sorted(A,key=lambda n:st[n]['me']):
        o=st[n];r=cv2.imread(f'{HERE}/d3/girls/{n[0]}{f:05d}.webp',-1).astype(np.float32);a=r[...,3:]/255;c=np.array(COL[n][::-1],np.float32)
        sh=np.zeros((480,270),np.float32);cv2.ellipse(sh,(int((540+(PX[n]-cx)*z)/4),int((1292+(1822-cy)*z)/4)),(int(58*z),int(8*z)),0,0,360,.65,-1);im*=1-cv2.resize(cv2.GaussianBlur(sh,(0,0),3),(1080,1920))[...,None]
        q=cv2.resize(cv2.GaussianBlur(cv2.resize(a[...,0],(270,480),interpolation=3),(0,0),8),(1080,1920))[...,None];im+=q*c*(.07+(.09+.22*o['mouth'])*o['me'])
        ol=cv2.GaussianBlur(cv2.dilate(a[...,0],cv2.getStructuringElement(2,(9,9))),(0,0),.8)[...,None]*(.6+.4*o['me']);im=im*(1-ol)+c*ol   # contorno neon da arte original
        im=im*(1-a)+r[...,:3]*a*(.86+.14*o['me'])
    im=im*(1-fl*.7)+255*fl*.35
    pil=Image.fromarray(np.clip(im,0,255).astype(np.uint8)[...,::-1]);caption(pil,t,caps)
    return np.asarray(pil)[...,::-1]
if __name__=='__main__':
    c=sys.argv[1];cv2.setNumThreads(1)
    if c=='audio':audio();print('dur',NF/FPS,[round(x,2) for x in T0])
    elif c=='bg':   # lista de fotogramas para as cenas 3D (d3/cap.js)
        fr=[]
        for f in range(NF):
            i=max(0,sum(x<=f/FPS for x in SCN)-1);fr.append([f'{f:05d}',i,round(f/FPS-SCN[i],4)])
        A={n:Act(n,L) for L in[lips()] for n in('kenia','lumi')};js=lambda o:{k:v.tolist() if isinstance(v,np.ndarray) else round(float(v),4) for k,v in o.items()}
        json.dump([dict(id=f'{f:05d}',cam=cam(f/FPS).tolist(),**{n:js(a.at(f)) for n,a in A.items()}) for f in range(NF)],open('d3/girls.json','w'))
        json.dump(dict(out='bg',cue=dict(GONE=T0[5]-SCN[2]+.45,BOAT=T0[6]+4.42-SCN[3],ALARM=4.0),f=fr),open('d3/frames.json','w'))
    elif c=='join':
        open('l.txt','w').write(''.join(f"file 'seg{i}.mp4'\n" for i in range(int(sys.argv[2]))))
        subprocess.run('ffmpeg -y -v error -f concat -i l.txt -i mix.wav -c:v copy -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 48000 -c:a aac -b:a 192k -movflags +faststart -shortest navio-short.mp4'.split(),check=True)
    else:
        L=lips();caps=captions();A={n:Act(n,L) for n in('kenia','lumi')}
        if c=='frame':
            r=[cv2.resize(frame(int(float(x)*FPS),A,caps),(432,768),interpolation=3) for x in sys.argv[2].split(',')];cv2.imwrite(sys.argv[3],np.hstack(r))
        else:
            i,n=int(sys.argv[2]),int(sys.argv[3]);a,b=NF*i//n,NF*(i+1)//n
            p=subprocess.Popen(f'ffmpeg -y -v error -f rawvideo -pix_fmt bgr24 -s 1080x1920 -r {FPS} -i - -c:v libx264 -crf 18 -preset fast -threads 1 -pix_fmt yuv420p seg{i}.mp4'.split(),stdin=subprocess.PIPE)
            for f in range(a,b):p.stdin.write(frame(f,A,caps).tobytes())
            p.stdin.close();assert p.wait()==0
