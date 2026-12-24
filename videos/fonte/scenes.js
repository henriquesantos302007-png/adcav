import * as T from 'three';
import {RoundedBoxGeometry} from 'three/addons/geometries/RoundedBoxGeometry.js';
const W=1080,H=1920;
const R=new T.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});
R.setSize(W,H);R.shadowMap.enabled=true;R.shadowMap.type=T.PCFShadowMap;
R.toneMapping=T.ACESFilmicToneMapping;R.toneMappingExposure=1.15;
const out=document.createElement('canvas');out.width=W;out.height=H;const cx=out.getContext('2d');
let s=7;const rnd=()=>(s=(s*16807)%2147483647)/2147483647;
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),ss=(a,b,t)=>{t=cl((t-a)/(b-a));return t*t*(3-2*t)};
const M=(c,o={})=>new T.MeshStandardMaterial({color:c,roughness:.6,...o});
const add=(p,g,m,x=0,y=0,z=0,o={})=>{const q=new T.Mesh(g,m);q.position.set(x,y,z);q.castShadow=o.cast!==false;q.receiveShadow=true;if(o.r)q.rotation.set(...o.r);if(o.s)q.scale.set(...o.s);p.add(q);return q};
const box=(w,h,d,r=.04)=>new RoundedBoxGeometry(w,h,d,3,Math.min(r,w/2.1,h/2.1,d/2.1));
const cyl=(a,b,h,n=32)=>new T.CylinderGeometry(a,b,h,n),sph=r=>new T.SphereGeometry(r,32,20),cap=(r,h)=>new T.CapsuleGeometry(r,h,8,20);
function tex(w,h,f){const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'),w,h);const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.anisotropy=8;return t}
const glowT=tex(256,256,(c)=>{const g=c.createRadialGradient(128,128,0,128,128,128);g.addColorStop(0,'rgba(255,255,255,1)');g.addColorStop(.25,'rgba(255,255,255,.42)');g.addColorStop(.6,'rgba(255,255,255,.1)');g.addColorStop(1,'rgba(255,255,255,0)');c.fillStyle=g;c.fillRect(0,0,256,256)});
function glow(p,c,size,x,y,z,o=1){const q=new T.Sprite(new T.SpriteMaterial({map:glowT,color:c,blending:T.AdditiveBlending,depthWrite:false,transparent:true,opacity:o}));q.scale.set(size,size,1);q.position.set(x,y,z);p.add(q);return q}
const sky=(...st)=>tex(8,960,(c,w,h)=>{const g=c.createLinearGradient(0,0,0,h*.32);st.forEach((k,i)=>g.addColorStop(i/(st.length-1),k));c.fillStyle=g;c.fillRect(0,0,w,h)});
function cam(y,d,p=.26,fov=50,x=0){const c=new T.PerspectiveCamera(fov,W/H,.1,200);c.position.set(x,y,d);c.setViewOffset(W,H,0,H*(.5-p),W,H);return c}
function lights(S,hemi,hi,key,ki,pos,range=9){const h=new T.HemisphereLight(...hemi,hi);S.add(h);const d=new T.DirectionalLight(key,ki);d.position.set(...pos);d.castShadow=true;d.shadow.mapSize.set(2048,2048);Object.assign(d.shadow.camera,{left:-range,right:range,top:range,bottom:-range,near:.1,far:50});d.shadow.bias=-.0006;d.shadow.normalBias=.03;d.shadow.radius=4;S.add(d);return {h,d}}
function point(S,c,i,dist,x,y,z){const l=new T.PointLight(c,i,dist,1.6);l.position.set(x,y,z);S.add(l);return l}
function stars(S,n,y0,y1,z=-45,w=26){const a=[];for(let i=0;i<n;i++){const q=new T.Sprite(new T.SpriteMaterial({map:glowT,color:0xffffff,transparent:true,depthWrite:false,fog:false}));const k=(.22+rnd()*rnd()*.6)*(w<5?.22:1);q.scale.set(k,k,1);q.position.set((rnd()-.5)*w*2,y0+rnd()*(y1-y0),z);q.userData={p:rnd()*6.28,o:rnd()};S.add(q);a.push(q)}
 return (t,vis=1)=>a.forEach(q=>q.material.opacity=ss(q.userData.o-.05,q.userData.o+.05,vis*1.1)*(.7+.3*Math.sin(t*2.4+q.userData.p)))}
function snow(S,n){const g=sph(.028),m=new T.MeshBasicMaterial({color:0xffffff}),a=[];for(let i=0;i<n;i++){const q=new T.Mesh(g,m);q.userData={x:(rnd()-.5)*11,y:rnd()*9,z:-2+rnd()*10,v:.7+rnd()*.7,p:rnd()*6};S.add(q);a.push(q)}
 return t=>a.forEach(q=>{const u=q.userData;q.position.set(u.x+Math.sin(t+u.p)*.25,((u.y-u.v*t)%9+9)%9-1,u.z)})}
function moon(S,x,y,z,r){const m=new T.MeshBasicMaterial({color:0xe6ebff});const g=add(S,sph(r),m,x,y,z,{cast:false});const k=new T.MeshBasicMaterial({color:0xbfc8e8});[[-.3,.25,.2],[.32,-.2,.24],[.05,.55,.13],[-.35,-.4,.12]].forEach(([a,b,c])=>add(S,new T.CircleGeometry(c*r,24),k,x+a*r,y+b*r,z+r*1.02,{cast:false}));glow(S,0x8fa8ff,r*6,x,y,z-.5,.55)}
function hills(S,c,y=0){const m=M(c,{roughness:1});[[-9,-17,8,3.6],[2,-21,10,4.6],[11,-17,8,3.4],[-2,-15,6,2]].forEach(([x,z,w,h])=>add(S,sph(1),m,x,y-.4,z,{s:[w,h,4],cast:false}))}
function ground(S,c,y=0,map){return add(S,new T.PlaneGeometry(90,60),M(c,{roughness:1,map}),0,y,-8,{r:[-Math.PI/2,0,0],cast:false})}
function tree(S,x,z,k,c,sn){const g=new T.Group();g.position.set(x,0,z);g.scale.setScalar(k);S.add(g);add(g,cyl(.1,.13,.5),M(0x4a2f22),0,.25,0);const cap=[];[[.75,.9,.75],[.58,.8,1.25],[.4,.75,1.72]].forEach(([r,h,y])=>{add(g,new T.ConeGeometry(r,h,28),M(c),0,y,0);if(sn)cap.push(add(g,new T.ConeGeometry(r*.62,h*.55,28),M(0xf2f6ff),0,y+h*.24,0))});return cap}
// boneco estilo brinquedo, ~2 unidades de altura
function toy(P,o){const g=new T.Group();P.add(g);const skin=M(o.skin||0xe0a27c),top=o.stripes?M(0xffffff,{map:tex(8,256,c=>{for(let i=0;i<10;i++){c.fillStyle=i%2?'#f1eee6':'#232845';c.fillRect(0,i*25.6,8,26)}})}):M(o.top),leg=M(o.leg),shoe=M(0x17151c,{roughness:.35}),hair=M(o.hair,{roughness:.75}),dark=M(0x14131c,{roughness:.2}),white=M(0xffffff,{roughness:.3});
 const limb=(m,r,l,x,y,end,ey)=>{const p=new T.Group();p.position.set(x,y,0);g.add(p);add(p,cap(r,l),m,0,-l/2,0);end(p,-l);return p};
 g.legs=[-.14,.14].map(x=>limb(leg,.115,.42,x,.6,(p,y)=>add(p,sph(.14),shoe,0,y-.06,.05,{s:[1,.62,1.35]})));
 add(g,cyl(.25,.33,.72),top,0,.94,0);add(g,sph(.25),top,0,1.3,0,{s:[1,.45,1]});add(g,sph(.33),top,0,.58,0,{s:[1,.3,1]});
 g.arms=[-1,1].map(k=>{const p=limb(top,.095,.42,k*.33,1.24,(p,y)=>add(p,sph(.1),skin,0,y-.1,0));p.rotation.z=k*.16;return p});
 if(o.btn)[.78,.95,1.12].forEach(y=>add(g,sph(.026),M(0xe8b84a,{metalness:.5,roughness:.3}),0,y,.318-(y-.58)*.1));
 const h=g.head=new T.Group();h.position.y=1.72;g.add(h);add(h,sph(.37),skin);
 [-1,1].forEach(k=>{add(h,sph(.085),skin,k*.37,-.02,0);add(h,sph(.075),white,k*.13,.02,.325,{s:[.8,1.1,.45],cast:false});add(h,sph(.045),dark,k*.125,.012,.358,{s:[.9,1.2,.4],cast:false});add(h,sph(.014),white,k*.125+.018,.038,.378,{cast:false});add(h,box(.12,.024,.03,.01),hair,k*.135,.145,.342,{r:[0,0,k*(o.happy?-.06:-.22)],cast:false})});
 add(h,sph(.035),skin,0,-.06,.37);add(h,new T.TorusGeometry(.05,.011,8,16,Math.PI),M(0x7c3a30),0,o.happy?-.135:-.19,.335,{cast:false,s:o.happy?[1.4,1.4,1]:null,r:[0,0,o.happy?Math.PI:0]});
 add(h,new T.SphereGeometry(.4,32,20,0,6.2832,0,1.45),hair,0,.03,-.03,{r:[-.32,0,0]});
 if(o.long){add(h,cap(.3,.55),hair,0,-.27,-.2,{s:[1.15,1,.62]});[-1,1].forEach(k=>add(h,cap(.085,.5),hair,k*.34,-.22,.06,{r:[0,0,k*.07]}))}
 else{[[-.25,.17,.27,.35],[-.13,.2,.32,.15],[0,.21,.335,-.1],[.13,.2,.32,-.2],[.25,.17,.27,-.4]].forEach(([x,y,z,r])=>add(h,new T.ConeGeometry(.095,.2,12),hair,x,y,z,{r:[Math.PI-.25,0,r]}));[-1,1].forEach(k=>add(h,sph(.14),hair,k*.31,.12,.05,{s:[.6,1.3,1.1]}));if(o.curls){for(let i=0;i<150;i++){const y=1-1.45*i/150,q=Math.sqrt(Math.max(0,1-y*y)),a=i*2.4,x=Math.sin(a)*q,z=Math.cos(a)*q;if(z>.42&&y<.52)continue;add(h,sph(.115+.03*Math.sin(i*7)),x>.35&&z>-.1?o.streak:hair,x*.43,.08+y*.4,z*.4-.03)}}else if(!o.happy||o.tuft)[[-.22,.3,.16,.5],[-.05,.36,.2,.2],[.13,.35,.18,-.25],[.27,.27,.1,-.7],[0,.41,-.08,.1],[-.17,.38,-.1,.5],[.18,.38,-.1,-.5]].forEach(([x,y,z,r])=>add(h,new T.ConeGeometry(.17,.24,14),hair,x,y-.01,z,{r:[.35,0,r]}))}
 if(o.scarf){const c=M(o.scarf,{roughness:.8});add(g,new T.TorusGeometry(.23,.09,14,32),c,0,1.4,0,{r:[Math.PI/2,0,0]});g.tail=add(g,box(.16,.72,.07,.03),c,.13,1.05,o.back?-.32:.33);g.tail2=add(g,box(.14,.5,.06,.03),c,-.03,1.14,o.back?-.31:.32)}
 g.walk=(t,on=1)=>{const a=Math.sin(t*8)*.55*on;g.legs[0].rotation.x=a;g.legs[1].rotation.x=-a;g.arms[0].rotation.x=-a*.7;g.position.y=(g.y0||0)+Math.abs(Math.cos(t*8))*.05*on;g.head.rotation.z=Math.sin(t*4)*.04*on};return g}
const man=(P,o={})=>toy(P,{top:0x68728c,leg:0x2b2d3f,hair:0x2a1c1a,btn:1,...o});
function woman(P){const g=toy(P,{top:0x9a5cc6,leg:0x3a2d57,hair:0x6d3523,long:1,scarf:0xf0c6d8});const b=new T.Group();b.position.set(.52,.42,.05);g.add(b);const m=M(0xc84f43);add(b,box(.24,.5,.62,.07),m);[-.17,.17].forEach(z=>add(b,box(.26,.52,.05,.02),M(0x7c2b2a),0,0,z));add(b,new T.TorusGeometry(.09,.022,8,20,Math.PI),M(0x3a2220),0,.25,0,{r:[0,Math.PI/2,0]});g.arms[1].rotation.z=.32;return g}
function bubble(P,txt){const q=new T.Sprite(new T.SpriteMaterial({transparent:true,depthTest:false,toneMapped:false,map:tex(512,256,c=>{c.fillStyle='#fff';c.strokeStyle='#1a1830';c.lineWidth=12;c.beginPath();c.roundRect(16,16,480,160,60);c.fill();c.stroke();c.beginPath();c.moveTo(215,172);c.lineTo(255,232);c.lineTo(295,172);c.fill();c.stroke();c.fillRect(214,158,84,16);c.fillStyle='#1a1830';c.font='800 92px "Noto Sans"';c.textAlign='center';c.fillText(txt,256,126)})}));q.renderOrder=9;P.add(q);return q}
function lamp(P,x,y,z,k){const g=new T.Group();g.position.set(x,y,z);g.scale.setScalar(k);P.add(g);const w=M(0xb9783a,{roughness:.35});add(g,cyl(.3,.36,.1),w,0,.05,0);add(g,cyl(.05,.07,.75),w,0,.45,0);add(g,sph(.11),w,0,.3,0);g.shade=add(g,new T.CylinderGeometry(.32,.6,.68,40,1,true),M(0xffdf90,{emissive:0xffb648,emissiveIntensity:1.1,side:T.DoubleSide}),0,1.12,0,{cast:false});add(g,new T.TorusGeometry(.6,.02,8,40),M(0xe0a850),0,.78,0,{r:[Math.PI/2,0,0],cast:false});add(g,new T.TorusGeometry(.32,.02,8,40),M(0xe0a850),0,1.46,0,{r:[Math.PI/2,0,0],cast:false});add(g,cyl(.008,.008,.3),w,.22,.68,.2);add(g,sph(.03),w,.22,.52,.2);return g}
function win(P,x,y,z,w,h,m,t=.12){const g=new T.Group();g.position.set(x,y,z);P.add(g);[-1,1].forEach(k=>{add(g,box(t,h+t,.2),m,k*w/2,0,0);add(g,box(w+t,t,.2),m,0,k*h/2,0)});add(g,box(t*.6,h,.14),m);add(g,box(w,t*.6,.14),m);return g}
const planks=(a,b,rx,ry)=>{const t=tex(512,512,c=>{for(let i=0;i<8;i++){c.fillStyle=i%2?a:b;c.fillRect(i*64,0,64,512);c.fillStyle='rgba(0,0,0,.35)';c.fillRect(i*64,0,3,512);c.fillRect(i*64,(i*197)%512,64,3)}});t.wrapS=t.wrapT=T.RepeatWrapping;t.repeat.set(rx,ry);return t};

function building(kind){const S=new T.Scene(),winter=kind=='winter',dark=kind=='dark';S.background=winter?sky('#070b2a','#27376f'):sky('#050824','#1c2460');
 const C=cam(1.75,12.4),L=lights(S,[0xb4c0f2,0x3a3648],dark?1.3:1.5,0xd3dcff,dark?1.5:1.9,[-6,9,8]);
 const tw=stars(S,90,1,16);moon(S,-5.6,7.9,-18,1.0);hills(S,winter?0xaebbe2:0x4a5488);
 const G=ground(S,winter?0x8f9ed6:0x565e8e);[[-7,-6,2.6,4.4],[7.3,-7,3,3.6],[-10,-9,3,6],[10.5,-9,3,5]].forEach(([x,z,w,h])=>add(S,box(w,h,2,.1),M(0x3a4070),x,h/2,z));
 for(let i=0;i<9;i++)add(S,cyl(.36,.38,.05),M(i%2?0x8a90b4:0x7a80a6,{roughness:1}),-.62+Math.sin(i*1.9)*.16-i*.12,.02,.75+i*.85,{s:[1.15,1,.8]});
 const B=new T.Group();B.position.set(-.1,0,-.6);B.rotation.y=-.17;S.add(B);const wall=M(0x6a5a8c),trim=M(0x8d7bb0),sn=M(0xf4f7ff,{roughness:.9}),caps=[];
 // paredes com a porta aberta para ela poder sair
 add(B,box(3.7,3.45,1.6,.05),wall,0,2.525,0);add(B,box(1.05,.9,1.6,.04),wall,-1.325,.43,0);add(B,box(2.05,.9,1.6,.04),wall,.825,.43,0);add(B,box(3.6,.9,.1),M(0x1a1428),0,.43,-.7);
 add(B,box(4.0,.22,1.85),trim,0,4.3,0);caps.push(add(B,box(4.02,.2,1.87,.09),sn,0,4.47,0));add(B,box(.4,.5,.4),wall,1.2,4.6,-.2);
 const off=M(0x1b2450,{roughness:.15,metalness:.3});let lit;
 for(let r=0;r<4;r++)for(let c=0;c<4;c++){const x=-1.32+c*.88,y=.55+r*1.0;if(r==0&&c==1)continue;const on=r==2&&c==2&&!dark;if(on)add(B,box(.66,.1,.3),trim,x,y-.42,.95);
  if(on){lit=[x,y]}add(B,box(.6,.68,.06,.02),on?new T.MeshStandardMaterial({color:0xffd070,emissive:0xffb63c,emissiveIntensity:1.25}):off,x,y,.79,{cast:false});
  [-1,1].forEach(k=>{add(B,box(.05,.74,.1,.02),trim,x+k*.31,y,.83);add(B,box(.67,.05,.1,.02),trim,x,y+k*.35,.83)});if(!on){add(B,box(.03,.68,.06,.01),trim,x,y,.83);add(B,box(.6,.03,.06,.01),trim,x,y,.83)}
  add(B,box(.76,.08,.22,.03),trim,x,y-.4,.88);caps.push(add(B,box(.77,.09,.23,.04),sn,x,y-.33,.89))}
 [-1,1].forEach(k=>add(B,box(.07,.94,.14),trim,-.44+k*.38,.46,.82));add(B,box(.9,.09,.3),trim,-.44,.95,.88);caps.push(add(B,box(.9,.09,.31,.04),sn,-.44,1.02,.88));
 const door=new T.Group();door.position.set(-.77,.44,.78);B.add(door);add(door,box(.66,.86,.06),M(0x7a4632),.33,0,0);add(door,sph(.035),M(0xffcf5a,{metalness:.6,roughness:.3}),.56,0,.06);
 const trees=[...tree(S,-2.75,.6,.8,0x2c7a63,winter),...tree(S,2.75,-.4,1,0x24685a,winter)];
 let g,pl,m;if(lit){g=glow(B,0xffa23c,3.4,lit[0],lit[1],.80,.75);pl=point(B,0xffa040,3.2,5,lit[0],lit[1],1.9);m=man(B);m.legs.forEach(q=>q.visible=false);m.scale.setScalar(.33);m.position.set(lit[0],lit[1]-.5,.88)}
 const F=winter?snow(S,170):null;caps.forEach(q=>q.visible=winter);trees.forEach(q=>q.visible=winter);
 let w,b;if(kind=='night'){w=woman(S);w.scale.setScalar(.78);b=bubble(S,'eu volto')}
 return{S,C,f(t,u){tw(t);C.position.z=12.4-u*.05;if(lit){const k=1+.06*Math.sin(t*5);g.material.opacity=.7*k;pl.intensity=3.2*k;m.head.rotation.y=w?ss(3,5.5,t)*.7:Math.sin(t*1.3)*.4}
  if(F){F(t);const k=ss(8.5,9.8,t);caps.forEach(q=>q.scale.y=.05+k*.95);trees.forEach(q=>q.scale.setScalar(.6+.4*k));G.material.color.set(0x8f9ed6).lerp(new T.Color(0xe9edfa),k)}
  if(w){const a=ss(2.7,3.0,t),p=cl((t-2.95)/.75),q=Math.max(0,t-3.7);door.rotation.y=-1.7*ss(2.55,2.95,t)*(1-ss(4.1,4.5,t));w.visible=a>0;const stop=ss(4.15,4.35,t)*(1-ss(5.2,5.4,t));
   const d=q<.5?q*.75:q<1.65?.375+(q-.5)*.22:.63+(q-1.65)*2.1;w.position.x=-.62+p*.25+d;w.position.z=-1+p*2.6;w.rotation.y=(p<1?0:1.35*ss(3.7,3.95,t))*(1-stop*.75);w.walk(t,1-stop*.8);
   const e=ss(4.2,4.35,t)*(1-ss(5.3,5.4,t));b.visible=e>0;b.scale.set(1.5*e,.75*e,1);b.position.set(w.position.x+.1,2.15,2)}}}}

function calendar(){const S=new T.Scene();S.background=sky('#2a1720','#2a1720');const C=cam(1.5,11,.275);lights(S,[0xffd9b0,0x5a3040],1.1,0xffd2a0,2.4,[-4,8,7],7);
 add(S,new T.PlaneGeometry(40,20),M(0x8a5548,{roughness:1}),0,6,-3,{cast:false});ground(S,0xffffff,0,planks('#8a5535','#7a4a2e',14,6));
 const g=new T.Group();g.rotation.set(-.08,-.16,0);S.add(g);add(g,box(3.7,3.75,.28,.1),M(0xfff0d2),0,1.95,0);add(g,box(3.78,.8,.34,.1),M(0xe03440),0,3.5,0);[-1.1,0,1.1].forEach(x=>{add(g,new T.TorusGeometry(.17,.045,10,24),M(0xd8dcea,{metalness:.7,roughness:.25}),x,3.95,0,{r:[0,Math.PI/2,0]})});
 const cell=M(0xf0d8b0),red=M(0xe02c40),X=[];for(let r=0;r<5;r++)for(let c=0;c<7;c++){const x=-1.47+c*.49,y=2.78-r*.52;add(g,box(.43,.45,.05,.03),cell,x,y,.15,{cast:false});if(!r){const q=new T.Group();q.position.set(x,y,.21);g.add(q);[-1,1].forEach(k=>add(q,box(.44,.085,.07,.03),red,0,0,0,{r:[0,0,k*.8]}));X.push(q)}}
 // caneca e lapis dao escala de brinquedo
 add(S,cyl(.3,.27,.6),M(0x5c7fd0),2.35,.3,1.1);add(S,new T.TorusGeometry(.17,.045,10,24),M(0x5c7fd0),2.35+.33,.32,1.1);add(S,cyl(.27,.27,.02),M(0x3a1d12),2.35,.6,1.1);add(S,cyl(.05,.05,1.3,6),M(0xf2b63a),-2.1,.06,1.6,{r:[Math.PI/2,0,1.1]});
 glow(S,0xffa050,9,0,2.6,-2,.35);return{S,C,f(t){C.position.x=(t-7.6)*.25;X.forEach((q,i)=>{const e=cl((t-6.85-i*.17)/.13);q.visible=e>0;q.scale.setScalar(e<1?.3+e*1.0:1+.25*Math.max(0,1-(t-6.98-i*.17)/.12))})}}}

function sill(){const S=new T.Scene();S.background=sky('#070b2a','#31437f');const C=cam(1.15,9.4,.27);lights(S,[0x9db0ff,0x5a3530],.9,0xffd0a0,1.5,[3,7,8],7);
 const tw=stars(S,60,0,14);hills(S,0x9fb1ea,-.6);const o=[[-3.6,-7,1.5],[-1.3,-9,1.4],[2.9,-7,1.7],[1.5,-10,1.2]].map(a=>tree(S,...a,0x2c7a63,1));
 add(S,new T.PlaneGeometry(60,16),M(0xe6ecff,{roughness:1}),0,-.1,-10,{r:[-Math.PI/2,0,0],cast:false});
 const wood=M(0xa9663f),wl=M(0x80505a,{roughness:1});win(S,0,2.45,-.9,4.1,4.7,wood,.2);[-1,1].forEach(k=>add(S,box(4,14,.3),wl,k*4.18,5,-1));
 ground(S,0xffffff,0,planks('#9a5f3c','#8b5333',16,5)).position.z=29.1;add(S,box(4,.13,.3,.06),M(0xf4f7ff),0,.12,-1.05);
 const l=lamp(S,0,0,.6,2);const g=glow(S,0xff9a38,8,0,2.3,.2,.6),p=point(S,0xffa040,26,11,0,2.2,2.0),F=[...Array(1)].map(()=>{const h=new T.Group();h.position.z=-9;S.add(h);return snow(h,170)})[0];
 add(S,box(.95,.13,.7),M(0x4a6cc0),1.75,.07,.9,{r:[0,.3,0]});add(S,box(.85,.11,.62),M(0xc84f56),1.75,.19,.9,{r:[0,.1,0]});
 return{S,C,f(t,u){tw(t);F(t);C.position.z=9.4-u*.18;const k=1+.05*Math.sin(t*5);g.material.opacity=.55*k;p.intensity=26*k}}}

function room(second){const S=new T.Scene();S.background=sky('#1a0f1c','#1a0f1c');const C=cam(1.75,10.8,.235);const L=lights(S,[0xffd4b0,0x4a2a3a],.75,0xffcfa0,1.0,[-3,8,8],8);
 const wp=tex(256,8,c=>{c.fillStyle='#8c5a5c';c.fillRect(0,0,256,8);c.fillStyle='#7d4e54';c.fillRect(0,0,128,8)});wp.wrapS=T.RepeatWrapping;wp.repeat.x=30;
 const wm=M(0xffffff,{map:wp,roughness:1});// parede com buraco para a janela (centro 1.75,3.05; 1.9x1.9)
 const sh=new T.Shape([[-14,0],[14,0],[14,12],[-14,12]].map(a=>new T.Vector2(...a)));sh.holes.push(new T.Path([[.8,2.1],[2.7,2.1],[2.7,4],[.8,4]].map(a=>new T.Vector2(...a))));const wg=new T.ShapeGeometry(sh);const uv=wg.attributes.uv;for(let i=0;i<uv.count;i++)uv.setX(i,uv.getX(i)/28);add(S,wg,wm,0,0,-1.6,{cast:false});
 const sk=add(S,new T.PlaneGeometry(9,7),new T.MeshBasicMaterial({color:0x182460}),1.8,3,-5,{cast:false});const tw=(()=>{const h=new T.Group();S.add(h);h.position.set(1.8,0,0);return stars(h,26,1.5,4.6,-4.8,2)})();
 ground(S,0xffffff,0,planks('#7a4a35','#6b3f2f',14,6));add(S,box(28,.22,.1),M(0x5a3236),0,.11,-1.55);win(S,1.75,3.05,-1.52,1.9,1.9,M(0xb87a50));add(S,box(2.3,.1,.4),M(0xb87a50),1.75,2.02,-1.4);
 const D=new T.Group();D.position.set(-2.1,0,-1.5);S.add(D);add(D,box(1.3,2.75,.1),M(0x8a5030),0,1.37,0);add(D,box(1.1,2.6,.14),M(0xc07a42),0,1.3,.02);[.75,1.9].forEach(y=>add(D,box(.75,.85,.06),M(0xa86636),0,y,.1));add(D,sph(.07),M(0xffcf5a,{metalness:.6,roughness:.3}),.4,1.25,.18);
 add(S,cyl(2.5,2.5,.04,64),M(0x9a3f4c,{roughness:1}),.3,.02,.9,{cast:false});add(S,cyl(2.2,2.2,.05,64),M(0xd9a06a,{roughness:1}),.3,.025,.9,{cast:false});add(S,cyl(2.0,2.0,.06,64),M(0x9a3f4c,{roughness:1}),.3,.03,.9,{cast:false});
 const wd=M(0x8a522e);add(S,cyl(.5,.5,.08),wd,-.55,.95,-.4);[0,1,2].forEach(i=>add(S,cyl(.04,.04,.95),wd,-.55+Math.cos(i*2.1+.5)*.33,.47,-.4+Math.sin(i*2.1+.5)*.33));
 const l=lamp(S,-.55,.99,-.4,.8),g=glow(S,0xff9a38,5.5,-.55,1.95,-.1,.6),p=point(S,0xffa040,24,12,-.55,2.1,.7);
 const m=man(S);m.scale.setScalar(1.02);
 if(!second){const a=new T.Group();a.position.set(1.45,0,0);a.rotation.y=-.35;S.add(a);const c=M(0xc4434c,{roughness:.85});add(a,box(1.5,.5,1.15,.14),c,0,.4,0);add(a,box(1.5,1.5,.35,.16),c,0,1,-.5);[-1,1].forEach(k=>{add(a,box(.32,.95,1.2,.15),c,k*.75,.52,.05);[-.4,.45].forEach(z=>add(a,cyl(.05,.04,.18),wd,k*.6,.08,z))});a.add(m);m.position.set(0,.18,.12);m.legs.forEach(q=>q.rotation.x=-1.45);m.arms.forEach((q,i)=>{q.rotation.x=-.75;q.rotation.z=(i?1:-1)*.1})}
 else{m.position.set(.72,0,.25)}
 const ms=new T.SpotLight(0x7d9cff,0,30,.42,.35,.4);ms.position.set(4.6,7.4,-8);ms.target.position.set(-.1,0,3.2);S.add(ms,ms.target);
 // feixe de luar visivel
 const bg=new T.BufferGeometry();bg.setAttribute('position',new T.Float32BufferAttribute([.85,4,-1.4,2.65,4,-1.4,1.6,.05,3.6,.85,4,-1.4,1.6,.05,3.6,-1.5,.05,3.6],3));const bm=add(S,bg,new T.MeshBasicMaterial({color:0x5f80ff,transparent:true,opacity:0,side:T.DoubleSide,blending:T.AdditiveBlending,depthWrite:false}),0,0,0,{cast:false});bm.receiveShadow=false;
 const c0=new T.Color(0xffd4b0),c1=new T.Color(0x7f95ff),k0=new T.Color(0xffcfa0);
 return{S,C,f(t,u){tw(t);C.position.z=10.8-u*.12;const off=second?ss(21.72,21.88,t):0,k=(1+.04*Math.sin(t*5))*(1-off);g.material.opacity=.6*k;p.intensity=24*k;l.shade.material.emissiveIntensity=1.1*k;l.shade.material.color.set(0xffdf90).lerp(new T.Color(0x8088b0),off);
  L.h.color.copy(c0).lerp(c1,off);L.h.intensity=.75;L.d.color.copy(k0).lerp(c1,off);L.d.intensity=1-.5*off;ms.intensity=off*26;bm.material.opacity=off*.17;sk.material.color.set(0x182460).lerp(new T.Color(0x2c45a8),off);
  if(second){const r=ss(21.2,21.65,t)*(1-ss(22.2,22.8,t));m.rotation.y=-1.0*(1-ss(22.2,23,t))+ss(22.2,23,t)*.25;m.arms[0].rotation.x=-1.65*r;m.head.rotation.x=.12*ss(22.5,23.2,t)-.25*ss(23.5,24.3,t);m.position.y=Math.sin(t*2)*.008}
  else{m.head.rotation.y=-.5+.65*ss(14.3,14.8,t);m.head.rotation.x=.35*ss(14.6,15.1,t)+Math.sin(t*2)*.02}}}}

function road(){const S=new T.Scene();S.background=sky('#050824','#26306e');const C=cam(2.7,12,.235);lights(S,[0xb4c0f2,0x3a3648],1.4,0xd3dcff,1.9,[6,9,7],10);
 const tw=stars(S,90,2,15);moon(S,5.2,7.6,-18,1.15);hills(S,0x4a5488);ground(S,0x4a6272);
 const c=new T.CatmullRomCurve3([[-.6,0,14],[-.4,0,6],[.2,0,1],[1.4,0,-5],[2.3,0,-10],[1.8,0,-15]].map(a=>new T.Vector3(...a)));
 const strip=(w,y,m,a=0,b=1)=>{const v=[],ix=[],n=60;for(let i=0;i<=n;i++){const u=a+(b-a)*i/n,p=c.getPoint(u),d=c.getTangent(u),k=new T.Vector3(-d.z,0,d.x).multiplyScalar(w/2);v.push(p.x-k.x,y,p.z-k.z,p.x+k.x,y,p.z+k.z);if(i<n){const j=i*2;ix.push(j,j+1,j+2,j+1,j+3,j+2)}}const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(v,3));g.setIndex(ix);g.computeVertexNormals();m.side=T.DoubleSide;return add(S,g,m,0,0,0,{cast:false})};
 strip(2.7,.012,M(0xa0a4c0));strip(2.4,.02,M(0x64647e,{roughness:1}));for(let i=0;i<16;i++)strip(.09,.03,M(0xffe9b0),i/16,i/16+.028);
 const h=new T.Group();h.position.set(-2.35,0,-.2);h.rotation.y=.35;S.add(h);add(h,box(1.9,1.5,1.6,.05),M(0xc98a68),0,.75,0);const rf=M(0xa8403f);[-1,1].forEach(k=>add(h,box(1.5,.14,2.0,.05),rf,k*.55,1.95,0,{r:[0,0,-k*.72]}));const tri=new T.Shape([new T.Vector2(-.95,1.48),new T.Vector2(.95,1.48),new T.Vector2(0,2.3)]);add(h,new T.ExtrudeGeometry(tri,{depth:1.5,bevelEnabled:false}),M(0xc98a68),0,0,-.75);add(h,box(.28,.8,.28),M(0x7a4a48),-.5,2.3,-.3);
 add(h,box(.55,.55,.06),new T.MeshStandardMaterial({color:0xffd070,emissive:0xffb63c,emissiveIntensity:1.25}),-.35,.85,.81);win(h,-.35,.85,.83,.55,.55,M(0xf2dcc0),.07);add(h,box(.45,.95,.08),M(0x6a3a2a),.5,.48,.81);const g=glow(h,0xffa23c,3,-.35,.85,1.1,.65);point(h,0xffa040,8,5,-.35,.85,1.6);
 const s=new T.Group();s.position.set(2.35,0,1.3);s.rotation.y=-.2;S.add(s);const w=M(0xb07845);add(s,cyl(.07,.08,1.6),w,0,.8,0);const ar=new T.Shape([[-.62,-.2],[.38,-.2],[.68,0],[.38,.2],[-.62,.2]].map(a=>new T.Vector2(...a)));add(s,new T.ExtrudeGeometry(ar,{depth:.09,bevelSize:.02,bevelThickness:.02}),w,0,1.4,.05);const dk=M(0x3a2218);add(s,box(.55,.06,.04,.01),dk,-.08,1.4,.18);[-1,1].forEach(k=>add(s,box(.22,.06,.04,.01),dk,.14,1.4+k*.065,.18,{r:[0,0,-k*.75]}));
 [[-4.6,-5,1.2],[4.6,-4,1.3],[5.2,-8,1.5],[-1.4,-9,1.2],[-6,-10,1.6]].forEach(a=>tree(S,...a,0x2a7466));
 const q=woman(S);q.scale.setScalar(.95);const fs=[];for(let i=0;i<34;i++){const u=.40+i*.0135,p=c.getPoint(u);const f=add(S,new T.CircleGeometry(.075,14),new T.MeshBasicMaterial({color:0xc5cbf0}),p.x+(i%2?.14:-.14)+.45,.035,p.z,{r:[-Math.PI/2,0,0],s:[1,1.7,1],cast:false});f.userData.u=u;fs.push(f)}
 return{S,C,f(t,u){tw(t);C.position.z=12-u*.08;g.material.opacity=.62+.04*Math.sin(t*5);const k=.40+.45*cl((t-15.5)/4.0),p=c.getPoint(k),d=c.getTangent(k);q.position.set(p.x+.45,0,p.z);q.rotation.y=Math.atan2(d.x,d.z);q.walk(t);const f=1-ss(18.9,19.4,t);q.visible=f>0;q.scale.setScalar(.95*f+.001);fs.forEach(a=>a.visible=a.userData.u<k-.01)}}}

function roof(quote){const S=new T.Scene();S.background=tex(8,960,(c,w,h)=>{const g=c.createLinearGradient(0,0,0,h*.4);g.addColorStop(0,'#050824');g.addColorStop(.55,'#1d1f68');g.addColorStop(1,'#5a3a94');c.fillStyle=g;c.fillRect(0,0,w,h)});const C=cam(1.75,11.2,.265);lights(S,[0x98a2ff,0x3a2850],1.5,0xc2ccff,2.0,[-5,9,7],8);const tw=stars(S,300,-1,21,-45,14);
 [[-7,-9,3,1.4],[-3.6,-11,2.6,2.0],[.5,-12,3,1.5],[4,-10,2.6,1.9],[7.6,-9,3,1.2]].forEach(([x,z,w,h],i)=>{add(S,box(w,8,2,.1),M(0x2c2a64),x,h-4,z);for(let j=0;j<3;j++)if((i+j)%2&&!quote)add(S,box(.22,.28,.05,.01),new T.MeshBasicMaterial({color:0xffc060}),x-.7+j*.6,h-.6-j*.35,z+1.03)});
 const t0=tex(512,512,c=>{c.fillStyle='#5b4a78';c.fillRect(0,0,512,512);for(let r=0;r<8;r++)for(let i=-1;i<8;i++){c.fillStyle=['#6b5789','#62507f','#705c8f'][(r*3+i+3)%3];c.beginPath();c.roundRect(i*64+(r%2)*32+2,r*64+2,60,60,6);c.fill()}});t0.wrapS=t0.wrapT=T.RepeatWrapping;t0.repeat.set(16,8);const fl=add(S,new T.PlaneGeometry(36,18),M(0xffffff,{map:t0,roughness:1}),0,0,7,{r:[-Math.PI/2,0,0],cast:false});
 add(S,box(36,.55,.35,.06),M(0x75629a),0,.27,-1.8);add(S,box(36,.12,.5,.05),M(0x9482b8),0,.58,-1.8);
 const c=new T.Group();c.position.set(2.05,0,-.6);S.add(c);add(c,box(.85,1.7,.85,.04),M(0x9a5058),0,.85,0);add(c,box(1.05,.18,1.05),M(0xb8737a),0,1.75,0);[-.2,.2].forEach(x=>add(c,cyl(.11,.13,.3),M(0x5a3a48),x,1.95,0));for(let i=0;i<6;i++)for(let j=0;j<2;j++)add(c,box(.3,.09,.03,.01),M(0xb0646a),-.2+j*.38-(i%2)*.06,.25+i*.24,.42,{cast:false});
 const sm=[...Array(6)].map(()=>glow(S,0x9a90c8,1,0,0,-.6,.2));const st=new T.Mesh(new T.PlaneGeometry(5,.1),new T.MeshBasicMaterial({color:0xffffff,transparent:true,map:tex(128,8,c=>{const g=c.createLinearGradient(0,0,128,0);g.addColorStop(0,'rgba(255,255,255,0)');g.addColorStop(1,'#fff');c.fillStyle=g;c.fillRect(0,0,128,8)})}));S.add(st);
 let m;if(!quote){m=man(S,{scarf:0xe02c40,back:1});m.position.set(-.35,0,.6);m.scale.setScalar(1.05)}
 return{S,C,f(t,u){C.position.z=11.2-u*.06;tw(t,quote?1:.3+.7*ss(25,28,t));sm.forEach((q,i)=>{const a=(t*.35+i/6)%1;q.position.set(1.9+Math.sin(a*4+i)*.12+a*.4,2.1+a*1.9,-.6);q.scale.setScalar(.35+a*.9);q.material.opacity=.3*(1-a)*Math.min(1,a*6)});
  const a=cl((t-27.75)/.75);st.visible=!quote&&a>0&&a<1;st.position.set(-9+a*13,15.5-a*4,-44);st.rotation.z=-.3;st.material.opacity=Math.sin(a*3.14);
  if(m){m.rotation.y=2.75;m.head.rotation.x=-.12-.3*ss(25.6,26.6,t);m.head.rotation.y=.15*Math.sin(t*.8);m.tail.rotation.x=.15+Math.sin(t*2.2)*.12;m.tail.rotation.z=Math.sin(t*1.7)*.12;m.tail2.rotation.x=.12+Math.sin(t*2.2+1)*.1;m.position.y=Math.sin(t*2)*.008}}}}

{const f=new FontFace('Noto Sans','url(Noto.ttf)',{weight:'100 900'});await f.load();document.fonts.add(f)}
const mk=[()=>building('night'),calendar,()=>building('winter'),sill,()=>room(0),road,()=>room(1),()=>roof(0),()=>building('dark'),()=>roof(1)],cut=[0,6.87,8.47,10.42,12.75,15.62,20.52,24.97,29.53,33.93,99],inst={};
function draw(i,t,al){if(!inst[i]){s=7+i;inst[i]=mk[i]()}const q=inst[i];q.f(t,t-cut[i]);R.render(q.S,q.C);cx.globalAlpha=al;cx.drawImage(R.domElement,0,0)}
window.frame=t=>{let i=0;while(t>=cut[i+1])i++;const h=.14;let j=i,a=1;
 if(i<9&&t>cut[i+1]-h){j=i+1;a=(t-cut[i+1]+h)/(2*h)}else if(i>0&&t<cut[i]+h){j=i;i--;a=(t-cut[j]+h)/(2*h)}
 draw(i,t,1);if(j!=i)draw(j,t,a);return out.toDataURL('image/jpeg',.94)};

// Natal: tempos em segundos do video (voz comeca em .3)
function natal(love,ped){const S=new T.Scene();S.background=love?sky('#1a1040','#c46a9c'):sky('#070b2a','#31437f');const C=cam(1.7,12,.265);const L=lights(S,[0xb4c0f2,0x3a3648],1.25,0xd3dcff,1.6,[-5,9,8]);
 const tw=stars(S,110,1,15);moon(S,6.2,5.9,-18,.9);hills(S,0xaebbe2);ground(S,0xdfe6fa);const F=snow(S,190);
 [[-5.6,-6,1.3],[5.2,-5,1.2],[-3.6,-9,1.4],[7,-9,1.6]].forEach(a=>tree(S,...a,0x2c7a63,1));
 // casinha
 const h=new T.Group();h.position.set(-3.3,0,-3);h.rotation.y=.4;S.add(h);const wm=M(0xc98a68),rf=M(0xf4f7ff);add(h,box(2,1.5,1.6,.05),wm,0,.75,0);[-1,1].forEach(k=>add(h,box(1.55,.2,2.05,.09),rf,k*.57,1.97,0,{r:[0,0,-k*.72]}));const tri=new T.Shape([new T.Vector2(-1,1.48),new T.Vector2(1,1.48),new T.Vector2(0,2.35)]);add(h,new T.ExtrudeGeometry(tri,{depth:1.5,bevelEnabled:false}),wm,0,0,-.75);const lit=new T.MeshStandardMaterial({color:0xffd070,emissive:0xffb63c,emissiveIntensity:1.2});add(h,box(.6,.55,.06),lit,.35,.85,.81);win(h,.35,.85,.83,.6,.55,M(0xf2dcc0),.07);add(h,box(.45,.95,.08),M(0x9a3034),-.5,.48,.81);glow(h,0xffa23c,3,.35,.85,1.1,.5);
 // arvore grande
 const g=new T.Group();S.add(g);g.position.set(0,0,-.8);g.scale.setScalar(.84);add(g,cyl(.2,.25,.6),M(0x5a3626),0,.3,0);const gm=M(0x1f6b52);[[1.35,1.3,1.1],[1.08,1.2,1.85],[.8,1.1,2.55],[.52,1,3.2]].forEach(([r,q,y])=>{add(g,new T.ConeGeometry(r,q,40),gm,0,y,0);add(g,new T.TorusGeometry(r*.93,.045,10,48),M(0xf2f6ff),0,y-q/2+.07,0,{r:[Math.PI/2,0,0]})});
 const B=[];const cs=[0xff4a5c,0xffc83c,0x4aa8ff,0xff8ad0,0x7dff9a];[[1.3,.62],[1.04,1.42],[.77,2.15],[.5,2.83]].forEach(([r,y],j)=>{const n=11-j*2;for(let i=0;i<n;i++){const a=i/n*6.28+j*.5,c=cs[(i+j)%5];const m=new T.MeshStandardMaterial({color:c,emissive:c,emissiveIntensity:0,roughness:.25});const R=r*.86,q=add(g,sph(.085),m,Math.sin(a)*R,y+.2,Math.cos(a)*R);const w=Math.cos(a)>0?glow(g,c,.75,Math.sin(a)*R,y+.2,Math.cos(a)*R+.1,0):null;B.push([m,w,j*.14+i*.02,i])}});
 const sg=new T.Shape();for(let i=0;i<10;i++){const a=i*Math.PI/5,r=i%2?.16:.36;sg[i?'lineTo':'moveTo'](Math.sin(a)*r,Math.cos(a)*r)}const sm=new T.MeshStandardMaterial({color:0xffcf4a,emissive:0xffb020,emissiveIntensity:0,roughness:.3});const st=add(g,new T.ExtrudeGeometry(sg,{depth:.1,bevelSize:.03,bevelThickness:.03}),sm,0,3.95,-.05);const sw=glow(g,0xffc860,3,0,3.95,.3,0);const p=point(S,0xffb050,0,12,0,2.2,2.2);
 // presentes
 const G=[[-.75,.55,.5,0xe03440,0xffd45a,8.75],[.72,.62,.6,0x2f7fe0,0xffffff,8.9],[-.1,.8,.4,0x3fae5c,0xff5a6a,9.05],[1.25,.3,.42,0xb05ae0,0xffd45a,9.2],[-1.3,.35,.38,0xffa93c,0xe03440,9.3]].map(([x,z,k,a,b,t0])=>{const q=new T.Group();q.position.set(x,0,z);q.rotation.y=x*.5;S.add(q);add(q,box(k,k*.85,k,.03),M(a),0,k*.43,0);add(q,box(k*.18,k*.87,k*1.03,.01),M(b),0,k*.43,0);add(q,box(k*1.03,k*.87,k*.18,.01),M(b),0,k*.43,0);[-1,1].forEach(e=>add(q,new T.TorusGeometry(k*.15,k*.045,10,20),M(b),e*k*.15,k*.98,0,{r:[0,0,e*.4]}));q.userData=t0;return q});
 // familia que chega ("por perto")
 const cap2=q=>{const r=M(0xe03440),w=M(0xffffff);add(q.head,new T.ConeGeometry(.36,.6,28),r,.03,.5,-.04,{r:[-.12,0,-.15]});add(q.head,new T.TorusGeometry(.34,.075,12,32),w,0,.24,-.02,{r:[Math.PI/2-.12,0,0]});add(q.head,sph(.1),w,.1,.83,-.08)};
 const P=love||ped?[]:[[toy(S,{top:0x9a5cc6,leg:0x3a2d57,hair:0x6d3523,happy:1,long:1,scarf:0xf0c6d8}),-1.75,.1,.8,-1],[toy(S,{top:0x3f8f5c,leg:0x2b2d3f,hair:0x2a1c1a,happy:1,scarf:0xe02c40,btn:1}),1.62,.1,.86,1],[toy(S,{top:0xffb03c,leg:0x34507e,hair:0x4a2a1c,happy:1,scarf:0x4aa8ff}),2.3,.95,.56,1]];P.forEach(a=>cap2(a[0]));
 let c1,c2,H=[],pf;if(ped){
  // tempos do video = tempos da voz + .3
  const o={top:0x25232b,leg:0x2b2930,hair:0x1d1719,scarf:0xc42438,skin:0xa8704e,tuft:1},a=toy(S,o),b=toy(S,{...o,happy:1});[a,b].forEach(q=>q.scale.setScalar(.95));
  const lab=(txt,bg,w=256)=>tex(w,256,c=>{c.fillStyle=bg;c.fillRect(0,0,w,256);c.fillStyle='#fff';c.font=`800 ${txt.length>1?104:210}px "Noto Sans"`;c.textAlign='center';c.textBaseline='middle';c.fillText(txt,w/2,138)});
  const gift=(k,c,rb)=>{const q=new T.Group();S.add(q);add(q,box(k,k*.85,k,.03),M(c),0,k*.43,0);add(q,box(k*.18,k*.87,k*1.03,.01),M(rb),0,k*.43,0);[-1,1].forEach(e=>add(q,new T.TorusGeometry(k*.15,k*.045,10,20),M(rb),e*k*.15,k*.98,0,{r:[0,0,e*.4]}));return q};
  const i1=gift(.55,0x3fae5c,0xffd45a);i1.position.set(-1.95,0,1.2);
  const i2=new T.Group();S.add(i2);add(i2,box(.95,.95,.95,.05),M(0xb05ae0),0,.48,0);add(i2,new T.PlaneGeometry(.8,.8),M(0xffffff,{map:lab('?','#b05ae0')}),0,.48,.485,{cast:false});add(i2,box(1.03,.2,1.03,.05),M(0xffd45a),0,1.0,0);i2.position.set(-1.0,0,.9);i2.rotation.y=.2;
  const i3=new T.Group();S.add(i3);add(i3,box(.72,1.3,.12,.08),M(0x17151c,{roughness:.3}),0,.68,0);add(i3,new T.PlaneGeometry(.6,1.12),new T.MeshBasicMaterial({map:tex(256,480,c=>{c.fillStyle='#19b39f';c.fillRect(0,0,256,480);c.fillStyle='#fff';c.textAlign='center';c.font='800 100px "Noto Sans"';c.fillText('PIX',128,215);c.font='800 130px "Noto Sans"';c.fillText('$',128,360)})}),0,.68,.075,{cast:false});i3.position.set(1.85,0,1.2);i3.rotation.y=-.25;
  const I=[[i1,11.34],[i2,12.5],[i3,14.14]],cs=[0xe03440,0x2f7fe0,0x3fae5c,0xb05ae0,0xffa93c],R=[...Array(22)].map((_,i)=>{const q=gift(.34+rnd()*.24,cs[i%5],i%2?0xffd45a:0xffffff);const x=(rnd()-.5)*5.6,z=rnd()*1.7-.5;q.position.set(x,0,z);q.rotation.y=rnd()*3;q.userData={t:16.1+rnd()*1.5,v:3+rnd()};if(Math.abs(x-.65)<.75&&z>.3)q.position.z=-.3;return q});
  pf=t=>{const hp=t>11.2,q=hp?b:a;a.visible=!hp;b.visible=hp;const w=cl((t-.2)/1.5),bend=ss(6.7,7.1,t)*(1-ss(8.6,8.95,t)),j=ss(16.1,16.3,t);
   q.walk(t,1-ss(.85,1,w));q.position.x=.65+(1-w)*3;q.position.z=1.1;q.position.y+=j*Math.abs(Math.sin(t*7))*.28;
   q.rotation.y=-1.4*(1-ss(.8,1,w))-1.9*bend+(hp?0:.0);q.rotation.x=0;q.head.rotation.x=.55*bend+.32*ss(8.9,9.2,t)*(hp?0:1);q.head.rotation.y=bend*.5*Math.sin(t*5)+(hp&&!j?-.5*ss(11.3,11.6,t)*(1-ss(13.9,14.2,t))+.5*ss(14,14.3,t):0);
   q.arms[0].rotation.z=-.16-2.4*j;q.arms[1].rotation.z=.16+2.4*j;if(!hp&&t>8.9){const k=ss(8.9,9.2,t);q.arms[0].rotation.z=-.16-.6*k;q.arms[1].rotation.z=.16+.6*k}
   I.forEach(([m,t0])=>{const e=cl((t-t0)/.3);m.visible=e>0;m.scale.setScalar(e<1?Math.max(.001,e*(1+.6*Math.sin(e*Math.PI))):1)});
   R.forEach(m=>{const u=m.userData,d=t-u.t;m.visible=d>0;const y=5-4.9*d*d;m.position.y=y>0?y:Math.max(0,.35*Math.sin(Math.min(Math.PI,(d-1.01)*8)))})}}
 if(love){const rs=M(0xc4283c);
  c1=toy(S,{top:0x25232b,leg:0x2b2930,hair:0x1d1719,scarf:0xc42438,skin:0xa8704e,happy:1,tuft:1});c2=toy(S,{stripes:1,top:0,leg:0x6f95c4,hair:0x3a2019,skin:0x8a5439,happy:1,curls:1,streak:rs});[c1,c2].forEach((q,i)=>q.scale.setScalar(i?.84:.9));
  const hs=new T.Shape();hs.moveTo(0,-.42);hs.bezierCurveTo(-.7,.05,-.42,.55,0,.22);hs.bezierCurveTo(.42,.55,.7,.05,0,-.42);const hg=new T.ExtrudeGeometry(hs,{depth:.14,bevelSize:.05,bevelThickness:.05,curveSegments:20});const hm=[0xff4d6d,0xff8fb3,0xff2f55].map(c=>M(c,{emissive:c,emissiveIntensity:.35,roughness:.3}));for(let i=0;i<16;i++){const q=add(S,hg,hm[i%3],0,0,0,{cast:false});q.userData={x:(rnd()-.5)*5.4,z:rnd()*1.6-.4,o:rnd(),k:.22+rnd()*.25,b:i>5};H.push(q)}}
 return{S,C,f(t){tw(t);F(t);C.position.z=12.4-t*.05-.35*(love?ss(14.6,15.4,t):ss(11.8,12.6,t));if(love){const j=ss(14.7,14.9,t);c1.position.set(-.5,Math.abs(Math.sin(t*6))*.16*j,1.1);c2.position.set(.52,Math.abs(Math.sin(t*6+.5))*.16*j,1.1);c1.rotation.y=.3;c2.rotation.y=-.3;c1.head.rotation.z=-.1+.05*Math.sin(t*1.8);c2.head.rotation.z=.12+.05*Math.sin(t*1.8+1);c1.arms[1].rotation.z=.5;c2.arms[0].rotation.z=-.5;c1.arms[0].rotation.z=-.16-2.3*j;c2.arms[1].rotation.z=.16+2.3*j;
  H.forEach((q,i)=>{const u=q.userData,a=(t*.17+u.o)%1,v=u.b?j:1;q.visible=v>0;q.position.set(u.x+Math.sin(t*1.3+i)*.2,.6+a*4.4,u.z);q.rotation.set(0,Math.sin(t*1.6+i)*.7,.15*Math.sin(t+i));q.scale.setScalar(Math.max(.001,u.k*v*Math.sin(Math.PI*a)))})}const on=love||ped?-2:5.2;B.forEach(([m,w,d,i])=>{const k=ss(on+d,on+d+.12,t)*(.72+.28*Math.sin(t*5+i*2.1));m.emissiveIntensity=k*.55;if(w)w.material.opacity=k*.6});
  const k=ss(on+.6,on+.85,t),f=1+.5*Math.exp(-Math.pow((t-12.2)*2.2,2));sm.emissiveIntensity=k*1.2;st.rotation.y=Math.sin(t*1.5)*.4;sw.material.opacity=k*.9;sw.scale.setScalar(3*f*(.95+.05*Math.sin(t*6)));p.intensity=ss(on,on+.8,t)*13*f;
  if(pf){pf(t);G.forEach(q=>q.visible=false)}else G.forEach(q=>{const e=love?1:cl((t-q.userData)/.3);q.visible=e>0;q.scale.setScalar(e<1?e*(1+.6*Math.sin(e*Math.PI)):1)});
  P.forEach(([q,x,z,s0,k],i)=>{const a=cl((t-9.5-i*.15)/1.5),e=1-Math.pow(1-a,2);q.visible=a>0;q.scale.setScalar(s0);q.position.set(x+k*(1-e)*3,0,z);q.rotation.y=-k*(1.4*(1-ss(.75,1,a))+.12);q.walk(t,1-ss(.8,1,a));const w=ss(11.8,12.1,t);q.arms.forEach((r,j)=>{r.rotation.z=(j?1:-1)*(.16+w*(2.35+.25*Math.sin(t*9+i)))});q.position.y+=w*Math.abs(Math.sin(t*6+i))*.13;q.head.rotation.x=0})}}}
mk[20]=()=>natal(0);cut[20]=0;mk[21]=()=>natal(1);cut[21]=0;mk[22]=()=>natal(0,1);cut[22]=0;window.presente=t=>{draw(22,t,1);return out.toDataURL('image/jpeg',.94)};window.amor=t=>{draw(21,t,1);return out.toDataURL('image/jpeg',.94)};
window.natal=t=>{draw(20,t,1);return out.toDataURL('image/jpeg',.94)};
window.ready=1;
