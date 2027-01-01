// Biblioteca de desenho 2D do canal. Tudo devolve texto SVG num palco de 1080x1920.
// Personagens têm a origem (x,y) no chão, entre os pés. s = escala.
const L = '#2B1720', W = 1080, H = 1920;
const COR = { creme:'#FFF1D6', amarelo:'#FFC229', vermelho:'#D9402B', azul:'#4FB3C6', verde:'#7BD65B',
  roxo:'#6B3F8F', teal:'#2F7F86', pano:'#E6C592', caramelo:'#D9883A', pele:'#B9794A' };
window.COR = COR;
const clamp = (v, a=0, b=1) => Math.max(a, Math.min(b, v));
const suave = v => { v = clamp(v); return v*v*(3-2*v); };
const entre = (a, b, v) => a + (b-a)*suave(v);
// 0 -> passa de 1 -> 1, em ~0,3 s. Receber segundos desde o evento.
const pop = t => t <= 0 ? 0 : t >= .32 ? 1 : 1 + 2.7*Math.pow(t/.32-1,3) + 1.7*Math.pow(t/.32-1,2);
const onda = (t, hz=1, amp=1) => Math.sin(t*hz*2*Math.PI)*amp;
const treme = (t, amp=6) => `translate(${onda(t,13,amp)} ${onda(t,17,amp*.7)})`;
// Entra de lado (dx px fora do lugar) e passa um pouco do ponto antes de parar.
const entraDe = (t,dx,c) => `<g transform="translate(${dx*(1-pop(t*.7))} 0)">${c}</g>`;
// Pulo com peso: agacha, sobe, cai, amassa e volta. (x,chao) = ponto dos pés. Antes de t=0 fica parado.
function saltar(t,alt,x,chao,c) {
  const ag=.14, ar=.5; let dy=0, a=0;
  if (t>0 && t<ag) a = Math.sin(t/ag*Math.PI/2)*.14;
  else if (t>=ag && t<ag+ar) { const k=(t-ag)/ar; dy = -alt*4*k*(1-k); a = -.08*Math.abs(1-2*k); }
  else if (t>=ag+ar) { const u=t-ag-ar; a = .18*Math.exp(-u*9)*Math.cos(u*22); }
  return `<g transform="translate(${x} ${chao+dy}) scale(${1+a} ${1-a}) translate(${-x} ${-chao})">${c}</g>`;
}
const g = (tr, ...c) => `<g transform="${tr}">${c.join('')}</g>`;
const st = (w=12) => `stroke="${L}" stroke-width="${w}" stroke-linejoin="round" stroke-linecap="round"`;
const ret = (x,y,w,h,f,r=14,sw=12) => `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${r}" fill="${f}" ${sw?st(sw):''}/>`;
const bola = (x,y,r,f,sw=12,ry) => `<ellipse cx="${x}" cy="${y}" rx="${r}" ry="${ry||r}" fill="${f}" ${sw?st(sw):''}/>`;
const forma = (d,f,sw=12) => `<path d="${d}" fill="${f}" ${sw?st(sw):''}/>`;
const risco = (d,sw=12,c=L) => `<path d="${d}" fill="none" stroke="${c}" stroke-width="${sw}" stroke-linecap="round" stroke-linejoin="round"/>`;
// Braço ou perna: contorno grosso por baixo, cor por cima.
const membro = (d,c,w=34) => risco(d,w+22)+risco(d,w,c);

// ---------- Texto (encolhe sozinho para caber) ----------
const _cx = document.createElement('canvas').getContext('2d');
const larg = (txt, tam) => { _cx.font = `${tam}px Lilita`; return _cx.measureText(txt).width; };
const caber = (txt, tam, max) => Math.min(tam, tam*max/larg(txt,tam));
const esc = s => String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;');
const texto = (txt,x,y,tam,cor='#fff',sw=tam*.26,anc='middle') =>
  `<text x="${x}" y="${y}" font-family="Lilita" font-size="${tam}" text-anchor="${anc}" fill="${cor}" ${sw?`stroke="${L}" stroke-width="${sw}" stroke-linejoin="round" paint-order="stroke"`:''}>${esc(txt)}</text>`;
function manchete([a,b], t) {
  const ta = caber(a,104,900), tb = b ? caber(b,118,930) : 0;
  return g(`translate(540 270) rotate(-1.5) scale(${pop(t+.1)})`, texto(a,0,-30,ta,COR.creme), b?texto(b,0,84,tb,COR.amarelo):'');
}
function etiqueta(txt,x,y,t,{cor=COR.amarelo,letra=L,tam=68,gira=-3}={}) {
  const w = larg(txt,tam)+64;
  // Nunca sai da tela.
  x = clamp(x, w/2+30, W-w/2-30);
  return g(`translate(${x} ${y}) rotate(${gira}) scale(${pop(t)})`, ret(-w/2,-tam*.78,w,tam*1.5,cor,16,10), texto(txt,0,tam*.33,tam,letra,0));
}
function balao(linhas,x,y,t,{ponta=[0,150],tam=76}={}) {
  const w = Math.max(...linhas.map(l=>larg(l,tam)))+90, h = linhas.length*tam*1.08+60;
  x = clamp(x, w/2+30, W-w/2-30);
  return g(`translate(${x} ${y}) scale(${pop(t)})`,
    forma(`M-34 ${h/2-8}L${ponta[0]} ${h/2+ponta[1]}L34 ${h/2-8}Z`,COR.creme,10), ret(-w/2,-h/2,w,h,COR.creme,36,10),
    forma(`M-28 ${h/2-10}L28 ${h/2-10}L24 ${h/2+6}L-22 ${h/2+6}Z`,COR.creme,0),
    ...linhas.map((l,i)=>texto(l,0,-h/2+30+tam*.86+i*tam*1.08,tam,i===linhas.length-1&&i?COR.vermelho:L,0)));
}

// ---------- Rosto ----------
// olhos: normal feliz bravo susto triste fechado | boca: fala (segue a voz) sorriso riso aberta reta triste costurada brava
function olhos(tipo,d,r,t,olhar=0) {
  const um = s => {
    const x = s*d;
    if (tipo==='feliz') return risco(`M${x-r*.8} ${r*.3}Q${x} ${-r} ${x+r*.8} ${r*.3}`,10);
    if (tipo==='fechado' || (tipo!=='susto' && t%3.1<.12)) return risco(`M${x-r*.8} 0Q${x} ${r*.5} ${x+r*.8} 0`,10);
    const sob = tipo==='bravo' ? risco(`M${x-s*r*1.2} ${-r*.75}L${x+s*r*1.2} ${-r*1.65}`,13)
      : tipo==='triste' ? risco(`M${x-s*r} ${-r*1.9}L${x+s*r} ${-r*1.25}`,12) : '';
    const R = tipo==='susto' ? r*1.18 : r;
    return bola(x,0,R,'#fff',9)+bola(x+olhar*r*.35,3,r*(tipo==='susto'?.28:.45),L,0)+sob;
  };
  return um(-1)+um(1);
}
let _vol = 0; // volume da voz neste quadro, de 0 a 1
const voz = () => _vol;
function boca(tipo,w) {
  switch (tipo) {
    case 'fala': return _vol<.12 ? risco(`M${-w*.7} 6H${w*.7}`,9) : bola(0,w*.25,w*(.45+.25*_vol),'#8E1F2C',9,w*(.15+.6*_vol));
    case 'riso': return forma(`M${-w} -8H${w}Q${w*.8} ${w*1.1} 0 ${w*1.1}Q${-w*.8} ${w*1.1} ${-w} -8Z`,'#8E1F2C',9);
    case 'aberta': return bola(0,w*.3,w*.5,'#8E1F2C',9,w*.72);
    case 'reta': return risco(`M${-w*.7} 6H${w*.7}`,9);
    case 'triste': return risco(`M${-w*.8} 20Q0 ${-w*.5} ${w*.8} 20`,10);
    case 'brava': return risco(`M${-w*.8} 20Q0 ${-w*.3} ${w*.8} 20`,12);
    case 'costurada': return risco(`M${-w} 6H${w}`,7)+[-.7,-.25,.2,.65].map(i=>risco(`M${i*w} -6V18`,6)).join('');
    default: return risco(`M${-w*.9} 0Q0 ${w*.9} ${w*.9} 0`,10);
  }
}
const lagrimas = (d,t) => [0,1].flatMap(i=>[-1,1].map(s=>{const k=(t*.9+i*.5)%1; return `<g opacity="${1-k*.6}">${bola(s*(d+k*16),18+k*110,12,'#63CDEE',7,19)}</g>`;})).join('');
const gotaSuor = (x,y,t) => g(`translate(${x} ${y+(t%1)*40})`, forma('M0 -28Q24 6 0 16Q-24 6 0 -28Z','#63CDEE',8));

// ---------- Personagens ----------
// Braços em graus: 0 = caído, 90 = aberto, 160 = para cima. anda = true balança as pernas.
const braco = (s,ang,len,x,y) => { const a = ang*Math.PI/180; return [s*(x+Math.sin(a)*len), y+Math.cos(a)*len]; };

function tonho({x=540,y=1700,s=1,t=0,olho='normal',bocaT='costurada',bE=20,bD=20,anda=false,pulo=0,olhar=0,gira=0,roupa='',mao=''}={}) {
  const p = anda ? onda(t,2,38) : 0, b = anda ? Math.abs(onda(t,2,14)) : onda(t,.6,4);
  const [ex,ey] = braco(-1,bE,150,84,-330), [dx,dy] = braco(1,bD,150,84,-330);
  const corpoY = -b - pulo;
  return g(`translate(${x} ${y}) scale(${s}) rotate(${gira})`,
    g(`translate(0 ${-pulo})`,
      membro(`M-44 -170L${-46+p} -40`,COR.teal,46), membro(`M44 -170L${46-p} -40`,COR.teal,46),
      forma(`M${-94+p} 0Q${-94+p} -52 ${-46+p} -52H${-14+p}V0Z`,'#7A4526',11), forma(`M${94-p} 0Q${94-p} -52 ${46-p} -52H${14-p}V0Z`,'#7A4526',11)),
    g(`translate(0 ${corpoY})`,
      membro(`M-84 -330L${ex} ${ey}`,'#E2622B',42), bola(ex,ey,30,COR.pano,11),
      membro(`M84 -330L${dx} ${dy}`,'#E2622B',42),
      forma('M-98 -370H98L116 -150Q0 -120 -116 -150Z','#E2622B'),
      risco('M-98 -330H98M-60 -368V-300M60 -368V-300',7,'#F5A13A'),
      forma('M-72 -300H72L104 -262L116 -150Q0 -120 -116 -150L-104 -262Z',COR.teal),
      bola(-66,-296,13,COR.amarelo,7), bola(66,-296,13,COR.amarelo,7), ret(-40,-256,80,62,COR.teal,14,8),
      mao ? g(`translate(${dx} ${dy})`,mao) : '', bola(dx,dy,30,COR.pano,11),
      // cabeça
      g(`translate(0 -510) rotate(${onda(t,.5,2)})`,
        [-120,-70,-10,50,105].map((h,i)=>risco(`M${h*.6} -118Q${h} -190 ${h*1.15} ${-160+Math.abs(h)*.35}`,40)).join(''),
        [-120,-70,-10,50,105].map(h=>risco(`M${h*.6} -118Q${h} -190 ${h*1.15} ${-160+Math.abs(h)*.35}`,20,'#8A4B22')).join(''),
        bola(0,0,150,COR.pano,13,140), bola(-96,42,24,'#EE9A76',0,16), bola(96,42,24,'#EE9A76',0,16),
        risco('M-4 -116V-62M-22 -102H16M-22 -78H16',7,'#7A4526'),
        g('translate(0 -14)',olhos(olho,54,34,t,olhar)), g('translate(0 62)',boca(bocaT,44)), roupa),
      forma('M0 -374L-54 -404V-344ZM0 -374L54 -404V-344Z',COR.amarelo,10), bola(0,-374,15,COR.amarelo,8)));
}

function caramelo({x=300,y=1700,s=1,t=0,olho='normal',corre=false,vira=1,lingua=true,pulo=0}={}) {
  const p = corre ? onda(t,3.5,42) : 0, rabo = onda(t,corre?4:2.2,16);
  const perna = (px,d,c) => membro(`M${px} -120L${px+d} -24`,c,34);
  return g(`translate(${x} ${y-pulo-(corre?Math.abs(onda(t,3.5,18)):0)}) scale(${s*vira} ${s})`,
    perna(-96,-p,'#A9642A'), perna(74,p,'#A9642A'),
    g(`rotate(${rabo} -130 -190)`, membro('M-128 -190Q-200 -210 -192 -296',COR.caramelo,26)),
    forma('M-130 -220Q0 -250 110 -226Q150 -170 104 -112Q0 -86 -112 -110Q-160 -150 -130 -220Z',COR.caramelo),
    forma('M20 -106Q80 -150 122 -150Q118 -110 90 -104Z','#F6D9A8',0),
    perna(-60,p,COR.caramelo), perna(106,-p,COR.caramelo),
    g(`translate(130 -300) rotate(${onda(t,.8,3)})`,
      lingua ? forma('M58 48Q66 104 86 98Q102 90 90 44Z','#F07C8E',8) : '',
      forma('M-76 -50Q-10 -116 66 -62L128 -18Q150 10 120 38Q60 66 -6 62Q-84 40 -76 -50Z',COR.caramelo),
      bola(126,-10,20,L,0,16), g('translate(34 -26) scale(.8)',olhos(olho,26,24,t,.6)),
      forma('M-70 -60Q-124 -40 -112 50Q-76 66 -54 10Z','#8A4B22')));
}

const chinelo = (gira=0,s=1) => g(`rotate(${gira}) scale(${s})`, forma('M-46 -20Q-60 -170 0 -186Q62 -176 48 -40Q40 70 0 74Q-38 70 -46 -20Z','#6CC5D6'), risco('M-40 -50Q-6 -76 0 -132Q10 -76 42 -54',16,COR.vermelho));
function vo({x=540,y=1700,s=1,t=0,olho='bravo',bocaT='brava',bE=30,bD=150,temChinelo=true}={}) {
  const [ex,ey] = braco(-1,bE,160,72,-390), [dx,dy] = braco(1,bD+(temChinelo?onda(t,2.4,9):0),160,72,-390);
  return g(`translate(${x} ${y+onda(t,.7,4)}) scale(${s})`,
    bola(-44,-6,44,'#8B8790',10,20), bola(44,-6,44,'#8B8790',10,20),
    temChinelo ? g(`translate(${dx} ${dy})`, chinelo(20+onda(t,2.4,12),.95)) : '',
    membro(`M-72 -390L${ex} ${ey}`,COR.roxo,44), membro(`M72 -390L${dx} ${dy}`,COR.roxo,44),
    bola(ex,ey,28,COR.pele,10), bola(dx,dy,28,COR.pele,10),
    forma('M-82 -430H82L150 -24Q0 6 -150 -24Z',COR.roxo), forma('M-52 -310H52L80 -70Q0 -50 -80 -70Z',COR.creme,10),
    bola(0,-676,48,'#DAD7DF',11), bola(0,-540,118,'#DAD7DF',12,116), bola(0,-520,100,COR.pele,10,100),
    g('translate(0 -536)',olhos(olho,42,30,t)), g('translate(0 -464)',boca(bocaT,32)));
}

// ---------- Fundos ----------
const grad = (id,a,b) => `<defs><linearGradient id="${id}" x2="0" y2="1"><stop stop-color="${a}"/><stop offset="1" stop-color="${b}"/></linearGradient></defs><rect x="-60" y="-60" width="1200" height="2040" fill="url(#${id})"/>`;
let _n = 0;
const fundo = {
  raios: (t,a=COR.roxo,b='#C77A92') => { let r=''; for(let i=0;i<14;i++){const A=(i*360/14+t*6)*Math.PI/180,B=A+.2; r+=`<path d="M540 1100L${540+2200*Math.cos(A)} ${1100+2200*Math.sin(A)}L${540+2200*Math.cos(B)} ${1100+2200*Math.sin(B)}Z" fill="#fff" opacity=".13"/>`;} return grad('f'+_n++,a,b)+r; },
  quarto: (t,a='#E3A3AE',b='#F0C2B4',noite=false) => grad('f'+_n++,noite?'#3D2C5E':a,noite?'#5D4676':b)+Array.from({length:10},(_,i)=>`<rect x="${i*120-20}" y="-60" width="58" height="1640" fill="#fff" opacity="${noite?.05:.14}"/>`).join('')+forma('M-60 1560H1140V1990H-60Z','#8A4B2A')+[1660,1760,1860].map(y=>risco(`M-60 ${y}H1140`,6,'#6B3719')).join(''),
  campo: t => grad('f'+_n++,'#52B5A4','#F5EFA0')+[-40,200,440,680,920,1120].map((x,i)=>forma(`M${x} 1360V1240`,'none')+ret(x-22,1330,44,110,'#8A4B22',4,10)+[0,1,2].map(j=>forma(`M${x-150+j*18} ${1350-j*130}L${x} ${1120-j*130}L${x+150-j*18} ${1350-j*130}Z`,i%2?'#2F7D4F':'#3E9A5E',10)).join('')).join('')+forma('M-60 1430Q540 1370 1140 1430V1990H-60Z','#7FB347')+forma('M-60 1600Q500 1530 1140 1610V1790Q540 1720 -60 1790Z','#E8C98C',8),
  cozinha: t => grad('f'+_n++,'#8ED0C8','#D9EFD8')+Array.from({length:8},(_,i)=>risco(`M${i*160-20} 700V1560`,4,'#ffffff88')).join('')+[700,860,1020,1180,1340].map(y=>risco(`M-60 ${y}H1140`,4,'#ffffff88')).join('')+forma('M-60 1560H1140V1990H-60Z','#D9A06B')+risco('M-60 1700H1140M-60 1850H1140',6,'#B97F4E'),
  planta: t => grad('f'+_n++,'#1D5C86','#123C63')+Array.from({length:12},(_,i)=>risco(`M${i*100} 560V1980`,2,'#ffffff30')).join('')+Array.from({length:15},(_,i)=>risco(`M0 ${560+i*100}H1080`,2,'#ffffff30')).join(''),
  noite: t => grad('f'+_n++,'#231a3d','#4a3568')+Array.from({length:22},(_,i)=>`<circle cx="${(i*197)%1080}" cy="${560+(i*131)%560}" r="${3+i%3}" fill="#fff" opacity="${.4+.4*Math.sin(t*3+i)}"/>`).join('')+forma('M-60 1560H1140V1990H-60Z','#4d2d2a'),
};
const camera = (k,z0,z1,cx,cy,c) => { const z=entre(z0,z1,k); return g(`translate(${cx} ${cy}) scale(${z}) translate(${-cx} ${-cy})`,c); };

// ---------- Realista: fotos da pasta fotos/ e vídeos da pasta clipes/ ----------
// foto('a.jpg', k, {z0,z1,x0,x1,y0,y1}): câmera lenta sobre a imagem. x e y vão de -1 a 1 (borda a borda).
function foto(nome,k,{z0=1.06,z1=1.2,x0=0,x1=0,y0=0,y1=0,t=0,treme:tr=0}={}) {
  const z=z0+(z1-z0)*k, fx=(z-1)*540, fy=(z-1)*960, x=(x0+(x1-x0)*k)*fx, y=(y0+(y1-y0)*k)*fy;
  return `<g transform="translate(${540-x+onda(t,13,tr)} ${960-y+onda(t,17,tr*.7)}) scale(${z}) translate(-540 -960)"><image href="/pasta/fotos/${nome}" width="1080" height="1920" preserveAspectRatio="xMidYMid slice"/></g>`;
}
// clipe('a.mp4', segundos): quadro do vídeo; no fim, segura o último.
function clipe(nome,s) {
  const n = CLIPES[nome]; if (!n) throw Error(`clipe "${nome}" não está em clipes/`);
  return `<image href="/pasta/.clipes/${nome}/${String(clamp(Math.floor(s*30)+1,1,n)).padStart(5,'0')}.jpg" width="1080" height="1920"/>`;
}
const poeira = (t,n=18) => Array.from({length:n},(_,i)=>`<circle cx="${(i*211+t*(12+i%5*6))%1140-30}" cy="${(i*397+1900-t*(18+i%4*9))%1920}" r="${2+i%4}" fill="#fff" opacity="${.15+.12*Math.sin(t*2+i)}"/>`).join('');
// Escurece em cima para a manchete e a legenda se lerem sobre qualquer foto.
const sombraTopo = () => `<defs><linearGradient id="st" x2="0" y2="1"><stop stop-color="#000" stop-opacity=".62"/><stop offset="1" stop-color="#000" stop-opacity="0"/></linearGradient></defs><rect width="1080" height="760" fill="url(#st)"/>`;

// ---------- Quadro ----------
function legenda(t) {
  const b = TEMPO.legendas.find((l,i)=>t>=l.ini && t<(TEMPO.legendas[i+1]?.ini ?? 1e9));
  if (!b || t > b.fim+.5) return '';
  const tam = caber(b.palavras.map(p=>p.w).join(' '),68,900);
  const atual = b.palavras.filter(p=>t>=p.ini).length-1;
  return `<text x="540" y="485" font-family="Lilita" font-size="${tam}" text-anchor="middle" stroke="${L}" stroke-width="${tam*.28}" stroke-linejoin="round" paint-order="stroke" xml:space="preserve">${b.palavras.map((p,i)=>`<tspan fill="${i===atual?'#FFE14A':'#fff'}">${esc(p.w)}</tspan>`).join(' ')}</text>`;
}
const limpo = s => s.toLowerCase().normalize('NFD').replace(/[^a-z0-9]/g,'');
function cena(i,T) {
  const c = TEMPO.cenas[i], t = T-c.ini, d = c.fim-c.ini;
  // desde('palavra') = segundos desde que a palavra foi dita nesta cena (negativo antes)
  const desde = p => { const a = c.palavras.find(x=>limpo(x.w)===limpo(p)); if (!a) throw Error(`cena ${c.id}: a palavra "${p}" não está na fala`); return T-a.ini; };
  const def = CENAS[c.id]; if (!def) throw Error(`falta CENAS["${c.id}"] em cenas.js`);
  return def({t,d,k:clamp(t/d),T,desde}) + (c.manchete ? manchete(c.manchete,t) : '');
}
function quadro(T) {
  _n = 0; _vol = TEMPO.volume[Math.round(T*30)] || 0;
  let i = TEMPO.cenas.findLastIndex(c=>T>=c.ini); if (i<0) i = 0;
  if (VISUAL==='3d') T3.limpa();
  // No 3D só existe um mundo por quadro: o corte é seco.
  const f = VISUAL==='3d' ? 1 : clamp((T-TEMPO.cenas[i].ini)/.16);
  const svg = (i && f<1 ? cena(i-1,T) : '') + `<g opacity="${i?f:1}">${cena(i,T)}</g>` + (TEMPO.cenas[i].legenda===false?'':legenda(T));
  // Nas provas, o vermelho marca onde ficam os botões e o texto do YouTube.
  const guia = PROVAS ? '<g fill="#f00" opacity=".22"><path d="M0 1575H1080V1920H0ZM930 960H1080V1575H930Z"/></g>' : '';
  document.getElementById('p').innerHTML = svg + guia;
  if (VISUAL==='3d') T3.desenha();
}
function capa() { _n = 0; if (VISUAL==='3d') T3.limpa(); document.getElementById('p').innerHTML = CAPA(); if (VISUAL==='3d') T3.desenha(); }
