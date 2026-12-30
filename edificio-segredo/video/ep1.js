// Episódio 1: cada cena acompanha uma fala. T = tempos (audios/ep1.json)
const W=1080,H=1920;
function cenas(T){const i=k=>T[k].ini-.12, F=T[8].fim+1.6;return [
 [0,i(1),abertura],[i(1),i(2),envelope],[i(2),i(3)-.2,etiqueta],[i(3)-.2,i(4),corredor],[i(4),i(5),sindica],[i(5),i(6)-.3,bronca],[i(6)-.3,i(7),madrugada],[i(7),i(8)-.35,atende],[i(8)-.35,F,janela]]}
const cam=(k,a,b,c,ox=540,oy=960,tx=0,ty=0)=>{const z=a+(b-a)*ez(k);return `<g transform="translate(${ox+tx*k} ${oy+ty*k}) scale(${z}) translate(${-ox} ${-oy})">${c}</g>`};
const pisca=t=>(t%3.1)>2.95;
function portaria(noite){const a=noite?'#141036':'#332c78',b=noite?'#241a54':'#5a3f9a';
 let s=grad(-200,-200,1480,1700,a,b)+azulejo(-200,1080,1480,700,noite?'#182054':'#2c3f8f',noite?'#3a4a92':'#6f8ce0');
 s+=R(640,330,400,470,'#3b2350',11)+R(620,300,440,40,'#5a3570',9);
 for(let r=0;r<4;r++)for(let c=0;c<3;c++){const x=664+c*122,y=358+r*108;s+=R(x,y,106,92,noite?'#160f33':'#23173f',6);if((r*3+c)%4!=1)s+=LN(`M${x+53} ${y+20}v34`,'#b98d3c',7)+C(x+53,y+24,11,'#b98d3c',4)}
 s+=P('M60 1080V520Q210 330 360 520V1080z',noite?'#0c1238':'#4b67c8',12)+LN('M210 425V1080M60 760H360',INK,10)+(noite?C(150,600,34,'#cfd9ff'):LN('M100 700L190 560M130 760L250 580','#a9c0ff',10,'opacity=".6"'));
 return s}
const mesa=(y=1430,c='#7a4634')=>R(-100,y,1280,700,c,12)+R(-100,y,1280,46,'#a0614a',9)+LN(`M-60 ${y+150}Q300 ${y+120} 620 ${y+160}T1140 ${y+140}M-60 ${y+320}Q420 ${y+280} 1140 ${y+330}`,'#5b3024',8);

function abertura(k,t){const b=Math.sin(t*2.2)*6, g=.75+.2*Math.sin(t*5);
 return cam(k,1.32,1.06,portaria(0)+planta(975,1400,1.05)+brilho(330,1000,820,g*.55)+G(610,1130+b,1.28,davi({luz:1,olhar:[-15,5],pisca:pisca(t+.6),susto:t>3.6,boca:t>3.6?'o':'fecha'}))+
  brilho(306,900,380,g)+G(318,1010+b,1.12,G(0,0,[1.05,-1.05],chave({et:false}))+LN('M-14 34Q-70 90 -100 130',INK,12)+LN('M-14 34Q-70 90 -100 130','#e8ddc4',5)+G(-100,128,1,P('M-70 26L-44 0H44L70 26V122H-70z','#f6ecd2',8)+C(0,20,9,INK)+TX(0,104,'304',72,'#8d1b2f','font-family="CaveatBrush"'),Math.sin(t*3)*7)+mao())+mesa(1600),470,1000)}
function envelope(k,t){const a=ez((t-.5)/.9);
 return cam(k,1,1.16,grad(-200,-200,1480,2400,'#6b3d2e','#46251f')+[200,620,1040,1460].map(y=>LN(`M-100 ${y}Q400 ${y-40} 1180 ${y+20}`,'#532d23',12)).join('')+brilho(540,880,900,.35)+
  `<ellipse cx="560" cy="1130" rx="450" ry="300" fill="${INK}" opacity=".35"/>`+
  G(540,900,1.12,P('M-370 -240H370V240H-370z','#efe2c4',12)+brilho(60,-300,330,.5*a)+G(60,-70-a*130,.95,chave({et:false}),188)+P('M-370 -240L0 60L370 -240V240H-370z','#efe2c4',12)+LN('M-370 240L-90 -10M370 240L90 -10','#b8a47c',7)+P('M-52 28a52 52 0 1 0 104 0a52 52 0 1 0 -104 0z','#a3243f',9)+LN('M-20 28h40M0 8v40','#d95a70',8)+TX(0,186,'Davi',128,'#2b2350','font-family="CaveatBrush"'),-5)+
  G(860,1420,1,C(0,0,120,'#d9d6ea',10)+C(0,0,88,'#4a2417',8)+LN('M118 -30q80 0 70 60q-10 50 -84 30',INK,30)+LN('M118 -30q80 0 70 60q-10 50 -84 30','#d9d6ea',14)),540,900)}
function etiqueta(k,t){const n=ez((t-1.1)/.35);
 return cam(k,1,1.12,grad(-200,-200,1480,2400,'#2a1f63','#120c33')+[...Array(18)].map((_,i)=>`<path d="M540 860L${540+1700*Math.cos(i*.349)} ${860+1700*Math.sin(i*.349)}L${540+1700*Math.cos(i*.349+.15)} ${860+1700*Math.sin(i*.349+.15)}z" fill="#4a35a0" opacity=".32"/>`).join('')+brilho(540,860,800,.5+.4*n)+
  G(720,420,1.7,chave({et:false}),24)+LN('M690 420Q520 420 500 640',INK,16)+LN('M690 420Q520 420 500 640','#e8ddc4',7)+
  G(490,640,1,P('M-330 120L-220 0H220L330 120V600H-330z','#f6ecd2',14)+C(0,70,30,'#2a1f63',10)+LN('M-270 540H270M-270 180H270','#cdb98c',8)+G(0,460,1+.35*(1-n),TX(0,0,'304',330,'#a3182f',`font-family="CaveatBrush" opacity="${n}"`)),Math.sin(t*2.4)*3-3),540,900)}
function corredor(k,t){const x=-ez((t-.2)/3.2)*1500;let s=grad(-200,-200,3000,2400,'#2b2468','#4a3690');
 s+=azulejo(-200,1240,3000,290)+P('M-200 1520H2900V2200H-200z','#6d4a7c',12)+[...Array(12)].map((_,i)=>LN(`M${-200+i*280} 1520L${-420+i*340} 2200`,'#4f3563',9)).join('')+LN('M-200 1690H2900','#4f3563',9)+R(-200,150,3000,40,'#1b1548',8);
 s+=[301,302,303].map((n,i)=>porta(110+i*560,n)).join('');
 s+=planta(545+560,1560,.7)+armario(1890,620,{luz:.28+.25*ez((t-2.6)/.6)*(1+.3*Math.sin(t*9))});
 const c=[.75,1.75,2.55].map((q,i)=>{const a=ez((t-1.55-i*.42)/.18);return a?G(290+i*560,1010,1.6-.6*a,C(0,0,96,'#a3182f',12)+TX(0,52,i+1,150,'#fff',`font-family="Anton"`)):''}).join('');
 return `<g transform="translate(${x} 0)">${s}${c}</g>`}
function sindica(k,t){const p=ez((t-2.5)/.7);
 return cam(k,1.02,1.16,portaria(0)+brilho(520,1160,560,.45)+G(790,1190,1.12,celia({palida:p,susto:p>.3,olhar:p>.3?[-12,9]:[-10,2],pisca:t>1.2&&t<1.32}))+G(215,1290,1.02,davi({olhar:[15,-4],luz:0,pisca:pisca(t+1),boca:'fecha'}))+
  G(500,1185,.8,brilho(0,-60,300,.7)+G(0,0,[1,-1],chave({et:false}))+G(0,0,1,LN('M10 30Q50 80 60 120','#e8ddc4',6)+G(60,118,.8,P('M-70 26L-44 0H44L70 26V122H-70z','#f6ecd2',8)+TX(0,104,'304',72,'#8d1b2f','font-family="CaveatBrush"')))+G(0,0,[-1,1],mao()))+mesa(1640),620,1000)}
function bronca(k,t){const f=(t<1.15||(t>1.4&&t<2.75))?Math.abs(Math.sin(t*13))*(.6+.4*Math.sin(t*5)):0;
 return cam(k,1.04,1.2,grad(-200,-200,1480,2400,'#571a48','#1c0f38')+[...Array(22)].map((_,i)=>LN(`M${540+620*Math.cos(i*.2856)} ${800+800*Math.sin(i*.2856)}L${540+1500*Math.cos(i*.2856)} ${800+1700*Math.sin(i*.2856)}`,'#a33a6a',14,'opacity=".45"')).join('')+
  G(540+Math.sin(t*40)*(t<.3?8:0),1190,1.75,celia({palida:1,susto:1,brava:1,fala:f,olhar:[Math.sin(t*1.3)*4,2]}))+G(150,1010+Math.sin(t*3)*10,1.12,mao('#dcc9c4','#a98d9c','#8a2347',{pulseira:1}),-8),540,900)}
function madrugada(k,t){const on=(t>1.0&&t<1.95)||(t>2.05&&t<9)?1:0,l=on*(.65+.35*Math.sin(t*16)),z=ez((t-2.0)/.8),sh=on&&t<3?Math.sin(t*90)*4:0;
 const rel=G(200,300,1,C(0,0,120,'#d9d6ea',12)+[...Array(12)].map((_,i)=>LN(`M0 -98V-84`,INK,7,`transform="rotate(${i*30})"`)).join('')+LN('M0 0V-56',INK,13,'transform="rotate(92)"')+LN('M0 0V-84',INK,9,'transform="rotate(24)"')+C(0,0,10,'#a3182f'));
 return `<g transform="translate(540 960) scale(${1+z*.62}) translate(${-540-z*200} ${-960-z*330})">`+grad(-200,-200,1480,1700,'#120e33','#221a55')+azulejo(-200,1240,1480,420,'#151b4a','#33428a')+rel+P('M60 1240V640Q190 480 320 640V1240z','#0c1238',12)+C(190,740,40,'#e6ecff')+LN('M190 560V1240',INK,9)+
  brilho(740,1290,900,l*.55)+G(500+sh,560,1,interfone({luz:l}))+mesa(1500,'#3c2436')+G(270,1530,1.05,`<g opacity="1">${cachos([[-100,-120,44],[-50,-165,54],[20,-175,56],[85,-140,48],[-10,-110,70],[60,-95,50]],'#231637','#4c3a78')}${limb('M-210 -18Q-60 -60 190 -22',92,'#2f479c')}</g>`)+
  (z<.5?[0,1,2].map(i=>TX(420+i*42,1290-i*58-((t*26)%30),'Z',60+i*22,'#8f9ad8',`font-family="CaveatBrush" opacity="${on?0:.9}"`)).join(''):'')+'</g>'}
function atende(k,t){const s=t>1.35;
 return cam(k,1.02,1.26,grad(-200,-200,1480,2400,'#0f0c2e','#2a1d63')+brilho(120,900,900,.35)+[...Array(7)].map((_,i)=>LN(`M${-60+i*190} -100V2100`,'#1c1650',16)).join('')+
  G(560,1270,1.62,davi({luz:.8,susto:s,medo:1,olhar:s?[-4,0]:[-16,3],pisca:t>.9&&t<1.02,boca:s?'medo':'fecha',suor:s?cl((t-1.4)*34,0,60):0}))+G(300,1000,1.35,telefone(),-9)+G(310,1010,1.1,G(0,0,[-1,1],limb('M-40 70L60 78',44,PELE)+limb('M-44 14L66 20',46,PELE)+limb('M-40 -44L62 -38',46,PELE)+limb('M60 120L170 700',120,'#3f5fc4')+P('M36 -70C110 -80 130 60 104 150C70 170 36 150 30 120z',PELE)))+
  [0,1,2].map(i=>{const a=((t*1.1+i/3)%1);return `<path d="M${150-a*90} ${800-a*70}Q${90-a*120} ${900} ${150-a*90} ${1000+a*70}" fill="none" stroke="${AMB}" stroke-width="10" stroke-linecap="round" opacity="${s?1-a:0}"/>`}).join(''),540,1000)}
function janela(k,t){const l=ez((t-.45)/.25)*(.93+.07*Math.sin(t*11)),z=1+ez(t/3.6)*1.5,fim=ez((t-3.25)/.12);let s=grad(-300,-300,1680,2600,'#0a0826','#3a2580');
 s+=C(880,230,90,'#e6ecff')+C(915,210,80,'#120d36')+[[120,160],[330,90],[560,210],[700,80],[90,420],[1000,480]].map(a=>C(a[0],a[1],5,'#cfd9ff')).join('');
 s+=R(130,430,820,1700,'#3b3384',14)+R(90,380,900,70,'#564cae',12)+P('M700 450H950V2130H760z','#2a2466',0)+R(420,300,220,86,'#564cae',10);
 for(let r=0;r<4;r++)for(let c=0;c<3;c++){const x=190+c*170,y=530+r*290;s+=R(x,y,124,190,'#15113c',9)+LN(`M${x+62} ${y}v190M${x} ${y+95}h124`,INK,7)+R(x-12,y+190,148,22,'#564cae',7)}
 const x=742,y=820; s+=(l?brilho(x+76,y+100,560,l*.85):'')+R(x,y,152,200,mix('#2a2466','#ffcf5a',l),10);
 if(l>.05) s+=clip(`M${x+5} ${y+5}h142v190h-142z`,`<g opacity="${l}">`+C(x+84,y+66,27,INK)+C(x+84,y+36,15,INK)+`<path d="M${x+30} ${y+200}C${x+32} ${y+110} ${x+60} ${y+94} ${x+84} ${y+94}C${x+112} ${y+94} ${x+138} ${y+112} ${x+138} ${y+200}z" fill="${INK}"/>`+[0,1].map(i=>LN(`M${x+24+i*16} ${y+150-((t*30+i*14)%34)}q-10 -14 0 -28t0 -28`,'#8a5a14',5,'opacity=".7"')).join('')+'</g>');
 s+=R(x-14,y+200,180,22,'#564cae',7)+LN(`M${x+76} ${y}v200`,INK,6);
 return `<g transform="translate(540 900) scale(${z}) translate(${-540-(z-1)*185} ${-900-(z-1)*-12})">${s}</g>`+(fim?`<rect width="1080" height="1920" fill="${INK}" opacity="${fim}"/>`+`<g opacity="${ez((t-3.35)/.2)}">`+TX(540,930,'EPISÓDIO 2',150,AMB,'font-family="Anton"')+TX(540,1030,'atrás do armário',84,'#fff','font-family="CaveatBrush"')+'</g>':'')}

// legendas: blocos curtos, tempo proporcional às letras
const CHAVES=/chave|existe|davi|trezentos|quatro|três|célia|branca|fora|interfone|sem número|sussurrou|sobe|esfriando|envelope/i;
function legendas(T){const out=[];T.forEach(l=>{const p=l.texto.split(' '),b=[];let c=[];p.forEach((w,i)=>{c.push(w);const s=c.join(' ');if(/[.,:!?]$/.test(w)||s.length>=15||(p[i+1]&&(s+' '+p[i+1]).length>21)){b.push(s);c=[]}});if(c.length)b.push(c.join(' '));
 for(let i=1;i<b.length;i++)if(b[i].length<5&&!/[.,:]$/.test(b[i-1])){b[i-1]+=' '+b[i];b.splice(i--,1)}
 const w=b.map(s=>s.length+(/[.:]$/.test(s)?6:/,$/.test(s)?4:0)),tot=w.reduce((a,x)=>a+x,0)-(/[.:]$/.test(l.texto)?6:0);let t=l.ini;b.forEach((s,i)=>{const d=(l.fim-l.ini)*w[i]/tot;out.push([t,i==b.length-1?l.fim+.25:t+d,s.replace(/[.,:]$/,'').toUpperCase().replace('TREZENTOS E QUATRO','304')]);t+=d})});return out}
function quadro(t,T){_id=0;const cs=cenas(T);let c=cs.find(c=>t<c[1])||cs[cs.length-1];const u=t-c[0],k=cl(u/(c[1]-c[0]));
 let s=c[2](k,u);
 s+=`<rect width="1080" height="1920" fill="url(#pontos)"/><rect width="1080" height="1920" fill="url(#vin)"/>`;
 if(u<.1&&t>.2)s+=`<rect width="1080" height="1920" fill="#fff" opacity="${.35*(1-u/.1)}"/>`;
 if(t<3)s+=`<g opacity="${ez((3-t)/.3)}">`+R(290,215,500,96,AMB,9,14)+TX(540,287,'A CHAVE DO 304 · EP. 1',50,INK,'font-family="Anton"')+'</g>';
 const lg=legendas(T).find(l=>t>=l[0]&&t<l[1]);
 if(lg&&!(c[2]===janela&&u>3.2)){const a=.86+.14*ez((t-lg[0])/.09),h=CHAVES.test(lg[2])||/304/.test(lg[2]);s+=G(540,1490,a,TX(0,0,lg[2],lg[2].length>17?88:104,h?AMB:'#fff',`font-family="Anton" stroke="${INK}" stroke-width="22" paint-order="stroke" stroke-linejoin="round"`))}
 return `<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920" viewBox="0 0 1080 1920"><defs><radialGradient id="vin" cx=".5" cy=".46" r=".75"><stop offset=".5" stop-color="#070418" stop-opacity="0"/><stop offset="1" stop-color="#070418" stop-opacity=".78"/></radialGradient><radialGradient id="pm" cx=".5" cy=".45" r=".72"><stop offset=".5" stop-color="#000"/><stop offset="1" stop-color="#fff"/></radialGradient><mask id="m"><rect width="1080" height="1920" fill="url(#pm)"/></mask><pattern id="pontos" width="16" height="16" patternUnits="userSpaceOnUse" patternTransform="rotate(35)"><circle cx="8" cy="8" r="2.6" fill="#0a0626" opacity=".28"/></pattern></defs>${s}</svg>`}
