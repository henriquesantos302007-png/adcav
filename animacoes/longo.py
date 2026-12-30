"""Video longo 1920x1080 com uma so narradora e fotos reais. Correr na pasta do episodio (ep.py + texto.py + voz/NN.mp3+json + fotos/):
../longo.py audio | info | frame t1,t2.. f.jpg | seg i n | join n saida.mp4
ep.py: B (capitulos), SHOTS(q) -> [(instante,imagem,foco,zoom0,zoom1,legenda)], FIM [(segundos,imagem,foco,z0,z1,legenda,texto)], LAY(q) -> [(instante,modo)], REAC(q) -> [(instante,quem,gesto,dur)], som(tt,noise,L)"""
import sys,os,json,types,wave,subprocess,random,functools
import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
sys.path[:0]=[os.getcwd(),os.path.dirname(os.path.abspath(__file__))]
import ep as E
s_=types.ModuleType('ep');s_.LN=[];s_.TXT=s_.PO=s_.CLOSE=[];s_.som=None;s_.cenas=lambda T:([],{});sys.modules['ep']=s_
import motor as M
from falas import nrm
FPS,SR=30,44100;NAR=E.NARRA;OU='kenia' if NAR=='lumi' else 'lumi';CARD=3.6;GAP=.75
# ---------- linha do tempo
W=[];LN=[];T0=[];BL=[];CARDS=[];t=.35
for i,(tit,tx) in enumerate(E.B):
    w=json.load(open(f'voz/{i:02d}.json'));k=0;P=[]
    if tit:CARDS.append((t+.1,t+.1+CARD,len(CARDS)+1,tit,E.DATAS[i]));t+=CARD+.45
    ps=[M.re.sub(r'\[[^\]]*\]\s*','',p) for p in tx.split('\n\n')] if hasattr(M,'re') else [__import__('re').sub(r'\[[^\]]*\]\s*','',p) for p in tx.split('\n\n')]
    for j,p in enumerate(ps):
        n=len(p.split());g=w[k:k+n];k+=n;a=max(0,g[0][0]-.08);nx=w[k][0] if k<len(w) else g[-1][1]+.4;b=min(g[-1][1]+.25,max(g[-1][1],nx-.06))
        T0.append(t);LN.append((NAR,a,b,i));W.append([(t+x[0]-a,t+x[1]-a,v) for x,v in zip(g,p.split())]);P.append(len(LN)-1);t+=b-a+GAP+E.PAUSA.get((i,j),0)
    assert k==len(w),(i,k,len(w));BL.append(P)
TFIM=t+.4;FIM=[];t=TFIM
for d,*r in E.FIM:FIM.append((t,t+d,*r));t+=d
DUR=t+.3;NF=int(DUR*FPS)
def q(b,p=0,pal=None,n=0):
    i=BL[b][p]
    return T0[i] if pal is None else [x for x in W[i] if nrm(x[2]).startswith(nrm(pal))][n][0]
SH=sorted(E.SHOTS(q),key=lambda x:x[0])+[(a,im,fo,z0,z1,le) for a,b,im,fo,z0,z1,le,tx in FIM];LAY=sorted(E.LAY(q)+[(TFIM-.2,'fora')]+[(TFIM+a,m) for a,m in E.LAYFIM])
# ---------- som
def pcm(f):
    r=subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True);return np.frombuffer(r.stdout,np.float32)
def voz():
    o=np.zeros(int(DUR*SR)+SR,np.float32)
    A=[pcm(f'voz/{i:02d}.mp3') for i in range(len(E.B))];A=[a*(.11/np.sqrt((a[np.abs(a)>.02]**2).mean())) for a in A]
    for (_,a,b,i),t in zip(LN,T0):
        s=A[i][int(a*SR):int(b*SR)].copy();f=int(.012*SR);s[:f]*=np.linspace(0,1,f);s[-f:]*=np.linspace(1,0,f);k=int(t*SR);o[k:k+len(s)]+=s
    return o
def audio():
    v=voz();n=len(v);r=np.random.default_rng(0);tt=np.arange(n,dtype=np.float32)/SR
    def noise(lo,hi,seg=30):      # ruido em ciclo de 30 s (chega para fundo e poupa memoria)
        m=seg*SR;fq=np.fft.rfftfreq(m,1/SR);z=np.fft.rfft(r.standard_normal(m));z*=1/np.sqrt(np.maximum(fq,20))*np.exp(-(fq/hi)**2)*(1-np.exp(-(fq/lo)**2));x=np.fft.irfft(z,m);x/=x.std();return np.tile(x,n//m+1)[:n].astype(np.float32)
    fala=np.zeros(n,np.float32)
    for (_,a,b,_),x in zip(LN,T0):i,j=int(max(0,x-.3)*SR),int((x+b-a+.4)*SR);fala[i:j]=1
    k=int(.35*SR);c=np.cumsum(np.r_[np.zeros(k),fala]);fala=((c[k:]-c[:-k])/k).astype(np.float32)[:n]
    x=v+E.som(tt,noise,dict(q=q,CARDS=CARDS,FIM=FIM,TFIM=TFIM,DUR=DUR))*(1-.55*fala)
    x=x*np.clip((DUR-tt)/2.5,0,1);x=x[:int(NF/FPS*SR)];x*=.89/np.abs(x).max()
    with wave.open('mix.wav','wb') as f:f.setnchannels(1);f.setsampwidth(2);f.setframerate(SR);f.writeframes((x*32767).astype('<i2').tobytes())
def lips():
    x=voz();h=SR/FPS;Ev=[];C=[]
    for i in range(NF):
        s=x[max(0,int(i*h-300)):int(i*h+h+300)];Ev.append(np.sqrt((s**2).mean()));z=np.abs(np.fft.rfft(s*np.hanning(len(s))));f=np.fft.rfftfreq(len(s),1/SR);b=(f>250)&(f<3500);C.append((z[b]*f[b]).sum()/max(z[b].sum(),1e-6))
    Ev=np.convolve(np.clip((np.array(Ev)-.012)/.15,0,1)**.7,[.2,.6,.2],'same');z=np.zeros(NF);return {NAR:(Ev,np.clip((np.array(C)-600)/900,0,1)),OU:(z,z)}
# ---------- letras
F=functools.lru_cache(None)(lambda k,z:ImageFont.truetype(f'/usr/share/fonts/opentype/inter/Inter-{k}.otf',z))
def legendas():
    o=[]
    for ws in W:
        g=[]
        for it in ws:
            g.append(it)
            if (it[2][-1] in '.!?:' ) or (it[2][-1]==',' and len(g)>3) or sum(len(z[2])+1 for z in g)>30:o.append(g);g=[]
        if g:o.append(g)
    return [(g,g[0][0]-.05,min(o[i+1][0][0]-.05,g[-1][1]+.7) if i+1<len(o) else g[-1][1]+.6) for i,g in enumerate(o)]
CAPS=legendas()
@functools.lru_cache(8)
def tira(txt,k,z,cor,an,maxw):      # texto com quebra de linha -> RGBA
    f=F(k,z);L=[]
    for par in txt.split('|'):
        l=''
        for w in par.split():
            if f.getlength((l+' '+w).strip())>maxw:L.append(l);l=w
            else:l=(l+' '+w).strip()
        L.append(l)
    h=int(z*1.28);im=Image.new('RGBA',(maxw+40,h*len(L)+30));d=ImageDraw.Draw(im)
    for i,l in enumerate(L):d.text(((maxw+40)/2 if an=='m' else 20,15+i*h+h/2),l,font=f,fill=cor,anchor=an+'m',stroke_width=max(3,z//12),stroke_fill=(6,4,14,255))
    return im
def cola(pil,im,x,y,al=1):
    if al<=.01:return
    if al<1:im=im.copy();im.putalpha(im.getchannel('A').point(lambda a:int(a*al)))
    pil.paste(im,(int(x),int(y)),im)
def legenda(pil,t):
    for g,a,b in CAPS:
        if a<=t<b:
            f=F('ExtraBold',54);d=ImageDraw.Draw(pil);sp=15;ws=[x[2] for x in g];wd=[f.getlength(x) for x in ws];x=960-(sum(wd)+sp*(len(ws)-1))/2;y=1004-8*max(0,1-(t-a)/.1)
            for i,w in enumerate(ws):
                on=g[i][0]-.05<=t and (i+1==len(g) or t<g[i+1][0]-.05);d.text((x,y),w,font=f,fill=(208,130,255) if on else (255,255,255),stroke_width=7,stroke_fill=(6,4,14),anchor='lm');x+=wd[i]+sp
            return
# ---------- imagens reais: enquadramento em movimento; as estreitas aparecem inteiras sobre fundo desfocado
VI=np.clip(1.12-.55*((np.mgrid[0:1080,0:1920][1]/960-1)**2*.6+(np.mgrid[0:1080,0:1920][0]/540-1)**2*.45),0,1)[...,None].astype(np.float32)
@functools.lru_cache(3)
def foto(n):
    if n.startswith('map:'):return E.mapa(n[4:]),1
    im=cv2.imread(f'fotos/{n}.jpg')
    if im is None and os.environ.get('PREV'):im=cv2.putText(np.full((900,1400,3),70,np.uint8),'FALTA '+n,(200,450),0,3,(0,0,255),6)
    assert im is not None,n
    h,w=im.shape[:2];cheia=w/h>1.12 and w>=700
    if cheia:k=2300/w;im=cv2.resize(im,None,fx=k,fy=k,interpolation=cv2.INTER_AREA if k<1 else cv2.INTER_CUBIC)
    else:
        k=1240/h;a=cv2.resize(im,None,fx=k,fy=k,interpolation=cv2.INTER_AREA if k<1 else cv2.INTER_CUBIC)
        if a.shape[1]>2100:k=2100/a.shape[1];a=cv2.resize(a,None,fx=k,fy=k)
        z=max(2300/w,1294/h);bg=cv2.resize(im,None,fx=z,fy=z);y,x=(bg.shape[0]-1294)//2,(bg.shape[1]-2300)//2;bg=cv2.GaussianBlur(bg[y:y+1294,x:x+2300],(0,0),38)*.42
        y,x=(1294-a.shape[0])//2,(2300-a.shape[1])//2;bg[y-6:y+a.shape[0]+6,x-6:x+a.shape[1]+6]=(225,235,240);bg[y:y+a.shape[0],x:x+a.shape[1]]=a;im=bg.astype(np.uint8)
    return im,cheia
def quadro(i,t):
    a,n,fo,z0,z1,le=SH[i];fim=SH[i+1][0] if i+1<len(SH) else DUR;u=min(1.15,(t-a)/max(fim-a,.1));im,_=foto(n);h,w=im.shape[:2];z=z0+(z1-z0)*u;k=1920/w*z
    if h*k<1080:k=1080/h*z
    fx,fy=fo if len(fo)==2 else (fo[0]+(fo[2]-fo[0])*u,fo[1]+(fo[3]-fo[1])*u)
    x,y=np.clip(fx*w*k-960,0,w*k-1920),np.clip(fy*h*k-500,0,h*k-1080);return cv2.warpAffine(im,np.float32([[k,0,-x],[0,k,-y]]),(1920,1080),flags=cv2.INTER_AREA if k<1 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
GR=[np.random.default_rng(i).normal(0,5.5,(540,960)).astype(np.float32) for i in range(6)]
MODO=dict(normal=((1690,.60,1112),(228,.60,1112),0),duas=((1290,.80,1200),(630,.80,1200),1),sola=((960,.86,1230),(120,.60,1112),1),fora=((2240,.60,1112),(-320,.60,1112),0))   # (x do centro, escala, y dos pes virtuais na altura 1000 da arte), fundo desfocado
def modo(t):
    i=max(0,sum(a<=t for a,_ in LAY)-1);f=lambda m:np.array([*MODO[m][0],*MODO[m][1],MODO[m][2]],float);e=np.clip((t-LAY[i][0])/.6,0,1);e=e*e*(3-2*e);return f(LAY[i-1][1])*(1-e)+f(LAY[i][1])*e if i else f(LAY[0][1])
G2={'kenia':dict(ouvidos=((520,250),(795,250)),olhos=((612,242),(702,242)),boca=((625,318),(690,322)),peito=((585,600),(725,560)),adeus=((492,735),(930,260))),'lumi':dict(aponta=((90,560),(688,815)),peito=((400,600),(540,560)),testa=((262,815),(560,215)),adeus=((262,815),(800,260)))}
def gestos():
    r=random.Random(7);PO=[];last={}
    def pose(n,L):p=r.choice([x for x in L if x not in last.get(n,())]);last[n]=(last.get(n,())+(p,))[-4:];return p
    for i,(w,a,b,c) in enumerate(LN):
        t=.05
        while t<b-a-.6:PO.append((NAR,i,round(t,2),pose(NAR,['l','r','chest','both','aponta','shrug','chin','peito','rest','aponta']),r.choice((-1,1))*r.choice((1,2,3)),r.randint(-8,8)));t+=r.uniform(1.5,2.5)
        t=.4
        while t<b-a:PO.append((OU,i,round(t,2),pose(OU,['chin','both','rest','hip','hairR','peito','hairL']),r.choice((-1,1))*2,r.randint(-5,5)));t+=r.uniform(3,5)
    R=[];Q=E.REAC(q)
    for a,n,p,d in Q:
        i=max(0,sum(x<=a for x in T0)-1);PO=[x for x in PO if not(x[0]==n and a-.1<=T0[x[1]]+x[2]<a+d)]+[(n,i,a-T0[i],p,3,0),(n,i,a+d-T0[i],'rest',1,0)]
    return PO
def prepara():
    for n in G2:M.G[n].update(G2[n])
    M.G['lumi']['hip']=M.G['lumi']['rest'];M.LN=[x[:3] for x in LN];M.T0=T0;M.DUR=DUR;M.NF=NF;M.FPS=FPS;M.PO=gestos();M.CALMO=[i for i in range(len(LN)) if LN[i][3:]!=() and i not in [BL[b][p] for b,p in E.PULA]]
    L=lips();P={n:M.Puppet(n) for n in('kenia','lumi')};return P,{n:M.Act(n,L) for n in P}
CH={};LG={n:np.uint8([round(255*(i/255)**g) for i in range(256)]) for n,g in(('lumi',.80),('kenia',.92))}
def boneca(im,P,o,n,x,s,y,luz):
    k=int(round(o['t']*FPS))//(1 if n==NAR else 2)      # quem so ouve e desenhada a 15 quadros/s; o corpo continua a mover-se a 30
    if CH.get(n,(None,))[0]!=(k,luz):
        r=P[n].render(o['t'],o);u=cv2.LUT(np.clip(r[...,:3],0,255).astype(np.uint8),LG[n]);al=r[...,3].astype(np.float32);m=al*(luz/255);u=cv2.multiply(u.astype(np.float32),cv2.merge([m,m,m]));CH[n]=((k,luz),cv2.merge([*cv2.split(u),al]))
    r=CH[n][1]
    c,qn=np.cos(np.radians(o['rot']*.6)),np.sin(np.radians(o['rot']*.6));cx=M.CX[n];sx,sy=s*(1-o['sq']*.7),s*(1+o['sq']);gx=x+o['px']*.5*s;gy=y-o['hop']*.6*s
    x0,x1=int(max(0,x-620*s)),int(min(1920,x+620*s))
    if x1-x0<8:return
    r=cv2.warpAffine(r,np.float32([[sx*c,-sy*qn,gx-sx*c*cx+sy*qn*1000-x0],[sx*qn,sy*c,gy-sx*qn*cx-sy*c*1000]]),(x1-x0,1080),flags=cv2.INTER_AREA);a=r[...,3:]/255;R=im[:,x0:x1]
    h=cv2.resize(cv2.GaussianBlur(cv2.resize(a[...,0],None,fx=.125,fy=.125),(0,0),6),(x1-x0,1080))[...,None];R*=1-.45*h*(1-a);R+=h*(1-a)*np.array(M.COL[n][::-1],np.float32)*(.10+.22*o['mouth'])
    im[:,x0:x1]=R*(1-a)+r[...,:3]
def frame(f,P,A):
    t=f/FPS;i=max(0,sum(x[0]<=t for x in SH)-1);im=quadro(i,t)
    if i and t-SH[i][0]<.45:e=(t-SH[i][0])/.45;im=quadro(i-1,t)*(1-e)+im*e
    m=modo(t);bl=m[6];cb=next((min(1,(t-c[0]+.3)/.35,(c[1]+.3-t)/.35) for c in CARDS if c[0]-.3<=t<c[1]+.3),0)
    if cb>.02:im=im*(1-cb)+cv2.resize(cv2.GaussianBlur(cv2.resize(im,(480,270),interpolation=3),(0,0),9),(1920,1080))*cb      # fundo desfocado atras do titulo da parte
    if bl>.02:b=cv2.resize(cv2.GaussianBlur(cv2.resize(im,(480,270),interpolation=3),(0,0),7),(1920,1080))*.55;im=im*(1-bl)+b*bl
    im=im*VI+cv2.resize(np.roll(GR[f%6],(f*37%540,f*91%960),(0,1)),(1920,1080),interpolation=0)[...,None];im*=1+.012*np.sin(t*23)*np.sin(t*7.1)
    card=next((c for c in CARDS if c[0]-.3<=t<c[1]+.3),None);ca=0
    if card:
        ca=min(1,(t-card[0]+.3)/.35,(card[1]+.3-t)/.35);ca=max(0,ca);im*=1-.62*ca
    esc=0
    for a,b,_,_,_,_,_,tx in FIM:
        if a<=t<b and tx:esc=min(1,(t-a)/.8,(b-t)/.5)
    if esc and not SH[i][1].startswith('map:') and bl<.02:im*=1-.12*esc-(.72*esc*np.clip((np.arange(1080)-560)/300,0,1))[:,None,None].astype(np.float32)      # texto em baixo: nao tapa a foto
    else:im*=1-.42*max(0,esc)
    pil=None
    for n,k in((OU,3),(NAR,0)):
        if -300<m[k]<2220:
            o=A[n].at(min(f,NF-1));o['t']=t;y=m[k+2]
            if t>=TFIM:o['look']=0
            boneca(im,P,o,n,m[k],m[k+1],y+(560*ca if card else 0),1 if n==NAR else .92)
    pil=Image.fromarray(np.clip(im,0,255).astype(np.uint8)[...,::-1].copy())
    le=SH[i][5];al=min(1,max(0,(t-SH[i][0]-.25)/.4))*(1-ca)*(1-bl)
    if le:cola(pil,tira(le,'SemiBold',27,(255,240,205,255),'l',1500),34,24,al)
    if card:
        k=min(1,(t-card[0]+.3)/.5);cola(pil,tira(f'PARTE {card[2]}','Bold',40,(208,150,255,255),'m',1500),190,330-20*(1-k),ca);cola(pil,tira(card[3],'Black',118,(255,255,255,255),'m',1700),90,395,ca);cola(pil,tira(card[4],'SemiBold',46,(255,224,150,255),'m',1500),190,570+20*(1-k),ca)
    for a,b,_,_,_,_,_,tx in FIM:
        if a<=t<b and tx:
            L=tira(tx,'ExtraBold',56,(255,255,255,255),'m',1760);cola(pil,L,960-L.width/2,(470-240*bl if bl>.02 or SH[i][1].startswith('map:') else 900)-L.height/2+12*(1-min(1,(t-a)/.8)),max(0,min(1,(t-a)/.8,(b-t)/.5)))
    legenda(pil,t);o=np.asarray(pil)[...,::-1]
    pr=min(1,t/.4,(DUR-t)/1.2);return o if pr>=1 else (o*max(0,pr)).astype(np.uint8)
if __name__=='__main__':
    c=sys.argv[1];cv2.setNumThreads(1)
    if c=='audio':audio();print('dur',DUR)
    elif c=='info':print('dur',round(DUR/60,2),'min; fim silencioso em',round(TFIM,1));[print(f'{int(a)//60}:{int(a)%60:02d}',tt) for a,_,_,tt,_ in CARDS];[print(round(x[0],1),x[1],round((SH[i+1][0] if i+1<len(SH) else DUR)-x[0],1)) for i,x in enumerate(SH)]
    elif c=='join':
        open('l.txt','w').write(''.join(f"file 'seg{i}.mp4'\n" for i in range(int(sys.argv[2]))));subprocess.run('ffmpeg -y -v error -f concat -i l.txt -i mix.wav -c:v copy -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 48000 -c:a aac -b:a 192k -movflags +faststart -shortest'.split()+[sys.argv[3]],check=True)
    else:
        P,A=prepara()
        if c=='frame':
            r=[cv2.resize(frame(int(float(x)*FPS),P,A),(960,540),interpolation=3) for x in sys.argv[2].split(',')];r+=[r[0]*0]*(len(r)%2);cv2.imwrite(sys.argv[3],np.vstack([np.hstack(r[i:i+2]) for i in range(0,len(r),2)]),[1,88])
        else:
            i,n=int(sys.argv[2]),int(sys.argv[3]);a0=int(os.environ.get('DE',0));a,b=a0+(NF-a0)*i//n,a0+(NF-a0)*(i+1)//n;p=subprocess.Popen(f'ffmpeg -y -v error -f rawvideo -pix_fmt bgr24 -s 1920x1080 -r {FPS} -i - -c:v libx264 -crf 21 -preset fast -threads 1 -pix_fmt yuv420p seg{i}.mp4'.split(),stdin=subprocess.PIPE)
            for f in range(a,b):p.stdin.write(np.ascontiguousarray(frame(f,P,A)).tobytes())
            p.stdin.close();assert p.wait()==0
