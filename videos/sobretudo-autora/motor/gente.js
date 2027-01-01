// Personagens originais do vídeo: um corpo só, montado por opções.
import {THREE,R,rnd,clamp,mix,peca,por,grupo,funde,m,esf,cap,cil,cone,cx,rx,toro,torno,corrente,obj,fixo,pla} from './base.js';
const RC=.25, RX=.235, RY=.27, RZ=.235;
const cabeca=()=>{const g=new THREE.SphereGeometry(1,40,30),p=g.attributes.position;for(let i=0;i<p.count;i++){let x=p.getX(i),y=p.getY(i),z=p.getZ(i);const k=clamp(-y);x*=RX*(1+.16*k*(1-k)*2-.1*k*k);z*=RZ*(1-.04*k)+(z>0?-.012:0);y*=RY;if(z>0&&y<-.05)z+=.01;p.setXYZ(i,x,y,z);}g.computeVertexNormals();return g;};
const face=(x,y)=>{const k=clamp(-y/RY),rx=RX*(1+.16*k*(1-k)*2-.1*k*k),rz=RZ*(1-.04*k)-.012;return Math.sqrt(Math.max(.02,1-(x/rx)**2-(y/RY)**2))*rz;};
// cabelo = mechas; estilo: [n, comprimento, levanta, desordem, grossura, linha da testa, nuca]
const CAB={curto:[170,.13,.12,.16,.046,.165,-.09],baguncado:[190,.17,.25,.35,.046,.155,-.1],liso:[190,.4,.0,.05,.045,.17,-.02],longo:[220,.46,.05,.1,.05,.17,-.1],cheio:[300,.24,.24,.3,.062,.16,-.2],ondulado:[240,.36,.03,.09,.055,.165,-.12],calvo:[90,.1,.12,.2,.036,9,-.1],coque:[150,.12,.02,.05,.042,.16,-.1]};
const mecha=(B)=>{const g=new THREE.SphereGeometry(1,9,10),p=g.attributes.position;for(let i=0;i<p.count;i++){const y=(p.getY(i)+1)/2,a=1-Math.pow(y,2.2)*.85;p.setXYZ(i,p.getX(i)*a,y,p.getZ(i)*a*.8-y*y*B);}g.computeVertexNormals();return g;};
function cabelo(tipo,cor){ if(!CAB[tipo])return []; const [n,l,sobe,e,gr,fr,tr]=CAB[tipo],o=[],V=(...a)=>new THREE.Vector3(...a);let j=0;
  const base=m(new THREE.SphereGeometry(1,28,18,0,6.2832,0,tipo==='calvo'?0.01:1.15),cor,[0,.012,-.014],{rug:.5,esc:[RX*1.05,RY*1.04,RZ*1.05],rot:[-24,0,0]}),mt=base.material;
  for(let i=0;i<n*3&&j<n;i++){const u=i*2.39996,y=1-(i+.5)/(n*2.6)*2;if(y<-1)break;if(y>.965)continue;const r=Math.sqrt(1-y*y),x=Math.cos(u)*r,z=Math.sin(u)*r,Y=y*RY,lim=z>.3?fr:z>-.15?mix(tr+.05,fr-.05,(z+.15)/.45):tr; if(Y<lim||(tipo==='calvo'&&(Y>.1||z>.2)))continue; j++;
    const N=V(x,y,z).normalize(),risca=V(x*.5+(x>0?.25:-.25)*(l>.2?1:0),-1,z>.1?(l>.2?-.25:.35):z*.4),T=risca.addScaledVector(N,-risca.dot(N)).normalize(),d=T.clone().addScaledVector(N,sobe+.08).add(V((rnd(i)-.5)*e*2,(rnd(i+1)-.35)*e*1.2,(rnd(i+2)-.5)*e*2)).normalize();
    const L=l*(.8+.4*rnd(i+3))*(z>.35&&l>.2?.5:1),c=new THREE.Mesh(mecha(.5+L/gr*(l>.2?.55:.3)*clamp(N.y+.35)),mt),ex=T.clone().cross(N).normalize(),zz=ex.clone().cross(d).normalize();c.position.set(x*RX*1.0,Y*1.0,z*RZ*1.0);c.quaternion.setFromRotationMatrix(new THREE.Matrix4().makeBasis(d.clone().cross(zz).normalize(),d,zz));c.scale.set(gr,L,gr);c.castShadow=true;o.push(c);}
  return [base,...o]; }
const EXP={ // pálpebra de cima, de baixo, inclinação da sobrancelha, altura, boca
  normal:[-6,0,0,0,'leve'],feliz:[-6,-20,-6,.016,'sorriso'],riso:[-4,-34,-9,.026,'riso'],susto:[-35,0,-14,.045,'aberta'],medo:[-22,-2,-24,.035,'triste'],bravo:[32,-14,22,-.018,'brava'],triste:[22,-8,-24,.012,'triste'],serio:[20,-10,7,-.008,'reta'],mau:[38,-18,24,-.02,'dentes'],fechado:[92,-48,-4,0,'reta'],dor:[92,-52,-20,0,'dentes'],grito:[-10,-10,18,.02,'grito'],dorme:[92,-48,0,0,'leve'],choro:[40,-45,-28,.018,'triste']};
function rosto(c){ const g=new THREE.Group(),f={olho:[],sob:[],boca:{}},r=(c.olhoTam??1)*.064,dx=.09,ey=.012;
  for(const s of [-1,1]){const o=new THREE.Group();o.position.set(s*dx,ey,face(dx,ey)-.03);const gl=new THREE.Group();gl.add(esf(r,c.esclera??'#fdfaf4',[0,0,0],{rug:.25}));
    gl.add(esf(r*.6,c.iris??'#5b3a22',[0,0,r*.58],{rug:.25,esc:[1,1,.75],...(c.emi?{emi:1.6}:{})}),c.fenda?esf(r*.34,'#12060a',[0,0,r*.95],{rug:.2,esc:[.35,1.35,.4]}):esf(r*.34,'#0d0a10',[0,0,r*.92],{rug:.2,esc:[1,1,.5]}),esf(r*.14,'#ffffff',[r*.24,r*.28,r*1.0],{luz:1.3}));o.add(gl);
    const lid=(baixo)=>{const l=m(new THREE.SphereGeometry(r*1.13,20,10,0,6.2832,0,1.5708),c.pele,[0,0,0],{rug:.65,duplo:true});if(baixo)l.rotation.x=Math.PI;const q=new THREE.Group();q.add(l);o.add(q);return q;};const up=lid(0),lo=lid(1);g.add(o);f.olho.push({gl,up,lo,s});
    const b=m(new THREE.CapsuleGeometry(.0135,.07,4,10),c.sobr??c.corCab??'#3a2416',[0,0,0],{rot:[0,0,90]}),bb=new THREE.Group();b.scale.set(1,1,.8);bb.add(b);bb.position.set(s*dx,.112,face(dx,.112)+.006);g.add(bb);f.sob.push({bb,s});}
  const by=-.122,z=face(0,by)-.002,L='#5a2320',B=(n,...x)=>{const q=grupo(x);q.position.set(0,by,z);g.add(q);f.boca[n]=q;},arc=(w,a,tb=.0075)=>{const ps=[];for(let i=0;i<=10;i++){const u=i/5-1;ps.push(new THREE.Vector3(u*w,a*(u*u-.4),-u*u*w*.35));}return m(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(ps),16,tb,6),L);};
  B('leve',arc(.042,.01));B('reta',arc(.04,0));B('sorriso',arc(.062,.034,.008));B('triste',arc(.045,-.026,.008));B('brava',arc(.05,-.018,.0095));
  const boc=(w,h,...e)=>[esf(1,'#4a1014',[0,0,-.004],{esc:[w,h,.018],rug:.6}),...e];B('aberta',...boc(.028,.036));B('grito',...boc(.046,.056,rx(.062,.013,.012,'#fff',[0,.04,.006])));B('riso',...boc(.058,.036,rx(.082,.016,.014,'#fff',[0,.018,.004],{r:.005})));B('dentes',...boc(.05,.02,rx(.082,.02,.014,'#f4ecd8',[0,0,.008],{r:.005})),arc(.056,-.02,.006));
  if(c.nariz!==0)g.add(esf((c.nariz??1)*.026,c.corNariz??c.pele,[0,-.045,face(0,-.045)+.006],{rug:.6,esc:[1,.95,1.1]}));else for(const s of[-1,1])g.add(cap(.0045,.016,'#3b2b33',[s*.012,-.045,face(0,-.045)+.002],{rot:[0,0,s*18]}));
  if(c.sardas)for(let i=0;i<14;i++){const x=(rnd(i+70)-.5)*.26,y=-.035-rnd(i+80)*.035;g.add(esf(.0042,'#c9743f',[x,y,face(x,y)+.001]));}
  for(const s of[-1,1])g.add(esf(.03,c.bochecha??'#f0a08a',[s*.125,-.062,face(.125,-.062)-.0235],{rug:.8,esc:[1,.75,.9],op:.32}));
  if(c.oculos)g.add(...[-1,1].map(s=>toro(.078,.0075,6.2832,c.oculos,[s*dx,ey,face(dx,ey)+.038],{rug:.3,met:.3})),cap(.006,.03,c.oculos,[0,ey+.015,face(0,ey)+.035],{rot:[0,0,90]}),...[-1,1].map(s=>cap(.005,.17,c.oculos,[s*.19,ey+.01,.13],{rot:[90,0,s*-14]})));
  f.g=g;return f; }
const ITENS={
  livro:()=>rx(.05,.3,.22,'#2f6f8f',[0,-.1,.05]), jornal:()=>cx(.4,.5,.01,'#e9e0c8',[0,-.1,.08],{rot:[60,0,0]}),
  folhas:()=>grupo(cx(.26,.34,.02,'#fbf7ec',[0,-.12,.06],{rot:[24,0,0]}),[0,1,2,3,4].map(i=>cx(.19,.008,.024,'#8a8fa0',[0,-.02-i*.045,.1-i*.02],{rot:[24,0,0]}))),
  caneta:()=>grupo(cap(.009,.14,'#1f4f9a',[0,-.07,.05],{rot:[40,0,0]})), caneca:()=>grupo(cil(.05,.042,.11,'#e2683c',[0,-.06,.06]),toro(.03,.009,6.28,'#e2683c',[.06,-.06,.06])),
  chave:()=>grupo(toro(.045,.012,6.28,'#f2c23a',[0,-.1,.04],{met:.8,rug:.2}),cap(.011,.13,'#f2c23a',[0,-.22,.04],{met:.8,rug:.2}),cx(.05,.018,.016,'#f2c23a',[.03,-.27,.04],{met:.8}),cx(.04,.018,.016,'#f2c23a',[.025,-.235,.04],{met:.8})),
  luzMao:()=>grupo(cil(.035,.028,.2,'#3a4a8a',[0,-.1,.05],{rot:[70,0,0]}),cil(.055,.035,.06,'#f2c23a',[0,-.06,.17],{rot:[70,0,0]}),esf(.045,'#fff6d0',[0,-.05,.2],{luz:2})),
  numero:()=>grupo(cil(.012,.012,.26,'#6a4526',[0,.06,.02]),cil(.13,.13,.02,'#f7efe0',[0,.28,.02],{rot:[90,0,0]}),toro(.13,.012,6.28,'#d9482f',[0,.28,.02])),
  foto:()=>grupo(rx(.2,.13,.06,'#2a2a30',[0,.02,.07]),cil(.045,.045,.06,'#4a4a55',[0,.02,.12],{rot:[90,0,0]}),esf(.014,'#fff',[.07,.06,.1],{luz:1.5})), giz:()=>cap(.012,.05,'#fff',[0,-.1,.02]),
  maleta:()=>grupo(rx(.16,.34,.5,'#a8552f',[0,-.28,0],{tex:'pano'}),toro(.06,.014,3.14,'#5a2f1c',[0,-.1,0],{rot:[0,90,0]})),
};
const cache={};
export function gente(nome,c,p={}){
  const o=peca('g-'+nome,()=>{const g=new THREE.Group(),u=g.userData,q=c.gordo??1,tam=c.cab??1,calca=c.calca??'#33353f',pele=c.pele,mang=c.manto??c.casaco??c.roupa;u.itens=[{},{}];
    u.tr=new THREE.Group();u.tr.position.y=.82;g.add(u.tr);
    u.pernas=[-1,1].map(s=>{const h=new THREE.Group();h.position.set(s*.095*(q>1?1+(q-1)*.5:1),.82,0);const r=.072*(1+(q-1)*.45);h.add(cap(r,.3,calca,[0,-.19,0],{tex:'pano',esp:.4}));const j=new THREE.Group();j.position.y=-.38;j.add(cap(r*.93,.3,calca,[0,-.16,0],{tex:'pano',esp:.4}),esf(.078,c.sapato??'#241a18',[0,-.38,.045],{rug:.35,esc:[.82,.62,1.5]}));h.add(j);g.add(h);return{h,j};});
    const corpo=[[.005,-.06],[.13*q,-.06],[.165*q,.02],[.172*q*(q>1?1.14:1),.16],[.178*(1+(q-1)*.7),.3],[.172*(1+(q-1)*.35),.4],[.125,.475],[.062,.52],[.055,.56]];
    const tronco=[torno(corpo,c.roupa,[0,0,0],{tex:'pano',esp:.4,esc:[1,1,.74]}),cil(.052,.058,.12,pele,[0,.56,0])];
    if(c.gravata)tronco.push(m(new THREE.ConeGeometry(.055,.1,4),'#f4f1ea',[0,.49,.088],{rot:[165,45,0],esc:[1.4,1,.5]}),cap(.021,.03,c.gravata,[0,.455,.115]),rx(.05,.22,.016,c.gravata,[0,.315,.137],{rot:[-4,0,0]}),...[0,1,2].map(i=>cx(.051,.014,.018,c.gravata2??'#f0c040',[0,.24+i*.06,.139],{rot:[-4,0,16]})));
    if(c.cinto)tronco.push(torno([[.176*q,0],[.182*q*(q>1?1.08:1),.03],[.176*q,.06]],'#3a2413',[0,.02,0],{esc:[1,1,.76]}),rx(.07,.07,.02,'#c9a24a',[0,.05,.137*q*(q>1?1.04:1)],{met:.7,rug:.3}));
    if(c.avental)tronco.push(m(new THREE.CylinderGeometry(.19*q,.25*q,.55,20,1,true,-.8,1.6),c.avental,[0,-.02,.005],{duplo:true,esc:[1,1,.78]}));
    if(c.saia)tronco.push(torno([[.155*q,.08],[.19*q,-.05],[.27*q,-.4],[.3*q,c.saia===true?-.74:-c.saia]],c.corSaia??c.roupa,[0,0,0],{duplo:true,tex:'pano',esp:.4,esc:[1,1,.85]}));
    if(c.manto||c.casaco){const L=c.casaco?-.3:-.72,pf=[[.07,.535],[.13,.49],[.2*(1+(q-1)*.7),.42],[.215*(1+(q-1)*.8),.3],[.215*q,.1],[.245*q,-.15],[.3*q,L]],ab=c.fechado?.02:c.casaco?.42:.5;
      tronco.push(torno(pf,c.manto??c.casaco,[0,0,0],{ini:ab,ang:6.2832-2*ab,duplo:true,tex:'pano',esp:.4,esc:[1,1,.8]}),torno(pf.map(([r,y])=>[r-.006,y]),c.forro??c.manto??c.casaco,[0,0,0],{ini:ab+.02,ang:6.2832-2*ab-.04,duplo:true,esc:[1,1,.8]}));
      if(c.manto&&!c.semGola)tronco.push(torno([[.09,.0],[.14,-.05],[.16,-.02],[.1,.03]],c.manto,[0,.51,-.03],{ini:1.4,ang:3.5,duplo:true}));}
    if(c.cachecol)tronco.push(toro(.085,.036,6.2832,c.cachecol,[0,.53,0],{rot:[90,0,0],tex:'pano',esp:.2}),rx(.075,.28,.03,c.cachecol,[.06,.37,.15],{rot:[-6,0,6]}),...[0,1].map(i=>rx(.078,.03,.033,'#f0c040',[.058+i*.008,.33+i*.08,.151],{rot:[-6,0,6]})));
    if(c.medalha)tronco.push(esf(.03,c.medalha,[0,.35,.15],{met:.8,rug:.2,emi:.3}));
    u.tr.add(funde(grupo(tronco)));
    u.br=[-1,1].map((s,i)=>{const a=new THREE.Group();a.position.set(s*.185*(1+(q-1)*.55),.425,0);const r=.05*(1+(q-1)*.4);a.add(esf(r*1.25,mang,[-s*.012,-.01,0],{tex:'pano',esp:.4}),cap(r,.24,mang,[0,-.14,0],{tex:'pano',esp:.4}));const e=new THREE.Group();e.position.y=-.27;e.add(cap(r*.97,.17,mang,[0,-.09,0],{tex:'pano',esp:.4}));if(c.manto)e.add(torno([[.05,0],[.07,-.1],[.1,-.215],[.092,-.21]],c.manto,[0,.02,0],{duplo:true}));
      const h=new THREE.Group();h.position.y=-.24;h.add(esf(.05,pele,[0,-.02,0],{rug:.6,esc:[.8,1.1,.95]}),cap(.014,.03,pele,[-s*.032,-.012,.03],{rot:[20,0,s*35]}),...[0,1,2].map(k=>cap(.0135,.032,pele,[(k-1)*.022,-.07,.008],{rot:[-20,0,0]})));e.add(h);a.add(e);u.tr.add(a);return{a,e,h};});
    u.cab=new THREE.Group();u.cab.position.y=.58;const ca=new THREE.Group();ca.position.y=.225*tam;ca.scale.setScalar(tam);u.cab.add(ca);u.tr.add(u.cab);u.f=rosto(c);
    const ce=[m(cabeca(),pele,[0,0,0],{rug:.62}),...[-1,1].map(s=>esf(.045,pele,[s*.232,-.01,-.015],{rug:.65,esc:[.45,1.15,.8]})),...cabelo(c.cabelo,c.corCab??'#3a2416')];
    if(c.cabelo==='coque')ce.push(esf(.1,c.corCab,[0,.27,-.1],{rug:.6}));
    if(c.bigode)ce.push(...[-1,1].map(s=>cap(.026,.06,c.corCab,[s*.045,-.09,face(.045,-.09)+.012],{rot:[0,0,90+s*16]})));
    if(c.barba){const n=c.barbaN??70;for(let i=0;i<n;i++){const a=(rnd(i+400)-.5)*3,y=-.09-rnd(i+500)*.15,x=Math.sin(a)*.19*(1+y*1.2),z=Math.cos(a)*.17;if(y>-.16&&Math.abs(x)<.07&&!c.boca0)continue;const d=new THREE.Vector3(x*.8,-1.2,z*.9+.1).normalize(),k=m(new THREE.ConeGeometry(.04,c.barba*(.7+.5*rnd(i)),7).translate(0,c.barba*.35,0),c.corBarba??c.corCab,[x,y+.02,z],{rug:.7});k.quaternion.setFromUnitVectors(new THREE.Vector3(0,1,0),d);ce.push(k);}}
    if(c.chapeu)ce.push(torno([[.38,0],[.37,.015],[.235,.025],[.2,.16],[.12,.36],[.03,.56],[.001,.6]],c.chapeu,[0,.13,-.03],{rot:[-9,0,3],tex:'pano',esp:.4,duplo:true}),torno([[.237,.03],[.222,.085]],c.fita??'#caa23c',[0,.13,-.03],{rot:[-9,0,3],duplo:true}));
    if(c.capuz)ce.push(m(new THREE.SphereGeometry(1,26,20,2.15,5.1,0,2.5),c.capuz,[0,.01,-.045],{esc:[.32,.36,.34],duplo:true,tex:'pano',esp:.4}));
    if(c.turbante)ce.push(...[0,1,2,3].map(i=>toro(.21-i*.035,.07,6.2832,c.turbante,[0,.1+i*.06,-.03],{rot:[78+i*3,i*9,0],tex:'pano',esp:.2})),esf(.17,c.turbante,[0,.24,-.03]));
    if(c.laco)ce.push(...[-1,1].map(s=>esf(.06,c.laco,[s*.06,.29,.05],{esc:[1,.7,.5]})),esf(.03,c.laco,[0,.29,.07]));
    if(c.mascara)ce.push(m(new THREE.SphereGeometry(1,24,18,.22,2.7,.75,1.9),'#cfc6b0',[0,0,0],{esc:[.256,.285,.262],met:.5,rug:.35,duplo:true}));
    ca.add(funde(grupo(ce)),u.f.g);u.ca=ca;
    if(c.mascara){u.f.olho.forEach(e=>{e.up.visible=e.lo.visible=false;});}
    return g;}),u=o.userData;
  let{x=0,y=0,z=0,s=1,vira=0,inclina=0,tomba=0,t=0,anda=0,corre=0,senta=null,E=[6,8,14],D=[6,8,14],cabV=0,cabI=0,cabT=0,olho='normal',boca,olhar=[0,0],itE,itD,curva=0,pernaE,pernaD,fala=0}=p; s*=c.alt??1;
  if(senta!=null)y+=senta-.74*s; const w=corre?onda2(t,2.6)*.95:anda?onda2(t,1.25)*.55:0,pula=corre?Math.abs(Math.cos(t*2.6*6.283))*.06:anda?Math.abs(Math.cos(t*1.25*6.283))*.025:0;
  por(o,{x,y:y+pula*s,z,s,vira,inclina,tomba});
  u.pernas.forEach((q,i)=>{const v=i?-w:w;q.h.rotation.set(senta!=null?-1.5:(i?pernaD:pernaE)!=null?-(i?pernaD:pernaE)[0]*R:-v,0,0);q.j.rotation.x=senta!=null?1.45:(i?pernaD:pernaE)!=null?(i?pernaD:pernaE)[1]*R:Math.max(0,(corre?1.5:.9)*(-v+.25)*(w?1:0));});
  u.tr.rotation.set((curva+(corre?14:0))*R,0,0);u.tr.scale.y=1+Math.sin(t*2.1+(nome.length))*.006;
  [E,D].forEach((b,i)=>{const sg=i?1:-1,a=u.br[i];a.a.rotation.set(-b[0]*R+(i?w:-w)*(corre?1:.75),0,sg*mix(b[1],-Math.max(26,Math.abs(b[1])),clamp((b[0]-80)/40))*R,'ZXY');a.e.rotation.set(-(b[2]+(corre?70:0))*R,0,0);a.e.rotation.z=-sg*(b[3]??0)*R;
    const it=i?itD:itE;for(const k in u.itens[i])u.itens[i][k].visible=k===it;if(it&&!u.itens[i][it]){const q=ITENS[it]();q.position.set(0,-.03,.02);u.itens[i][it]=q;a.h.add(q);}});
  u.cab.rotation.set((cabI+Math.sin(t*1.7+nome.length)*1.1)*R,(cabV+Math.sin(t*.9+nome.length*2)*1.6)*R,cabT*R);
  const ex=EXP[olho];if(!ex)throw Error('expressão? '+olho);const pisca=!['fechado','dorme','dor'].includes(olho)&&((t+nome.length*.7)%3.4)<.13;
  u.f.olho.forEach(e=>{const a=pisca?92:ex[0];e.up.rotation.set(Math.min(9,a-50)*R,0,-e.s*ex[2]*.35*R);e.lo.rotation.set((pisca?-6:46+ex[1])*R,0,0);e.gl.rotation.set(-olhar[1]*26*R,olhar[0]*30*R,0);e.lo.children[0].rotation.x=Math.PI;});
  u.f.sob.forEach(b=>{b.bb.position.y=.112+ex[3];b.bb.rotation.z=b.s*ex[2]*R;});const bo=fala&&Math.sin(t*19)+Math.sin(t*13.3)>0?'aberta':(boca??ex[4]);for(const k in u.f.boca)u.f.boca[k].visible=k===bo;if(!u.f.boca[bo])throw Error('boca? '+bo);

  o.updateMatrixWorld(true);return o;}
const onda2=(t,hz)=>Math.sin(t*hz*6.283);
export const mao=(o,i=1,d=.36)=>o.userData.br[i].h.localToWorld(new THREE.Vector3(0,-.03-d,.02)).toArray();
// ---------- Elenco original: a protagonista em cada idade, sempre com algo mostarda ----------
const V={pele:'#e9b892',cabelo:'ondulado',corCab:'#4b2a1b',iris:'#5f8a6a',sobr:'#3b2014'},jov={calca:'#3f5570'};
export const EL={
  v6:{...V,alt:.56,cab:1.44,roupa:'#e2a52c',saia:.42,calca:'#f1e3cf',laco:'#e2583c'}, v9:{...V,alt:.64,cab:1.34,roupa:'#e2a52c',saia:.46,corSaia:'#4a6a7a',calca:'#f1e3cf',oculos:'#1f8a86'},
  v15:{...V,cabelo:'cheio',corCab:'#1d1620',alt:.84,cab:1.14,roupa:'#2c2833',casaco:'#3c3546',calca:'#26242c',cachecol:'#d99a24'}, v17:{...V,alt:.88,cab:1.1,roupa:'#e2a52c',casaco:'#3f6a7a',...jov},
  v24:{...V,alt:.92,cab:1.08,roupa:'#f0e2c8',casaco:'#d9982a',...jov}, v28:{...V,cabelo:'coque',alt:.92,cab:1.08,roupa:'#d9982a',calca:'#4a5468',casaco:'#6f5a7a'}, v31:{...V,alt:.92,cab:1.08,roupa:'#d9982a',casaco:'#2f6a6a',calca:'#3a4254'},
  v41:{...V,alt:.93,cab:1.06,roupa:'#e8b23a',saia:.6,corSaia:'#3a3560',casaco:'#3a3560',calca:'#2b2840'},
  mae:{pele:'#eec3a0',cabelo:'curto',corCab:'#7a4526',iris:'#5f8a6a',roupa:'#5f9a78',saia:.6,corSaia:'#4a7d61',calca:'#f1e3cf',alt:.95,cab:1.04}, pai:{pele:'#dca47c',cabelo:'curto',corCab:'#3a281c',iris:'#4a3a2a',bigode:1,roupa:'#5a7fa8',calca:'#5d5348',alt:1,cinto:1},
  irma:{...V,cabelo:'liso',alt:.5,cab:1.5,roupa:'#d9705a',saia:.4,calca:'#f1e3cf'}, irmaA:{...V,cabelo:'liso',alt:.9,cab:1.07,roupa:'#d9705a',casaco:'#54707a',calca:'#3b4252'},
  prof:{pele:'#e6c2a8',cabelo:'coque',corCab:'#6d6a72',iris:'#3a3a44',roupa:'#4a3348',saia:.66,calca:'#2a2430',nariz:1.5,alt:1.02,oculos:'#2a2430'}, amigo:{pele:'#a86e48',cabelo:'cheio',corCab:'#1c1412',iris:'#2f1f14',roupa:'#e6e0d0',casaco:'#31547a',calca:'#353b4a',alt:.96,cab:1.06},
  jorn:{pele:'#d99f74',cabelo:'curto',corCab:'#1f1713',iris:'#3a2a1a',barba:.05,roupa:'#f0ece2',casaco:'#4d5f48',calca:'#3a3a40'}, medica:{pele:'#8a5a3c',cabelo:'coque',corCab:'#1a1210',iris:'#2a1a10',roupa:'#7fb0a8',casaco:'#f4f4f2',calca:'#4a5560',alt:.95}, medico:{pele:'#e0b090',cabelo:'calvo',corCab:'#8a8a8a',iris:'#3a5a7a',roupa:'#9ab8cc',casaco:'#f4f4f2',calca:'#4a5560'},
  agente:{pele:'#e8c2a4',cabelo:'calvo',corCab:'#d8d4cc',iris:'#4a5a6a',roupa:'#f0ece2',casaco:'#6a4a3a',gravata:'#b8452f',calca:'#4a3a32',gordo:1.35,alt:.95}, agente2:{pele:'#c98f68',cabelo:'curto',corCab:'#2a1c14',iris:'#3a2a1a',roupa:'#f0ece2',casaco:'#3f5a7a',gravata:'#d9982a',calca:'#2f3a4a',bigode:1},
  editor:{pele:'#efc7a8',cabelo:'curto',corCab:'#a8763a',iris:'#4a6a7a',oculos:'#5a3a22',roupa:'#cfdce4',casaco:'#7a5a3a',gravata:'#3a6a5a',calca:'#4a4036',gordo:1.12}, chefe:{pele:'#dfae88',cabelo:'curto',corCab:'#8d8a88',iris:'#3a3a3a',roupa:'#f2efe8',casaco:'#343b52',gravata:'#a83a4a',calca:'#2c3244'},
  alice:{pele:'#f0c8a8',cabelo:'liso',corCab:'#c98a3a',iris:'#4a7aa0',sardas:1,alt:.6,cab:1.38,roupa:'#6aa0c0',saia:.42,corSaia:'#5a88a8',calca:'#f4ead8'}, carteiro:{pele:'#b87e56',cabelo:'curto',corCab:'#2a1c14',iris:'#2a1a10',roupa:'#9fb4c8',casaco:'#b23a30',calca:'#2f3648',bigode:1},
  leil:{pele:'#e2b596',cabelo:'curto',corCab:'#5a3a22',iris:'#3a3a3a',roupa:'#f4f0e8',casaco:'#22242e',gravata:'#8a2f3a',calca:'#22242e'}, astro:{pele:'#c98f68',cabelo:'curto',corCab:'#2a1c14',iris:'#2a1a10',roupa:'#eef0f4',calca:'#eef0f4',cinto:1,gordo:1.25}, farao:{capuz:'#e2b23a',pele:'#b87a48',cabelo:'calvo',corCab:'#1f3f8a',iris:'#2a1a10',roupa:'#f2e6c8',saia:.5,calca:'#b87a48',cinto:1,medalha:'#f2c23a'}, craque:{pele:'#8a5a3c',cabelo:'curto',corCab:'#17100c',iris:'#2a1a10',roupa:'#f2d23a',calca:'#2f5fb0',sapato:'#e2683c'},
  jess:{...V,cabelo:'ondulado',alt:.42,cab:1.66,roupa:'#e2705a',saia:.38,calca:'#f4ead8',laco:'#e2a52c'}, jess6:{...V,alt:.55,cab:1.45,roupa:'#e2705a',saia:.4,calca:'#f4ead8',laco:'#e2a52c'},
  ideia:{pele:'#bfe0ff',cabelo:'curto',corCab:'#8fc4ff',iris:'#3f6fb0',sobr:'#6aa8f0',bochecha:'#9fd0ff',roupa:'#9fccff',calca:'#8fbcf4',sapato:'#8fbcf4',alt:.62,cab:1.3}, bebeG:null,
};delete EL.bebeG;
const pc=['#f0c8a8','#c98f68','#8a5a3c','#e2b08a','#6e4630','#f4d2b8','#b87e56'],cc=['#3a2416','#8a5a2c','#17131a','#c9a063','#6b2f1a','#9a9690'],rc=['#4f7fa8','#b8523c','#5f8a5a','#8a5a8a','#d9982a','#3f6a6a','#a84a62','#6a6a7a'],cb=['curto','longo','ondulado','cheio','liso','coque','curto','baguncado'];
for(let i=0;i<22;i++)EL['p'+i]={pele:pc[(i*3+1)%7],cabelo:cb[i%8],corCab:cc[(i*5+2)%6],iris:'#4a3320',roupa:rc[(i*5)%8],casaco:i%3?rc[(i*3+2)%8]:null,calca:['#3a4254','#5a4a3a','#2f3038'][i%3],alt:.92+.05*(i%3),cab:1.05,gordo:i%5===3?1.35:1};
for(let i=0;i<14;i++)EL['c'+i]={pele:pc[(i*2+3)%7],cabelo:cb[(i*3)%8],corCab:cc[(i*5+1)%6],iris:'#4a3320',roupa:rc[(i*3+1)%8],calca:['#3a4254','#8a5a3a','#4a5a8a'][i%3],alt:.58+.03*(i%4),cab:1.38,oculos:i%6===4?'#333a55':null,sardas:i%4===1};
export const P=new Proxy({},{get:(_,n)=>(p={})=>{if(!EL[n])throw Error('personagem? '+String(n));return gente(n,EL[n],p);}});
// bebê sentado, com ou sem manta
export function bebe({olho='normal',manta=false,t=0,...o}={}){const g=peca('bebe'+manta,()=>{const c={pele:'#f8d2b6',iris:'#5f8a6a',corCab:'#4b2a1b',olhoTam:1.12},g=new THREE.Group(),f=rosto(c),ca=grupo(m(cabeca(),c.pele,[0,0,0],{rug:.62}),[-1,1].map(s=>esf(.045,c.pele,[s*.232,-.01,-.015],{esc:[.45,1,.8]})),cabelo('calvo',c.corCab),f.g);ca.position.y=.5;const py='#8fb8d8',cor=manta?[torno([[.01,0],[.2,.02],[.26,.15],[.24,.32],[.2,.42],[.27,.5],[.29,.62]],'#f0cf7a',[0,0,-.02],{tex:'pano',esp:.3,ini:-2.6+Math.PI-.0,ang:5.2,duplo:true}),esf(.2,'#f0cf7a',[0,.18,0],{esc:[1.1,.95,1]})]:[esf(.17,py,[0,.17,0],{esc:[1,1.1,.9],tex:'pano',esp:.3}),[-1,1].map(s=>[cap(.055,.1,py,[s*.17,.24,.05],{rot:[-40,0,s*50]}),esf(.04,c.pele,[s*.24,.2,.1]),cap(.062,.12,py,[s*.11,.07,.16],{rot:[75,0,s*-22]}),esf(.06,c.pele,[s*.14,.07,.28])])];g.add(grupo(cor),ca);g.userData={f,ca};return g;});
  por(g,o);const u=g.userData,ex=EXP[olho],pis=(t%3.1)<.13&&olho!=='dorme';u.f.olho.forEach(e=>{e.up.rotation.set(Math.min(9,(pis?92:ex[0])-50)*R,0,-e.s*ex[2]*.35*R);e.lo.rotation.x=(pis?-6:46+ex[1])*R;});u.f.sob.forEach(b=>{b.bb.position.y=.112+ex[3];b.bb.rotation.z=b.s*ex[2]*R;});for(const k in u.f.boca)u.f.boca[k].visible=k===ex[4];u.ca.rotation.set(Math.sin(t*1.4)*.05,Math.sin(t*.8)*.12,Math.sin(t*1.1)*.06);return g;}
export const rato=({t=0,...o}={})=>{const g=peca('rato',()=>grupo(esf(.1,'#8c7a68',[0,.09,0],{esc:[.85,.85,1.35]}),esf(.065,'#8c7a68',[0,.12,.14],{esc:[.9,.9,1.25]}),esf(.014,'#e59a90',[0,.115,.222]),[-1,1].map(s=>[esf(.03,'#d9a090',[s*.045,.17,.11],{esc:[1,1,.3]}),esf(.011,'#111',[s*.03,.14,.19],{rug:.2}),esf(.02,'#e0a898',[s*.05,.015,.08])]),m(new THREE.TubeGeometry(new THREE.CatmullRomCurve3([[0,.06,-.12],[.06,.03,-.25],[-.04,.03,-.38],[.05,.05,-.5]].map(a=>new THREE.Vector3(...a))),20,.011,6),'#e0a898')));return por(g,{...o,y:(o.y??0)+Math.abs(Math.sin(t*14))*.01});};

// recém-nascido enrolado na manta, deitado no colo: cabeça à esquerda, rosto para a frente
export const nene=({t=0,...o}={})=>{const g=peca('nene',()=>{const p='#f6cdb0',arco=(x,y,r,rot,c='#5a2a22')=>toro(r,.006,2.4,c,[x,y,.148],{rot:[0,0,rot]});return grupo(funde(grupo(cap(.15,.3,'#f0cf7a',[.14,-.01,0],{rot:[0,0,86],tex:'pano',esp:.3,esc:[1,1,.9]}),esf(.185,'#e8c060',[-.2,.02,-.035],{tex:'pano',esp:.3}),esf(.158,p,[-.2,.02,.03]),toro(.155,.02,2.2,'#e2a52c',[.02,.0,0],{rot:[0,90,0]}),esf(.016,p,[-.2,0,.19]),[-1,1].map(s=>[arco(-.2+s*.06,.045,.03,198,'#3b2014').translateZ(.022),esf(.03,'#f0a08a',[-.2+s*.095,-.02,.135],{esc:[1,.75,.5]})]),arco(-.2,-.035,.026,198).translateZ(.024),cap(.014,.05,'#4b2a1b',[-.2,.165,.07],{rot:[50,0,20]}),esf(.035,p,[.03,-.03,.14]))));});por(g,{...o,tomba:10+Math.sin(t*1.2)*2});g.scale.multiplyScalar(1+Math.sin(t*2)*.008);return g;};
