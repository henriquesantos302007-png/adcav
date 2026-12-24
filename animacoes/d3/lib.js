// Pecas 3D (pessoas, luzes, mar, madeira). As cenas de cada historia ficam em world.js.
import * as T from 'three';
const W=720,H=1280,CY=235,VH=2560;                       // centro optico na faixa de cima; o chao continua atras das narradoras
const R=new T.WebGLRenderer({canvas:document.getElementById('c'),antialias:true,preserveDrawingBuffer:true});
R.setSize(W,H);R.shadowMap.enabled=true;R.shadowMap.type=T.PCFSoftShadowMap;R.toneMapping=T.ACESFilmicToneMapping;
const {sin,cos,PI,abs,min,max}=Math,cl=x=>min(1,max(0,x)),es=x=>{x=cl(x);return x*x*(3-2*x)};
let sd=7;const rnd=()=>(sd=(sd*16807)%2147483647)/2147483647;
const M=(c,o={})=>new T.MeshStandardMaterial({color:c,roughness:.75,...o});
const add=(p,g,m,x=0,y=0,z=0)=>{const o=new T.Mesh(g,m);o.position.set(x,y,z);o.castShadow=o.receiveShadow=true;p.add(o);return o};
const box=(p,m,w,h,d,x,y,z)=>add(p,new T.BoxGeometry(w,h,d),m,x,y,z),cyl=(p,m,a,b,h,x,y,z,n=16)=>add(p,new T.CylinderGeometry(a,b,h,n),m,x,y,z),sph=(p,m,r,x,y,z,n=20)=>add(p,new T.SphereGeometry(r,n,n*.7|0),m,x,y,z);
function rope(p,a,b,m,r=.02){a=new T.Vector3(...a);b=new T.Vector3(...b);const o=cyl(p,m,r,r,a.distanceTo(b),0,0,0,6);o.position.copy(a).add(b).multiplyScalar(.5);o.quaternion.setFromUnitVectors(new T.Vector3(0,1,0),b.clone().sub(a).normalize());return o}
function cam(fov,p,l){const vf=2*Math.atan(Math.tan(fov*PI/360)*(VH/2)/CY)*180/PI,c=new T.PerspectiveCamera(vf,W/VH,.1,300);c.setViewOffset(W,VH,0,VH/2-CY,W,H);c.position.set(...p);c.lookAt(...l);return c}
function planks(c1,c2,rx,ry){const k=document.createElement('canvas');k.width=k.height=256;const g=k.getContext('2d');for(let i=0;i<8;i++){g.fillStyle=i%2?c1:c2;g.fillRect(0,i*32,256,32);g.fillStyle='#0007';g.fillRect(0,i*32,256,2);g.fillRect((i*97)%256,i*32,2,32);for(let j=0;j<14;j++){g.fillStyle='#0002';g.fillRect(rnd()*256,i*32+rnd()*30,40+rnd()*60,1)}}const t=new T.CanvasTexture(k);t.wrapS=t.wrapT=T.RepeatWrapping;t.repeat.set(rx,ry);t.colorSpace=T.SRGBColorSpace;return t}
function sprite(txt,col,s){const k=document.createElement('canvas');k.width=k.height=128;const g=k.getContext('2d');if(txt){g.font='900 110px Inter,sans-serif';g.textAlign='center';g.textBaseline='middle';g.lineWidth=12;g.strokeStyle='#0a0618';g.strokeText(txt,64,68);g.fillStyle=col;g.fillText(txt,64,68)}else{const q=g.createRadialGradient(64,64,0,64,64,64);q.addColorStop(0,col);q.addColorStop(1,'#0000');g.fillStyle=q;g.fillRect(0,0,128,128)}const t=new T.CanvasTexture(k);t.colorSpace=T.SRGBColorSpace;const o=new T.Sprite(new T.SpriteMaterial({map:t,transparent:true,depthWrite:false,fog:!txt}));o.scale.setScalar(s);return o}
// ---------- pessoas
const SK=0xe8b08c;
function person(o){
 const g=new T.Group(),b=new T.Group();g.add(b);g.b=b;const sk=M(o.skin||SK,{roughness:.6}),top=M(o.top),pant=M(o.pant||0x2b2f45),hair=M(o.hair||0x3a2418),dk=M(0x14100f,{roughness:.35});
 if(o.dress){add(b,new T.LatheGeometry([[0,0],[.40,.02],[.37,.14],[.28,.42],[.17,.70],[.19,.92],[.13,1.06],[0,1.08]].map(p=>new T.Vector2(...p)),28),top,0,.02,0);add(b,new T.TorusGeometry(.385,.03,8,28),M(o.trim),0,.07,0).rotation.x=PI/2;const s=add(b,new T.TorusGeometry(.172,.028,8,24),M(o.trim),0,.73,0);s.rotation.x=PI/2}
 else{for(const s of[-1,1]){add(b,new T.CapsuleGeometry(.085,.34,6,12),pant,s*.1,.32,0);const f=sph(b,dk,.1,s*.1,.07,.045);f.scale.set(.95,.65,1.5)}
  add(b,new T.LatheGeometry([[0,0],[.2,.01],[.215,.1],[.21,.32],[.235,.46],[.16,.57],[.07,.6],[0,.6]].map(p=>new T.Vector2(...p)),24),top,0,.5,0).scale.z=.78;
  if(o.stripe)for(let i=0;i<4;i++){const q=add(b,new T.TorusGeometry(.216,.017,6,28),M(o.stripe),0,.6+i*.1,0);q.rotation.x=PI/2;q.scale.set(1.01+(i==3)*.07,.80+(i==3)*.05,1)}
  if(o.coat){for(const s of[-1,1]){for(let i=0;i<3;i++)sph(b,M(0xe8b84a,{metalness:.8,roughness:.3}),.022,s*.065,.66+i*.12,.178,10);const e=box(b,M(0xe8b84a,{metalness:.6,roughness:.4}),.13,.035,.13,s*.2,1.0,0);e.rotation.z=-s*.3}
   add(b,new T.CylinderGeometry(.215,.29,.3,24,1,true),M(o.top,{side:T.DoubleSide}),0,.46,0).scale.z=.8}}
 cyl(b,sk,.06,.07,.12,0,1.1,0);
 const h=new T.Group();h.position.set(0,1.36,0);b.add(h);g.h=h;const hd=sph(h,sk,.25,0,0,0,28);hd.scale.set(1,1,.94);
 for(const s of[-1,1]){sph(h,sk,.05,s*.245,-.01,0,10);const w=sph(h,M(0xffffff,{roughness:.3}),.056,s*.09,.02,.196,14);w.scale.set(.85,1.15,.5);const e=sph(h,M(o.eye||0x2a3a66,{roughness:.2}),.036,s*.088,.015,.221,12);e.scale.set(.9,1.2,.5);sph(h,new T.MeshBasicMaterial({color:0xffffff}),.010,s*.088+.012,.035,.239,8);
  const br=box(h,hair,.09,.018,.02,s*.09,.112,.212);br.rotation.z=s*(o.worry?-.35:-.05);(g.br=g.br||[]).push(br);if(o.dress){const c=sph(h,M(0xf08a86),.035,s*.15,-.06,.185,10);c.scale.z=.3}}
 sph(h,sk,.032,0,-.035,.245,10);const mo=sph(h,M(0x6a1f28),.03,0,-.115,.215,12);mo.scale.set(1.1,.45,.5);g.mo=mo;
 const cap=add(h,new T.SphereGeometry(.266,28,16,0,2*PI,0,PI*.5),hair,0,.02,-.018);cap.rotation.x=-.28;
 const bk=sph(h,hair,.235,0,-.02,-.055,24);bk.scale.set(1.07,1.02,.95);
 if(o.beard){const q=add(h,new T.SphereGeometry(.2,22,14,0,2*PI,PI*.45,PI*.55),hair,0,-.075,.055);q.scale.set(1.08,1.05,1);mo.position.z=.248;mo.position.y=-.1;const mu=add(h,new T.CapsuleGeometry(.022,.09,4,8),hair,0,-.072,.244);mu.rotation.z=PI/2}
 if(o.bun){sph(h,hair,.12,0,.24,-.12);for(const s of[-1,1]){const q=sph(h,hair,.09,s*.19,.03,.1);q.scale.set(.6,1.5,.8)}}
 if(o.pig)for(const s of[-1,1]){sph(h,hair,.095,s*.29,-.02,-.03);sph(h,hair,.065,s*.32,-.14,-.03);sph(h,M(0xff5577),.04,s*.26,.05,0,10)}
 if(o.hat=='cap'){cyl(h,M(0x1b2547),.285,.255,.11,0,.2,-.02,28);cyl(h,M(0x1b2547),.3,.29,.045,0,.27,-.02,28);cyl(h,M(0xe8b84a,{metalness:.7,roughness:.35}),.262,.262,.03,0,.158,-.02,28);const v=add(h,new T.CylinderGeometry(.2,.21,.022,24,1,false,-PI/2,PI),dk,0,.14,.13);v.rotation.x=.2;sph(h,M(0xe8b84a,{metalness:.7,roughness:.3}),.035,0,.21,.25,10)}
 if(o.hat=='beanie'){const q=add(h,new T.SphereGeometry(.275,24,14,0,2*PI,0,PI*.45),M(o.hc),0,.035,-.02);q.rotation.x=-.18;const t=add(h,new T.TorusGeometry(.262,.035,8,28),M(o.hc),0,.085,-.025);t.rotation.x=PI/2-.18}
 if(o.hat=='band'){const t=add(h,new T.TorusGeometry(.262,.03,8,28),M(o.hc),0,.11,-.02);t.rotation.x=PI/2-.15;sph(h,M(o.hc),.05,.24,.08,-.12,10)}
 g.arm=[-1,1].map(s=>{const a=new T.Group();a.position.set(s*(o.dress?.17:.235),1.0,0);b.add(a);add(a,new T.CapsuleGeometry(.062,.2,6,12),top,0,-.14,0);const f=new T.Group();f.position.y=-.27;a.add(f);add(f,new T.CapsuleGeometry(.055,.14,6,12),o.coat||o.dress||o.long?top:sk,0,-.09,0);sph(f,sk,.068,0,-.22,0,12);a.f=f;a.s=s;a.rotation.z=s*.18;return a});
 g.scale.setScalar(o.s||1);return g}
const CREW=[[0xf2efe6,0x27427c,'beanie',0xb03038,0x5a3a20,1],[0x7c3034,0,'band',0xe0b040,0x1c1410,0],[0xe9e4d4,0xa83030,'beanie',0x2c4a80,0xc27a34,1],[0x46624a,0,'beanie',0x33363f,0x86868a,1],[0xf2efe6,0x2c6a5c,'band',0xc04040,0x2a1a12,0],[0x5a5f78,0,'beanie',0x7a5a34,0x6a4424,1],[0xece6d6,0x3a3a48,'band',0x3a6aa8,0xd0a050,0]];
const SKN=[0xe8b08c,0x9a6240,0xf0bc98,0xe0a480,0x6e4530,0xd89c74,0xf0c09c];
function family(){return{cap:person({top:0x223468,coat:1,pant:0x1a1f33,hat:'cap',beard:1,hair:0x4a2e1c,s:1.06}),sarah:person({top:0x9a4470,trim:0xf2d8e0,dress:1,bun:1,hair:0x6a3a1c,eye:0x3a5a3a}),soph:person({top:0xf2b23e,trim:0xffffff,dress:1,pig:1,hair:0xa8662c,eye:0x3a5a8a,s:.6}),
 crew:CREW.map((c,i)=>person({top:c[0],stripe:c[1]||0,hat:c[2],hc:c[3],hair:c[4],beard:c[5],skin:SKN[i],long:i%2==0,s:.97+(i*7%5)*.022}))}}
const all=f=>[f.cap,f.sarah,f.soph,...f.crew];
const idle=(p,u,k)=>{p.b.rotation.z=.03*sin(u*2+k);p.h.rotation.set(.05*sin(u*1.7+k),.25*sin(u*.9+k*1.7),.05*sin(u*1.3+k));p.b.scale.y=1+.012*sin(u*3+k);p.arm.forEach((a,i)=>{a.rotation.set(.12*sin(u*2+k+i*2),0,a.s*(.2+.05*sin(u*2+k)));a.f.rotation.x=-.35})};
// ---------- navio, mar, ceu
const wood=()=>M(0xffffff,{map:planks('#6b4730','#5c3b28',1,1)});
function loft(L,B,D,n=40,k=10,open=0){const v=[],ix=[],uv=[];for(let i=0;i<=n;i++){const s=i/n*2-1,b=B*Math.pow(max(0,1-Math.pow(abs(s),s>0?2.4:4)),.62),sh=.28*D*s*s;for(let j=0;j<=k;j++){const a=(j/k)*PI,c=cos(a);v.push(s*L/2*(1-.06*sin(a)),-Math.pow(sin(a),.8)*D*(1-.35*Math.pow(abs(s),4))+sh,Math.sign(c)*Math.pow(abs(c),.55)*b);uv.push(i/n*4,j/k*2)}}for(let i=0;i<n;i++)for(let j=0;j<k;j++){const a=i*(k+1)+j,b=a+k+1;ix.push(a,a+1,b,b,a+1,b+1)}const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(v,3));g.setAttribute('uv',new T.Float32BufferAttribute(uv,2));g.setIndex(ix);g.computeVertexNormals();return g}
function sail(p,m,pts,bulge=.35){const n=8,v=[],ix=[];const[a,b,c,d]=pts.map(q=>new T.Vector3(...q));for(let i=0;i<=n;i++)for(let j=0;j<=n;j++){const x=i/n,y=j/n,q=a.clone().lerp(b,x).lerp(d.clone().lerp(c,x),y);q.x+=bulge*sin(PI*x)*sin(PI*(.15+.75*y));v.push(q.x,q.y,q.z)}for(let i=0;i<n;i++)for(let j=0;j<n;j++){const q=i*(n+1)+j;ix.push(q,q+1,q+n+1,q+n+1,q+1,q+n+2)}const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(v,3));g.setIndex(ix);g.computeVertexNormals();return add(p,g,m)}
function ship(){const g=new T.Group(),hull=M(0x3a2a26,{side:T.DoubleSide,map:planks('#8a6a55','#765844',1,1)}),wd=M(0x7a5638),sl=M(0xe9e2cf,{side:T.DoubleSide,roughness:.9,emissive:0x2a2a38}),rp=M(0x2a2220);
 add(g,loft(10,1.35,1.5),hull,0,.9,0);const dk=new T.Shape();for(let i=0;i<=40;i++){const s=i/40*2-1,b=1.25*Math.pow(max(0,1-Math.pow(abs(s),s>0?2.4:4)),.62);i?dk.lineTo(s*4.85,b):dk.moveTo(s*4.85,b)}for(let i=40;i>=0;i--){const s=i/40*2-1;dk.lineTo(s*4.85,-1.25*Math.pow(max(0,1-Math.pow(abs(s),s>0?2.4:4)),.62))}
 const d=add(g,new T.ShapeGeometry(dk),M(0x9a7450,{side:T.DoubleSide}),0,.78,0);d.rotation.x=-PI/2;box(g,wd,1.5,.5,1.2,-3,1.0,0);box(g,wd,.9,.3,.8,.2,.95,0);
 for(const s of[-1,1])add(g,new T.TubeGeometry(new T.CatmullRomCurve3(Array.from({length:21},(_,i)=>{const q=i/20*1.96-.98;return new T.Vector3(q*5,.93+.42*q*q,s*1.36*Math.pow(max(0,1-Math.pow(abs(q),q>0?2.4:4)),.62))})),40,.05,6),M(0xd8b878));
 for(const x of[1.9,-1.5])cyl(g,wd,.07,.13,7.6,x,4.4,0);rope(g,[4.4,1.3,0],[7,2.3,0],wd,.08);
 for(const[y,w,h]of[[7.2,1.3,1.25],[5.75,1.6,1.4],[4.1,1.9,1.5]]){const yd=cyl(g,wd,.045,.045,w*2.1,1.98,y,0);yd.rotation.x=PI/2;sail(g,sl,[[2,y-h,-w*1.05],[2,y-h,w*1.05],[2,y,w],[2,y,-w]],.45)}
 sail(g,sl,[[-1.6,2,0],[-4.6,2.1,.35],[-4,5.4,.3],[-1.6,6.9,0]],0);rope(g,[-1.5,1.9,0],[-4.9,2,.35],wd,.05);sail(g,sl,[[2.3,2.2,.1],[6.6,2.3,.1],[2.2,6.9,0],[2.15,6.9,0]],0);
 rope(g,[1.9,8.1,0],[7,2.3,0],rp);rope(g,[-1.5,8.1,0],[1.9,6.6,0],rp);rope(g,[-1.5,8.1,0],[-4.8,1.4,0],rp);for(const x of[1.9,-1.5])for(const s of[-1,1])for(const q of[-.5,0,.5])rope(g,[x,6,0],[x+q,1.1,s*1.2],rp,.012);return g}
function sea(c,amp){const n=110,g=new T.PlaneGeometry(130,130,n,n);g.rotateX(-PI/2);const m=new T.Mesh(g,new T.MeshStandardMaterial({color:c,roughness:.28,metalness:.35,flatShading:true}));m.receiveShadow=true;const P=g.attributes.position,b=P.array.slice();
 m.y=(x,z,u)=>amp*(.5*sin(x*.45+u*1.1)+.35*sin(z*.6-u*1.4+x*.2)+.22*sin(x*1.1-z*.8+u*2));m.up_=u=>{for(let i=0;i<P.count;i++)P.array[i*3+1]=m.y(b[i*3],b[i*3+2],u);P.needsUpdate=true;g.computeVertexNormals()};return m}
function stars(s,n=260){const v=[];for(let i=0;i<n;i++){const a=(rnd()-.5)*2.2,e=rnd()*.9+.02;v.push(sin(a)*110*cos(e),sin(e)*110,-cos(a)*110*cos(e))}const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(v,3));s.add(new T.Points(g,new T.PointsMaterial({color:0xcfd8ff,size:2,sizeAttenuation:false,fog:false})))}
function lights(s,amb,key,ki,p,sz=12){s.add(new T.HemisphereLight(amb,0x1a1420,1.1));const l=new T.DirectionalLight(key,ki);l.position.set(...p);l.castShadow=true;l.shadow.mapSize.set(1024,1024);Object.assign(l.shadow.camera,{left:-sz,right:sz,top:sz,bottom:-sz,far:60});l.shadow.bias=-.002;l.shadow.normalBias=.03;s.add(l);return l}
const mist=(s,n,c,sz,f)=>Array.from({length:n},(_,i)=>{const o=sprite('',c,sz);f(o,i);s.add(o);return o});
function lantern(s,x,y,z,I=14){const g=new T.Group();g.position.set(x,y,z);rope(g,[0,0,0],[0,-1,0],M(0x1a1512));cyl(g,M(0x2a2018,{metalness:.6}),.05,.15,.08,0,-1,0);cyl(g,new T.MeshBasicMaterial({color:0xffd27a}),.09,.09,.22,0,-1.16,0);cyl(g,M(0x2a2018,{metalness:.6}),.15,.15,.05,0,-1.3,0);const l=new T.PointLight(0xffa850,I,14,1.6);l.position.y=-1.2;l.castShadow=true;l.shadow.bias=-.004;l.shadow.normalBias=.04;g.add(l);const h=sprite('','#ffb04066',1.7);h.position.y=-1.15;g.add(h);g.l=l;s.add(g);return g}
function barrel(p,x,y,z,s=1,ry=0,rx=0){const g=new T.Group();add(g,new T.LatheGeometry([[0,-.5],[.3,-.5],[.36,-.25],[.385,0],[.36,.25],[.3,.5],[0,.5]].map(q=>new T.Vector2(...q)),22),M(0xffffff,{map:BT}));for(const q of[-.38,-.15,.15,.38]){const t=add(g,new T.TorusGeometry(.385-.3*q*q*1.6,.018,6,26),M(0x8a90a0,{metalness:.7,roughness:.4}),0,q,0);t.rotation.x=PI/2}g.position.set(x,y,z);g.rotation.set(rx,ry,0);g.scale.setScalar(s);p.add(g);return g}
const BT=planks('#a8703c','#94602f',1,1);BT.rotation=PI/2;
function deck(s,mast=1){const d=add(s,new T.PlaneGeometry(26,26),M(0xffffff,{map:planks('#7a5540','#6a4835',3,7)}));d.rotation.x=-PI/2;const r=M(0x8a6244);box(s,r,26,.12,.2,0,1.0,-2.6);box(s,M(0x5a3e2e),26,.35,.12,0,.17,-2.6);for(let x=-6;x<=6;x+=.55)cyl(s,r,.04,.055,.8,x,.6,-2.6,10);if(mast)cyl(s,M(0x6a4a34),.17,.2,12,0,5,-1.9)}
function boatG(m){const g=new T.Group();add(g,loft(4.6,.95,.95,30,10),m,0,0,0);return g}
export{T,R,sin,cos,PI,abs,min,max,cl,es,rnd,M,add,box,cyl,sph,rope,cam,planks,sprite,person,idle,ship,boatG,sea,stars,lights,mist,lantern,barrel,deck};
