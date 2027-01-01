// Mais lugares para o 3D: cenario.rua(noite), escola, mercado, praia(t), onibus(t), banheiro.
import * as THREE from 'three';
const { peca, luz, sala, m } = T3, R = Math.PI/180;
const deita = (w,h,cor,pos) => { const c=m(new THREE.PlaneGeometry(w,h),cor,pos); c.rotation.x=-90*R; return c; };
const parede = (w,h,cor,pos,tipo) => m(new THREE.PlaneGeometry(w,h),cor,pos,tipo);
const nuvem3 = (x,y,z,s) => { const a=grupo(...[[-.6,0,.45],[0,.18,.62],[.65,.02,.48]].map(([p,q,r])=>esf(r,'#ffffff',[p,q,0],'luz',[1,.7,.5]))); a.position.set(x,y,z); a.scale.setScalar(s); a.traverse(o=>o.castShadow=false); return a; };
Object.assign(cenario, {
  rua: (noite=false) => { noite?luz(.8,1,'#9db4ff','#3b3260',[9,26]):luz(1.8,3.1,'#fff0d6','#a9def0',[10,30]);
    peca('rua'+noite,()=>{ const C=noite?['#6b4f86','#4f5b8f','#7a4f6d','#56708f','#66578f']:['#F2B05E','#EE8E7A','#8CC9B0','#F4D58A','#9DB8E8'];
      const casa=(x,w,h,i)=>grupo(cx(w,h,1.4,C[i],[x,h/2,-3.4]),cx(w+.16,.14,1.6,noite?'#5a3350':'#B4523A',[x,h,-3.4]),...Array.from({length:Math.floor((h-.9)/.85)},(_,k)=>[-.25,.25].map(q=>cx(.38,.46,.06,noite?((i+k+(q>0))%3?'#FFD86B':'#3b3260'):'#CDEFF8',[x+q*w,1.45+k*.85,-2.69],noite&&(i+k+(q>0))%3?'luz':'brilho'))).flat(),cx(.46,.95,.06,noite?'#3d2640':'#7A4526',[x,.5,-2.69]),esf(.03,'#FFC229',[x+.15,.5,-2.64]));
      const p=new THREE.Group(); p.add(deita(40,3.4,noite?'#8a80a3':'#CFC7B8',[0,.0,-1.2]),cx(40,.1,.16,noite?'#6d6488':'#b6ad9b',[0,.02,.55]),deita(40,9,noite?'#3c3654':'#6E6A78',[0,-.02,5]),...[-4,-2.4,-.8,.8,2.4,4].map(x=>deita(.9,.12,noite?'#b9a566':'#FFD95A',[x,0,2.3])));
      p.add(casa(-3.3,1.7,3.1,0),casa(-1.55,1.6,2.3,1),casa(.15,1.6,3.6,2),casa(1.85,1.6,2.5,3),casa(3.6,1.7,3.3,4));
      p.add(cil(.045,.06,2.9,'#3a3546',[1,1.45,-.9]),cap(.035,.35,'#3a3546',[.83,2.88,-.9]).rotateZ(90*R),esf(.13,noite?'#FFE9A0':'#F4F0E2',[.63,2.82,-.9],noite?'luz':'brilho'));
      if (noite) { const l=new THREE.PointLight('#FFE0A0',9,7); l.position.set(.63,2.6,-.5); p.add(l,esf(.5,'#FFF1C4',[-1.9,5.2,-9],'luz')); } else p.add(nuvem3(-1.8,4.9,-8,1),nuvem3(2.1,5.6,-9,1.2)); return p; }); },
  escola: () => { luz(1.7,2.8); sala('escola','#F5DDA6','#D9A06B',()=>[parede(14,1.1,'#8CC3A6',[0,.55,-2.19]),cx(2.2,1.75,.08,'#A7693C',[-.25,2.1,-2.16]),cx(2,1.55,.04,'#2F6B55',[-.25,2.1,-2.11]),...[[-.65,2.45,.9],[-.75,2.2,.7]].map(([x,y,w])=>cx(w,.035,.02,'#EAF4EC',[x,y,-2.08])),...[-20,20].map(a=>{const c=cx(.035,.6,.02,'#EAF4EC',[.42+a*.005,2.15,-2.08]); c.rotation.z=a*R; return c;}),cx(.3,.035,.02,'#EAF4EC',[.42,2.05,-2.08]),
      cil(.24,.24,.06,'#fff',[1.18,2.55,-2.14]).rotateX(90*R),cx(.025,.15,.02,'#2B1720',[1.18,2.61,-2.09]),cx(.12,.025,.02,'#2B1720',[1.23,2.55,-2.09]),
      ...[[-1.1,-1.1],[1.1,-1.1]].flatMap(([x,z])=>[cx(.95,.07,.55,'#E9B25C',[x,.72,z]),...[-.4,.4].map(q=>cil(.025,.025,.7,'#6E7787',[x+q,.35,z]))]),cx(.32,.07,.24,'#D9402B',[-1.15,.79,-1.1]),cx(.28,.06,.22,'#4FB3C6',[-1.13,.86,-1.1]),esf(.09,'#D9402B',[.95,.84,-1.1],'brilho')]); },
  mercado: () => { luz(2,2.6,'#fff','#e6efee'); sala('mercado','#DCEBEA','#EDE7DA',()=>{ const cs=['#D9402B','#FFC229','#4FB3C6','#7BD65B','#F28C38','#C15A9B'], a=[cx(6.4,3.5,.1,'#9FB6BE',[0,1.75,-2.05])];
      for (let p=0;p<4;p++) { const y=.25+p*.82; a.push(cx(6.4,.06,.5,'#F2EEE2',[0,y,-1.85]),cx(6.4,.1,.02,'#FFC229',[0,y,-1.59])); for (let i=0;i<19;i++) { const x=i*.335-3.02, k=(i*5+p*2)%6; a.push((i+p)%4===0?cil(.11,.11,.4,cs[k],[x,y+.24,-1.8],'brilho'):(i+p)%4===2?cap(.1,.26,cs[k],[x,y+.25,-1.8],'brilho'):cx(.25,.38+(i%3)*.06,.2,cs[k],[x,y+.24+(i%3)*.03,-1.8])); } }
      return [...a,...[-1,1].map(x=>cx(1.3,.06,.25,'#ffffff',[x,4.3,-1.7],'luz'))]; }); },
  praia: (t=0) => { luz(2,3.4,'#fff2d2','#9fdcf2',[12,40]);
    peca('praia',()=>{ const p=new THREE.Group(); p.add(deita(40,7.4,'#F2D79B',[0,0,2.2]),deita(60,40,'#2F9CC0',[0,-.03,-20]),esf(1,'#FFE27A',[2.3,6,-16],'luz'),nuvem3(-2.4,5.2,-13,1.3),nuvem3(1,4.3,-14,1));
      const s=new THREE.Group(); for (let i=0;i<8;i++) s.add(m(new THREE.SphereGeometry(1.15,8,12,i*45*R,45*R,0,62*R),i%2?'#FFF1D6':'#D9402B')); s.children.forEach(o=>o.material=Object.assign(o.material.clone(),{side:THREE.DoubleSide})); s.position.set(.95,1.3,-1); s.rotation.z=-12*R;
      const c=cil(.035,.035,2.5,'#F4EBD8',[.75,1.15,-1]); c.rotation.z=-12*R; const to=deita(.8,1.6,'#4FB3C6',[-.95,.012,-.5]); to.rotation.z=14*R; p.add(s,c,to,esf(.2,'#FFC229',[-.85,.2,-.2],'brilho')); return p; });
    for (let i=0;i<3;i++) objeto('onda',()=>{ const o=cap(.16,16,i?'#8AD6E6':'#F4FBF7',[0,0,0],'liso',[1,1,.3]); o.rotation.z=90*R; o.castShadow=false; return grupo(o); },{z:-1.75-i*1.5+Math.sin(t*1.3+i*1.7)*.28,y:-.1,x:0}); },
  onibus: (t=0) => { luz(1.9,2.6,'#fff0d6','#a9def0',[10,30]);
    for (let i=0;i<6;i++) objeto('predio'+i,()=>{ const h=2.6+i%3*.8; return grupo(cx(1.5,h,1,['#F2B05E','#8CC9B0','#EE8E7A','#F4D58A','#9DB8E8','#C9A0C8'][i],[0,h/2,0]),...[-.35,.35].flatMap(q=>[1.3,2.1].map(y=>cx(.34,.42,.06,'#CDEFF8',[q,y,.5])))); },{x:(((i*2-t*3.2)%12)+12)%12-6,z:-5});
    peca('onibus',()=>{ const P='#F0D9A8', z=-1.6, g0=grupo(deita(14,8,'#6E6A78',[0,0,2]),parede(14,1.25,P,[0,.62,z]),parede(14,2.6,P,[0,3.85,z]),...[-3.35,-1.15,1.15,3.35].map(x=>cx(.5,1.5,.1,P,[x,1.9,z])),...[-2.25,0,2.25].flatMap(x=>[cx(1.86,.07,.14,'#5b5f6b',[x,1.25,z]),cx(1.86,.07,.14,'#5b5f6b',[x,2.57,z])]));
      g0.add(...[-1.35,1.35].flatMap(x=>[cx(1.5,.85,.2,'#3F7FB5',[x,.95,-1.35],'pano'),cx(1.5,.18,.6,'#356B99',[x,.5,-1.05],'pano'),cx(1.3,.4,.4,'#7c8290',[x,.2,-1.1])]),cil(.035,.035,4.2,'#FFC229',[.05,2.1,-.75],'brilho')); const b=cil(.03,.03,12,'#AEB4BE',[0,2.95,-.75],'brilho'); b.rotation.z=90*R; g0.add(b); return g0; });
    [-1.3,-.6,.75,1.45].forEach((x,i)=>objeto('alca',()=>grupo(cil(.012,.012,.26,'#3b3f4a',[0,-.13,0]),arco(.085,.018,Math.PI*2,'#2B1720',[0,-.34,0],0)),{x,y:2.95,z:-.75,tomba:Math.sin(t*6+i*.6)*9})); },
  banheiro: () => { luz(1.9,2.6,'#fff','#d6ecf2'); sala('banheiro','#BFE3EE','#F2F8F8',()=>{ const a=[...Array.from({length:12},(_,i)=>cx(.02,8,.02,'#eefafc',[i*.55-3,4,-2.19])),...Array.from({length:9},(_,i)=>cx(8,.02,.02,'#eefafc',[0,.5+i*.5,-2.19]))];
      for (let i=0;i<9;i++) for (let j=0;j<7;j++) if ((i+j)%2) a.push(deita(.6,.6,'#8FB8C6',[i*.6-2.4,.005,j*.6-1.8]));
      a.push(cil(.5,.5,.05,'#F7FBFC',[-.85,2.35,-2.14],'brilho').rotateX(90*R),arco(.5,.035,Math.PI*2,'#9AA6B2',[-.85,2.35,-2.1],0),cx(.95,.16,.55,'#fff',[-.85,1.05,-1.85],'brilho'),cil(.1,.14,1,'#F4F7F7',[-.85,.5,-1.95]),cil(.025,.025,.24,'#9AA6B2',[-.85,1.23,-2],'brilho'),cap(.022,.16,'#9AA6B2',[-.85,1.35,-1.92],'brilho').rotateX(90*R),
        cx(.62,.55,.26,'#fff',[.95,.95,-1.98],'brilho'),esf(.05,'#FFC229',[.95,1.25,-1.98],'brilho'),cil(.33,.2,.42,'#fff',[.95,.25,-1.55],'brilho'),arco(.27,.06,Math.PI*2,'#F4F7F7',[.95,.49,-1.5],0).rotateX(90*R),cil(.24,.24,.02,'#7cc4dc',[.95,.46,-1.5],'brilho'),cil(.1,.1,.16,'#fff',[.25,1.1,-2.05]).rotateZ(90*R),deita(1.5,.9,'#F28CA0',[0,.012,.2])); return a; }); },
});
