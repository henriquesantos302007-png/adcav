// Seu Nilton: careca, bigode, chapéu de papel e avental. Origem no chão, entre os pés.
function nilton({x=540,y=1700,s=1,t=0,olho='normal',bocaT='sorriso',bE=20,bD=20,olhar=0,gira=0,mao=''}={}) {
  const [ex,ey]=braco(-1,bE,165,104,-400), [dx,dy]=braco(1,bD,165,104,-400);
  return g(`translate(${x} ${y}) scale(${s}) rotate(${gira})`,
    membro('M-50 -140V-30','#3E4A73',50), membro('M50 -140V-30','#3E4A73',50), bola(-58,-10,50,'#fff',10,24), bola(58,-10,50,'#fff',10,24),
    g(`translate(0 ${onda(t,.6,4)})`,
      membro(`M-104 -400L${ex} ${ey}`,'#3FA36B',46), membro(`M104 -400L${dx} ${dy}`,'#3FA36B',46),
      forma('M-104 -450Q0 -480 104 -450Q176 -260 120 -130Q0 -90 -120 -130Q-176 -260 -104 -450Z','#3FA36B'),
      forma('M-70 -400H70L96 -130Q0 -104 -96 -130Z','#fff',10), ret(-44,-260,88,62,'#F3E4D2',12,8), risco('M-70 -400L-86 -452M70 -400L86 -452',9,'#fff'),
      bola(ex,ey,32,'#E8A77C',10), mao?g(`translate(${dx} ${dy})`,mao):'', bola(dx,dy,32,'#E8A77C',10),
      g(`translate(0 -575) rotate(${onda(t,.5,2)})`,
        bola(-128,10,26,'#E8A77C',10), bola(128,10,26,'#E8A77C',10), bola(0,0,128,'#E8A77C',12,134),
        forma('M-104 -92L-128 -176L0 -150L128 -176L104 -92Q0 -66 -104 -92Z','#fff',11), risco('M0 -148V-86',7),
        g('translate(0 -20)',olhos(olho,48,32,t,olhar)), g('translate(0 82)',boca(bocaT,34)), bola(0,24,24,'#D98A62',9,20),
        forma('M0 42Q-40 26 -92 62Q-50 88 0 66Q50 88 92 62Q40 26 0 42Z','#4A3A36',8))));
}
// Papagaio. Origem nos pés.
function louro({x=540,y=1500,s=1,t=0,olho='normal',fala=0,asa=0,vira=1}={}) {
  const ab = fala>0 ? Math.abs(onda(t,3))*16 : 0;
  return g(`translate(${x} ${y-Math.abs(onda(t,1.2,8))}) scale(${s*vira} ${s})`,
    forma('M-40 -60L-84 120L-30 100L-4 130L16 -40Z','#D9402B',10), forma('M-96 -190Q-100 -40 0 -14Q96 -40 90 -200Z','#4DB64A',12), bola(18,-110,52,'#B6DD5A',0,70),
    g(`rotate(${asa?onda(t,5,26)-20:0} -60 -190)`, forma('M-78 -210Q-140 -100 -66 -36Q-10 -90 -30 -200Z','#2F8F4A',10), risco('M-84 -110Q-60 -70 -52 -66',8,'#FFC229')),
    bola(0,-262,104,'#4DB64A',12,98), forma('M-34 -352Q-60 -410 -16 -404Q-6 -440 24 -398Q50 -396 34 -350Z','#FFC229',9),
    g('translate(14 -278)',olhos(olho,40,27,t,.4)),
    forma(`M34 ${-226+ab}Q66 ${-200+ab} 92 ${-222+ab}L70 -236Z`,'#6B5A4A',8), forma('M28 -250Q92 -286 126 -236Q132 -196 106 -184Q100 -222 34 -226Z','#FFC229',10),
    risco('M-24 -14V14M22 -14V14',12,'#E08A2E'));
}
const pastel = (x,y,s=1,gira=0) => g(`translate(${x} ${y}) rotate(${gira}) scale(${s})`, forma('M-120 50Q-120 -74 0 -78Q120 -74 120 50Q0 78 -120 50Z','#F0B652',11), risco('M-98 38l12 -20M-60 48l8 -22M-20 52l4 -22M22 52l-4 -22M62 48l-8 -22M98 38l-12 -20',8,'#B9772A'), bola(-30,-26,10,'#D9953A',0), bola(36,-18,13,'#D9953A',0));
const folha = (x,y,s=1,gira=0) => g(`translate(${x} ${y}) rotate(${gira}) scale(${s})`, ret(-62,-84,124,168,'#FFF9E6',6,9), texto('PASTEL',0,-40,32,COR.vermelho,0), pastel(0,14,.36), risco('M-40 54H40M-28 68H28',6,'#9A8C86'));
const predio = (x,w,h,c) => ret(x,1500-h,w,h+70,c,6,10) + [0,1].flatMap(i=>[0,1].map(j=>ret(x+34+i*(w-148),1540-h+j*150,80,96,'#4B6A8C',6,8))).join('');
const loja = (t) => grad('f'+_n++,'#8AD0E6','#FFF0C9') + predio(-40,270,620,'#C9A3D1') + predio(850,290,540,'#F0A58B') +
  ret(190,880,700,690,'#F7D98B',8,12) + ret(250,1130,580,300,'#6B3F2A',8,11) + ret(230,1400,620,60,'#D98A4A',8,11) +
  [0,1,2,3,4,5,6].map(i=>forma(`M${190+i*100} 1030H${290+i*100}V1110Q${240+i*100} 1160 ${190+i*100} 1110Z`,i%2?'#fff':COR.vermelho,9)).join('') +
  ret(230,890,620,120,COR.vermelho,14,11) + texto('PASTELARIA',540,980,92,COR.amarelo) +
  forma('M-60 1560H1140V1640H-60Z','#D5CABB',8) + forma('M-60 1640H1140V1990H-60Z','#6A6777',0);
const gaiolaFrente = () => [-210,-140,-70,0,70,140,210].map(x=>risco(`M${x} 0V${-430+Math.abs(x)*.5}Q${x*.8} ${-560+Math.abs(x)*.3} 0 -600`,10,'#D9A520')).join('') + risco('M-214 -210H214',9,'#D9A520');

CENAS.panfleto = ({t,k,desde}) => { const m=desde('mil'), p=desde('pastelaria'); return loja(t) + camera(k,1,1.06,540,1300,
  nilton({x:350,y:1760,s:1,t,olho:'feliz',bocaT:'riso',bE:m>0?140:30,bD:95+onda(t,1.6,9),mao:folha(20,-70,1,8)}) +
  Array.from({length:14},(_,i)=>{const q=clamp(((m>0?m:t*.25-.2)+.5-i*.07)/.25); return q>0?folha(790+(i%3-1)*10,1690-i*34-(1-q)*500,1.05,(i*37%11)-5):'';}).join('')) +
  etiqueta('1000',800,700,m,{tam:110,cor:COR.vermelho,letra:COR.creme}); };
CENAS.vento = ({t,d,k,desde}) => { const v=desde('vento')+.3, n=desde('novecentos'); return loja(t) +
  [0,1,2,3,4].map(i=>{const q=(t*1.2+i*.2)%1; return v>0?risco(`M${-300+q*1500} ${800+i*170}q90 -40 180 0t180 0`,11,'#ffffffcc'):'';}).join('') +
  nilton({x:330+(v>0?30:0),y:1760,s:1,t,olho:v>0?'susto':'feliz',bocaT:v>0?'aberta':'sorriso',bE:v>0?130+onda(t,3,15):30,bD:v>0?125+onda(t,3,15):60,olhar:1,gira:v>0?5+onda(t,3,2):0}) +
  Array.from({length:20},(_,i)=>{const q=v>0?Math.max(0,v*.95-i*.07):0, u=(q%1.5), x=790+(i%3-1)*10+(q>0?u*260-Math.sin(u*5+i)*260:0), y=q>0?Math.max(640,1560-u*700-(i%4)*70):1690-i*24; return q>1.5&&i<10?'':folha(x,y,q>0?.85:1.05,q>0?t*200+i*50:(i*37%11)-5);}).join('') +
  etiqueta('-900',540,660,n,{tam:130,cor:COR.vermelho,letra:COR.creme}); };
CENAS.gaiola = ({t,k,desde}) => { const f=desde('forrou'), p=desde('papagaio'); return fundo.cozinha(t) + camera(k,1,1.1,420,1300,
  g('translate(400 1560)', risco('M0 -600V-950',11), [-150,-60,40,130].map((x,i)=>{const q=clamp((f+.25-i*.08)/.2); return q>0?folha(x,-24-(1-q)*260,.95,82+i*9):'';}).join(''),
    louro({x:0,y:-50,s:1.15,t,olho:p>0?'susto':'normal',asa:p>0?1:0,fala:p}), gaiolaFrente(), ret(-250,-14,500,56,'#D9A520',14,11)) +
  nilton({x:840,y:1740,s:.9,t,olho:'triste',bocaT:'triste',olhar:-1,bE:30,bD:20})) + balao(['PASTEL DE','VENTO!'],690,690,p-.1,{ponta:[-130,140],tam:70}); };
// A cena de antes encolhe para dentro do celular.
CENAS.celular = ({t,k,desde}) => { const a=clamp(t/.7), z=entre(1,.44,a), cx=entre(540,320,a), cy=entre(960,1130,a), id='cel'+_n++, n=desde('negócio');
  const dentro = loja(t) + nilton({x:entre(300,480,k),y:1780,s:1.15,t,olho:'feliz',bocaT:'riso',bE:140+onda(t,2,10),bD:100,mao:pastel(30,-60,1,onda(t,1,10))}) + louro({x:860,y:1760,s:1.1,t,vira:-1,asa:1,olho:'feliz'});
  return fundo.raios(t,'#2F5FA0','#8FC9E8') + nilton({x:800,y:1740,s:1.02,t,olho:n>0?'feliz':'susto',bocaT:n>0?'riso':'aberta',bE:95,bD:n>0?140:30,olhar:-1}) +
    g(`translate(${cx} ${cy}) rotate(${-4*a}) scale(${z}) translate(-540 -960)`, ret(-40,-60,1160,2040,'#2B1720',120,30), `<defs><clipPath id="${id}"><rect width="1080" height="1920" rx="70"/></clipPath></defs><g clip-path="url(#${id})">${dentro}</g>`) +
    etiqueta('PADARIA, SALÃO, OFICINA...',540,1500,n,{tam:64}); };
CENAS.preco = ({t,desde}) => { const q=desde('trinta'); return fundo.raios(t,'#D9622B','#FFD27A') + nilton({x:290,y:1740,s:1.05,t,olho:q>0?'feliz':'normal',bocaT:q>0?'riso':'reta',bE:25,bD:q>0?125:60,olhar:1}) +
  g(`translate(700 790) rotate(${onda(t,.6,4)})`, g(`scale(${pop(t-.15)})`, risco('M0 -230V-120',10), forma('M-250 -60L-180 -140H180L250 -60V330H-250Z',COR.amarelo,14), bola(0,-88,22,COR.creme,9), texto('A PARTIR DE',0,30,74,L,0)), g(`translate(0 200) scale(${pop(q)})`, texto('R$ 30',0,50,180,COR.vermelho))) +
  [0,1,2].map(i=>g(`translate(${590+i*130} ${1480-i%2*60}) scale(${pop(q-.2-i*.15)})`,pastel(0,onda(t+i*.3,1,10),.72,-8+i*8))).join(''); };
CENAS.tempo = ({t,k,desde}) => { const q=desde('vinte'), T=desde('ter'), f=q>0?1:T>-.1?clamp((T+.1)/Math.max(.2,T-q))*.97:0;
  const seg=Math.round(entre(30,1200,f)), mm=String(Math.floor(seg/60)).padStart(2,'0')+':'+String(seg%60).padStart(2,'0');
  return fundo.quarto(t,'#8FC4B7','#D6EBD0') + ret(130,580,820,560,'#332B35',40,14) + `<defs><clipPath id="tv"><rect x="170" y="620" width="740" height="480" rx="20"/></clipPath></defs><g clip-path="url(#tv)">${ret(170,620,740,480,'#F7D98B',0,0)}${[0,1,2,3].map(i=>pastel(((i*260+t*170)%1040)+60,930+onda(t+i*.3,1,22),.8,onda(t+i,.8,12))).join('')}</g>` +
    ret(210,1040,660,24,'#00000044',12,0) + ret(210,1040,Math.max(24,660*f),24,COR.vermelho,12,0) + bola(210+660*f,1052,20,COR.vermelho,7) +
    g(`translate(540 745) scale(${pop(t)*(1+(q>0?.16*Math.exp(-q*5):0))})`, texto(mm,0,40,150,q>0?COR.amarelo:'#fff')) +
    nilton({x:330,y:1860,s:.9,t,olho:q>0?'susto':'feliz',bocaT:q>0?'aberta':'sorriso',bE:q>0?130:20,bD:q>0?130:20}) + louro({x:760,y:1700,s:1.15,t,vira:-1,olho:q>0?'susto':'feliz',asa:q>0?1:0}); };
CENAS.quero = ({t,desde}) => { const w=desde('quero'), n=Math.floor(clamp((w+.25)/.5)*5), p=desde('papagaio')-.05, s='QUERO'.slice(0,n); return loja(t) +
  nilton({x:300,y:1770,s:1,t,olho:p>0?'susto':'feliz',bocaT:p>0?'aberta':'riso',bE:30,bD:p>0?40:130,olhar:1}) +
  ret(690,1480,26,260,'#8A5A34',6,10) + ret(600,1460,210,30,'#8A5A34',10,10) + louro({x:705,y:1446,s:1.1,t,asa:p>0?1:0,fala:p,olho:p>0?'feliz':'normal',vira:-1}) +
  g(`translate(540 660) scale(${pop(t)})`, ret(-420,-90,840,180,'#fff',90,12), bola(-320,0,56,COR.teal,9), texto(s||' ',-235,38,110,L,0,'start'), (t*2%1<.6||n<5)?risco(`M${-222+larg(s||' ',110)} -48V48`,9,COR.vermelho):'', bola(330,0,58,COR.vermelho,9), forma('M306 -28L364 0L306 28Z','#fff',0)) +
  balao(['QUERO!'],760,880,p,{ponta:[-50,80],tam:84}); };

CAPA = () => fundo.raios(0,'#D9402B','#FFC95A') + nilton({x:400,y:1870,s:1.6,t:1,olho:'feliz',bocaT:'riso',bE:25,bD:120,mao:pastel(40,-60,1.1,-10)}) + louro({x:860,y:1800,s:1.25,t:.2,vira:-1,olho:'feliz'}) +
  g('translate(540 300) rotate(-3)', texto('A PARTIR DE',0,-30,140,COR.creme), texto('R$ 30',0,190,250,COR.amarelo));
