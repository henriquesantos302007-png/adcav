// Desenhos do Edifício Segredo: traço de quadrinhos, azul e roxo; amarelo só onde está o segredo.
const INK='#0e0a24', AMB='#ffc23d', PELE='#a9683f', PELE_S='#7c4530';
let _id=0; const uid=()=>'i'+(_id++);
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));
const ez=x=>{x=cl(x);return x*x*(3-2*x)};
const mix=(a,b,k)=>{const h=s=>[1,3,5].map(i=>parseInt(s.slice(i,i+2),16));const A=h(a),B=h(b);return '#'+A.map((v,i)=>Math.round(v+(B[i]-v)*k).toString(16).padStart(2,'0')).join('')};
const P=(d,f,s=9,o='')=>`<path d="${d}" fill="${f}" stroke="${INK}" stroke-width="${s}" stroke-linejoin="round" stroke-linecap="round" ${o}/>`;
const LN=(d,c=INK,w=8,o='')=>`<path d="${d}" fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round" ${o}/>`;
const limb=(d,w,c)=>LN(d,INK,w+16)+LN(d,c,w);
const R=(x,y,w,h,f,s=8,r=0,o='')=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${r}" fill="${f}" ${s?`stroke="${INK}" stroke-width="${s}"`:''} ${o}/>`;
const C=(x,y,r,f,s=0)=>`<circle cx="${x}" cy="${y}" r="${r}" fill="${f}" ${s?`stroke="${INK}" stroke-width="${s}"`:''}/>`;
const G=(x,y,s,c,r=0)=>`<g transform="translate(${x} ${y}) rotate(${r}) scale(${Array.isArray(s)?s.join(' '):s})">${c}</g>`;
const TX=(x,y,t,sz,f,o='')=>`<text x="${x}" y="${y}" font-size="${sz}" fill="${f}" text-anchor="middle" ${o}>${t}</text>`;
const brilho=(x,y,r,a=.8,c=AMB)=>{const i=uid();return `<radialGradient id="${i}"><stop offset="0" stop-color="${c}" stop-opacity="${a}"/><stop offset=".45" stop-color="${c}" stop-opacity="${a*.35}"/><stop offset="1" stop-color="${c}" stop-opacity="0"/></radialGradient><circle cx="${x}" cy="${y}" r="${r}" fill="url(#${i})"/>`};
const grad=(x,y,w,h,a,b)=>{const i=uid();return `<linearGradient id="${i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${a}"/><stop offset="1" stop-color="${b}"/></linearGradient><rect x="${x}" y="${y}" width="${w}" height="${h}" fill="url(#${i})"/>`};
const clip=(d,c)=>{const i=uid();return `<clipPath id="${i}"><path d="${d}"/></clipPath><g clip-path="url(#${i})">${c}</g>`};

function olho(x,y,w,h,o){
  if(o.pisca) return LN(`M${x-w} ${y}Q${x} ${y+h*.7} ${x+w} ${y}`,INK,10);
  const [dx,dy]=o.olhar||[0,0], d=`M${x-w} ${y}Q${x} ${y-h*1.75} ${x+w} ${y}Q${x} ${y+h*1.55} ${x-w} ${y}z`, r=h*(o.susto?.52:.72);
  return `<path d="${d}" fill="#fffaf0"/>`+clip(d,`<path d="M${x-w} ${y-h*1.3}h${2*w}v${h*.75}h${-2*w}z" fill="#c9c3dd" opacity=".7"/>`+C(x+dx,y+dy,r,o.iris||'#4b2a1a',5)+C(x+dx,y+dy,r*.45,INK)+C(x+dx-r*.35,y+dy-r*.4,r*.28,'#fff'))+
  LN(`M${x-w-3} ${y+2}Q${x} ${y-h*1.85} ${x+w+3} ${y+2}`,INK,12)+LN(`M${x-w*.6} ${y+h*.72}Q${x} ${y+h*.98} ${x+w*.6} ${y+h*.72}`,INK,4);
}
function cachos(L,cor,luz){return L.map(([x,y,r])=>C(x,y,r+8,INK)).join('')+L.map(([x,y,r])=>C(x,y,r,cor)).join('')+L.map(([x,y,r])=>LN(`M${x-r*.55} ${y-r*.1}Q${x-r*.3} ${y-r*.65} ${x+r*.3} ${y-r*.55}`,luz,6)).join('')}

// Davi: origem na base do pescoço
function davi(o={}){
  const luz=o.luz??0, face='M-122 -270C-130 -165 -104 -78 -52 -42Q0 -14 52 -42C104 -78 130 -165 122 -270C120 -380 -120 -380 -122 -270z';
  const corpo=`M-62 -22C-120 0 -215 20 -250 95C-280 170 -290 420 -295 700H295C290 420 280 170 250 95C215 20 120 0 62 -22z`;
  let s='';
  s+=cachos([[-128,-300,48],[-100,-365,54],[-42,-405,58],[28,-410,58],[92,-370,54],[128,-305,46],[-138,-240,34],[138,-245,32]],'#231637','#4c3a78');
  s+=P(corpo,'#3f5fc4')+clip(corpo,`<path d="M40 -40C120 60 110 300 90 720H400V-40z" fill="#2a3f92"/>`+(luz?`<path d="M-300 60C-262 60 -236 240 -248 720H-330V60z" fill="${AMB}" opacity="${.75*luz}"/>`:''));
  s+=P('M-54 -90V-4Q0 46 54 -4V-90z',PELE_S);
  s+=P('M-64 -24L-6 44L-66 100L-112 2z','#5b7be0')+P('M64 -24L6 44L66 100L112 2z','#4a67c9');
  s+=LN('M0 48V700',INK,6)+[150,270,390].map(y=>C(0,y,9,'#c9d3ff',5)).join('');
  s+=P('M82 160h118v120q-59 30-118 0z','#3553b4',6)+R(-206,170,130,50,'#f3e9d2',6,6)+TX(-141,207,'DAVI',36,INK,'font-family="Anton"');
  s+=P('M-120 -235C-160 -262 -172 -170 -114 -162z',PELE)+P('M120 -235C160 -262 172 -170 114 -162z',PELE_S);
  s+=P(face,PELE)+clip(face,`<path d="M30 -420C96 -300 84 -200 58 -150C76 -100 50 -50 0 -8H200V-420z" fill="${PELE_S}" opacity=".75"/>`+(luz?`<path d="M-140 -330C-104 -250 -100 -140 -60 -58L-90 -30H-160z" fill="${AMB}" opacity="${.8*luz}"/>`:''));
  s+=C(-78,-138,20,'#d9683f55')+C(74,-138,18,'#b04a3a44');
  const sb=o.susto?-24:0, tr=o.medo?12:0;
  s+=olho(-54,-196,35,25,o)+olho(54,-196,35,25,o);
  s+=LN(`M-94 ${-252+sb+tr}Q-60 ${-276+sb} -22 ${-256+sb-tr}`,'#231637',18)+LN(`M94 ${-252+sb+tr}Q60 ${-276+sb} 22 ${-256+sb-tr}`,'#231637',18);
  s+=LN('M4 -184Q22 -140 12 -130Q-2 -120 -16 -130',INK,7);
  const b=o.boca||'fecha';
  s+= b=='fecha'?LN('M-30 -84Q2 -76 34 -90',INK,9): b=='o'?P('M-20 -86Q0 -112 20 -86Q24 -54 0 -52Q-24 -54 -20 -86z','#4a1626',8): LN('M-34 -76Q-14 -96 4 -82T38 -84',INK,9);
  s+=cachos([[-104,-318,34],[-62,-342,40],[-10,-350,42],[44,-346,40],[92,-322,34]],'#231637','#5a4690');
  if(o.suor) s+=P(`M100 ${-250+o.suor}q-20 36 0 44q20 -8 0 -44z`,'#9fd4ff',6);
  return s;
}
// Dona Célia: pulseira azul sempre à vista. palida 0..1
function celia(o={}){
  const k=o.palida||0, pele=mix('#d39a76','#dcc9c4',k), som=mix('#a56a55','#a98d9c',k), V='#8a2347', V2='#5b1433';
  const face='M-108 -270C-114 -165 -94 -84 -44 -44Q0 -18 44 -44C94 -84 114 -165 108 -270C104 -372 -104 -372 -108 -270z';
  const corpo='M-54 -22C-110 4 -190 18 -222 100C-246 200 -250 420 -258 700H258C250 420 246 200 222 100C190 18 110 4 54 -22z';
  let s=P('M0 -500C78 -500 92 -440 80 -400C70 -350 -70 -350 -80 -400C-92 -440 -78 -500 0 -500z','#4a2b33')+LN('M-46 -430Q-24 -478 26 -476','#a8909a',7)+LN('M-20 -400Q30 -420 54 -450','#2e1820',6);
  s+=P('M-130 -190C-176 -450 176 -450 130 -190C122 -150 -122 -150 -130 -190z','#4a2b33');
  s+=P(corpo,V)+clip(corpo,`<path d="M30 -40C90 100 90 400 70 720H400V-40z" fill="${V2}"/>`);
  s+=P('M-46 -90V0Q0 60 46 0V-90z',som)+P('M-54 -22L0 84L-70 130L-112 6z','#a5335a')+P('M54 -22L0 84L70 130L112 6z','#7a1f42');
  s+=[-40,-20,0,20,40].map((x,i)=>C(x,40+[0,12,17,12,0][i],10,'#f3ead8',4)).join('');
  s+=P(face,pele)+clip(face,`<path d="M26 -420C84 -300 76 -200 50 -150C66 -100 44 -50 0 -8H200V-420z" fill="${som}" opacity=".7"/>`);
  s+=C(-112,-150,14,'#3aa0ff',6)+C(112,-150,14,'#3aa0ff',6);
  const sb=o.susto?-20:0;
  s+=olho(-48,-196,32,21,{...o,iris:'#5a4a2a'})+olho(48,-196,32,21,{...o,iris:'#5a4a2a'});
  s+=LN(`M-86 ${-244+sb+8}Q-52 ${-272+sb} -20 ${-246+sb+(o.brava?14:-4)}`,'#4a2b33',11)+LN(`M86 ${-244+sb+8}Q52 ${-272+sb} 20 ${-246+sb+(o.brava?14:-4)}`,'#4a2b33',11);
  s+=LN('M2 -184Q16 -142 8 -134Q-4 -126 -14 -134',INK,6)+LN('M-74 -150Q-60 -120 -52 -104',som,6)+LN('M74 -150Q60 -120 52 -104',INK,4,'opacity=".5"');
  const m=o.fala||0; const lab=mix('#a5283f','#a77f93',k);
  s+= m>.12?P(`M-30 -84Q0 ${-98-m*8} 30 -84Q${22} ${-70+m*34} 0 ${-66+m*36}Q-22 ${-70+m*34} -30 -84z`,'#3d0f22',8)+LN('M-30 -84Q0 -100 30 -84',lab,9): P('M-32 -82Q-12 -98 0 -88Q12 -98 32 -82Q0 -60 -32 -82z',lab,6)+LN('M-32 -82Q0 -76 32 -82',INK,5);
  s+=P('M-122 -215C-150 -420 150 -420 122 -215C112 -262 74 -304 -24 -318C-60 -304 -104 -268 -122 -215z','#4a2b33')+LN('M-92 -300Q-50 -362 10 -366','#a8909a',9)+LN('M-24 -318Q50 -340 96 -300','#2e1820',6);
  return s;
}
// Chave: argola na origem, dentes para baixo
function chave(o={}){
  const y='#ffcf5a', d='#c98414';
  let s=''; if(o.et!==false) s+=LN('M-40 20Q-90 60 -84 104',INK,12)+LN('M-40 20Q-90 60 -84 104','#e8ddc4',5)+G(-84,100,1,P('M-70 26L-44 0H44L70 26V122H-70z','#f6ecd2',8)+C(0,20,9,INK)+TX(0,104,'304',72,'#8d1b2f','font-family="CaveatBrush"'),o.gira||0);
  s+=P('M-13 50h26v232h-26z',y)+P('M13 190h50v26h-22v18h22v34h-50z',y)+P('M2 54h9v224h-9z',d,0);
  s+=`<path fill-rule="evenodd" d="M0 -66a62 62 0 1 1 -.1 0zM0 -30a26 26 0 1 0 .1 0z" fill="${y}" stroke="${INK}" stroke-width="9"/>`+LN('M-40 -14Q-34 -44 -6 -50','#fff3c4',8)+P('M-24 52h48v18h-48z',y,7);
  return s;
}
// Mão segurando algo na origem (pinça); o braço desce
function mao(p=PELE,ps=PELE_S,manga='#3f5fc4',o={}){
  let s=limb(o.pulseira?'M110 200L60 1000':'M110 200L250 520',112,manga)+limb('M95 165L128 240',74,p);
  if(o.pulseira) s+=LN('M76 232Q130 238 156 192',INK,34)+LN('M76 232Q130 238 156 192','#dfe6ff',18)+C(112,226,22,'#2f9dff',8)+C(106,219,7,'#d6efff');
  s+=P('M30 40C70 10 140 30 146 90C152 150 140 190 96 200C50 206 24 170 20 120z',p);
  s+=limb('M92 160L26 158',36,ps)+limb('M100 122L14 120',40,p)+limb('M104 80L10 82',42,p);
  s+=limb('M112 46Q56 6 10 10',42,p)+limb('M58 150Q-24 110 -14 34',40,p)+LN('M-24 44Q-22 30 -10 28','#e0a784',6);
  return s;
}
function azulejo(x,y,w,h,c1='#2c3f8f',c2='#6f8ce0'){const i=uid();return `<pattern id="${i}" width="90" height="90" patternUnits="userSpaceOnUse" x="${x}" y="${y}"><rect width="90" height="90" fill="${c1}"/><path d="M45 6L84 45L45 84L6 45z" fill="none" stroke="${c2}" stroke-width="6"/><circle cx="45" cy="45" r="13" fill="${c2}"/><path d="M0 0h90v90" fill="none" stroke="${INK}" stroke-width="4" opacity=".6"/></pattern>`+R(x,y,w,h,`url(#${i})`)}
function interfone(o={}){ // painel 480x760
  let s=R(0,0,480,760,'#565d8e',12,26)+R(26,26,428,708,'#3a3f6e',6,14);
  for(let r=0;r<4;r++)for(let c=0;c<3;c++){const x=66+c*124,y=170+r*108,n=(4-r)*100+c+1;s+=R(x,y,100,78,'#cfd3ea',7,10)+TX(x+50,y+56,n,44,'#23264e','font-family="Anton"')}
  for(let i=0;i<5;i++)s+=LN(`M120 ${60+i*18}H360`,INK,7);
  const a=o.luz||0; s+=(a?brilho(240,660,330,a):'')+R(180,622,120,76,a?mix('#4d4f75',AMB,a):'#4d4f75',8,12);
  return s;
}
function porta(x,n,o={}){const y=o.y||620;
  return R(x-24,y-24,408,924,'#2a2558',9)+R(x,y,360,900,o.cor||'#5a3f86',9)+[[40,60,280,300],[40,420,280,400]].map(a=>R(x+a[0],y+a[1],a[2],a[3],'#4a3273',7,8)).join('')+R(x+115,y+130,130,76,'#e6cf8e',7,8)+TX(x+180,y+190,n,58,INK,'font-family="Anton"')+C(x+318,y+470,19,'#d8a748',7)+
  R(x+130,y-120,100,26,'#20183f',6)+brilho(x+180,y-80,250,.28,'#b9a8ff')}
function planta(x,y,s=1){return G(x,y,s,[-70,-35,0,35,70].map((a,i)=>G(0,-90,1,P('M0 0C-50 -90 -34 -200 0 -260C34 -200 50 -90 0 0z',i%2?'#1f7a6a':'#2a9a80')+LN('M0 -10V-220',INK,5),a)).join('')+P('M-80 -110H80L58 40H-58z','#a4533f')+R(-92,-130,184,40,'#bf664c'))}
function armario(x,y,o={}){return (o.luz?brilho(x+230,y+450,620,o.luz)+R(x-14,y+10,16,880,AMB,0)+R(x+458,y+10,16,880,AMB,0):'')+R(x,y,460,900,'#5b3527',12)+R(x-18,y-34,496,54,'#74462f',10)+R(x+26,y+50,196,790,'#6b402d',8)+R(x+238,y+50,196,790,'#6b402d',8)+[70,470].map(k=>R(x+54,y+k+10,140,330,'#4e2c20',6)+R(x+266,y+k+10,140,330,'#4e2c20',6)).join('')+C(x+204,y+450,13,'#d8a748',6)+C(x+256,y+450,13,'#d8a748',6)+LN(`M${x+70} ${y+130}l40 -50M${x+300} ${y+560}l50 -60`,'#8a5a42',7)}
function telefone(){return P('M-54 -190C-110 -190 -112 -60 -70 -46L-46 -60C-60 -20 -60 30 -46 66L-70 54C-112 66 -110 200 -54 200C10 200 20 130 16 0C20 -130 10 -190 -54 -190z','#e8e2f4',10)+LN('M-20 -140Q-4 -60 -6 10','#fff',9)}
