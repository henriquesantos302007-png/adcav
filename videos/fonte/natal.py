import numpy as np,math,subprocess
from PIL import Image,ImageDraw,ImageFont
from scipy import ndimage as N
from scipy.io import wavfile
from multiprocessing import Pool
W,H,FPS,DUR,OFF=1080,1920,30,15,.3
# frases: (palavras, inicios) nos tempos da voz
C=[("OI!",[.336],.62),("EU SOU O LUCAS",[.72,.92,1.067,1.12],1.5),("HENRIQUE,",[1.56],2.25),("E PASSEI AQUI",[2.32,2.44,2.76],3.2),("RAPIDINHO",[3.28],3.78),("PRA TE DESEJAR",[3.8,3.92,4.08],4.52),("UM FELIZ NATAL!",[4.56,4.88,5.24],6.15),("QUE A SUA NOITE",[6.213,6.28,6.4,6.6],6.9),("TENHA MUITA LUZ,",[6.92,7.24,7.68],8.32),("MUITA PAZ,",[8.36,8.72],9.3),("E AS PESSOAS",[9.333,9.44,9.56],10.02),("QUE VOCÊ AMA",[10.04,10.16,10.48],10.78),("POR PERTO.",[10.8,10.92],11.6),("FELIZ NATAL!",[11.68,12.0],13.0)]
def F(s):
    f=ImageFont.truetype('Noto.ttf',s);ax=[a['name'] for a in f.get_variation_axes()];f.set_variation_by_axes([700 if b'eight' in (n if isinstance(n,bytes) else n.encode()) else 100 for n in ax]);return f
def text(im,parts,y,size,sw):
    f=F(size);sp=f.getlength(' ');w=sum(f.getlength(p) for p,_ in parts)+sp*(len(parts)-1)
    if w>W-110:return text(im,parts,y,int(size*(W-110)/w),sw)
    d=ImageDraw.Draw(im)
    for st in(1,0):
        x=(W-w)/2
        for p,c in parts:
            d.text((x,y),p,font=f,fill=(8,8,14) if st else c,anchor='ls',stroke_width=sw if st else 0,stroke_fill=(8,8,14));x+=f.getlength(p)+sp
BG,OUT,VOZ,JU='nf','nfin','voz.mp3',(11.7,13.2)
G_,P_=(255,214,102),(255,255,255)
TAGS=[('LUCAS HENRIQUE',1.12,4.4,172,72,G_),('FELIZ NATAL!',11.68,99,172,92,G_),('@citando._frases_',13.1,99,900,42,P_)]
def env():
    raw=subprocess.run(['ffmpeg','-v','error','-i',VOZ,'-f','s16le','-ac','1','-ar','24000','-'],capture_output=True).stdout
    a=np.frombuffer(raw,np.int16)/32768;n=24000//FPS;return [float(np.sqrt((a[i*n:(i+1)*n]**2).mean())) for i in range(len(a)//n)]
E=env();MX=np.percentile(E,92)
POSE=[(0,'n'),(.7,'c'),(2.3,'s'),(4.5,'b'),(6.2,'n'),(6.9,'s'),(8.36,'c'),(9.3,'s'),(11.62,'b')]
def spr(k):
    a=np.asarray(Image.open(f'nx/{k}.png')).astype(np.float32);m=a[...,3]>127
    xs=np.where(m[1780:1880].any(0))[0];cx=(xs.min()+xs.max())/2
    ys=np.where(m.any(1))[0]
    al=N.gaussian_filter(N.binary_erosion(m).astype(np.float32),.8);a[...,3]=al*255
    return Image.fromarray(a.astype(np.uint8)),cx,ys.max()
S={k+str(j):spr(k+str(j)) for k in 'nsbc' for j in(0,1)}
def go(n):
    t=(n-1)/FPS;v=t-OFF
    bg=np.asarray(Image.open(f'{BG}/{n:04d}.jpg').convert('RGB')).astype(np.float32)
    i=max(j for j,(a,_) in enumerate(POSE) if v>=a or j==0);t0,k=POSE[i]
    e=E[int(v*FPS)] if 0<=v<len(E)/FPS else 0
    # boca: abre/fecha em blocos de 3 fotogramas enquanto ha voz
    op=e>MX*.22 and (n//3)%3!=2
    im,cx,by=S[k+('1' if op else '0')]
    pop=math.exp(-(v-t0)*9)*math.sin((v-t0)*22)*.05 if i and v>=t0 else 0
    ju=abs(math.sin((v-JU[0])*6))*38 if JU[0]<v<JU[1] else 0
    sy=1+pop+.006*math.sin(t*3.2);sx=1-pop*.6;sk=.014*math.sin(t*1.7);tx,ty=W/2,1868-ju
    # saida->entrada, ancorado nos pes
    M=(1/sx,sk,cx-tx/sx-sk*ty,0,1/sy,by-ty/sy)
    q=np.asarray(im.transform((W,H),Image.AFFINE,M,Image.BICUBIC)).astype(np.float32);al=q[...,3:]/255;f=al[...,0]
    yy,xx=np.mgrid[0:H,0:W];sh=np.exp(-(((xx-W/2)/(210-ju))**2+((yy-1856)/38)**2)*1.3);bg*=1-(.45-ju*.004)*sh[...,None]
    g=(np.maximum(N.gaussian_filter(f,9),N.gaussian_filter(f,22))*.75)[...,None]
    bg=bg*(1-g)+np.float32([235,32,66])*g
    o=Image.fromarray(np.clip(bg*(1-al)+q[...,:3]*al,0,255).astype(np.uint8))
    for s,st,en in C:
        if st[0]<=v<en:
            ws=s.split();a=max(j for j,x in enumerate(st) if v>=x);text(o,[(w,(255,72,96) if j==a else (255,255,255)) for j,w in enumerate(ws)],900-int(8*max(0,1-(v-st[0])/.1)),74,9)
    def tag(s,a,b,y,z,c):
        if a<=v<b:
            u=min(1,(v-a)/.18);u=u*(1+.5*math.sin(u*math.pi)*.5);text(o,[(s,c)],y,max(8,int(z*u)),8)
    for g in TAGS:tag(*g)
    fa=min(1,(DUR-t)/.35)
    if fa<1:o=o.point(lambda x:int(x*max(0,fa)))
    o.save(f'{OUT}/{n:04d}.jpg',quality=95)
def music():
    sr=44100;x=np.zeros(sr*(DUR+2));b=.29
    def note(m,t,vol,d=1.6):
        i=int(t*sr);tt=np.arange(int(d*sr))/sr;f=440*2**((m-69)/12)
        w=sum(a*np.sin(2*np.pi*f*h*tt)*np.exp(-tt*dc) for h,a,dc in((1,1,2.6),(2,.35,4),(4.1,.18,8)));w[:60]*=np.linspace(0,1,60);x[i:i+len(w)]+=w*vol
    # Jingle Bells (dominio publico)
    ref=[(76,1),(76,1),(76,2),(76,1),(76,1),(76,2),(76,1),(79,1),(72,1.5),(74,.5),(76,4),(77,1),(77,1),(77,1.5),(77,.5),(77,1),(76,1),(76,1),(76,.5),(76,.5),(79,1),(79,1),(77,1),(74,1),(72,4)]
    t=.1
    for m,d in ref: note(m,t,.5);t+=d*b*1.5
    ch=[(48,64,67)]*4+[(53,65,69),(48,64,67),(43,62,67),(48,64,67)]
    for i,c in enumerate(ch):
        for j,m in enumerate(c):note(m,.1+i*4*b*1.5+j*.03,.28,2.2)
    x/=abs(x).max();wavfile.write('mus.wav',sr,(x*30000).astype(np.int16));print('musica ate',round(t,2))
if __name__=='__main__':
    import os,sys;os.makedirs('nfin',exist_ok=True);music()
    with Pool(4) as p:p.map(go,list(map(int,sys.argv[1].split(','))) if len(sys.argv)>1 else range(1,FPS*DUR+1),8)
