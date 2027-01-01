// Motor 3D do vídeo: luz, peças, efeitos. 1 unidade = 1 m, chão em y=0, personagem olha para +z.
import * as THREE from 'three';
import { mergeGeometries } from 'three/addons/utils/BufferGeometryUtils.js';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';
export { THREE };
{const a=THREE.Object3D.prototype.add;THREE.Object3D.prototype.add=function(...x){return a.apply(this,x.flat(9).filter(Boolean));};} // aceita listas de peças
export const R = Math.PI/180, W = 1920, H = 1080;
export const clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)), mix=(a,b,k)=>a+(b-a)*k, suave=k=>{k=clamp(k);return k*k*(3-2*k);}, onda=(t,hz=1,a=1,f=0)=>Math.sin(t*hz*6.283+f)*a;
export const rnd=n=>{const s=Math.sin(n*127.1+311.7)*43758.5453;return s-Math.floor(s);};
export const mv=(a,b,k)=>a.map((v,i)=>mix(v,b[i],k));
const canvas=document.getElementById('c');
export const rend=new THREE.WebGLRenderer({canvas,antialias:true,preserveDrawingBuffer:true});
rend.setSize(W,H,false); rend.shadowMap.enabled=true; rend.shadowMap.type=THREE.PCFShadowMap; rend.toneMapping=THREE.ACESFilmicToneMapping; rend.toneMappingExposure=1.25;
export const mundo=new THREE.Scene(), cam=new THREE.PerspectiveCamera(32,W/H,.05,300);
const hemi=new THREE.HemisphereLight(), sol=new THREE.DirectionalLight(), borda=new THREE.DirectionalLight(), P=[0,1].map(()=>new THREE.PointLight('#fff',0,12,1.6));
const frente=new THREE.DirectionalLight('#fff2e2',1.05); mundo.add(frente,frente.target); sol.castShadow=true; sol.shadow.mapSize.set(2048,2048); sol.shadow.radius=3; sol.shadow.bias=-.0006; sol.shadow.normalBias=.03; mundo.add(hemi,sol,sol.target,borda,borda.target,...P);
// luz({...}) define o clima inteiro do plano
export function luz({ceu='#cfe0ff',chao='#6b5a48',amb=1.2,sol:sc='#fff1d8',forca=3,de=[4,7,5],borda:bc='#9fc4ff',bf=1.5,bde=[-4,5,-5],fundo='#9fb8d8',topo=null,nevoa=[20,90],area=7,centro=[0,1,0],p1=null,p2=null,estrelas=0,exp=1.25}={}) {
  hemi.color.set(ceu); hemi.groundColor.set(chao); hemi.intensity=amb; sol.color.set(sc); sol.intensity=forca; sol.position.set(de[0]+centro[0],de[1]+centro[1],de[2]+centro[2]); sol.target.position.set(...centro); sol.target.updateMatrixWorld();
  const s=sol.shadow.camera; s.left=s.bottom=-area; s.right=s.top=area; s.near=.1; s.far=60; s.updateProjectionMatrix();
  borda.color.set(bc); borda.intensity=bf; borda.position.set(...bde); mundo.fog=new THREE.Fog(fundo,...nevoa); rend.toneMappingExposure=exp; mundo.background=new THREE.Color(fundo);
  [p1,p2].forEach((p,i)=>{ P[i].intensity=p?p.i??8:0; if(p){P[i].color.set(p.cor??'#ffb060'); P[i].position.set(...p.pos); P[i].distance=p.d??12;} });
  if(topo) ceuGrad(topo,fundo); if(estrelas) part('estrelas',260,i=>{const a=rnd(i)*6.28,e=.05+rnd(i+900)*1.1;return [Math.cos(a)*Math.cos(e)*120,Math.sin(e)*120,Math.sin(a)*Math.cos(e)*120,.5+rnd(i+50)*.9,estrelas*(.4+.6*rnd(i+7))];},'#dfe8ff',false);
}
// ---- texturas desenhadas aqui, sem imagem de fora
const tx={}, tela2=(n,fn,w=256)=>tx[n]??=(()=>{const c=document.createElement('canvas');c.width=c.height=w;const x=c.getContext('2d');x.fillStyle='#fff';x.fillRect(0,0,w,w);fn(x,w);const t=new THREE.CanvasTexture(c);t.wrapS=t.wrapT=THREE.RepeatWrapping;t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=4;return t;})();
const gr=v=>{v=Math.round(clamp(v)*255);return `rgb(${v},${v},${v})`;};
const ruido=(x,w,a,n=900)=>{for(let i=0;i<n;i++){x.fillStyle=`rgba(${rnd(i)>.5?'255,255,255':'0,0,0'},${a*rnd(i+5)})`;const r=2+rnd(i+9)*w*.06;x.beginPath();x.arc(rnd(i+1)*w,rnd(i+2)*w,r,0,7);x.fill();}};
const TEX={
  pedra:()=>tela2('pedra',(x,w)=>{x.fillStyle=gr(.45);x.fillRect(0,0,w,w);for(let j=0;j<6;j++)for(let i=0;i<4;i++){const q=w/4,h=w/6,o=(j%2)*q/2;for(const d of [0,-w]){x.fillStyle=gr(.72+.26*rnd(i*7+j*13));x.beginPath();x.roundRect(i*q+o+2+d+(0),j*h+2,q-4,h-4,6);x.fill();}}ruido(x,w,.08);}),
  tijolo:()=>tela2('tijolo',(x,w)=>{x.fillStyle=gr(.55);x.fillRect(0,0,w,w);for(let j=0;j<10;j++)for(let i=0;i<4;i++){const q=w/4,h=w/10,o=(j%2)*q/2;for(const d of [0,-w]){x.fillStyle=gr(.75+.25*rnd(i*3+j*11));x.fillRect(i*q+o+2+d,j*h+2,q-3,h-3);}}ruido(x,w,.06);}),
  tabua:()=>tela2('tabua',(x,w)=>{for(let i=0;i<5;i++){x.fillStyle=gr(.74+.25*rnd(i+3));x.fillRect(i*w/5,0,w/5,w);x.strokeStyle='rgba(0,0,0,.13)';for(let j=0;j<6;j++){const p=i*w/5+rnd(i*9+j)*w/5;x.beginPath();x.moveTo(p,0);x.bezierCurveTo(p+6,w*.3,p-6,w*.6,p,w);x.stroke();}x.fillStyle='rgba(0,0,0,.5)';x.fillRect(i*w/5,0,2,w);}}),
  ruido:()=>tela2('ruido',(x,w)=>{x.fillStyle=gr(.9);x.fillRect(0,0,w,w);ruido(x,w,.05,1400);}),
  pano:()=>tela2('pano',(x,w)=>{for(let i=0;i<w;i+=4)for(let j=0;j<w;j+=4){x.fillStyle=gr(.84+.16*(((i+j)/4)%2)*.8+.06*rnd(i*w+j));x.fillRect(i,j,4,4);}}),
  papel:()=>tela2('papel',(x,w)=>{for(let i=0;i<8;i++){x.fillStyle=gr(i%2?1:.88);x.fillRect(i*w/8,0,w/8,w);}for(let i=0;i<4;i++)for(let j=0;j<4;j++){x.fillStyle=gr(.78);x.beginPath();x.arc((i+.25)*w/4,(j+(i%2)*.5+.25)*w/4,5,0,7);x.fill();}}),
  telha:()=>tela2('telha',(x,w)=>{x.fillStyle=gr(.4);x.fillRect(0,0,w,w);for(let j=0;j<9;j++)for(let i=-1;i<9;i++){x.fillStyle=gr(.62+.36*rnd(i*5+j*17));x.beginPath();x.roundRect((i+(j%2)*.5)*w/8+1,j*w/9,w/8-2,w/9-1,[0,0,8,8]);x.fill();}}),
  azulejo:()=>tela2('azulejo',(x,w)=>{x.fillStyle=gr(.35);x.fillRect(0,0,w,w);for(let i=0;i<8;i++)for(let j=0;j<8;j++){x.fillStyle=gr(.7+.3*rnd(i+j*8));x.fillRect(i*w/8+1,j*w/8+1,w/8-2,w/8-2);}}),
  livros:()=>tela2('livros',(x,w)=>{x.fillStyle='#2a1a10';x.fillRect(0,0,w,w);for(let j=0;j<4;j++){let p=2,i=0;while(p<w-6){const l=6+rnd(i+j*40)*12,h=w/4*(.62+.26*rnd(i*3+j));x.fillStyle=`hsl(${[8,28,210,140,350,45][Math.floor(rnd(i*7+j*3)*6)]},${24+rnd(i)*22}%,${18+rnd(i+2)*20}%)`;x.fillRect(p,(j+1)*w/4-6-h,l,h);x.fillStyle='rgba(255,220,140,.55)';x.fillRect(p+1,(j+1)*w/4-6-h*.8,l-2,2);p+=l+1;i++;}x.fillStyle='#4b2f1b';x.fillRect(0,(j+1)*w/4-6,w,6);}}),
  caixas:()=>tela2('caixas',(x,w)=>{x.fillStyle='#1c110a';x.fillRect(0,0,w,w);for(let j=0;j<16;j++)for(let i=0;i<5;i++){x.fillStyle=`hsl(${[18,35,2,220,160][Math.floor(rnd(i*7+j*3)*5)]},${16+rnd(i+j)*16}%,${16+rnd(i*j+2)*18}%)`;x.fillRect(i*w/5+1,j*w/16+1,w/5-2-rnd(i+j*5)*6,w/16-2);x.fillStyle='rgba(255,235,190,.5)';x.fillRect(i*w/5+6,j*w/16+5,9,5);}}),
};
const mats={};
export const mat=(cor,o={})=>mats[cor+JSON.stringify(o)]??=(()=>{const b={color:cor,side:o.duplo?THREE.DoubleSide:THREE.FrontSide}; if(o.tex)b.map=TEX[o.tex](); if(o.op!=null&&o.op<1){b.transparent=true;b.opacity=o.op;b.depthWrite=false;}
  if(o.luz)return new THREE.MeshBasicMaterial({...b,color:new THREE.Color(cor).multiplyScalar(o.luz===true?1.4:o.luz),fog:o.fog??true});
  if(o.fosco)return new THREE.MeshLambertMaterial(b); return new THREE.MeshStandardMaterial({...b,roughness:o.rug??.7,metalness:o.met??0,emissive:o.emi?cor:'#000',emissiveIntensity:o.emi??0});})();
const uvMundo=(g,e=1.7)=>{const p=g.attributes.position,n=g.attributes.normal,u=new Float32Array(p.count*2);for(let i=0;i<p.count;i++){const x=Math.abs(n.getX(i)),y=Math.abs(n.getY(i)),z=Math.abs(n.getZ(i));let a,b;if(y>x&&y>z){a=p.getX(i);b=p.getZ(i);}else if(x>z){a=p.getZ(i);b=p.getY(i);}else{a=p.getX(i);b=p.getY(i);}u[i*2]=a/e;u[i*2+1]=b/e;}g.setAttribute('uv',new THREE.BufferAttribute(u,2));return g;};
export const m=(geo,cor,pos=[0,0,0],o={})=>{const {rot,esc,esp,sombra,...mo}=o; if(mo.tex&&esp!==0)uvMundo(geo,esp); const x=new THREE.Mesh(geo,mat(cor,mo)); x.position.set(...pos); if(rot)x.rotation.set(rot[0]*R,rot[1]*R,rot[2]*R); if(esc)x.scale.set(...esc); x.castShadow=sombra??!(mo.luz||mo.op); x.receiveShadow=!mo.luz; return x;};
export const cx=(w,h,d,...a)=>m(new THREE.BoxGeometry(w,h,d),...a), rx=(w,h,d,cor,pos,o={})=>m(new RoundedBoxGeometry(w,h,d,3,o.r??Math.min(w,h,d)*.2),cor,pos,(({r,...q})=>q)(o));
export const esf=(r,...a)=>m(new THREE.SphereGeometry(r,24,16),...a), cap=(r,h,...a)=>m(new THREE.CapsuleGeometry(r,h,6,14),...a), cil=(a,b,h,...z)=>m(new THREE.CylinderGeometry(a,b,h,20),...z), cone=(r,h,...a)=>m(new THREE.ConeGeometry(r,h,16),...a);
export const pla=(w,h,...a)=>m(new THREE.PlaneGeometry(w,h),...a), chao=(w,d,cor,o={},y=0)=>pla(w,d,cor,[0,y,0],{rot:[-90,0,0],...o}), toro=(r,tb,ang,...a)=>m(new THREE.TorusGeometry(r,tb,10,28,ang),...a);
export const torno=(perfil,cor,pos,o={})=>{const {ini=0,ang=6.2832,seg=28,...q}=o;return m(new THREE.LatheGeometry(perfil.map(p=>new THREE.Vector2(...p)),seg,ini,ang),cor,pos,q);};
export const grupo=(...f)=>{const g=new THREE.Group();g.add(...f.flat(9).filter(Boolean));return g;};
export const em=(o,x=0,y=0,z=0,s=1,v=0)=>{o.position.set(x,y,z);o.scale.setScalar(s);o.rotation.y=v*R;return o;};
// Junta as peças paradas por material: muito menos trabalho por quadro.
export function funde(g){ g.updateMatrixWorld(true); const por=new Map(),inv=g.matrixWorld.clone().invert(); g.traverse(o=>{if(!o.isMesh)return;let q=o.geometry.index?o.geometry.toNonIndexed():o.geometry.clone();for(const k of Object.keys(q.attributes))if(!['position','normal','uv'].includes(k))q.deleteAttribute(k);if(!q.attributes.uv)q.setAttribute('uv',new THREE.BufferAttribute(new Float32Array(q.attributes.position.count*2),2));q.applyMatrix4(inv.clone().multiply(o.matrixWorld));const k=o.material.uuid+o.castShadow+o.receiveShadow;if(!por.has(k))por.set(k,{o,l:[]});por.get(k).l.push(q);});
  const r=new THREE.Group(); por.forEach(({o,l})=>{const x=new THREE.Mesh(mergeGeometries(l),o.material);x.castShadow=o.castShadow;x.receiveShadow=o.receiveShadow;r.add(x);}); return r; }
// ---- peças guardadas: construídas uma vez, visíveis só no quadro em que são pedidas
const guarda=new Map(); let conta={}, efem=[];
export function peca(nome,monta){const n=conta[nome]=(conta[nome]||0)+1,k=nome+'#'+n;if(!guarda.has(k)){const o=monta();mundo.add(o);guarda.set(k,o);}const o=guarda.get(k);o.visible=true;return o;}
export const fixo=(nome,monta,o)=>por(peca('f-'+nome,()=>grupo(funde(grupo(monta())))),o);
export const por=(o,{x=0,y=0,z=0,s=1,vira=0,inclina=0,tomba=0,esc}={})=>{o.position.set(x,y,z);o.rotation.set(inclina*R,vira*R,tomba*R,'YXZ');esc?o.scale.set(...esc):o.scale.setScalar(s);return o;};
export const obj=(nome,monta,o)=>por(peca('o-'+nome,()=>grupo(monta())),o);
export const unico=o=>{mundo.add(o);efem.push(o);return o;};
// ---- brilhos e partículas
const pts=new Map();
export function part(nome,n,fn,cor='#fff',soma=true){ let p=pts.get(nome); if(!p){const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.BufferAttribute(new Float32Array(n*3),3));g.setAttribute('ta',new THREE.BufferAttribute(new Float32Array(n*2),2));
    p=new THREE.Points(g,new THREE.ShaderMaterial({transparent:true,depthWrite:false,blending:soma?THREE.AdditiveBlending:THREE.NormalBlending,uniforms:{cor:{value:new THREE.Color()}},vertexShader:'attribute vec2 ta;varying float a;void main(){a=ta.y;vec4 q=modelViewMatrix*vec4(position,1.);gl_Position=projectionMatrix*q;gl_PointSize=min(900.,ta.x*1880./max(.1,-q.z));}',fragmentShader:'uniform vec3 cor;varying float a;void main(){float d=length(gl_PointCoord-.5)*2.;float v=smoothstep(1.,0.,d);gl_FragColor=vec4(cor,a*v*v);if(gl_FragColor.a<.004)discard;}'}));p.frustumCulled=false;mundo.add(p);pts.set(nome,p);}
  p.visible=true;p.material.uniforms.cor.value.set(cor);const a=p.geometry.attributes.position,b=p.geometry.attributes.ta;for(let i=0;i<n;i++){const v=fn(i);a.setXYZ(i,v[0],v[1],v[2]);b.setXY(i,v[3],v[4]);}a.needsUpdate=b.needsUpdate=true;return p;}
let nb=0; export const brilho=(x,y,z,tam=1,cor='#ffb060',a=.6)=>part('br'+(nb++),1,()=>[x,y,z,tam,a],cor);
export const neve=(t,n=260,area=14,cor='#fff',v=.7)=>part('neve'+n,n,i=>[(rnd(i)-.5)*area+Math.sin(t*.7+i)*.3,((rnd(i+1)*9-t*v*(.6+rnd(i+2)*.7))%9+9)%9,(rnd(i+3)-.6)*area,.05+rnd(i+4)*.05,.75],cor,false);
export const poeira=(t,cor='#ffe2a8',n=70,area=6,a=.5)=>part('poeira'+n,n,i=>[(rnd(i)-.5)*area+Math.sin(t*.3+i)*.3,rnd(i+1)*3.2+Math.sin(t*.4+i*2)*.15,(rnd(i+2)-.4)*area*.7,.025+rnd(i+3)*.03,a*(.5+.5*Math.sin(t*1.3+i))],cor);
export const fagulhas=(t,x,y,z,cor='#ffb44a',n=60,alt=3,raio=1,nome='fag')=>part(nome+n,n,i=>{const u=(t*(.25+rnd(i)*.4)+rnd(i+1))%1;return [x+(rnd(i+2)-.5)*raio*2+Math.sin(t*2+i)*.15,y+u*alt,z+(rnd(i+3)-.5)*raio*2,.04+.04*rnd(i+4),(1-u)*.9];},cor);
export const fumaca=(t,x,y,z,cor='#555',n=26,alt=2.5,raio=.6,a=.3,nome='fum',tam=1.3)=>part(nome+n,n,i=>{const u=(t*.22*(.7+rnd(i))+rnd(i+1))%1;return [x+(rnd(i+2)-.5)*raio*2*(1+u),y+u*alt,z+(rnd(i+3)-.5)*raio*2,tam*(.5+u),a*Math.sin(u*3.14)];},cor,false);
export const explode=(s,x,y,z,cor='#ffcf70',n=90,f=4,nome='exp')=>s>0&&s<2.2&&part(nome+n,n,i=>{const a=rnd(i)*6.28,b=(rnd(i+1)-.3)*3,v=f*(.3+rnd(i+2))*(1-Math.exp(-s*3))/2;return [x+Math.cos(a)*Math.cos(b)*v,y+Math.sin(b)*v-s*s*.5,z+Math.sin(a)*Math.cos(b)*v,.06+.09*rnd(i+3),clamp(1.3-s*.8)];},cor);
// fogo de tocha/vela/fogueira
export const fogo=(t,x,y,z,s=1,cor='#ff8a2a',n=10)=>{part('fogo'+(nb++)+'n'+n,n,i=>{const u=(t*(1.1+rnd(i)*.8)+rnd(i+1))%1;return [x+Math.sin(t*6+i*2)*.05*s*u+(rnd(i+2)-.5)*.14*s*(1-u),y+u*.55*s,z,s*.34*(1-u*.75),.55*(1-u)];},cor);};
// feitiço: raio torto de a até b; k = quanto já andou
export function raio(a,b,cor='#3dff6e',{t=0,k=1,larg=.035,torto=.16}={}){ if(k<=0)return; const n=14,ps=[],A=new THREE.Vector3(...a),B=new THREE.Vector3(...b).sub(A).multiplyScalar(clamp(k)).add(A),q=Math.floor(t*18);for(let i=0;i<=n;i++){const p=A.clone().lerp(B,i/n),f=Math.sin(i/n*3.14)*torto;p.y+=(rnd(i*3+q*7)-.5)*2*f;p.x+=(rnd(i*5+q*11)-.5)*f;p.z+=(rnd(i*9+q*13)-.5)*2*f;ps.push(p);}
  const c=new THREE.CatmullRomCurve3(ps);for(const [r,co,o] of [[larg*.45,'#ffffff',1],[larg,cor,.75],[larg*2.6,cor,.22]]){const g=new THREE.TubeGeometry(c,40,r,6),x=new THREE.Mesh(g,new THREE.MeshBasicMaterial({color:co,transparent:true,opacity:o,blending:THREE.AdditiveBlending,depthWrite:false}));unico(x);}
  brilho(B.x,B.y,B.z,1.5,cor,.9); brilho(A.x,A.y,A.z,.7,cor,.8); part('fr'+(nb++),30,i=>{const p=c.getPoint(rnd(i));return [p.x+(rnd(i+q)-.5)*.3,p.y+(rnd(i+2+q)-.5)*.3,p.z,.09,.8];},cor);}
let ceuM; function ceuGrad(topo,base){ceuM??=(()=>{const x=new THREE.Mesh(new THREE.SphereGeometry(140,24,16),new THREE.ShaderMaterial({side:THREE.BackSide,depthWrite:false,uniforms:{a:{value:new THREE.Color()},b:{value:new THREE.Color()}},vertexShader:'varying float h;void main(){h=normalize(position).y;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:'uniform vec3 a,b;varying float h;void main(){gl_FragColor=vec4(mix(b,a,smoothstep(0.,.5,h)),1.);\n#include <colorspace_fragment>\n}'}));x.renderOrder=-9;mundo.add(x);return x;})();ceuM.visible=true;ceuM.material.uniforms.a.value.set(topo);ceuM.material.uniforms.b.value.set(base);}
// ---- câmera: de/para e olha/olhaFim, k de 0 a 1
export function camera({de=[0,1.5,6],para,olha=[0,1.2,0],olhaFim,k=0,t=0,treme=0,fov=32,rola=0}){const e=suave(k),p=mv(de,para??de,e),o=mv(olha,olhaFim??olha,e),q=.012+treme;cam.fov=fov;cam.updateProjectionMatrix();cam.up.set(Math.sin(rola*R),Math.cos(rola*R),0);
  cam.position.set(p[0]+Math.sin(t*(treme?61:.9))*q,p[1]+Math.sin(t*(treme?73:1.2))*q,p[2]);cam.lookAt(...o);frente.position.set(p[0],p[1]+.5,p[2]);frente.target.position.set(...o);frente.target.updateMatrixWorld();cam.updateMatrixWorld();if(ceuM)ceuM.position.copy(cam.position);const s=pts.get('estrelas');if(s)s.position.copy(cam.position);}
export const naTela=(x,y,z)=>{const v=new THREE.Vector3(x,y,z).project(cam);return [(v.x+1)*W/2,(1-v.y)*H/2];};
export function limpa(){conta={};nb=0;guarda.forEach(o=>o.visible=false);pts.forEach(o=>o.visible=false);if(ceuM)ceuM.visible=false;for(const o of efem){mundo.remove(o);o.geometry?.dispose();o.material?.dispose?.();}efem=[];}
export const desenha=()=>rend.render(mundo,cam);
// ---- corrente de esferas (cobra, pescoço, rabo): curva(u) -> [x,y,z,raio]
const _M=new THREE.Matrix4(),_Q=new THREE.Quaternion();
export function corrente(nome,n,cor,curva,o={}){const x=peca('cor-'+nome,()=>{const i=new THREE.InstancedMesh(new THREE.SphereGeometry(1,16,12),mat(cor,{rug:.45,...o}),n);i.castShadow=i.receiveShadow=true;i.frustumCulled=false;return i;});for(let i=0;i<n;i++){const [a,b,c,r]=curva(i/(n-1));x.setMatrixAt(i,_M.compose(new THREE.Vector3(a,b,c),_Q,new THREE.Vector3(r,r,r)));}x.instanceMatrix.needsUpdate=true;return x;}
