"""Monta o vídeo. Uso: montar.py PASTA_TRABALHO SAIDA.mp4 [--teste] [--cenas N]
Espera voz.wav e cenas.json na pasta de trabalho, imagens/<chave>.jpg e imagens/slime_<expressão>.png."""
import sys, json, os, subprocess, zlib
import numpy as np, cv2, soundfile as sf
from PIL import Image, ImageDraw, ImageFont
from concurrent.futures import ProcessPoolExecutor
AQUI=os.path.dirname(os.path.abspath(__file__)); W,H,FPS,SR=1920,1080,30,24000
TESTE='--teste' in sys.argv
cv2.setNumThreads(1)
def fonte(t): return ImageFont.truetype(AQUI+'/fontes/LilitaOne.ttf',t)
def imagem(k):
    p=f'{AQUI}/imagens/{k}.jpg'
    if os.path.exists(p):
        i=cv2.imread(p); e=max(W/i.shape[1],H/i.shape[0]); i=cv2.resize(i,None,fx=e,fy=e,interpolation=cv2.INTER_CUBIC)
        y,x=(i.shape[0]-H)//2,(i.shape[1]-W)//2; return i[y:y+H,x:x+W]
    if not TESTE: sys.exit('falta a imagem '+p)
    i=np.full((H,W,3),(70,30+zlib.crc32(k.encode())%60,50),'uint8'); cv2.putText(i,k,(500,560),0,5,(255,255,255),8); return i
def sprite(e):
    p=f'{AQUI}/imagens/slime_{e}.png'
    if os.path.exists(p): return np.array(Image.open(p).convert('RGBA'))
    if not TESTE: sys.exit('falta a imagem '+p)
    i=Image.new('RGBA',(500,500)); d=ImageDraw.Draw(i); d.ellipse((10,60,490,490),fill=(130,60,220,255),outline=(0,0,0,255),width=12)
    d.text((250,280),e,font=fonte(70),fill='white',anchor='mm'); return np.array(i)
def colar(f,s,cx,base,alt,larg=1.0):
    """Cola o sprite RGBA com o pé em `base`, cortando o que passar do quadro."""
    h=int(alt); w=int(s.shape[1]*alt/s.shape[0]*larg)
    if h<4 or w<4: return
    s=cv2.resize(s,(w,h),interpolation=cv2.INTER_AREA); x,y=int(cx-w/2),int(base-h)
    x0,y0,x1,y1=max(x,0),max(y,0),min(x+w,W),min(y+h,H)
    if x1<=x0 or y1<=y0: return
    s=s[y0-y:y1-y,x0-x:x1-x]; a=s[...,3:]/255.; r=f[y0:y1,x0:x1]
    r[:]=(r*(1-a)+s[...,2::-1]*a).astype('uint8')
def texto(t,tam,cor=(255,255,255),caixa=None):
    f=fonte(tam); b=f.getbbox(t,stroke_width=9); i=Image.new('RGBA',(b[2]-b[0]+60,b[3]-b[1]+44)); d=ImageDraw.Draw(i)
    if caixa: d.rounded_rectangle((2,2,i.width-3,i.height-3),26,fill=caixa,outline=(20,8,35,255),width=8)
    d.text((30-b[0],22-b[1]),t,font=f,fill=cor,stroke_width=9,stroke_fill=(20,8,35)); return np.array(i)
COR={'S':(255,255,255),'C':(255,205,60),'O':(150,225,255),'L':(255,150,140)}
def legendas(fala):
    ps=fala['texto'].split(); g=[]; a=[]
    for p in ps:
        a.append(p)
        if len(a)>=5 or p[-1] in '.!?:,' and len(a)>=2 or p[-1] in '.!?': g.append(' '.join(a)); a=[]
    if a: g.append(' '.join(a))
    tot=sum(len(x)+3 for x in g); t=fala['ini']; r=[]
    for x in g:
        d=(fala['fim']-fala['ini'])*(len(x)+3)/tot; r.append((t,t+d,texto(x.rstrip('.,'),68,COR[fala['quem']]))); t+=d
    return r
def quadros(c): return round(c['ini']*FPS),round(c['fim']*FPS)
def cena(arg):
    n,c,fundo,pasta=arg; y,_=sf.read(pasta+'/voz.wav',dtype='float32'); q0,q1=quadros(c)
    camera=c['img'][0]=='!'; img=imagem(fundo)
    if camera: img=(cv2.GaussianBlur(img,(0,0),16)*.6).astype('uint8')
    expr=sprite(c['expr'] or 'neutro') if camera or c['expr'] else None; boca=sprite('fala') if camera else None
    legs=[l for f in c['falas'] for l in legendas(f)]; cart=texto(c['cartela'],120,(255,214,64),(92,34,150,255)) if c['cartela'] else None
    s=f'{pasta}/seg{n:03}.mp4'
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','21','-threads','1','-pix_fmt','yuv420p',s],stdin=subprocess.PIPE)
    dx,dy=[(1,0),(-1,.4),(.5,-1),(-.6,-.6)][n%4]; tot=max(q1-q0-1,1)
    for q in range(q0,q1):
        t=q/FPS; u=(q-q0)/tot; dt=t-c['ini']; v=u if n%2 else 1-u
        z=1.05+.11*v+.05*max(0,1-dt/.25); m=(z-1)/2*.8
        tr=5*np.sin(dt*55)*max(0,1-dt/.5) if c['cartela'] else 0
        f=cv2.warpAffine(img,np.float32([[z,0,-(z-1)*W/2+dx*m*W*(u*2-1)*.7+tr],[0,z,-(z-1)*H/2+dy*m*H*(u*2-1)*.7]]),(W,H),borderMode=cv2.BORDER_REPLICATE)
        i=int(t*SR); vol=float(np.abs(y[i:i+800]).mean()) if i<len(y) else 0
        if expr is not None:
            fala=c['falas'][0]['ini']
            if camera:
                pop=min(dt/.18,1); aber=min(vol*4,1); alt=720*pop*(1+.05*aber+.015*np.sin(t*5))
                colar(f,boca if vol>.07 and int(t*9)%2 else expr,W/2,H-170,alt,1.04-.06*aber)
            elif dt<3.2:
                e=min(max(dt/.2,0),1)*min(max((3.2-dt)/.2,0),1); colar(f,expr,W-270,H-20+440*(1-e),400*(1+.03*np.sin(t*9)))
        if cart is not None and dt<2.3: colar(f,cart,W/2,330,cart.shape[0]*min(dt/.12,1)*min((2.3-dt)/.12,1))
        for a,b,l in legs:
            if a<=t<b: colar(f,l,W/2,H-46,l.shape[0]*min(.82+(t-a)*2.2,1)); break
        p.stdin.write(f.tobytes())
    p.stdin.close(); assert p.wait()==0; return s
def trilha(cenas,y):
    """Música sintetizada aqui (sem direitos de terceiros), mais baixa quando há voz, com impacto nas cartelas."""
    n=len(y); t=np.arange(n)/SR; m=np.zeros(n,'float32'); rng=np.random.default_rng(7)
    acordes=[(110,130.8,164.8),(87.3,130.8,174.6),(98,123.5,146.8),(82.4,123.5,164.8)]; dur=6
    for k in range(int(n/SR/dur)+1):
        a,b=k*dur*SR,min((k*dur+dur+1)*SR,n)
        if b-a<SR: break
        tt=t[a:b]-t[a]; env=np.clip(tt/1.2,0,1)*np.clip((tt[-1]-tt)/1.2,0,1); ac=acordes[k%4]
        for f in ac: m[a:b]+=(np.sin(2*np.pi*f*tt)+.5*np.sin(2*np.pi*f*1.004*tt)+.2*np.sin(4*np.pi*f*tt))*env*.05
        for j in range(12):
            i=a+int(j*.5*SR); g=min(i+SR,n)
            if i<n: x=np.arange(g-i)/SR; m[i:g]+=np.sin(2*np.pi*ac[[0,2,1,2][j%4]]*4*x)*np.exp(-x*6)*.05
    env=np.convolve(np.abs(y),np.ones(4800)/4800,'same'); m*=1.25-.75*np.clip(env*14,0,1)
    for c in cenas:
        i=int(c['ini']*SR)
        if c['cartela']: g=min(i+SR,n); x=np.arange(g-i)/SR; m[i:g]+=np.sin(2*np.pi*(52*x+9*(1-np.exp(-x*9))))*np.exp(-x*5)*.5
        else: g=min(i+5000,n); x=np.linspace(0,1,g-i); m[i:g]+=np.convolve(rng.normal(0,1,g-i),np.ones(9)/9,'same')*np.sin(np.pi*x)**2*.09
    m[-3*SR:]*=np.linspace(1,0,3*SR); return m
if __name__=='__main__':
    pasta,saida=sys.argv[1:3]; cenas=json.load(open(pasta+'/cenas.json'))
    if '--cenas' in sys.argv: cenas=cenas[:int(sys.argv[sys.argv.index('--cenas')+1])]
    ult=None; args=[]
    for n,c in enumerate(cenas):
        if c['img'][0]!='!': ult=c['img']
        args.append((n,c,ult,pasta))
    falta=[k for k in dict.fromkeys(a[2] for a in args) if not os.path.exists(f'{AQUI}/imagens/{k}.jpg')]
    if falta and not TESTE: sys.exit('faltam imagens: '+' '.join(falta))
    with ProcessPoolExecutor(4) as ex: segs=list(ex.map(cena,args))
    y,_=sf.read(pasta+'/voz.wav',dtype='float32'); y=y[:int(cenas[-1]['fim']*SR)]
    sf.write(pasta+'/mix.wav',np.clip(y+trilha(cenas,y)*.55,-1,1),SR); open(pasta+'/l.txt','w').write(''.join(f"file '{s}'\n" for s in segs))
    subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i',pasta+'/l.txt','-i',pasta+'/mix.wav','-c:v','copy','-af','loudnorm=I=-14:TP=-1.5','-ar','48000','-c:a','aac','-b:a','192k','-movflags','+faststart',saida],check=True)
    d=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','stream=duration','-select_streams','v','-of','csv=p=0',saida])); assert abs(d-cenas[-1]['fim'])<.2,(d,cenas[-1]['fim'])
    print('ok',saida,round(d/60,2),'min')
