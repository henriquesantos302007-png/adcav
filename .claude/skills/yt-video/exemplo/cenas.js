// Objeto só deste vídeo: desenhar aqui, com as mesmas peças da biblioteca.
const geladeira = (x,y,{aberta=false}={}) => g(`translate(${x} ${y})`,
  ret(-170,-720,340,720,'#E9F3F4',34), risco('M-170 -470H170',12), ret(110,-640,22,110,'#9DB3B8',8,8), ret(110,-420,22,170,'#9DB3B8',8,8),
  ret(-120,-400,70,70,COR.amarelo,8,8), aberta ? ret(-140,-440,280,400,'#9FD8E6',20,10) : '');
const relogio = (x,y,s=1,t=0) => g(`translate(${x} ${y}) scale(${s}) rotate(${onda(t,9,7)})`,
  bola(-58,-82,34,COR.amarelo,10), bola(58,-82,34,COR.amarelo,10), bola(0,0,96,COR.vermelho), bola(0,0,70,'#fff',8), risco('M0 0V-44M0 0L30 16',10));

CENAS.tranca = ({t,k,desde}) => fundo.cozinha(t) + camera(k,1,1.08,620,1250,
  geladeira(770,1640,{aberta:true}) + relogio(770,1420,.95,t) + tonho({x:330,y:1700,s:1.15,t,olho:'feliz',bocaT:'riso',bD:95+onda(t,1.5,6),olhar:1})) + etiqueta('TRIIIM!',770,800,desde('despertador'),{cor:COR.vermelho,letra:COR.creme});
CENAS.dorme = ({t,k,desde}) => fundo.quarto(t,'','',true) + camera(k,1,1.1,540,1300,
  ret(70,1020,940,420,'#8A5A34',50) + ret(300,1060,480,240,COR.creme,70) +
  g('translate(0 0)', tonho({x:540,y:1810,s:1.1,t,olho:'fechado',bocaT:'sorriso',bE:10,bD:10})) + forma(`M60 1470Q540 ${1420+onda(t,.5,10)} 1020 1470L1060 1990H20Z`,COR.roxo)) +
  [0,1,2].map(i=>{const q=(t*.5+i/3)%1; return `<g opacity="${1-q}">${texto('Z',760+q*130,1080-q*330,70+i*22,COR.creme)}</g>`;}).join('');
CENAS.treme = ({t,k,desde}) => fundo.cozinha(t) + camera(k,1,1.15,540,1300,
  g(treme(t,desde('toca')>0?5+k*13:0), geladeira(540,1660)) + (desde('toca')>0 ? [0,1,2].map(i=>risco(`M${300-i*50} ${1080-i*30}Q${250-i*60} 1250 ${300-i*50} ${1420+i*30}M${780+i*50} ${1080-i*30}Q${830+i*60} 1250 ${780+i*50} ${1420+i*30}`,12,COR.vermelho)).join('') : '')) +
  etiqueta('TRIIIM!',300,800,desde('toca'),{cor:COR.vermelho,letra:COR.creme}) + etiqueta('BRRRR!',800,880,desde('tremer'),{gira:4});
CENAS.corre = ({t,k}) => fundo.cozinha(t) + g(treme(t,12), geladeira(820,1640)) + caramelo({x:entre(760,120,k),y:1740,s:1.35,t,corre:true,vira:-1,olho:'susto'}) +
  [0,1,2].map(i=>risco(`M${entre(1000,420,k)+i*30} ${1500+i*70}h130`,12,COR.creme)).join('');
CENAS.quem = ({t,k,desde}) => fundo.noite(t) + ret(560,820,380,800,'#FBE0A0',10) + g('translate(750 1620)', `<g opacity=".95">${forma('M-110 0L-80 -360H80L110 0Z','#1a1028',0)}${bola(0,-430,90,'#1a1028',0)}${bola(0,-545,42,'#1a1028',0)}</g>`, bola(-32,-435,13,COR.amarelo,0), bola(32,-435,13,COR.amarelo,0)) +
  saltar(desde('adivinha'),170,300,1720,tonho({x:300,y:1720,s:1.15,t,olho:'susto',bocaT:'aberta',olhar:1,bE:35,bD:35})) + gotaSuor(470,1050,t);
CENAS.bronca = ({t,desde}) => fundo.quarto(t) + vo({x:400,y:1690,s:1.15,t,bocaT:'fala'}) + tonho({x:830,y:1780,s:.85,t,olho:'susto',bocaT:'costurada',olhar:-1}) +
  balao(['QUEM MANDOU,','TONHO?'],420,560,desde('Quem'),{ponta:[10,110]});

CAPA = () => fundo.raios(0,'#A3262A','#F08A2E') + g('translate(640 1750) rotate(4)', geladeira(0,0,{aberta:true}), relogio(0,-230,1.15,.03)) + tonho({x:290,y:1800,s:1.35,t:1,olho:'susto',bocaT:'aberta',bE:150,bD:120}) + g('translate(540 330) rotate(-3)', texto('NÃO FAÇA',0,-30,150,COR.creme), texto('ISSO!',0,140,190,COR.amarelo));
