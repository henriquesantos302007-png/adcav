"""Marionetas: recorta Kenia/Lumi da arte original, separa bracos e deforma corpo, cabeca, cabelo e boca."""
import cv2,numpy as np,os
from PIL import Image,ImageDraw,ImageFont
from anim import CFG,blink,sm,poly,S
H_=os.path.dirname(os.path.abspath(__file__))
Q=4; y4,x4=np.mgrid[0:S//Q+1,0:S//Q+1].astype(np.float32)*Q
def pm(p,b=0):
    m=np.zeros((S,S),np.float32); cv2.fillPoly(m,[np.array(p,np.int32)],1.,cv2.LINE_AA)
    return cv2.GaussianBlur(m,(0,0),b) if b else m
SPEC={
'kenia':dict(px=1,mouth=(656,292),skin=(212,212,236),L=340,W=230,
  arm=[(486,424),(545,428),(562,447),(580,482),(574,535),(592,560),(592,600),(585,640),(565,672),(530,692),(498,682),(468,642),(449,600),(446,570),(462,530),(468,500),(484,470)],
  ax=((522,424),(532,690)),sh=((527,436),(772,452)),mid=1299,rs=.94,
  pernas=640,joelho=((562,86,72),(738,86,72)),rem=[(752,508),(785,515),(805,550),(822,590),(830,620),(826,662),(803,695),(778,692),(762,660),(757,620),(750,575)]),
'lumi':dict(px=0,mouth=(450,297),skin=None,L=392,W=230,
  arm=[(262,453),(326,451),(334,488),(350,522),(357,562),(358,650),(349,745),(325,802),(290,817),(272,822),(230,806),(186,785),(181,745),(180,700),(198,640),(222,570),(247,502),(252,470)],
  ax=((303,453),(250,812)),sh=((312,470),(638,470)),mid=950,rs=1.,
  pernas=478,joelho=((335,122,80),(592,118,80)),rem=[(502,292),(540,286),(585,288),(604,297),(628,303),(664,368),(709,408),(716,470),(706,530),(694,572),(660,594),(618,584),(588,535),(556,472),(522,412),(497,352),(495,315)])}
def silhouette(n,f):
    B,G,R=f[...,0],f[...,1],f[...,2]
    if n=='kenia':
        o=((B>150)&(R<130)).astype(np.uint8);o[:,:340]=0;o[:,905:]=0
        o=cv2.morphologyEx(o,cv2.MORPH_CLOSE,np.ones((21,21)));cs,_=cv2.findContours(o,0,cv2.CHAIN_APPROX_NONE)
        m=np.zeros((S,S),np.uint8);cv2.drawContours(m,[max(cs,key=cv2.contourArea)],-1,1,-1)
        gap=(cv2.GaussianBlur(f,(0,0),2).max(2)<60).astype(np.uint8)     # vao entre as pernas
        g=np.zeros((S,S),np.uint8);cv2.fillPoly(g,[np.array([(654,775),(637,900),(634,975),(616,1010),(612,1050),(622,1090),(600,1140),(592,1225),(660,1225),(660,1140),(640,1100),(638,1060),(658,1020),(655,1000),(640,965),(645,870)])],1)
        return (m&(1-cv2.erode(g,np.ones((9,9))))).astype(np.float32)
    o=((B>112)&(B-G>85)&(R<225)).astype(np.uint8)
    lim=pm([(330,0),(480,0),(570,90),(625,200),(640,300),(725,420),(765,560),(790,700),(765,800),(738,870),(705,900),(715,1010),(738,1100),(728,1160),(700,1240),(210,1240),(170,1190),(185,1050),(215,960),(255,935),(190,950),(110,860),(50,790),(45,680),(75,560),(95,470),(165,270),(185,140)])
    o=cv2.morphologyEx(o,cv2.MORPH_CLOSE,np.ones((5,5)));o[lim<.5]=1
    o[lim<.5]=0;o[1000:]=0
    legs=pm([(262,880),(245,935),(222,965),(208,1000),(212,1040),(188,1085),(186,1125),(196,1150),(182,1185),(186,1200),(222,1210),(222,1240),(462,1240),(464,1200),(508,1200),(510,1240),(686,1240),(690,1205),(716,1195),(712,1150),(718,1105),(690,1060),(690,1030),(703,1015),(692,975),(696,940),(684,915),(680,870)])
    o=np.maximum(o,(pm([(300,80),(470,60),(530,150),(570,250),(600,330),(690,430),(700,560),(720,640),(720,740),(690,820),(680,900),(260,880),(180,850),(110,760),(100,680),(130,560),(150,480),(180,360),(230,200)])>.5).astype(np.uint8))
    o=np.maximum(o,(legs*(np.mgrid[0:S,0:S][0]<1000)).astype(np.uint8))
    o=cv2.copyMakeBorder(o,30,30,30,30,cv2.BORDER_CONSTANT)
    cs,_=cv2.findContours(cv2.morphologyEx(o,cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(25,25))),0,cv2.CHAIN_APPROX_NONE)
    m=np.zeros_like(o);cv2.drawContours(m,[max(cs,key=cv2.contourArea)],-1,1,-1);m=m[30:-30,30:-30]
    m=np.maximum(m,(legs>.5).astype(np.uint8))
    leg=np.zeros((S,S),np.uint8);cv2.fillPoly(leg,[np.array([(474,960),(484,1000),(470,1030),(487,1058),(474,1095),(483,1130),(478,1160),(508,1190),(508,1245),(464,1245),(462,1170),(466,1130),(462,1095),(450,1062),(468,1025)])],1)
    return (m&(1-leg)).astype(np.float32)
def rect(img,ax,W,H):
    """textura do braco com o eixo na vertical"""
    a,b=map(np.float32,ax);L=np.hypot(*(b-a));d=(b-a)/L;p=np.float32([-d[1],d[0]])
    M=cv2.getAffineTransform(np.float32([a,b,a-p*50]),np.float32([[W/2,20],[W/2,20+L],[W/2+50,20]]))
    return cv2.warpAffine(img,M,(W,H),flags=cv2.INTER_CUBIC),L
class Puppet:
    def __init__(s,n):
        s.n=n;c=s.c=SPEC[n];g=s.g=CFG[n];im=cv2.imread(f'{H_}/{n}.png');f=im.astype(np.float32)
        sil=silhouette(n,f)
        am=pm(c['arm']);W,H=c['W'],c['L']+60
        t,L=rect(np.dstack([f,am*255]),c['ax'],W,H);t=np.clip(t,0,255)
        s.tex=s.hand(t,int(L)+20,W);base=f.copy()
        if n=='lumi':
            curls=cv2.resize(im[400:640,1062:1172],(200,400),interpolation=cv2.INTER_CUBIC).astype(np.float32)
            b=f.copy();b[440:840,172:372]=curls
            m=cv2.GaussianBlur(cv2.dilate(am,np.ones((7,7))),(0,0),2)[...,None];base=base*(1-m)+b*m
            mir=np.zeros_like(base);mir[:,:950]=base[:,:950][:,::-1];up=np.zeros_like(base);up[:,:884]=base[:,:884][:,::-1]
            k=sm(np.mgrid[0:S,0:S][0].astype(np.float32),322,346)[...,None];mir=up*(1-k)+mir*k
            m=cv2.GaussianBlur(pm(c['rem']),(0,0),2)[...,None];base=base*(1-m)+mir*m
        else:
            m=pm(c['arm']);m=cv2.dilate(m,np.ones((5,5)))[...,None];base=base*(1-m)+np.array((30,22,24))*m
            cv2.fillPoly(base,[np.array([(560,440),(592,560),(592,640),(572,672),(560,672),(575,630),(572,560),(545,450)])],(92,30,8))
            m=pm(c['rem'])[...,None];base=base*(1-m)+np.array((30,22,24))*m
            for q in([(470,520),(500,560),(505,620)],[(520,480),(545,560),(540,640)],[(775,540),(795,590),(790,650)]): cv2.polylines(base,[np.array(q)],False,(14,8,10),6)
        s.base=np.dstack([base,sil*255]).astype(np.uint8)
        # capa da articulacao: original por cima do inicio do braco
        if n=='lumi':
            k=pm([(255,300),(372,300),(425,400),(425,620),(362,625),(352,560),(330,490),(322,462),(262,452)],2)
            cov=k*(1-am);cov=np.maximum(cov,np.pad(cov[:,:c['mid']][:,::-1],((0,0),(0,S-c['mid']))))
            yy,xx=np.mgrid[0:S,0:S];cov*=np.maximum(*[1-sm(np.hypot(xx-a,(yy-b)*.9).astype(np.float32),70,120) for a,b in c['sh']])
        else:
            cov=np.maximum(pm([(480,370),(560,375),(635,430),(640,470),(600,450),(560,428),(484,426)]),pm([(738,380),(790,380),(835,430),(845,495),(800,500),(760,478),(738,470)],1))
        s.cov=cov
        s.hair=[(cv2.resize(poly(p)*sm(np.mgrid[0:S,0:S][0].astype(np.float32),a,b),x4.shape[::-1]),A,ph) for p,A,a,b,ph in (g['hair'][:3] if n=='lumi' else g['hair'])]
        s.fig=g['figs'][0];s.eyes=g['eyes'][:2]
        x,y=c['mouth'];s.skin=np.median(im[y-10:y-5,x-8:x+9].reshape(-1,3),0)
        B=f[...,0];s.neon=(sm(B-f[...,1],90,170)*cv2.dilate(1-cv2.erode(sil,np.ones((13,13))),np.ones((3,3)))*sil).astype(np.float32)
    def hand(s,t,y,W):
        """mao em mitene (a arte original usa cotos) + punho"""
        k=8;c=W//2;H=t.shape[0];big=np.zeros((H,W,4),np.float32)
        sk=(205,205,234) if s.n=='kenia' else (140,132,196);sh=(170,168,214) if s.n=='kenia' else (112,92,160);ol=(8,4,6)
        y0=y-26 if s.n=='lumi' else y+10
        P=np.array([(c-30,y0),(c-34,y0+28),(c-27,y0+56),(c-8,y0+68),(c+14,y0+64),(c+27,y0+48),(c+30,y0+20),(c+27,y0)])
        T=np.array([(c+22,y0+4),(c+44,y0+18),(c+48,y0+36),(c+38,y0+42),(c+20,y0+34)])
        for A in(T,P): cv2.polylines(big,[A*k],True,(*ol,255),11,cv2.LINE_AA,3);cv2.fillPoly(big,[A*k],(*sk,255),cv2.LINE_AA,3)
        cv2.fillPoly(big,[np.array([(c-28,y0),(c+26,y0),(c+28,y0+16),(c-31,y0+16)])*k],(*sh,255),cv2.LINE_AA,3)
        for dx in(-10,5): cv2.line(big,((c+dx)*k,(y0+46)*k),((c+dx+1)*k,(y0+60)*k),(*sh,255),3,cv2.LINE_AA,3)
        if s.n=='kenia':
            cv2.rectangle(big,(c-44,y-20),(c+44,y+16),(*ol,255),-1);cv2.rectangle(big,(c-38,y-16),(c+38,y+9),(36,30,34,255),-1)
            q=cv2.resize(big,(W//5,H//5),interpolation=cv2.INTER_AREA);q[...,3]=(q[...,3]>110)*255
            big=cv2.resize(q,(W,H),interpolation=cv2.INTER_NEAREST)
            a=t[...,3:]/255;out=big*(1-a)+t*a;out[...,3]=np.maximum(big[...,3],t[...,3]);return out
        a=big[...,3:]/255;out=t*(1-a)+big*a;out[...,3]=np.maximum(big[...,3],t[...,3]);return out
    def mouth(s,im,op,wd):
        if op<.07:return im
        x,y=s.c['mouth'];k=5 if s.c['px'] else 1;R=30
        p=im[y-R:y+R,x-R:x+R].astype(np.float32);cv2.ellipse(p,(R,R),(13,6),0,0,360,s.skin.tolist(),-1,cv2.LINE_AA)
        w=(8+8*wd)*(1 if k==1 else 1.05);h=2.5+10*op
        q=np.zeros((2*R*4,2*R*4,4),np.float32);C=(R*4,int((R+1)*4))
        cv2.ellipse(q,C,(int(w*4),int(h*4)),0,0,360,(38,12,60,255),-1)
        if op>.4: cv2.ellipse(q,(C[0],int(C[1]+h*2.6)),(int(w*2.6),int(h*1.6)),0,0,360,(110,80,205,255),-1)
        if op>.55: cv2.rectangle(q,(int(C[0]-w*2.2),int(C[1]-h*3.5)),(int(C[0]+w*2.2),int(C[1]-h*2.3)),(235,225,240,255),-1)
        m=np.zeros(q.shape[:2],np.uint8);cv2.ellipse(m,C,(int(w*4),int(h*4)),0,0,360,1,-1);q*=m[...,None]
        q=cv2.resize(q,(2*R//k,2*R//k),interpolation=cv2.INTER_AREA)
        if k>1:q[...,3]=(q[...,3]>120)*255;q=cv2.resize(q,(2*R,2*R),interpolation=cv2.INTER_NEAREST)
        a=q[...,3:]/255;p=p*(1-a)+(q[...,:3]*(1 if k>1 else 255/np.maximum(q[...,3:],1)))*a
        im=im.copy();im[y-R:y+R,x-R:x+R]=np.clip(p,0,255);return im
    def curve(s,sh,hd,side,L,asa=None):
        """IK de dois ossos; cotovelo para fora, curva arredondada"""
        S0=np.float32(sh);v=np.float32(hd)-S0;d=np.hypot(*v);a=L/2;d2=np.clip(d,L*.22,L*.995);v=v/max(d,1);H=S0+v*d2
        h=np.sqrt(max(a*a-d2*d2/4,0));n=np.float32([side*.88,.47])   # cotovelo sempre para fora e para baixo
        if asa:n[1]=.47*(1-asa[0])-asa[1]*asa[0];n/=np.hypot(*n)     # asas: o cotovelo sobe e desce
        E=S0+v*d2/2+n*h
        t=np.linspace(0,1,9)[:,None];A=S0+(E-S0)*.45;B=E+(H-E)*.55
        bz=(1-t)**2*A+2*t*(1-t)*E+t*t*B
        return np.vstack([S0,bz,H]).astype(np.float32)
    def joelhos(s,out,src,yk,k,t):
        """coxas vistas de frente: dois joelhos redondos com o tecido da propria calca e contorno"""
        z=5 if s.c['px'] else 1
        for i,(cx,rx,ry) in enumerate(s.c['joelho']):
            ry=ry*k;cy=yk-ry*.30+5*k*np.sin(t*2.7+i*2.4);R=int(rx+14);x0,y0=int(cx-R),int(cy-R);yy,xx=np.mgrid[y0:y0+2*R,x0:x0+2*R].astype(np.float32)
            gx,gy=(np.floor(a/z)*z+z/2 for a in(xx,yy));q=np.hypot((gx-cx)/rx,(gy-cy)/ry);g=np.hypot((gx-cx)/(rx+9),(gy-cy)/(ry+9))
            w=(lambda a:(a<1).astype(np.float32)) if z>1 else (lambda a:np.clip((1-a)*rx/2,0,1))
            tx=cv2.remap(src[...,:3],xx,np.float32((yy-cy)*1.15+905),cv2.INTER_LINEAR).astype(np.float32)*(1.55-.6*np.clip((gy-cy)/ry,-.4,1))[...,None]
            n_=(np.clip((q-.90)/.05,0,1)*(q<1)*np.clip((gy-cy-ry*.1)/(ry*.3),0,1))[...,None]*.85;tx=tx*(1-n_)+np.array((235,105,60) if s.c['px'] else (225,60,150))*n_;p=out[y0:y0+2*R,x0:x0+2*R];o_=(w(g)*np.clip((gy-cy+ry*.45)/(ry*.3),0,1))[...,None];m=(w(q)*np.clip((gy-cy+ry*.75)/(ry*.3),0,1))[...,None]
            p[...,:3]=p[...,:3]*(1-o_)+np.array((14,6,10))*o_;p[...,:3]=p[...,:3]*(1-m)+tx*m;p[...,3]=np.maximum(p[...,3],np.maximum(o_,m)[...,0]*255)
    def celular(s,out,hd,k,vira,txt):
        """celular na mao direita da imagem: costas viradas para nos, ou ecra com texto quando vira passa de .5; k = presenca"""
        if k<.05:return
        cx,cy=hd[0],hd[1]-52;W,H=(74,124) if vira<.5 else (104,172);W=max(6,W*abs(np.cos(np.pi*vira)))*k;H=H*k;cy-=H*.25;n=4;R=130
        L=Image.new('RGBA',(2*R*n,2*R*n));d=ImageDraw.Draw(L);cor=(47,125,255) if s.n=='kenia' else (170,70,255);bx=lambda w,h,dx=0,dy=0:[(R+dx-w/2)*n,(R+dy-h/2)*n,(R+dx+w/2)*n,(R+dy+h/2)*n]
        d.rounded_rectangle(bx(W+12,H+12),14*n,fill=(10,6,14));d.rounded_rectangle(bx(W+4,H+4),11*n,fill=cor if vira<.5 else (30,26,40))
        if vira<.5:
            d.rounded_rectangle(bx(W*.36,H*.26,-W*.24,-H*.30),6*n,fill=(16,12,24));d.ellipse(bx(W*.17,W*.17,-W*.24,-H*.355),fill=(150,190,230));d.ellipse(bx(W*.17,W*.17,-W*.24,-H*.245),fill=(150,190,230))
            f=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Black.otf',int(34*n));d.text((R*n,(R+H*.16)*n),'X' if s.n=='kenia' else '★',font=f if s.n=='kenia' else ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',int(40*n)),fill=(255,255,255),anchor='mm')
        else:
            d.rounded_rectangle(bx(W-6,H-8),8*n,fill=txt[0]);l=txt[1].split('|')
            for i,t in enumerate(l):
                q=60*n;f=lambda q:ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Black.otf',int(q))
                while d.textlength(t,f(q))>(W-16)*n and q>8:q*=.93
                d.text((R*n,(R+(i-(len(l)-1)/2)*H*.26)*n),t,font=f(q),fill='white',anchor='mm')
        L=L.resize((2*R,2*R),1)
        if s.c['px']:L=L.resize((R,R),1).resize((2*R,2*R),0)
        p=np.asarray(L).astype(np.float32);x0,y0=int(cx)-R,int(cy)-R;X0,Y0,X1,Y1=max(0,x0),max(0,y0),min(S,x0+2*R),min(S,y0+2*R)
        if X1<=X0 or Y1<=Y0:return
        p=p[Y0-y0:Y1-y0,X0-x0:X1-x0];a=p[...,3:]/255;q=out[Y0:Y1,X0:X1];q[...,:3]=q[...,:3]*(1-a)+p[...,2::-1]*a;q[...,3]=np.maximum(q[...,3],a[...,0]*255)
        y=int(hd[1])-40;x=int(hd[0]);cv2.ellipse(out,(x,y+34),(35,22),0,0,360,(8,4,6,255),-1,cv2.LINE_AA);cv2.ellipse(out,(x,y+34),(30,17),0,0,360,(*((205,205,234) if s.n=='kenia' else (140,132,196)),255),-1,cv2.LINE_AA)
    def arm(s,out,pts,side,L):
        t=s.tex if side<0 else s.tex[:,::-1];rs=s.c['rs'] if side>0 else 1.;W=s.c['W'];w=W/2*rs
        seg=np.diff(pts,axis=0);ln=np.hypot(*seg.T);cum=np.r_[0,np.cumsum(ln)];tot=cum[-1]
        lo=np.maximum(pts.min(0)-w*.9,0).astype(int);hi=np.minimum(pts.max(0)+w*.9,S-1).astype(int)
        yy,xx=np.mgrid[lo[1]:hi[1],lo[0]:hi[0]].astype(np.float32);best=np.full(xx.shape,1e9,np.float32);U=best.copy();V=best.copy();K=len(seg)
        for i,(p,q,l) in enumerate(zip(pts,seg,ln)):
            if l<.5:continue
            q=q/l;rx,ry=xx-p[0],yy-p[1];u=rx*q[0]+ry*q[1]
            uc=np.clip(u,-40 if i==0 else 0,l+(90 if i==K-1 else 0));ex,ey=rx-uc*q[0],ry-uc*q[1];D=ex*ex+ey*ey
            m=D<best;best=np.where(m,D,best);sg=np.sign(rx*-q[1]+ry*q[0])
            U=np.where(m,cum[i]+uc,U);V=np.where(m,sg*np.sqrt(D),V)
        # shortcut: comprimento total = L menos a mao; se o alvo esticar, a textura acompanha
        tl=L-0;my=np.where(U<tot,U/tot*(tl),tl+U-tot)/1.+20;mx=W/2-V/rs
        r=cv2.remap(t,mx.astype(np.float32),my.astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=0)
        a=r[...,3:]/255;reg=out[lo[1]:hi[1],lo[0]:hi[0]]
        # borda escura para destacar o braco do corpo
        al=np.maximum(a[...,0],0);rim=np.clip(cv2.dilate(al,np.ones((7,7)))-al,0,1)[...,None]
        reg[...,:3]=reg[...,:3]*(1-rim)+np.array((14,6,10))*rim
        reg[...,:3]=reg[...,:3]*(1-a)+r[...,:3]*a;reg[...,3]=np.maximum(reg[...,3],np.maximum(al,rim[...,0])*255)
    def render(s,t,o):
        """o: handL, handR, mouth, mw, blink, wide, look, tilt, lean, bounce, nodx, hair, glow"""
        g=s.fig;X,Y=x4,y4;dx=np.zeros_like(X);dy=dx.copy();_,h,n,w,ft=g['y']
        up=1-sm(Y,w-60,ft);dx+=up*o['lean'];hip=np.exp(-((Y-w-80)/190)**2);dx+=hip*o['hip']
        dy+=(1-sm(Y,w,ft-40))*o['bounce']-(1-sm(Y,n-40,w))*g['br']*(.5-.5*np.cos(t*1.9))
        a=np.radians(o['tilt']);hx=1-sm(Y,h+15,n);dx-=hx*a*(Y-g['p'][1]);dy+=hx*(a*(X-g['p'][0])+o['nod'])
        for m,A,ph in s.hair:
            k=o['hair'];dx+=m*A*k*(np.sin(t*2.6+ph*6-Y/115)*.75+np.sin(t*1.3+ph*6-Y/260)*.6);dx+=m*o['drag'];dy+=m*A*.25*k*np.sin(t*2.6+ph*6-Y/115+1)
        for (x0,x1),T,O,B in s.eyes:
            cx,cy=(x0+x1)/2,(np.mean(O)+np.mean(B))/2
            e=np.exp(-((X-cx)/(.36*(x1-x0)))**4-((Y-cy)/13)**4)
            dx+=e*o['look'];dy+=np.exp(-((X-cx)/(x1-x0))**4-((Y-cy)/26)**4)*o['wide']*(Y-cy)*.3
        src=s.base.copy();src[...,:3]=s.mouth(blink(src[...,:3],s.eyes,o['blink'],s.g['lid']),o['mouth'],o['mw'])
        fx=cv2.warpAffine(dx,np.float32([[Q,0,0],[0,Q,0]]),(S,S),flags=1,borderMode=1);fy=cv2.warpAffine(dy,np.float32([[Q,0,0],[0,Q,0]]),(S,S),flags=1,borderMode=1)
        yy,xx=np.mgrid[0:S,0:S].astype(np.float32);mx,my=xx-fx,yy-fy;k=o.get('sit',0)
        if k:     # sentada de frente: coxas encurtadas, pernas penduradas a baloicar (AN = quanto os pes sobem, em pixels da arte)
            c=1-SENTA[2]*k;W0,K0,_=SENTA;yk=W0+(K0-W0)*c;ys=np.where(yy<W0,yy,np.where(yy<yk,W0+(yy-W0)/c,yy+(K0-W0)*(1-c))).astype(np.float32)
            e=np.where(xx<s.c['pernas'],0,1);v=np.clip((yy-yk)/200,0,1.2)*k*sm(yy,yk-10,yk+30);f=np.sin(t*2.7+e*2.4)
            ys-=v*13*f*(xx*0+1);xs=(xx-(v*(12*np.sin(t*2.7+e*2.4+.8)+np.where(e,20,-20)))).astype(np.float32);ys=ys.astype(np.float32);cj=np.where(e,s.c['joelho'][1][0],s.c['joelho'][0][0]);xs=(cj+(xs-cj)/(1-.17*np.minimum(v*3,1))).astype(np.float32)     # canela e pe mais atras: mais estreitos
            mx=xs-cv2.remap(fx,xs,ys,1,borderMode=1);my=ys-cv2.remap(fy,xs,ys,1,borderMode=1)
        body=cv2.remap(src,mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=0).astype(np.float32)
        ne=cv2.remap(s.neon,mx,my,cv2.INTER_LINEAR)[...,None]
        if k:body[(v>0)&((e==0)&(xs>s.c['pernas']-2)|(e==1)&(xs<s.c['pernas']+2))]=0     # nao apanha a perna do outro lado
        if k:body[...,:3]*=(1-k*(.45*sm(yy,yk-14,yk+26)*(1-.6*sm(yy,yk+110,yk+170))-.10*np.exp(-((yy-yk+30)/34)**2)))[...,None]     # luz no joelho, canela na sombra
        if k>.02:s.joelhos(body,src,yk,k,t)
        out=body.copy();out[...,:3]*=1+ne*o['glow']*.5
        for sd,hd,sh in((-1,o['handL'],s.c['sh'][0]),(1,o['handR'],s.c['sh'][1])):
            iy,ix=int(sh[1]/Q),int(sh[0]/Q);p=(sh[0]+dx[iy,ix],sh[1]+dy[iy,ix]);L=s.c['L']-55
            s.arm(out,s.curve(p,hd,sd,L,o.get('asa')),sd,L)
        if o.get('cel'):s.celular(out,o['handR'],*o['cel'])
        cv=cv2.remap(s.cov,mx,my,cv2.INTER_LINEAR)[...,None]
        out[...,:3]=out[...,:3]*(1-cv)+body[...,:3]*cv
        return np.clip(out,0,255)
SENTA=(690,1010,.62)     # altura da anca e do joelho na arte, encurtamento da coxa
REST={'kenia':((492,735),(806,735)),'lumi':((262,815),(688,815))}
if __name__=='__main__':
    z=dict(mouth=0,mw=.5,blink=0,wide=0,look=0,tilt=0,lean=0,hip=0,bounce=0,nod=0,hair=1,drag=0,glow=0);rows=[]
    T={'kenia':[REST['kenia'],((300,560),(1000,470)),((430,330),(700,560)),((425,520),(860,330))],
       'lumi':[REST['lumi'],((90,560),(840,430)),((200,330),(520,560)),((385,325),(560,325))]}
    for n in T:
        p=Puppet(n);r=[]
        for i,(a,b) in enumerate(T[n]):
            o=p.render(i*.7,{**z,'handL':a,'handR':b,'mouth':i/3,'mw':(i%2),'tilt':[0,3,-3,2][i],'lean':[0,14,-14,0][i]})
            al=o[...,3:]/255;r.append((o[...,:3]*al+np.array((70,60,50))*(1-al))[:, :1100 if n=='kenia' else 950][:,150 if n=='kenia' else 0:])
        rows.append(cv2.resize(np.hstack(r),(2000,660),interpolation=3))
    cv2.imwrite('p.png',np.vstack(rows))
