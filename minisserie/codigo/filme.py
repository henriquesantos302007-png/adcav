"""Monta cada parte: python filme.py <parte> [--quadros]"""
import sys, os, json, math, subprocess, numpy as np, soundfile as sf, cairo
from multiprocessing import Pool
from desenho import *
from historia import PARTES, NOTAS
S=os.environ['TRABALHO']; FPS=30; SR=48000; ARROBA='@citando._frases_'
T=json.load(open(S+'/build/tempos.json')); V=sys.argv[1]; D=PARTES[int(V) if V.isdigit() else V]; P=int(V[0])  # V='3b' = parte 3 alternativa
FUNDOS={}
def fundo(c,f,*a):
    k=(f.__name__,)+a
    if k not in FUNDOS:
        s=cairo.ImageSurface(cairo.FORMAT_RGB24,1720,2560); q=cairo.Context(s); q.scale(1.25,1.25); q.translate(148,64); f(q,*a); FUNDOS[k]=s
    c.save(); c.translate(-148,-64); c.scale(.8,.8); c.set_source_surface(FUNDOS[k],0,0); c.get_source().set_filter(cairo.FILTER_BILINEAR); c.paint(); c.restore()
sm=lambda u:(lambda v:v*v*(3-2*v))(max(0,min(1,u)))
def pop(u): u=max(0,min(1,u)); return 1+2.2*(u-1)**3+1.2*(u-1)**2 if u<1 else 1
def cam(c,z,cx=540,cy=960): c.translate(540,960); c.scale(z,z); c.translate(-cx,-cy)
def tinta(c,col,a): c.identity_matrix(); c.set_source_rgba(*col,a); c.paint()
NOITE=(.10,.10,.34)
def chuva_janela(c,t):
    c.save(); c.rectangle(370,330,340,620); c.clip(); chuva(c,t,110,.35); c.restore()
def papel(c,t,i,ws):
    novo,velho=NOTAS[i]; grad(c,-300,-300,1700,2600,hx('5a382f'),hx('2f1c22'))
    for k in range(9): c.move_to(-50,k*240+20); c.curve_to(300,k*240-20,700,k*240+60,1200,k*240); c.set_source_rgba(0,0,0,.2); c.set_line_width(6); c.stroke()
    glow(c,540,760,1050,(1,.72,.38),.5); cam(c,1+.012*t,540,860); c.translate(540,860); c.rotate(-.025)
    c.set_source_rgba(0,0,0,.35); rr(c,-425,-505,880,1060,14); c.fill(); rr(c,-440,-520,880,1060,12); fs(c,hx('f4ead0'),7)
    for k in range(9): c.move_to(-390,-330+k*96); c.line_to(390,-330+k*96); c.set_source_rgba(.35,.45,.65,.22); c.set_line_width(3); c.stroke()
    c.move_to(-440,-20); c.line_to(440,-20); c.set_source_rgba(.3,.2,.1,.12); c.set_line_width(5); c.stroke()
    def bloco(s,y,sz,col,vis):
        c.select_font_face('Special Elite'); c.set_font_size(sz); L=[[]]
        for w in s.split():
            if c.text_extents(' '.join(L[-1]+[w])).x_advance>740: L.append([])
            L[-1].append(w)
        n=0
        for l in L:
            c.set_font_size(sz); x=-c.text_extents(' '.join(l)).x_advance/2
            for w in l:
                a=sm((t-vis[n])/.18) if vis else 1
                x+=texto(c,w+' ',x,y,sz,col,'Special Elite','l',a=a); n+=1
            y+=sz*1.42
        return y
    vis=[max(0,w[1]-.05) for w in ws]
    if velho: bloco(velho,-270,60,(.45,.42,.45),None); bloco(novo,130,92,hx('9c2743'),vis)
    else:
        n=len(novo); sz=88 if n<50 else 80; bloco(novo,-250 if n<50 else -290,sz,hx('9c2743') if i in(2,3,5) else hx('2b2438'),vis)
def escolha(c,t,plano,tt):
    BASE[P](c,tt); 
    c.identity_matrix(); c.scale(ESC,ESC); c.set_source_rgba(.06,.05,.14,.74); c.paint()
    k=plano.split(':')[1]; f=k=='intro'; u=t if f else 9
    c.save(); c.translate(540,420); s=pop(u/.4); c.scale(s,s); rr(c,-390,-52,780,100,50); fs(c,hx('f4ead0'),0)
    texto(c,'VOCÊS ESCOLHEM · PARTE '+('FINAL' if P==3 else str(P+1)),0,14,40,hx('2b2438'),'PopB800'); c.restore()
    for j,(L,y,col) in enumerate((('A',650,'d08a24'),('B',950,'8e2c4c'))):
        s=pop((u-.35-.25*j)/.4) if u>.35+.25*j else 0
        if s<=0: continue
        on=k==L; off=k in'AB' and not on
        if on: s*=1.05+.012*math.sin(t*8)
        a,b=D[L]; c.save(); c.translate(540,y); c.scale(s,s); c.push_group(); rr(c,-440,-120,880,240,46); fs(c,hx(col),10,(1,.97,.9))
        el(c,-320,0,78,78); fs(c,(1,.97,.9),0); texto(c,L,-320,38,108,hx(col),'PopB800'); texto(c,a,-210,-6,56,(1,1,1),'PopB800','l'); texto(c,b,-210,58,37,(1,.95,.88),'PopB600','l')
        c.pop_group_to_source(); c.paint_with_alpha(.42 if off else 1); c.restore()
    if k=='fim':
        s=1+.04*math.sin(t*7); c.save(); c.translate(540,1225); c.scale(s,s); texto(c,'Comenta A ou B',0,0,68,hx('ffd166'),'PopB800',cont=16); c.restore()
def cartao(c,s,t):
    f=1.7 if P==4 else 3.2
    if .1<t<f:
        a=pop((t-.1)/.35)*(1-sm((t-f+.3)/.3)); c.save(); c.translate(540,330); c.scale(max(.01,a),max(.01,a)); rr(c,-300,-46,600,92,46); fs(c,hx('f4ead0'),6); texto(c,s,0,15,40,hx('2b2438'),'PopB800'); c.restore()

# ---- planos: f(c,t,d) t=tempo na cena, d=duração
def bib(c,t,z,mood,arm='baixo',cx=540,cy=960,x=540,fala=0,olhar=0,s=1.28,q='davi',tremor=0):
    cam(c,z,cx+math.sin(t*55)*tremor,cy); fundo(c,biblioteca); chuva_janela(c,t); pessoa(c,q,x,1560,s,mood,t,arm,olhar,fala=fala)
    glow(c,545,300,800,(1,.7,.35),.07)
def bib_theo(c,t,d): bib(c,t,1.02+.02*t,'neutro' if t<1.6 else 'baixo','escreve')
def bib_livro(c,t,d): bib(c,t,1.12+.03*t,'baixo','segura',cy=1000+25*t)
def bib_volta(c,t,d): bib(c,t,1.02+.02*t,'baixo' if t<d*.72 else 'choque','segura',x=540-420*(1-sm(t/1.1)))
def bib_choque(c,t,d): bib(c,t,1.25+.22*sm(t/.35)+.02*t,'choque','segura',cy=880,tremor=5*max(0,1-t/.6))
def bib_close(c,t,d):
    b=max(0,math.sin(t*7.5))**6; bib(c,t,1.42+.035*b+.02*t,'choque' if t<1.6 else 'sorri','segura',cy=880)
def bib_entende(c,t,d): bib(c,t,1.15+.045*t,'baixo' if t<1.5 else 'sorri','segura',cy=900)
def esc(c,t,z,cx,cy,lia=None,mood='neutro',x=640):
    cam(c,z,cx,cy); fundo(c,corredor); c.save(); c.rectangle(520,330,420,600); c.clip(); chuva(c,t,120,.35); c.restore()
    if lia: lia()
    pessoa(c,'davi',x,1640,1.2,mood,t,'baixo',1); fundo2(c)
def fundo2(c): frente_estante(c)
def esconde(c,t,d): esc(c,t,1.02+.02*t,540,960,None,'neutro',x=640-270*sm((t-d*.42)/1.2))
def esconde_tempo(c,t,d):
    esc(c,t,1.12,500,960,None,'baixo',x=370); tinta(c,NOITE,.15+.1*t); c.scale(ESC,ESC)
    c.save(); c.translate(760,560); el(c,0,0,135,135); fs(c,hx('f4ead0'),10)
    for r,l,w in((t*5.2,95,9),(t*.6-1,62,14)): c.move_to(0,0); c.line_to(math.sin(r)*l,-math.cos(r)*l); c.set_source_rgb(*INK); c.set_line_width(w); c.set_line_cap(1); c.stroke()
    c.restore()
def lia_entra(c,t,d):
    u=sm(t/2.3); f=lambda:pessoa(c,'lia',1300-460*u,1600,1.08,'neutro',t,'baixo',-1,anda=t*9 if u<1 else 0,vira=-1,lag=1)
    esc(c,t,1.02+.012*t,540,960,f,'choque' if t>.8 else 'baixo',x=330)
def lia_triste(c,t,d): cam(c,1.3+.05*t,560,900); fundo(c,corredor); pessoa(c,'lia',560,1560,1.25,'triste',t,'segura',-.4)
def lia_escreve(c,t,d):
    if t<d*.62: cam(c,1.12+.03*t,560,980); fundo(c,corredor); pessoa(c,'lia',560,1560,1.25,'triste' if t<1.6 else 'baixo',t,'escreve',.3)
    else: v=t-d*.62; cam(c,1.05); fundo(c,biblioteca); chuva_janela(c,t); pessoa(c,'davi',60+480*sm(v/1.1),1560,1.25,'choque',t,'corre',1,anda=v*14)
def p_quarto(c,t,d): cam(c,1.02+.03*t,540,960); fundo(c,quarto); pessoa(c,'davi',560+130*math.sin(t*1.5),1580,1.22,'triste' if t>d*.6 else 'neutro',t,'peito',math.cos(t*1.5),fala=1,anda=t*7,vira=1 if math.cos(t*1.5)>0 else -1)
def p_sala(c,t,d):
    cam(c,1.0+.05*t,600,1020); fundo(c,sala); pessoa(c,'davi',250,1660,1.1,'neutro' if t<1.7 else 'triste',t,'baixo',1)
    if t>d*.62: tinta(c,NOITE,.42*sm((t-d*.62)/.5))
def cartas(c,t,d):
    if t<d*.45: bib(c,t,1.1+.03*t,'sorri','escreve')
    else: cam(c,1.12+.03*t,560,980); fundo(c,corredor); pessoa(c,'lia',560,1560,1.25,'sorri',t,'escreve',.3)
    c.identity_matrix()
    for i in range(4):
        u=(t-.3-i*.75)/1.3
        if 0<u<1:
            v=-1 if t>=d*.45 else 1; c.save(); c.translate(540+v*(-760+1520*u),520+(i%2)*110-150*math.sin(math.pi*u)); c.rotate(v*(.25-.4*u)); rr(c,-125,-82,250,164,10); fs(c,hx('f4ead0')); c.move_to(-125,-78); c.line_to(0,18); c.line_to(125,-78); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke(); c.restore()
def sala_dois(c,t,d):
    cam(c,1.0+.03*t,540,1020); fundo(c,sala,'prova na sexta'); pessoa(c,'davi',290,1660,1.1,'neutro' if t<2 else 'baixo',t,'baixo',1 if t>1 else 0); pessoa(c,'lia',790,1660,1.05,'feliz' if t<2.2 else 'sorri',t,'baixo',.6,lag=1.2)
def corre(c,t,d):
    c.save(); cam(c,1.06); c.translate(-((t*620)%620)-100,0); fundo_largo(c); c.restore(); c.save(); cam(c,1.06); pessoa(c,'davi',520,1600,1.2,'choque',t,'corre',1,anda=t*13,molhado=1); c.restore(); chuva(c,t,190,.5)
def fundo_largo(c):
    if 'rua' not in FUNDOS:
        s=cairo.ImageSurface(cairo.FORMAT_RGB24,2300,2300); q=cairo.Context(s); q.translate(250,150); rua(q); FUNDOS['rua']=s
    c.set_source_surface(FUNDOS['rua'],-250,-150); c.paint()
def onibus(c,t,d):
    c.save(); cam(c,1.04+.025*t,560,1000); fundo(c,rodoviaria); bus(c,330,1480,1.0,t,'triste')
    pessoa(c,'davi',-260+430*sm((t-1.2)/1.6),1690,1.05,'choque',t,'corre',1,anda=t*13 if t<2.8 else 0,molhado=1); c.restore(); chuva(c,t,170,.45)
def grito(c,t,d):
    u=t>d*.62; c.save(); cam(c,1.2+(.3*sm((t-d*.62)/.2) if u else .03*t),540,960+(6*math.sin(t*70) if u else 0)); fundo(c,rodoviaria); pessoa(c,'davi',540,1660,1.2,'grito' if u else 'triste',t,'segura',.7,molhado=1); c.restore(); chuva(c,t,170,.45)
    if u:
        s=pop((t-d*.62)/.25); c.save(); c.translate(540,430); c.rotate(-.06); c.scale(s,s); texto(c,'LIAAA!',0,0,210,hx('ffd166'),'PopB800',cont=40); c.restore()
def levanta(c,t,d):
    if t<1.35: c.save(); cam(c,1.7,560,1160); fundo(c,rodoviaria); bus(c,330,1480,1.0,t,'triste' if t<.7 else 'choque'); c.restore()
    else: c.save(); cam(c,1.0+.03*t,540,960); fundo(c,rodoviaria); pessoa(c,'davi',540,1680,1.15,'triste' if t<2.8 else 'sorri',t,'levanta' if t>2.7 else 'segura',.7,molhado=1); c.restore()
    chuva(c,t,170,.45)
def lia_janela(c,t,d): c.save(); cam(c,2.0+.1*t,535,1140); fundo(c,rodoviaria); bus(c,330,1480,1.0,t,'choque' if t<1.3 else 'sorri'); c.restore(); chuva(c,t,120,.35)
def dois(c,t,z,md,ml,fd=0,fl=0,cx=540,cy=960):
    c.save(); cam(c,z,cx,cy); fundo(c,rodoviaria); pessoa(c,'davi',290,1640,1.08,md,t,'segura',1,fala=fd,molhado=1); pessoa(c,'lia',790,1640,1.03,ml,t,'baixo',-1,vira=-1,fala=fl,molhado=1,lag=1.2); c.restore(); chuva(c,t,130,.35)
def juntos_chuva(c,t,d): dois(c,t,1.0+.03*t,'choque' if t<1.5 else 'baixo','neutro' if t<2.2 else 'triste',fl=t>2.2 and t<d-.4)
def theo_responde(c,t,d): dois(c,t,1.35+.02*t,'triste','baixo' if t<2.6 else 'sorri',fd=t>1 and t<d-.4,cx=430,cy=1010)
def sol(c): biblioteca(c)
def por_do_sol(c,t,d):
    if t<1.9: c.save(); cam(c,1.0); fundo(c,rodoviaria,('d9694f','f3b567')); bus(c,250+t*t*330,1480,1.0,t,'feliz'); pessoa(c,'davi',230,1690,1.0,'sorri',t,'levanta',1); c.restore(); tinta(c,(1,.5,.2),.14); c.scale(ESC,ESC)
    else:
        v=t-1.9; c.save(); bib(c,t,1.05+.02*v,'sorri','segura'); c.restore()
        for i in range(4):
            u=sm((v-.25-i*.42)/.5)
            if u>0:
                x=(210,870,250,840)[i]; y=(560,640,860,930)[i]; c.save(); c.translate(x,y-700*(1-u)); c.rotate((-.12,.1,.08,-.09)[i]+math.sin(t*2+i)*.03); rr(c,-125,-82,250,164,10); fs(c,hx('f4ead0')); c.move_to(-125,-78); c.line_to(0,18); c.line_to(125,-78); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
                texto(c,'Lia' if i%2==0 else 'Davi',0,62,42,hx('9c2743'),'Special Elite'); c.restore()
def fim(c,t,d):
    por_do_sol(c,6,9); c.set_source_rgba(.06,.05,.14,.72); c.paint(); s=pop(t/.4); c.save(); c.translate(540,760); c.scale(s,s)
    texto(c,'frases que tu sentes,',0,0,66,(1,.97,.9),'Special Elite'); texto(c,'mas não dizes.',0,90,66,(1,.97,.9),'Special Elite'); texto(c,ARROBA,0,240,58,hx('ffd166'),'PopB800'); c.restore()
esconde_=esconde
PL=dict(cartas=cartas,sala_dois=sala_dois,bib_theo=bib_theo,bib_livro=bib_livro,bib_volta=bib_volta,bib_choque=bib_choque,bib_close=bib_close,bib_entende=bib_entende,esconde=esconde,esconde_tempo=esconde_tempo,lia_entra=lia_entra,lia_triste=lia_triste,lia_escreve=lia_escreve,quarto=p_quarto,sala=p_sala,corre=corre,onibus=onibus,grito=grito,levanta=levanta,lia_janela=lia_janela,juntos_chuva=juntos_chuva,theo_responde=theo_responde,por_do_sol=por_do_sol,fim=fim)
BASE={1:lambda c,t:bib_close(c,2+t*.15,4),2:lambda c,t:bib_entende(c,2+t*.1,4),3:lambda c,t:onibus(c,3+t*.1,4)}

# ---- linha do tempo
CENAS=[]; tt=.15
for cid,plano,txt in D['cenas']:
    folga=.95 if plano.startswith('nota') else (1.4 if plane=='fim' else .9) if (plane:=plano) in('fim','escolha:fim') else .3
    dur=T[cid]['dur']+folga; CENAS.append((cid,plano,tt,dur)); tt+=dur
TOTAL=tt+.2; NF=int(TOTAL*FPS); ESC=1
def legenda(c,cid,t):
    ws=T[cid]['palavras']; G=[[]]
    for w in ws:
        g=G[-1]
        if g and (len(' '.join(q[0] for q in g))+len(w[0])>21 or g[-1][0][-1] in '.,:?!”'and len(g)>1): G.append([]); g=G[-1]
        g.append(w)
    k=0
    for i,g in enumerate(G):
        if t>=g[0][1]-.06: k=i
    g=G[k]; a=pop((t-g[0][1]+.08)/.16) if k else 1; s=' '.join(q[0] for q in g); c.save(); c.translate(540,1440); c.scale(.9+.1*a,.9+.1*a)
    c.select_font_face('PopB800'); c.set_font_size(76); x=-c.text_extents(s).x_advance/2; X=[]
    for w,_ in g: X.append(x); x+=c.text_extents(w+' ').x_advance
    for cam_ in(22,0):
        for j,(w,ti) in enumerate(g):
            on=t>=ti-.04 and (j+1==len(g) or t<g[j+1][1]-.04); texto(c,w,X[j],0,76,hx('ffd166') if on else (1,1,1),'PopB800','l',cont=cam_)
    c.restore()
def quadro(i):
    tg=i/FPS; surf=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H); c=cairo.Context(surf)
    j=max([k for k,q in enumerate(CENAS) if tg>=q[2]] or [0]); cid,plano,t0,d=CENAS[j]; t=max(0,tg-t0)
    c.save()
    if plano.startswith('nota'): papel(c,t,int(plano[5:]),T[cid]['palavras'])
    elif plano.startswith('escolha'): escolha(c,t,plano,tg-next(q[2] for q in CENAS if q[1].startswith('escolha')))
    else: PL[plano](c,t,d)
    c.restore(); c.identity_matrix()
    g=cairo.RadialGradient(540,900,650,540,960,1250); g.add_color_stop_rgba(0,0,0,0,0); g.add_color_stop_rgba(1,.02,.01,.08,.6); c.set_source(g); c.paint()
    if j==0: cartao(c,('PARTE FINAL' if P==4 else f'PARTE {P}')+' · '+D['titulo'].upper(),tg+.6)
    if not plano.startswith('nota'): legenda(c,cid,t)
    if plano!='fim': texto(c,ARROBA,540,1545,30,(1,1,1),'Special Elite',a=.6)
    muda=not(plano.startswith('escolha') and plano!='escolha:intro')
    if muda and j and t<.12: c.set_source_rgba(.04,.03,.09,.75*(1-t/.12)); c.paint()
    f=max(0,(tg-TOTAL+.35)/.35)
    if f: c.set_source_rgba(0,0,0,f); c.paint()
    return surf
def bruto(i): s=quadro(i); return bytes(s.get_data())

# ---- som
def som():
    N=int(TOTAL*SR)+SR; voz=np.zeros(N); mus=np.zeros(N); fx=np.zeros(N); rng=np.random.default_rng(3)
    for cid,pl,t0,d in CENAS:
        x,sr=sf.read(f'{S}/build/{cid}.wav'); x=np.interp(np.arange(0,len(x),sr/SR),np.arange(len(x)),x); a=int(t0*SR); voz[a:a+len(x)]+=x
    def nota(m,t,v,L=3.2):
        f=440*2**((m-69)/12); n=int(L*SR); q=np.arange(n)/SR; y=sum(A*np.sin(2*np.pi*f*h*(1+.0004*h*h)*q)*np.exp(-q*(1.1+.7*h)) for h,A in((1,1),(2,.42),(3,.16),(4,.07))); y*=np.minimum(1,q/.006)*np.minimum(1,(L-q)/.2); a=int(t*SR); e=min(N,a+n)
        if a<N: mus[a:e]+=v*y[:e-a]
    AC=[(45,57,60,64,71),(41,57,60,65,67),(48,55,60,64,67),(43,55,59,62,69)] if P<4 else [(41,57,60,65,69),(43,55,59,62,71),(45,57,60,64,72),(48,55,60,64,67)]
    b=.62; k=0
    while k*b*8<TOTAL:
        a=AC[k%4]; t=k*b*8; nota(a[0],t,.5,5); nota(a[0]+12,t+b*4,.25,4)
        for i,x in enumerate((1,2,3,4,3,2,3,1)): nota(a[x],t+i*b+rng.uniform(0,.012),.24+.05*rng.random())
        k+=1
    r=rng.standard_normal(N); F=np.fft.rfft(r); fr=np.fft.rfftfreq(N,1/SR); r=np.fft.irfft(F*(fr>400)*(1/(1+(fr/2600)**2)),N); r/=r.std(); env=np.full(N,.006)
    rua_=('corre','onibus','grito','levanta','lia_janela','juntos_chuva','theo_responde')
    for j,(cid,pl,t0,d) in enumerate(CENAS):
        a=int(t0*SR); z=int((t0+d)*SR)
        if pl in rua_ or (P==3 and pl.startswith('escolha')): env[a:z]=.022
        if j and pl[:8]!='escolha:' or pl=='escolha:intro':
            n=int(.32*SR); q=np.linspace(0,1,n); fx[a-n//2:a-n//2+n]+=r[:n]*np.sin(np.pi*q)**2*.035
        def bum(t,f,v,L=.4): n=int(L*SR); q=np.arange(n)/SR; o=int(t*SR); fx[o:o+n]+=v*np.sin(2*np.pi*(f*q+f*.06*np.exp(-q*30)))*np.exp(-q*11)*np.minimum(1,q/.004)
        if pl in('bib_choque',): bum(t0,55,.5,.7)
        if pl=='bib_close':
            for q in range(5): bum(t0+.1+q*.84,62,.34); bum(t0+.32+q*.84,56,.22)
        if pl in('escolha:A','escolha:B'):
            for f in(880,1320): n=int(.35*SR); q=np.arange(n)/SR; fx[a:a+n]+=.05*np.sin(2*np.pi*f*q)*np.exp(-q*12)
        if pl.startswith('nota'):
            for w,ti in T[cid]['palavras']: n=int(.03*SR); o=int((t0+ti)*SR); fx[o:o+n]+=rng.standard_normal(n)*np.exp(-np.arange(n)/SR*180)*.05
        if pl in('onibus',): q=np.arange(z-a)/SR; fx[a:z]+=.05*np.sign(np.sin(2*np.pi*41*q))*np.minimum(1,q)*.5
    env=np.convolve(env,np.ones(4800)/4800,'same'); fx+=r*env
    ker=np.ones(9600)/9600; duck=1-.5*np.clip(np.convolve(np.abs(voz),ker,'same')*12,0,1)
    mus/=np.abs(mus).max(); y=voz*.9+mus*.2*duck+fx; nn=int(NF/FPS*SR); y=y[:nn]; fo=int(.4*SR); y[-fo:]*=np.linspace(1,0,fo)
    sf.write(f'{S}/build/som{V}.wav',np.tanh(y),SR)
if __name__=='__main__':
    if '--quadros' in sys.argv:
        L=[]
        for cid,pl,t0,d in CENAS: L+= [t0+d*.3,t0+d*.85] if not pl.startswith(('nota','escolha')) else [t0+d*.85]
        cw=270; ch=480; n=len(L); cols=8; sh=cairo.ImageSurface(cairo.FORMAT_RGB24,cw*cols,ch*math.ceil(n/cols)); q=cairo.Context(sh)
        for i,t in enumerate(L): q.save(); q.translate(i%cols*cw,i//cols*ch); q.scale(.25,.25); q.set_source_surface(quadro(int(t*FPS)),0,0); q.get_source().set_filter(cairo.FILTER_BEST); q.paint(); q.restore()
        sh.write_to_png(f'{S}/build/folha{V}.png'); print(P,round(TOTAL,1),'s'); sys.exit()
    som(); saida=sys.argv[2]
    ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr0','-s','1080x1920','-r','30','-i','-','-i',f'{S}/build/som{V}.wav','-af','loudnorm=I=-15:TP=-1.5:LRA=9','-ar','48000','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart','-shortest',saida],stdin=subprocess.PIPE)
    with Pool(4) as p:
        for b in p.imap(bruto,range(NF),chunksize=6): ff.stdin.write(b)
    ff.stdin.close(); sys.exit(ff.wait())
