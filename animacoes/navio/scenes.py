"""Cenarios em pixel-art 270x480 (ampliados 4x). Cada cena recebe (d, im, u) com u = segundos desde o inicio."""
from PIL import Image,ImageDraw,ImageFont
import numpy as np,math
W,H=270,480
F=lambda n,b=1:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf',n)
rng=np.random.default_rng(3);ST=rng.random((90,3));DR=rng.random((160,3));sn=math.sin
def grad(a,b,h=H):
    k=np.linspace(0,1,h)[:,None,None]**.8;k=np.round(k*22)/22
    return Image.fromarray(np.broadcast_to(np.array(a)*(1-k)+np.array(b)*k,(h,W,3)).astype(np.uint8).copy())
def stars(d,t,hz,c=(150,160,220)):
    for x,y,p in ST:
        if y*hz<hz-12 and sn(t*2+p*40)>-.5: d.point((x*W,y*hz),tuple(int(v*(.4+.6*p)) for v in c))
def sea(d,t,hz,cols,amp=2,sp=1):
    for i,c in enumerate(cols):
        y=hz+i*i*3+i*7;p=[(x,y+amp*(1+i*.4)*sn(x/(13+i*6)+t*sp*(1+i*.25)*(1 if i%2 else -1)+i*2)+amp*.5*sn(x/5.+t*2*sp+i)) for x in range(0,W+3,3)]
        d.polygon(p+[(W,H),(0,H)],fill=c)
def ship(d,x,y,s=1.,c=(12,12,24),sail=(120,125,160),a=0,sails=1):
    R=lambda px,py:(x+(px*math.cos(a)-py*sn(a))*s,y+(px*sn(a)+py*math.cos(a))*s)
    P=lambda q,f:d.polygon([R(*v) for v in q],fill=f);Ln=lambda q,w=1:d.line([R(*v) for v in q],fill=c,width=max(1,int(w*s)))
    for mx in(-18,16):Ln([(mx,-8),(mx,-74)],1.6)
    Ln([(38,-10),(62,-22)],1.4);Ln([(16,-72),(60,-22)]);Ln([(-18,-72),(-46,-10)]);Ln([(-18,-70),(16,-60)])
    if sails:
        for yy,w in((-68,9),(-52,12),(-35,14)):
            P([(16-w,yy),(16+w,yy),(16+w+3,yy+13),(16-w+2,yy+13)],sail);Ln([(16-w-1,yy),(16+w+1,yy)])
        P([(-20,-62),(-20,-18),(-46,-16)],sail);P([(24,-52),(56,-22),(26,-18)],tuple(int(v*.8) for v in sail))
        P([(-16,-60),(-16,-46),(-6,-46),(-8,-60)],tuple(int(v*.7) for v in sail))
    P([(-50,-12),(-44,-8),(40,-8),(50,-13),(42,3),(36,8),(-40,8),(-47,0)],c)
    d.line([R(-46,-5),R(43,-5)],fill=tuple(min(255,v+45) for v in c))
def fog(im,t,ys,a,c=(120,130,170)):
    ov=Image.new('RGBA',im.size);d=ImageDraw.Draw(ov)
    for i,y in enumerate(ys):
        for k in range(5):
            x=(k*90+t*(7+i*3)*(1 if i%2 else -1)+i*37)%(W+160)-80
            d.ellipse((x-60,y-7-(k%3)*2,x+60,y+7+(k%2)*3),fill=(*c,a))
    im.paste(Image.alpha_composite(im.convert('RGBA'),ov).convert('RGB'))
def deckfloor(d,y=425,c=(34,24,30)):
    d.rectangle((0,y,W,H),fill=c)
    for i,yy in enumerate((y,y+9,y+21,y+37)):d.line((0,yy,W,yy),fill=(14,9,14));[d.line((x+i*23%47,yy,x+i*23%47,yy+12+i*4),fill=(14,9,14)) for x in range(0,W,58)]
SEA=[(20,30,70),(15,23,56),(11,17,44),(8,12,34),(6,9,26),(5,7,20)]
def s1(t):
    im=grad((6,6,22),(30,36,84));d=ImageDraw.Draw(im);stars(d,t,120)
    d.ellipse((188,18,226,56),fill=(214,216,240));d.ellipse((198,28,206,35),fill=(180,184,216));d.ellipse((210,38,215,43),fill=(180,184,216))
    sea(d,t,126,SEA[:1]);ship(d,70+t*7,132+2*sn(t*1.5),1.25,a=.05*sn(t*1.2));sea(d,t,136,SEA)
    for i in range(12):
        x=207+rng_[i]*26*sn(t*2+i);d.line((x-6+i%4,142+i*5,x+6,142+i*5),fill=(70,84,150))
    fog(im,t,(120,140,152),34);d=ImageDraw.Draw(im);deckfloor(d);return im
rng_=np.random.default_rng(1).random(40)
def s2(t):
    im=Image.new('RGB',(W,H),(26,18,24));d=ImageDraw.Draw(im)
    d.rectangle((8,14,262,160),fill=(196,166,116));d.rectangle((12,18,258,156),fill=(120,150,160))
    am=[(12,18),(70,18),(78,30),(66,44),(58,52),(62,60),(50,72),(44,88),(48,104),(38,112),(42,126),(30,130),(12,122)]
    eu=[(258,18),(206,18),(200,30),(212,40),(204,52),(212,62),(196,68),(188,80),(192,98),(204,104),(214,92),(222,80),(232,76),(240,92),(248,104),(246,88),(258,82)]
    af=[(258,122),(236,116),(222,110),(204,112),(192,122),(182,140),(176,156),(258,156)]
    for p in(am,eu,af):d.polygon(p,fill=(196,166,116));d.line(p+[p[0]],fill=(90,60,40))
    d.polygon([(186,36),(194,32),(196,48),(188,54),(184,46)],fill=(196,166,116))
    for g in range(30,256,28):d.line((g,18,g,156),fill=(112,140,150)) if 80<g<176 else None
    A,B=(60,62),(226,80);n=46;k=min(1,t/3.6);X=lambda u:(A[0]+(B[0]-A[0])*u,A[1]+(B[1]-A[1])*u+26*sn(math.pi*u))
    for i in range(int(n*k*.68)):
        if i%2==0:d.line((*X(i/n),*X((i+1)/n)),fill=(170,20,40),width=2)
    for p,l,dx in((A,'Nova York',-44),(B,'Gênova',-26)):
        d.ellipse((p[0]-3,p[1]-3,p[0]+3,p[1]+3),fill=(170,20,40));d.text((p[0]+dx,p[1]-16),l,font=F(10),fill=(40,20,20))
    e=X(k*.68);ship(d,e[0],e[1]-2+sn(t*3),.36,c=(40,20,24),sail=(240,230,210))
    if k>=1 and int(t*3)%3:d.text((e[0]+12,e[1]-6),'?',font=F(22),fill=(190,20,40))
    d.text((92,24),'1872',font=F(24),fill=(40,26,34))
    if t>5:d.text((90,134),'MARY CELESTE',font=F(11),fill=(40,20,30))
    d.rectangle((0,166,W,H),fill=(22,15,24));[d.line((0,y,W,y),fill=(14,9,16)) for y in range(190,H,34)];deckfloor(d);return im
def person(d,x,y,h,c,dress=0,hat=0):
    r=h*.13;d.ellipse((x-r,y-h,x+r,y-h+2*r),fill=c);w=h*.17
    d.polygon([(x-w*.8,y-h+2*r),(x+w*.8,y-h+2*r),(x+w*(1.7 if dress else .9),y),(x-w*(1.7 if dress else .9),y)],fill=c)
    if not dress:d.line((x,y-h*.35,x,y),fill=(20,22,50))
    if hat:d.rectangle((x-r*1.5,y-h,x+r*1.5,y-h+1),fill=c);d.rectangle((x-r,y-h-4,x+r,y-h),fill=c)
def deck(d,t):
    stars(d,t,96);sea(d,t,100,SEA[:3]);d.rectangle((0,118,W,190),fill=(44,31,36))
    [d.line((0,y,W,y),fill=(24,16,22)) for y in range(118,190,8)]
    d.rectangle((0,96,W,99),fill=(62,44,46));[d.rectangle((x,99,x+3,118),fill=(52,36,40)) for x in range(4,W,18)]
    d.rectangle((128,0,137,126),fill=(58,42,44));d.line((132,10,20,96),fill=(34,26,36));d.line((132,10,248,96),fill=(34,26,36))
    d.rectangle((0,190,W,H),fill=(20,14,22));[d.line((0,y,W,y),fill=(13,9,15)) for y in range(204,H,26)];deckfloor(d)
def lantern(im,x,y,a,r=46):
    k=np.asarray(im).astype(float);yy,xx=np.mgrid[0:H,0:W];g=np.clip(1-np.hypot(xx-x,yy-y)/r,0,1);g=np.round(g*5)/5
    k+=g[...,None]*np.array((120,78,24))*a;im.paste(Image.fromarray(np.clip(k,0,255).astype(np.uint8)));d=ImageDraw.Draw(im)
    d.rectangle((x-3,y-4,x+3,y+4),fill=(255,214,120),outline=(30,20,20))
def s3(t,cue=(0,.9,1.9,3.3),gone=5.0):
    im=grad((8,8,26),(26,30,70));d=ImageDraw.Draw(im);deck(d,t)
    sw=8*sn(t*1.6);d.line((160,20,160+sw,50),fill=(60,46,40));lantern(im,160+sw,54,.9+.1*sn(t*9));d=ImageDraw.Draw(im)
    a=1-min(1,max(0,(t-gone)/.9));mix=lambda c:tuple(int(v*a+b*(1-a)) for v,b in zip(c,(44,31,36)))
    if a>0:
        G=[(60,46,1,0,1,0),(88,42,1,1,0,1),(106,23,1,1,0,2)]+[(150+i*17,43+(i*7)%5,0,0,0,3) for i in range(7)]
        for i,(x,h,_,dr,ht,q) in enumerate(G):
            tt=t-cue[q]-(i-3)*.09*(q==3)
            if tt>0:
                j=-4*sn(min(1,tt/.25)*math.pi);person(d,x,150+(i%2)*3+j,h,mix([(120,150,230),(200,130,190),(240,190,120),(96,100,140)][q]),dr,ht)
    return im
def s4(t,boat=99):
    if t>boat:
        t2=t-boat;im=grad((8,8,26),(26,30,70));d=ImageDraw.Draw(im);deck(d,t)
        for x in(84,188):
            d.line((x,118,x,44),fill=(90,66,60),width=3);d.line((x,44,x+(18 if x<100 else -18),36),fill=(90,66,60),width=3);xx=x+(18 if x<100 else -18);d.line((xx,36,xx+3*sn(t*3),78+3*sn(t*2)),fill=(170,150,120))
        if int(t2*4)%2==0 or t2>1.6:
            for q in range(0,14,2):
                a=lambda k:(136+44*math.cos(math.pi*k/14),82+24*sn(math.pi*k/14));d.line((*a(q),*a(q+1)),fill=(230,60,80),width=2);d.line((92+q*6.3,82,98+q*6.3,82),fill=(230,60,80),width=2)
        return im
    im=Image.new('RGB',(W,H),(40,27,30));d=ImageDraw.Draw(im);[d.line((0,y,W,y),fill=(26,17,21)) for y in range(12,130,14)]
    [d.rectangle((x,0,x+7,130),fill=(56,38,38)) for x in(0,88,176,262)]
    for x in(46,220):d.ellipse((x-17,30,x+17,64),fill=(84,64,54));d.ellipse((x-13,34,x+13,60),fill=(24,34,80));yy=50+3*sn(t*1.3);d.chord((x-13,34,x+13,60),20-3*sn(t*1.3),160+3*sn(t*1.3),fill=(14,20,50))
    d.rectangle((0,130,W,H),fill=(28,19,24));[d.line((0,y,W,y),fill=(18,12,17)) for y in range(140,H,22)]
    d.rectangle((66,104,206,110),fill=(98,66,50));d.rectangle((76,110,82,146),fill=(70,46,40));d.rectangle((190,110,196,146),fill=(70,46,40))
    for x in(88,130,172):d.ellipse((x-13,99,x+13,105),fill=(200,200,214));d.ellipse((x-7,96,x+7,102),fill=(170,110,60))
    sl=6*sn(t*1.4);d.rectangle((108+sl,92,115+sl,103),fill=(150,160,190));d.rectangle((150+sl*.6,94,156+sl*.6,103),fill=(150,160,190))
    for x,y in((214,114),(236,114),(225,94)):d.rectangle((x,y,x+20,y+19),fill=(110,76,50),outline=(50,32,28));d.line((x,y,x+20,y+19),fill=(70,46,36))
    for x in(10,34):d.ellipse((x,100,x+22,140),fill=(94,62,46),outline=(44,28,26));d.line((x+1,112,x+21,112),fill=(140,140,160));d.line((x+1,128,x+21,128),fill=(140,140,160))
    deckfloor(d);sw=14*sn(t*1.4);d.line((135,0,135+sw,56),fill=(20,14,16));lantern(im,135+sw,60,.9+.15*sn(t*11),78);return im
def s5(t):
    im=Image.new('RGB',(W,H),(24,17,24));d=ImageDraw.Draw(im);[d.line((x,0,x,150),fill=(15,10,16)) for x in range(6,W,22)]
    for r,(y,xs) in enumerate(((26,range(24,W-20,54)),(66,range(-4,W,54)),(108,range(24,W-20,54)))):
        for x in xs:
            d.rounded_rectangle((x,y,x+48,y+38),9,fill=(118,76,48),outline=(38,22,22));[d.line((x+a,y+2,x+a,y+36),fill=(84,52,38)) for a in(16,24,32)]
            for a in(8,38):d.rectangle((x+a,y,x+a+3,y+38),fill=(130,134,156))
            d.ellipse((x+21,y+16,x+27,y+22),fill=(30,18,18))
    d.rectangle((0,150,W,H),fill=(18,12,18));deckfloor(d)
    ov=Image.new('RGBA',im.size);q=ImageDraw.Draw(ov)
    for i in range(46):
        k=(ST[i,2]+t*(.16+ST[i,0]*.14))%1;x=ST[i,0]*W+10*sn(t*1.5+i);y=165-k*160;r=6+k*17
        q.ellipse((x-r,y-r*.7,x+r,y+r*.7),fill=(150,220,170,int(58*(1-k)*min(1,.3+t/2.5))))
    im=Image.alpha_composite(im.convert('RGBA'),ov).convert('RGB')
    if t>4.2:
        k=(t-4.2);b=.5+.5*sn(k*16);a=np.asarray(im).astype(float);a[:170]+=np.array((110,34,0))*b*min(1,k);im=Image.fromarray(np.clip(a,0,255).astype(np.uint8));d=ImageDraw.Draw(im)
        d.polygon([(135,38),(172,104),(98,104)],fill=(255,190,30),outline=(40,20,10));d.rectangle((132,58,138,82),fill=(40,20,10));d.rectangle((132,88,138,94),fill=(40,20,10))
    return im
def s6(t):
    fl=max(0,1-abs((t%3.3)-1.2)*9)+max(0,.7-abs((t%3.3)-1.45)*9)
    im=grad((10+int(90*fl),10+int(95*fl),24+int(120*fl)),(26,30,52));d=ImageDraw.Draw(im)
    for i in range(9):x=(i*41+t*9)%330-30;d.ellipse((x-34,-14+i%3*6,x+34,26+i%3*7),fill=(22+int(60*fl),23+int(60*fl),42+int(80*fl)))
    if fl>.25:
        p=[(196,20)];[p.append((196+(-1)**i*8-i*3,20+i*13)) for i in range(1,8)];d.line(p,fill=(235,235,255),width=2)
    sea(d,t,104,[(30,42,72),(22,32,60)],6,1.7);x=130+10*sn(t*.7);y=124+9*sn(t*1.8);a=.22*sn(t*1.8+1)
    R=lambda px,py:(x+px*math.cos(a)-py*sn(a),y+px*sn(a)+py*math.cos(a))
    for i,(px,h) in enumerate(((-34,17),(-25,15),(-16,18),(-8,10),(0,16),(8,18),(16,15),(24,17),(32,16),(39,14))):
        b=R(px,2);person(d,b[0],b[1],h*1.35,[(120,150,230),(200,130,190),(96,100,140),(240,190,120)][[2,2,0,3,1,2,2,2,2,2][i]])
    d.polygon([R(-50,-6),R(50,-6),R(40,12),R(-38,12)],fill=(112,72,48),outline=(40,24,24));d.line([R(-48,-1),R(47,-1)],fill=(150,104,70))
    d.line([R(-20,-4),R(-44,20)],fill=(150,110,80));d.line([R(20,-4),R(46,20)],fill=(150,110,80))
    sea(d,t,140,[(18,27,54),(13,20,44),(9,14,34),(7,10,26),(5,8,20)],6,1.7);deckfloor(d)
    for a,b,c in DR:
        px=(a*W*1.3-t*90)%(W*1.3);py=(b*H+t*(420+160*c))%H;d.line((px,py,px-3,py+9),fill=(86,100,142))
    return im
def s7(t):
    k=min(1,t/7.);im=grad((5,5,14),(16+int(8*(1-k)),18,44));d=ImageDraw.Draw(im);stars(d,t,110)
    s=1.35-.75*k;f=lambda c:tuple(int(v*(1-k*.6)+b*k*.6) for v,b in zip(c,(14,16,40)))
    sea(d,t,120,[(13,18,44)]);ship(d,135+8*sn(t*.4),128+1.5*sn(t*1.4),s,c=f((10,10,20)),sail=f((130,134,170)),a=.04*sn(t));sea(d,t,130,SEA[1:]+[(4,5,15)])
    fog(im,t,(96,112,126,140,154),int(18+34*k));d=ImageDraw.Draw(im)
    if t>3.4:
        for i,(x,y) in enumerate(((40,30),(210,22),(120,12),(238,74),(20,84))):
            if (t-3.4)>i*.3:d.text((x,y+4*sn(t*2+i)),'?',font=F(26),fill=(150,60,240) if i%2 else (60,110,255))
    deckfloor(d);return im
if __name__=='__main__':
    o=Image.new('RGB',(W*8,H//2+0))
    for i,im in enumerate((s1(3),s2(6),s3(4.5),s4(2),s4(6,4),s5(5.5),s6(1.2),s7(5))):o.paste(im.crop((0,0,W,240)),(i*W,0))
    o=o.crop((0,0,W*8,190));a=o.crop((0,0,W*4,190));b=o.crop((W*4,0,W*8,190));c=Image.new('RGB',(W*4,380));c.paste(a,(0,0));c.paste(b,(0,190));c.resize((W*8,760),0).save('s.png')
