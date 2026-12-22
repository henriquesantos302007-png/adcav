"""Personagens e cenários da minissérie, desenhados em vetores (cairo)."""
import cairo, math, random
W,H=1080,1920
INK=(.09,.08,.13)
def hx(h): return tuple(int(h[i:i+2],16)/255 for i in(0,2,4))
def fs(c,f,lw=7,st=INK):
    c.set_source_rgba(*f)if len(f)==4 else c.set_source_rgb(*f)
    if lw: c.fill_preserve(); c.set_source_rgb(*st); c.set_line_width(lw); c.set_line_join(1); c.set_line_cap(1); c.stroke()
    else: c.fill()
def rr(c,x,y,w,h,r):
    r=min(r,w/2,h/2); c.new_sub_path(); c.arc(x+w-r,y+r,r,-math.pi/2,0); c.arc(x+w-r,y+h-r,r,0,math.pi/2); c.arc(x+r,y+h-r,r,math.pi/2,math.pi); c.arc(x+r,y+r,r,math.pi,1.5*math.pi); c.close_path()
def el(c,x,y,a,b,rot=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(a,b); c.new_sub_path(); c.arc(0,0,1,0,7); c.restore()
def poly(c,p):
    c.move_to(*p[0]); [c.line_to(*q) for q in p[1:]]; c.close_path()
def limb(c,p,w,col):
    for lw,k in((w+13,INK),(w,col)):
        c.move_to(*p[0])
        if len(p)==3: a,b,d=p; c.curve_to(b[0],b[1],b[0],b[1],*d)
        else: c.line_to(*p[1])
        c.set_line_width(lw); c.set_line_cap(1); c.set_source_rgb(*k); c.stroke()
def glow(c,x,y,r,col,a):
    g=cairo.RadialGradient(x,y,0,x,y,r); g.add_color_stop_rgba(0,*col,a); g.add_color_stop_rgba(1,*col,0); c.set_source(g); c.rectangle(x-r,y-r,2*r,2*r); c.fill()
def grad(c,x,y,w,h,a,b):
    g=cairo.LinearGradient(0,y,0,y+h); g.add_color_stop_rgb(0,*a); g.add_color_stop_rgb(1,*b); c.set_source(g); c.rectangle(x,y,w,h); c.fill()
def texto(c,s,x,y,sz,col,f='PopB700',al='c',cont=0,a=1):
    c.select_font_face(f); c.set_font_size(sz); e=c.text_extents(s); x-= {'c':e.x_advance/2,'l':0,'r':e.x_advance}[al]
    if cont: c.move_to(x,y); c.text_path(s); c.set_source_rgba(.05,.04,.09,a); c.set_line_width(cont); c.set_line_join(1); c.stroke()
    c.move_to(x,y); c.set_source_rgba(*col,a); c.show_text(s); return e.x_advance

def livro(c,x,y,s=1,rot=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s)
    rr(c,-62,-82,124,164,8); fs(c,hx('b23a48')); rr(c,-62,-82,24,164,8); fs(c,hx('8c2a38'),5)
    rr(c,-22,-48,66,34,4); fs(c,hx('f2d9a0'),4); rr(c,-10,70,80-26,16,3); fs(c,hx('f7f0df'),4); c.restore()

PELE={'davi':hx('e0a47c'),'lia':hx('a9684a')}
def pessoa(c,q,x,y,s=1,mood='neutro',t=0,arm='baixo',olhar=0,vira=1,anda=0,fala=0,molhado=0,lag=0):
    """q: 'davi' ou 'lia'. (x,y) = pés."""
    pele=PELE[q]; c.save(); c.translate(x,y); c.scale(s*vira,s); o=olhar*vira
    c.set_source_rgba(0,0,0,.28); el(c,0,4,175,26); c.fill()
    resp=math.sin(t*2.1)*4; sw=math.sin(anda) if anda else 0
    if anda: c.translate(0,-abs(math.cos(anda))*22); c.rotate(.07)
    calca=hx('39405e') if q=='davi' else hx('2f2b3d')
    for k,dx in((1,-46),(-1,46)):
        f=(dx+sw*k*95,-14-max(0,sw*k)*34); limb(c,((dx,-190),(dx+sw*k*50,-100),f),58,calca)
        el(c,f[0]+14,f[1],50,24); fs(c,hx('efe6d8') if q=='davi' else hx('6b2e3a'))
    b=resp; roupa=hx('d79a3a') if q=='davi' else hx('7d2f45')
    mao={'baixo':((-150,-215),(150,-215)),'segura':((-48,-268+b),(48,-268+b)),'levanta':((-150,-215),(135,-800)),
         'peito':((-150,-215),(38,-300+b)),'corre':((-150-sw*70,-300),(150-sw*70,-300)),'escreve':((-70,-262),(60+math.sin(t*9)*9,-262+math.cos(t*13)*5))}[arm]
    if arm=='levanta': mao=(mao[0],(150,-770+math.sin(t*5)*8))
    ombro=((-112,-405+b),(112,-405+b)); cot=((-175,-300),(175,-300) if arm!='levanta' else (225,-560))
    def braco(i):
        limb(c,(ombro[i],cot[i],mao[i]),56,roupa); el(c,*mao[i],31,31); fs(c,pele)
    if arm=='levanta': braco(1)
    if q=='lia': # cabelo atrás
        rr(c,-222,-790+b,444,400,150); fs(c,hx('241a2b'))
    c.move_to(-118,-440+b); c.curve_to(-160,-330,-150,-230,-140,-165); c.line_to(140,-165); c.curve_to(150,-230,160,-330,118,-440+b); c.close_path(); fs(c,roupa)
    if q=='davi':
        rr(c,-72,-262,144,70,24); fs(c,hx('c4862b'),5)
        el(c,0,-432+b,122,42); fs(c,hx('b87a24'))
        for d in(-28,28): c.move_to(d,-405+b); c.line_to(d*1.1,-340+b); c.set_source_rgb(*hx('f3e6cc')); c.set_line_width(7); c.stroke()
    else:
        poly(c,[(-34,-440+b),(34,-440+b),(0,-352+b)]); fs(c,hx('f0dfc6'),5)
        for yy in(-310,-255,-200): el(c,0,yy,8,8); fs(c,hx('f0c869'),3)
        rr(c,-108,-452+b,216,54,26); fs(c,hx('e2b04a')); rr(c,48,-430+b,52,130,16); fs(c,hx('e2b04a'))
    if arm!='levanta': 
        braco(0)
        if arm in('segura',): livro(c,0,-300+b,.95)
        if arm=='corre': livro(c,mao[1][0]+6,mao[1][1]-20,.8,.3)
        braco(1)
        if arm=='escreve':
            c.move_to(mao[1][0]-6,mao[1][1]+20); c.line_to(mao[1][0]+34,mao[1][1]-66); c.set_line_width(12); c.set_source_rgb(*hx('f0c869')); c.stroke()
    else: braco(0); livro(c,mao[1][0]+4,mao[1][1]-78,1.15,math.sin(t*5)*.05); el(c,*mao[1],31,31); fs(c,pele)
    # cabeça
    c.translate(0,-590+b*1.4); c.rotate({'triste':.045,'baixo':.07}.get(mood,0)+math.sin(t*1.3)*.012)
    for d in(-1,1): el(c,d*196,18,34,42); fs(c,pele)
    c.move_to(-196,-10); c.curve_to(-200,-230,200,-230,196,-10); c.curve_to(196,130,110,182,0,182); c.curve_to(-110,182,-196,130,-196,-10); c.close_path(); fs(c,pele)
    for d in(-1,1): glow(c,d*122,82,52,(.93,.35,.32),.42 if mood in('feliz','sorri') else .24)
    pisca=(t+lag)%3.4<.13 and mood!='choque'
    ex,ey={'choque':(50,60),'triste':(45,47),'baixo':(45,40)}.get(mood,(46,53))
    for d in(-1,1):
        cx=d*84; cy=12
        if pisca or mood=='feliz':
            c.move_to(cx-40,cy+(8 if mood=='feliz' else 0)); c.curve_to(cx-20,cy-(34 if mood=='feliz' else -16),cx+20,cy-(34 if mood=='feliz' else -16),cx+40,cy+(8 if mood=='feliz' else 0)); c.set_source_rgb(*INK); c.set_line_width(9); c.set_line_cap(1); c.stroke()
        else:
            el(c,cx,cy,ex,ey); fs(c,(1,.99,.96),6)
            c.save(); el(c,cx,cy,ex-3,ey-3); c.clip()
            dy=16 if mood in('baixo','triste') else 0; r=21 if mood=='choque' else 31
            el(c,cx+o*17,cy+dy,r,r*1.12); fs(c,hx('4a2c1d') if q=='davi' else hx('2d5a4d'),0); el(c,cx+o*17,cy+dy,r*.55,r*.62); fs(c,INK,0)
            el(c,cx+o*17-9,cy+dy-11,9,10); fs(c,(1,1,1),0); el(c,cx+o*17+10,cy+dy+10,5,5); fs(c,(1,1,1),0)
            if mood in('triste','baixo'):
                c.rectangle(cx-60,cy-70,120,44 if mood=='triste' else 58); fs(c,tuple(v*.9 for v in pele),0)
                yy=cy-26 if mood=='triste' else cy-12; c.move_to(cx-60,yy); c.line_to(cx+60,yy); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
            c.restore()
        by=-62-(24 if mood=='choque' else 0); k={'triste':20,'baixo':17,'choque':8}.get(mood,2)
        c.move_to(cx-d*38,by-k); c.curve_to(cx-d*14,by-k*.8-9,cx+d*14,by-4,cx+d*40,by+k*.7); c.set_source_rgb(*INK); c.set_line_width(12); c.set_line_cap(1); c.stroke()
        if q=='lia': el(c,cx,cy,66,66); c.set_source_rgb(*hx('e2b04a')); c.set_line_width(8); c.stroke()
    if q=='lia': c.move_to(-19,4); c.curve_to(-8,-6,8,-6,19,4); c.set_source_rgb(*hx('e2b04a')); c.set_line_width(8); c.stroke()
    c.move_to(-9,62); c.curve_to(-4,72,6,72,10,62); c.set_source_rgba(*INK,.7); c.set_line_width(6); c.stroke()
    m=abs(math.sin(t*11))*fala
    if mood=='choque': el(c,0,118,19,24); fs(c,hx('7c2030'),6)
    elif mood=='grito': el(c,0,118,50,44+math.sin(t*30)*4); fs(c,hx('7c2030'),7); el(c,0,142,28,14); fs(c,hx('e0707a'),0)
    elif fala and m>.25: el(c,0,114,22,8+16*m); fs(c,hx('7c2030'),6)
    else:
        k={'triste':-17,'baixo':-12,'sorri':20,'feliz':32}.get(mood,3); ww=48 if mood=='feliz' else 34
        c.move_to(-ww,112-k*.4); c.curve_to(-ww*.4,112+k,ww*.4,112+k,ww,112-k*.4); c.set_source_rgb(*INK); c.set_line_width(9); c.stroke()
    if mood=='triste': # lágrima
        u=(t*.45)%1; el(c,-92,64+u*80,9,14); c.set_source_rgba(.65,.85,1,.9*(1-u)); c.fill()
    if q=='davi':
        cab=hx('3a2320'); random.seed(4)
        for a,b2,r in((-172,-92,52),(-140,-150,62),(-78,-186,68),(0,-198,72),(78,-184,68),(140,-146,62),(172,-88,50)): el(c,a,b2,r,r*.9); fs(c,cab)
        c.move_to(-182,-70); c.curve_to(-150,-210,150,-210,182,-70); c.curve_to(120,-120,-120,-120,-182,-70); fs(c,cab,0)
        for a,b2,r in((-108,-104,46),(-38,-112,48),(36,-114,46),(106,-104,44)): el(c,a,b2,r,r*.72); fs(c,cab,5)
        el(c,0,-158,140,52); fs(c,cab,0)
        for a in(-90,-20,60): c.move_to(a,-170); c.curve_to(a+10,-200,a+45,-196,a+46,-166); c.set_source_rgb(*hx('5d3a30')); c.set_line_width(8); c.stroke()
    else:
        cab=hx('241a2b'); c.move_to(-214,40); c.curve_to(-250,-270,250,-270,214,40); c.curve_to(204,-20,190,-60,172,-84); c.curve_to(60,-52,-60,-52,-172,-84); c.curve_to(-190,-60,-204,-20,-214,40); c.close_path(); fs(c,cab)
        c.move_to(-110,-172); c.curve_to(-50,-205,40,-206,96,-178); c.set_source_rgb(*hx('54405f')); c.set_line_width(12); c.stroke()
        rr(c,112,-120,58,20,10); fs(c,hx('e2b04a'),5)
    if molhado:
        for i in range(4):
            u=(t*.9+i*.27)%1; el(c,(-150,-40,70,165)[i],-60+u*230,6,11); c.set_source_rgba(.75,.9,1,.8*(1-u)); c.fill()
    c.restore()

# ---------- cenários ----------
def estante(c,x,y,w,h,seed,esc=1):
    r=random.Random(seed); rr(c,x,y,w,h,8); fs(c,tuple(v*esc for v in hx('4d2f2b')))
    cores=['8f3b46','c98a35','35595c','5a466f','7c6a52','2f4568','a75a3a','47684a']; n=int(h//235)
    for i in range(n):
        yy=y+18+i*(h-20)/n; hh=(h-20)/n-22; rr(c,x+18,yy,w-36,hh,4); fs(c,tuple(v*esc for v in hx('2a1920')),5); xx=x+26
        while xx<x+w-62:
            bw=r.randint(24,46); bh=hh*r.uniform(.68,.93)
            if r.random()<.1: xx+=r.randint(20,50); continue
            co=tuple(v*esc for v in hx(r.choice(cores))); c.rectangle(xx,yy+hh-bh,bw,bh); fs(c,co,4)
            c.rectangle(xx+6,yy+hh-bh+18,bw-12,8); fs(c,tuple(min(1,v*1.5) for v in co),0); xx+=bw+1
def janela(c,x,y,w,h,ceu=('1b2347','3b3f70')):
    rr(c,x-20,y-20,w+40,h+40,12); fs(c,hx('6a4438')); grad(c,x,y,w,h,hx(ceu[0]),hx(ceu[1]))
    r=random.Random(2)
    for i in range(7): bw=w/6; bh=r.uniform(.15,.42)*h; c.rectangle(x+i*bw-20,y+h-bh,bw,bh); c.save(); c.restore(); fs(c,(.09,.1,.22),0)
    for i in range(16): c.rectangle(x+r.random()*(w-20)+4,y+h-r.random()*.2*h-14,9,12); fs(c,(1,.8,.42),0)
    c.set_source_rgb(*hx('6a4438')); c.set_line_width(16); c.move_to(x+w/2,y); c.line_to(x+w/2,y+h); c.move_to(x,y+h*.45); c.line_to(x+w,y+h*.45); c.stroke()
    c.rectangle(x,y,w,h); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
def biblioteca(c):
    grad(c,-300,-300,1700,1700,hx('2b2340'),hx('4a3348')); grad(c,-300,1390,1700,900,hx('5e3b35'),hx('2e1d28'))
    for i in range(9): c.move_to(540+(i-4)*150,1390); c.line_to(540+(i-4)*420,2200); c.set_source_rgba(0,0,0,.25); c.set_line_width(5); c.stroke()
    janela(c,370,330,340,620); estante(c,-150,210,470,1210,1); estante(c,765,210,470,1210,7)
    c.rectangle(-300,1385,1700,14); fs(c,hx('24151d'),0)
    for x in(545,): c.move_to(x,-300); c.line_to(x,130); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke(); poly(c,[(x-90,215),(x-45,130),(x+45,130),(x+90,215)]); fs(c,hx('2f6b5b')); glow(c,x,230,520,(1,.75,.38),.2)
def corredor(c): # atrás da estante
    grad(c,-300,-300,1700,1700,hx('241d38'),hx('3d2c44')); grad(c,-300,1390,1700,900,hx('4f322f'),hx('241720'))
    janela(c,520,330,420,600); glow(c,740,600,800,(.45,.5,1),.2); glow(c,760,1000,600,(1,.7,.35),.28)
    rr(c,560,1130,620,40,10); fs(c,hx('8a573d')); 
    for x in(600,1100): c.rectangle(x,1170,34,260); fs(c,hx('6a4030'))
    poly(c,[(960,1010),(990,940),(1050,940),(1080,1010)]); fs(c,hx('2f6b5b')); c.rectangle(1012,1010,14,120); fs(c,hx('c9a45a'),4)
def frente_estante(c): estante(c,-330,60,640,1900,3,.62)
def quarto(c):
    grad(c,-300,-300,1700,1700,hx('1c2142'),hx('343058')); grad(c,-300,1390,1700,900,hx('3a2d48'),hx('1d182c'))
    janela(c,90,360,360,520,('10183a','2c3a72')); el(c,360,480,46,46); fs(c,(1,.96,.8),0); glow(c,360,480,230,(1,.95,.75),.35)
    for i,(x,y,r) in enumerate(((640,420,-.05),(800,390,.06),(700,600,.04),(880,590,-.07))):
        c.save(); c.translate(x,y); c.rotate(r); rr(c,-62,-75,124,150,4); fs(c,hx('efe4c8'),5)
        for k in range(5): c.move_to(-42,-42+k*22); c.line_to(42-(k*13)%37,-42+k*22); c.set_source_rgba(.3,.25,.35,.6); c.set_line_width(5); c.stroke()
        c.restore()
    rr(c,-200,1180,560,250,40); fs(c,hx('4b5a92')); rr(c,-200,1140,250,110,40); fs(c,hx('d8d4e6'))
    c.rectangle(890,1100,330,30); fs(c,hx('7a4c3a')); c.rectangle(930,1130,28,280); fs(c,hx('5f3a2e')); poly(c,[(930,960),(965,890),(1035,890),(1070,960)]); fs(c,hx('c98a35')); c.rectangle(993,960,14,140); fs(c,hx('c9a45a'),4); glow(c,1000,1000,560,(1,.72,.35),.42)
def sala(c,frase='quem falta hoje?'):
    grad(c,-300,-300,1700,1650,hx('cfc6b0'),hx('b9ab93')); grad(c,-300,1330,1700,900,hx('a07a5a'),hx('6b4b3d'))
    rr(c,60,330,760,430,12); fs(c,hx('7a5038')); rr(c,85,355,710,380,6); fs(c,hx('2f5148'),5); texto(c,frase,440,565,58,(.85,.92,.86),'Special Elite')
    grad(c,880,330,300,560,hx('b5cfe0'),hx('e4ecec')); c.rectangle(880,330,300,560); c.set_source_rgb(*INK); c.set_line_width(12); c.stroke(); c.move_to(1020,330); c.line_to(1020,890); c.stroke()
    def cart(x,y,s,vazio):
        c.save(); c.translate(x,y); c.scale(s,s)
        rr(c,-85,-330,170,150,18); fs(c,hx('c98a35') if vazio else hx('4f6a86')); 
        for d in(-70,70): limb(c,((d,-190),(d,0)),14,hx('5c5a66'))
        rr(c,-150,-215,300,34,10); fs(c,hx('d8b07c')); 
        for d in(-130,130): limb(c,((d,-180),(d,20)),14,hx('5c5a66'))
        c.restore()
    for x in(150,930): cart(x,1210,.75,0)
    glow(c,700,1230,430,(1,.95,.7),.55); cart(700,1420,1.35,1)
def rua(c,ceu=('1a2146','4a4270'),luz=1):
    grad(c,-300,-300,2600,1650,hx(ceu[0]),hx(ceu[1])); r=random.Random(5); x=-300
    while x<2300:
        w=r.randint(150,260); h=r.randint(450,1000); c.rectangle(x,1300-h,w,h); v=r.uniform(.75,1.1); fs(c,(.13*v,.14*v,.27*v),5)
        for a in range(int(w//50)-1):
            for b in range(int(h//80)-1):
                if r.random()<.38: c.rectangle(x+28+a*50,1300-h+34+b*80,24,36); fs(c,(1,.78,.4) if r.random()<.6 else (.55,.65,.9),0)
        x+=w-4
    c.rectangle(-300,1290,2600,60); fs(c,hx('4c4a66'),5); grad(c,-300,1350,2600,900,hx('2c2d49'),hx('1a1a30'))
    for x in range(-200,2300,620):
        limb(c,((x,1310),(x,560)),18,hx('2b2a3c')); rr(c,x-42,470,84,110,14); fs(c,(1,.86,.5)); glow(c,x,530,420,(1,.75,.35),.55*luz)
        c.save(); c.translate(x,1500); c.scale(1,.35); glow(c,0,0,330,(1,.75,.35),.35*luz); c.restore()
def rodoviaria(c,ceu=('1a2146','4a4270')):
    rua(c,ceu,.8); rr(c,-320,250,1750,120,10); fs(c,hx('6b3a44')); texto(c,'RODOVIÁRIA',540,332,66,(1,.9,.7),'PopB800')
    for x in(40,1050): c.rectangle(x-18,370,36,1000); fs(c,hx('4c3a4c'))
def bus(c,x,y,s,t,lia=None):
    c.save(); c.translate(x,y+math.sin(t*26)*2); c.scale(s,s)
    rr(c,0,-640,1500,590,60); fs(c,hx('e8dcc4'),9); c.rectangle(4,-250,1492,70); fs(c,hx('b23a48'),6)
    for i in range(4):
        rr(c,50+i*350,-560,310,260,24); fs(c,hx('f3c469') if i==0 else hx('2c3154'))
        if i==0 and lia:
            c.save(); rr(c,53,-557,304,254,22); c.clip(); pessoa(c,'lia',205,-112,.55,lia,t); c.restore(); rr(c,50,-560,310,260,24); c.set_source_rgb(*INK); c.set_line_width(9); c.stroke()
    for wx in(260,1200):
        el(c,wx,-45,95,95); fs(c,hx('23222e'),9); el(c,wx,-45,42,42); fs(c,hx('9b9aa8'))
    c.restore()
def chuva(c,t,dens=130,a=.4):
    r=random.Random(9); c.set_source_rgba(.75,.85,1,a); c.set_line_width(3.2); c.set_line_cap(1)
    for i in range(dens):
        x=r.random()*1300-60; v=r.uniform(1700,2500); L=r.uniform(38,80); y=(r.random()*2100+t*v)%2100-100; xx=x-y*.12+120; c.move_to(xx,y); c.line_to(xx-L*.12,y+L)
    c.stroke()
