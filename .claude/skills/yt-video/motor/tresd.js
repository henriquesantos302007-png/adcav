// Biblioteca 3D do canal (Three.js). Mesma ideia da 2D: a cada quadro a cena diz o que aparece e onde.
// 1 unidade = 1 metro de brinquedo; chão em y=0; o personagem olha para +z (a câmera).
import * as THREE from 'three';
const R = Math.PI/180, pal = window.COR;
const canvas = document.getElementById('c');
const rend = new THREE.WebGLRenderer({canvas, antialias:true, preserveDrawingBuffer:true});
rend.setSize(1080,1920,false); rend.shadowMap.enabled = true; rend.shadowMap.type = THREE.PCFSoftShadowMap;
rend.toneMapping = THREE.ACESFilmicToneMapping; rend.toneMappingExposure = 1.15;
const mundo = new THREE.Scene(), cam = new THREE.PerspectiveCamera(34,1080/1920,.1,60);
const ceu = new THREE.HemisphereLight('#fff6e6','#b98f77',1.7), sol = new THREE.DirectionalLight('#fff0d6',3), borda = new THREE.DirectionalLight('#bfe4ff',1.3);
sol.position.set(3,6,5); sol.castShadow = true; sol.shadow.mapSize.set(1024,1024); sol.shadow.radius = 5; sol.shadow.bias = -.0005; sol.shadow.normalBias = .02;
Object.assign(sol.shadow.camera,{left:-5,right:5,top:6,bottom:-3}); borda.position.set(-4,4,-3);
mundo.add(ceu,sol,borda);

// Trama de pano: dá textura sem precisar de imagem.
const trama = (() => { const c = document.createElement('canvas'); c.width=c.height=64; const x=c.getContext('2d');
  for (let i=0;i<64;i++) for (let j=0;j<64;j++) { const v=128+50*Math.sin(i*Math.PI/4)*((j>>2)%2?1:-1)+30*Math.sin(j*Math.PI/4); x.fillStyle=`rgb(${v},${v},${v})`; x.fillRect(i,j,1,1); }
  const t = new THREE.CanvasTexture(c); t.wrapS=t.wrapT=THREE.RepeatWrapping; t.repeat.set(12,8); return t; })();
const _mat = {};
const mat = (cor,tipo='liso') => _mat[cor+tipo] ??= new THREE.MeshPhysicalMaterial(
  tipo==='pano' ? {color:cor,roughness:.95,bumpMap:trama,bumpScale:1.2,sheen:.5,sheenRoughness:.7}
  : tipo==='brilho' ? {color:cor,roughness:.18,clearcoat:1} : tipo==='luz' ? {color:cor,emissive:cor,emissiveIntensity:.9} : {color:cor,roughness:.6});
const m = (geo,cor,[x=0,y=0,z=0]=[],tipo,esc) => { const o = new THREE.Mesh(geo,mat(cor,tipo)); o.position.set(x,y,z); if (esc) o.scale.set(...esc); o.castShadow=o.receiveShadow=true; return o; };
const esf = (r,...a) => m(new THREE.SphereGeometry(r,32,24),...a);
const cap = (r,h,...a) => m(new THREE.CapsuleGeometry(r,h,8,20),...a);
const cil = (r1,r2,h,...a) => m(new THREE.CylinderGeometry(r1,r2,h,64),...a);
const cx = (w,h,d,...a) => { const b=Math.min(w,h,d)*.18, s=new THREE.Shape(), X=w/2-b, Y=h/2-b; // caixa de cantos macios
  s.moveTo(-X,-h/2); s.lineTo(X,-h/2); s.quadraticCurveTo(w/2,-h/2,w/2,-Y); s.lineTo(w/2,Y); s.quadraticCurveTo(w/2,h/2,X,h/2); s.lineTo(-X,h/2); s.quadraticCurveTo(-w/2,h/2,-w/2,Y); s.lineTo(-w/2,-Y); s.quadraticCurveTo(-w/2,-h/2,-X,-h/2);
  const q=Math.min(b*.5,.04), e=new THREE.ExtrudeGeometry(s,{depth:d-2*q,bevelSize:q*.6,bevelThickness:q,bevelSegments:3}); e.translate(0,0,-(d-2*q)/2); return m(e,...a); };
const arco = (r,tubo,ang,cor,pos,gira) => { const o=m(new THREE.TorusGeometry(r,tubo,10,28,ang),cor,pos); o.rotation.z=gira; return o; };
const grupo = (...f) => { const o=new THREE.Group(); o.add(...f); return o; };

// Cada peça é construída uma vez e reaproveitada; só aparece no quadro em que for pedida.
const guarda = new Map(); let conta = {};
function peca(nome, monta) {
  const n = conta[nome] = (conta[nome]||0)+1, k = nome+n;
  if (!guarda.has(k)) { const o = monta(); mundo.add(o); guarda.set(k,o); }
  const o = guarda.get(k); o.visible = true; return o;
}
const por = (o,{x=0,y=0,z=0,s=1,vira=0,inclina=0,tomba=0,amassa=0}) => { o.position.set(x,y,z); o.rotation.set(inclina*R,vira*R,tomba*R); o.scale.set(s*(1+amassa),s*(1-amassa),s*(1+amassa)); return o; };
// Objeto do vídeo: objeto('nome', () => grupo(...peças), {x,y,z,s,vira,inclina,tomba})
const objeto = (nome,monta,o={}) => por(peca(nome,monta),o);

// ---------- Rosto: as mesmas expressões da 2D ----------
const L3 = '#2B1720';
function rosto(r, dx, tam, escR=1) { // r = raio da cabeça
  const z = (x,y) => Math.sqrt(Math.max(.01,r*r-x*x-y*y))*escR, f = {olhos:{},bocas:{},pup:[]}, raiz = new THREE.Group();
  const olho = (nome,fn) => { const a=grupo(fn(-1),fn(1)); f.olhos[nome]=a; raiz.add(a); };
  const aberto = (R0,pr,sobr) => s => { const e=esf(R0,'#ffffff',[s*dx,tam*.35,z(dx,tam*.35)+.006],'brilho',[1,1.08,.4]); const p=esf(R0*pr,'#1a0f14',[0,0,R0*.94],'brilho',[1,1,.5]); f.pup.push(p); e.add(p); const g0=grupo(e); if (sobr) { const c=cap(tam*.13,tam*1.1,'#4a2a18',[s*dx,tam*1.75,z(dx,tam*1.75)+.01]); c.rotation.z=90*R+s*sobr*R; g0.add(c);} return g0; };
  olho('normal',aberto(tam,.5)); olho('bravo',aberto(tam,.5,24)); olho('triste',aberto(tam,.5,-24)); olho('susto',aberto(tam*1.25,.3));
  olho('feliz',s=>arco(tam*.75,tam*.17,Math.PI,L3,[s*dx,tam*.1,z(dx,0)+.01],0)); olho('fechado',s=>arco(tam*.75,tam*.17,Math.PI,L3,[s*dx,tam*.5,z(dx,0)+.01],Math.PI));
  const by=-r*.45, bz=z(0,by)+.005, boca=(n,...o)=>{const a=grupo(...o); a.position.set(0,by,bz); f.bocas[n]=a; raiz.add(a);};
  const B=tam*.95, oval=(e)=>esf(B*.55,'#7c1822',[0,0,-.01],'liso',e);
  const meia=()=>{const s=new THREE.Shape(); s.moveTo(-B,.02); s.lineTo(B,.02); s.absarc(0,.02,B,0,-Math.PI,true); const o=m(new THREE.ExtrudeGeometry(s,{depth:.02,bevelSize:.008,bevelThickness:.008}),'#7c1822'); return o;};
  boca('riso',meia(),esf(B*.5,'#f07c8e',[0,-B*.5,.012],'liso',[1,.6,.4])); boca('sorriso',arco(B,tam*.13,Math.PI*.8,L3,[0,B*.7,0],Math.PI*1.1));
  boca('triste',arco(B,tam*.13,Math.PI*.7,L3,[0,-B*.8,0],Math.PI*.15)); boca('brava',arco(B,tam*.17,Math.PI*.6,L3,[0,-B*.8,0],Math.PI*.2));
  boca('aberta',oval([.9,1.25,.35])); boca('fala',oval([1,1,.35]));
  const reta=()=>{const c=cap(tam*.12,B*1.2,L3); c.rotation.z=90*R; return c;}; boca('reta',reta());
  boca('costurada',reta(),...[-.6,-.2,.2,.6].map(i=>cap(tam*.08,tam*.4,L3,[i*B,0,.008])));
  f.raiz = raiz;
  f.usa = (ol,bo,t,olhar=0) => {
    if (!f.olhos[ol]) throw Error('olho desconhecido: '+ol); if (!f.bocas[bo]) throw Error('boca desconhecida: '+bo);
    const pisca = ['normal','bravo','triste'].includes(ol) && t%3.1<.12, v=voz();
    for (const k in f.olhos) f.olhos[k].visible = k===(pisca?'fechado':ol);
    const fb = bo==='fala' && v<.12 ? 'reta' : bo; for (const k in f.bocas) f.bocas[k].visible = k===fb;
    f.bocas.fala.scale.set(.8+.5*v,.25+1.1*v,1); f.pup.forEach(p=>p.position.x=olhar*tam*.3);
  };
  return f;
}
const bracoDe = (len,r,cor,mao,tipo) => { const a=grupo(cap(r,len,cor,[0,-len/2,0],tipo), esf(r*1.35,mao,[0,-len-r*.6,0],tipo)); return a; };
const respira = (t,hz=.5) => 1+Math.sin(t*hz*6.283)*.012;

// ---------- Personagens ----------
function tonho({x=0,y=0,z=0,s=1,vira=0,inclina=0,tomba=0,amassa=0,t=0,olho='normal',bocaT='costurada',bE=18,bD=18,frenteE=0,frenteD=0,anda=false,olhar=0,cabeca=0}={}) {
  const o = peca('tonho', () => {
    const P='#E6C592', C='#E2622B', J='#2F7F86', g0=new THREE.Group(), u=g0.userData;
    u.pernas = [-1,1].map(l=>{const p=grupo(cap(.085,.26,J,[0,-.17,0],'pano'),esf(.125,'#7A4526',[0,-.4,.05],'pano',[.95,.75,1.35])); p.position.set(l*.13,.49,0); return p;});
    u.corpo = new THREE.Group();
    u.corpo.add(cil(.2,.27,.5,C,[0,.72,0],'pano'), cil(.235,.305,.34,J,[0,.6,0],'pano'), cx(.3,.2,.06,J,[0,.82,.2],'pano'), cx(.16,.12,.03,J,[0,.66,.29],'pano'),
      ...[-1,1].flatMap(l=>{const a=cap(.028,.24,J,[l*.14,.92,.14],'pano'); a.rotation.x=-.5; return [a,esf(.032,pal.amarelo,[l*.13,.87,.245],'brilho')];}),
      ...[-1,1].map(l=>{const c=m(new THREE.ConeGeometry(.075,.15,20),pal.amarelo,[l*.075,.99,.235],'pano'); c.rotation.z=l*90*R; return c;}), esf(.035,pal.amarelo,[0,.99,.25],'pano'));
    u.br = [-1,1].map(l=>{const b=bracoDe(.3,.062,C,P,'pano'); b.position.set(l*.2,.92,0); u.corpo.add(b); return b;});
    u.cab = new THREE.Group(); u.cab.position.y=1.34; u.f=rosto(.4,.15,.088);
    const fio=(a,b,l)=>{const c=cap(.045,l,'#8A4B22',[Math.sin(a)*.37,Math.cos(a)*.37*Math.cos(b)+.01,Math.sin(b)*.2],'pano'); c.rotation.set(b*.8,0,-a*1.25); return c;};
    u.cab.add(esf(.4,P,[0,0,0],'pano',[1.03,.97,1]),u.f.raiz, ...[-1,1].map(l=>(()=>{const c=esf(.058,'#EE9A76',[l*.285,-.1,.262],'pano',[1,.75,.3]); c.rotation.y=l*.82; return c;})()),
      (()=>{const c=cap(.009,.12,'#7A4526',[0,.262,.308]); c.rotation.x=-.7; return c;})(), ...[.23,.285].map(h=>{const c=cap(.008,.05,'#7A4526',[0,h,.33-(h-.23)*.6]); c.rotation.z=90*R; return c;}),
      ...[-.9,-.6,-.3,0,.3,.6,.9].flatMap((a,i)=>[fio(a,.35,.13+.02*(i%3)),fio(a+.12,-.5,.16)]));
    u.corpo.add(u.cab); g0.add(...u.pernas,u.corpo); return g0;
  }), u=o.userData, p=anda?Math.sin(t*12.6)*.6:0;
  por(o,{x,y:y+(anda?Math.abs(Math.sin(t*12.6))*.05:0),z,s,vira,inclina,tomba,amassa}); u.corpo.scale.y=respira(t);
  u.pernas[0].rotation.x=p; u.pernas[1].rotation.x=-p;
  u.br[0].rotation.set(-frenteE*R-p*.7,0,-bE*R); u.br[1].rotation.set(-frenteD*R+p*.7,0,bD*R);
  u.cab.rotation.set(0,cabeca*R,Math.sin(t*3.1)*.03); u.f.usa(olho,bocaT,t,olhar); return o;
}
function caramelo({x=0,y=0,z=0,s=1,vira=0,inclina=0,tomba=0,amassa=0,t=0,olho='normal',corre=false,lingua=true,olhar=0,cabeca=0}={}) {
  const o = peca('caramelo', () => {
    const C='#D9883A', E='#A9642A', g0=new THREE.Group(), u=g0.userData, corpo=cap(.17,.36,C,[0,.44,0]); corpo.rotation.x=90*R;
    const peito=esf(.135,'#F6D9A8',[0,.4,.24],'liso',[1,1,.9]);
    u.p=[[-1,.2],[1,.2],[-1,-.24],[1,-.24]].map(([l,d])=>{const p=grupo(cap(.05,.22,C,[0,-.13,0]),esf(.065,C,[0,-.28,.03],'liso',[1,.7,1.3])); p.position.set(l*.1,.33,d); return p;});
    u.rabo=grupo(cap(.035,.24,C,[0,.14,0])); u.rabo.position.set(0,.55,-.34);
    u.cab=new THREE.Group(); u.cab.position.set(0,.78,.36); u.f=rosto(.21,.085,.05); u.f.raiz.children.forEach(b=>{ if (Object.values(u.f.bocas).includes(b)) b.position.set(0,-.13,.33); });
    u.lingua=esf(.045,'#F07C8E',[0,-.17,.33],'brilho',[.8,1.5,.4]);
    u.cab.add(esf(.21,C),esf(.12,'#F6D9A8',[0,-.06,.2],'liso',[1,.75,1.15]),esf(.042,'#1a0f14',[0,-.005,.345],'brilho',[1.2,.85,.8]),u.f.raiz,u.lingua,
      ...[-1,1].map(l=>{const e=esf(.1,E,[l*.2,.03,0],'liso',[.45,1.5,.9]); e.rotation.z=l*.35; return e;}), (()=>{const c=m(new THREE.TorusGeometry(.15,.022,10,28),pal.vermelho,[0,-.15,-.06]); c.rotation.x=70*R; return c;})());
    g0.add(corpo,peito,...u.p,u.rabo,u.cab); return g0;
  }), u=o.userData, q=corre?Math.sin(t*20)*.9:0;
  por(o,{x,y:y+(corre?Math.abs(Math.sin(t*20))*.1:0),z,s,vira,inclina,tomba,amassa});
  u.p.forEach((p,i)=>p.rotation.x=(i<2?1:-1)*q); u.rabo.rotation.set(-.6,0,Math.sin(t*(corre?26:13))*.5);
  u.cab.rotation.set(0,cabeca*R,Math.sin(t*4)*.05); u.lingua.visible=lingua; u.f.usa(olho,'sorriso',t,olhar); return o;
}
const chineloMalha = () => { const g0=grupo(cap(.085,.2,'#6CC5D6',[0,0,0],'liso',[1,1,.3]),...[-1,1].map(l=>{const c=cap(.014,.11,pal.vermelho,[l*.035,.03,.04]); c.rotation.z=l*.5; return c;})); return g0; };
function vo({x=0,y=0,z=0,s=1,vira=0,inclina=0,tomba=0,amassa=0,t=0,olho='bravo',bocaT='brava',bE=25,bD=150,frenteE=0,frenteD=0,temChinelo=true,olhar=0,cabeca=0}={}) {
  const o = peca('vo', () => {
    const P='#B9794A', V='#6B3F8F', g0=new THREE.Group(), u=g0.userData, perfil=[[.02,1.12],[.15,1.1],[.19,1],[.19,.8],[.27,.45],[.36,.08],[.33,.05]].map(a=>new THREE.Vector2(...a));
    u.br=[-1,1].map(l=>{const b=bracoDe(.3,.062,V,P); b.position.set(l*.18,1,0); return b;});
    u.ch=chineloMalha(); u.ch.position.set(0,-.5,.02); u.br[1].add(u.ch);
    u.cab=new THREE.Group(); u.cab.position.y=1.38; u.f=rosto(.28,.11,.065);
    const coque=esf(.13,'#DAD7DF',[0,.33,-.08]), cab=esf(.3,'#DAD7DF',[0,.045,-.05]);
    u.cab.add(esf(.28,P),cab,coque,u.f.raiz,esf(.04,'#a5683c',[0,-.02,.285]),...[-1,1].map(l=>esf(.05,'#d98a68',[l*.19,-.07,.18],'liso',[1,.7,.4])));
    const av=m(new THREE.CylinderGeometry(.2,.372,.8,24,1,true,-.55,1.1),pal.creme,[0,.5,.012]); av.material=av.material.clone(); av.material.side=THREE.DoubleSide;
    g0.add(m(new THREE.LatheGeometry(perfil,40),V),av,...u.br,u.cab,...[-1,1].map(l=>esf(.1,'#8B8790',[l*.14,.05,.16],'liso',[1,.6,1.5]))); return g0;
  }), u=o.userData;
  por(o,{x,y,z,s,vira,inclina,tomba,amassa}); u.br[0].rotation.set(-frenteE*R,0,-bE*R); u.br[1].rotation.set(-frenteD*R,0,(bD+(temChinelo?Math.sin(t*15)*8:0))*R);
  u.ch.visible=temChinelo; u.cab.rotation.set(0,cabeca*R,Math.sin(t*4)*.03); u.f.usa(olho,bocaT,t,olhar); return o;
}

// ---------- Cenários ----------
const luz = (ceuI,solI,cor='#fff0d6',fundoCor='#cfeae4',nevoa=[9,22]) => { ceu.intensity=ceuI; sol.intensity=solI; sol.color.set(cor); mundo.background=new THREE.Color(fundoCor); mundo.fog=new THREE.Fog(fundoCor,...nevoa); };
const sala = (nome,parede,chao,extra=()=>[]) => peca('sala-'+nome,()=>{ const g0=grupo(m(new THREE.PlaneGeometry(14,9),parede,[0,4,-2.2]),...extra()); const c=m(new THREE.PlaneGeometry(14,12),chao,[0,0,3]); c.rotation.x=-90*R; g0.add(c,cx(14,.16,.06,'#fff6e6',[0,.08,-2.15])); return g0; });
const arvore = (x,z,s) => { const a=grupo(cil(.09,.12,.6,'#8A4B22',[0,.3,0]),...[0,1,2].map(i=>m(new THREE.ConeGeometry(.75-i*.17,.9,24),i%2?'#3E9A5E':'#2F7D4F',[0,.95+i*.5,0]))); a.position.set(x,0,z); a.scale.setScalar(s); return a; };
const cenario = {
  cozinha: () => { luz(1.7,2.8); sala('cozinha','#9ED6CC','#D9A06B',()=>[...Array.from({length:13},(_,i)=>cx(.02,2.2,.02,'#d6f0ea',[i*.6-3.6,1.5,-2.19])),...[.9,1.5,2.1,2.6].map(y=>cx(8,.02,.02,'#d6f0ea',[0,y,-2.19])),cx(2.2,.9,.7,'#F4E3C4',[-2.1,.45,-1.8]),cx(2.3,.07,.78,'#8A5A34',[-2.1,.94,-1.78]),cx(1.2,1,.06,'#fff',[-1.6,2.6,-2.17]),m(new THREE.PlaneGeometry(1.05,.85),'#9FD8F0',[-1.6,2.6,-2.12],'luz')]); },
  quarto: (noite=false) => { noite?luz(.75,1.1,'#9db4ff','#3b3260'):luz(1.7,2.7,'#ffe9cf','#eebfb5'); sala(noite?'quartoN':'quarto',noite?'#6a5a9c':'#EBAFB2','#8A4B2A',()=>[...Array.from({length:12},(_,i)=>cx(.28,8,.02,noite?'#7767aa':'#F3C3BE',[i*.75-4.1,4,-2.19])),(()=>{const t=cil(1.5,1.5,.03,noite?'#56508a':'#F4D9A0',[0,.015,.3]);return t;})(),cx(1.1,1.1,.08,'#fff',[1.4,2.3,-2.16]),m(new THREE.PlaneGeometry(.95,.95),noite?'#22305e':'#9FD8F0',[1.4,2.3,-2.1],'luz')]); },
  campo: () => { luz(1.9,3.3,'#fff0cf','#bfe6e0',[7,26]); peca('campo',()=>{ const c=m(new THREE.CircleGeometry(30,48),'#7FB347'); c.rotation.x=-90*R; const tr=m(new THREE.PlaneGeometry(40,1.5),'#E8C98C',[0,.006,.1]); tr.rotation.x=-90*R; return grupo(c,tr,...[[-3.2,-4,1.3],[-1.7,-5.5,1.5],[.2,-6.5,1.4],[1.9,-4.6,1.3],[3.5,-5.6,1.7],[-4.6,-7,1.8],[4.8,-8,1.9]].map(a=>arvore(...a)),...[-2,2.4].map(x=>esf(3,'#8fc35a',[x*2.4,-1.9,-9],'liso',[1.6,1,1]))); }); },
  estudio: (cor='#8E5BB5') => { luz(1.8,2.8,'#fff',cor,[5.5,9]); peca('estudio'+cor,()=>{const c=m(new THREE.PlaneGeometry(60,60),cor); c.rotation.x=-90*R; return c;}); },
};
const camera3 = ({de=[0,1.5,6],para=null,olha=[0,1,0],olhaFim=null,k=0,treme=0,t=0}={}) => {
  const e=(a,b)=>a.map((v,i)=>entre(v,(b||a)[i],k)), [x,y,z]=e(de,para), q=.006+treme;
  cam.position.set(x+Math.sin(t*(treme?80:1.3))*q,y+Math.sin(t*(treme?67:1.7))*q,z); cam.lookAt(...e(olha,olhaFim)); cam.updateMatrixWorld();
};
// Ponto do mundo 3D -> [x,y] no palco de 1080x1920, para prender etiquetas e balões.
const tela = (x,y,z=0) => { const v=new THREE.Vector3(x,y,z).project(cam); return [(v.x+1)*540,(1-v.y)*960]; };
// Altura e amasso de um pulo: const p = pulo3(desde('x'),.5); tonho({y:p.y, amassa:p.amassa})
const pulo3 = (t,alt) => { const ag=.14, ar=.5; if (t<=0) return {y:0,amassa:0}; if (t<ag) return {y:0,amassa:Math.sin(t/ag*1.57)*.16};
  if (t<ag+ar) { const k=(t-ag)/ar; return {y:alt*4*k*(1-k),amassa:-.08*Math.abs(1-2*k)}; } const u=t-ag-ar; return {y:0,amassa:.2*Math.exp(-u*9)*Math.cos(u*22)}; };

window.T3 = {
  peca, luz, sala, m, // usados por cenarios3d.js
  limpa() { conta={}; guarda.forEach(o=>o.visible=false); cam.position.set(0,1.5,6); cam.lookAt(0,1,0); cam.updateMatrixWorld(); },
  desenha() { rend.render(mundo,cam); },
};
// Os nomes 3D substituem os da 2D; etiqueta, balao, texto e manchete continuam por cima.
Object.assign(window,{THREE,tonho3:tonho,caramelo3:caramelo,vo3:vo,cenario,camera3,tela,pulo3,objeto,grupo,esf,cap,cil,cx,arco,mat3:mat});
window.PRONTO3D = true;
