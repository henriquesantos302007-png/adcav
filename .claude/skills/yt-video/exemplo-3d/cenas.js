const geladeira = o => objeto('geladeira', () => grupo(cx(.95,1.9,.8,'#EAF3F5',[0,.95,0],'brilho'), cx(.97,.03,.82,'#9DB3B8',[0,1.3,0]), cap(.025,.25,'#9DB3B8',[.36,1.55,.44],'brilho'), cap(.025,.45,'#9DB3B8',[.36,.95,.44],'brilho'), cx(.16,.16,.03,COR.amarelo,[-.2,1.05,.42])), o);
const relogio = o => objeto('relogio', () => { const f=cil(.2,.2,.14,COR.vermelho,[0,.24,0],'brilho'), b=cil(.16,.16,.02,'#fff',[0,.24,.075]); f.rotation.x=b.rotation.x=Math.PI/2;
  const p=cap(.012,.07,'#222',[0,.29,.095]), q=cap(.012,.05,'#222',[.035,.24,.095]); q.rotation.z=Math.PI/2; return grupo(f,b,p,q,esf(.075,COR.amarelo,[-.13,.43,0],'brilho'),esf(.075,COR.amarelo,[.13,.43,0],'brilho'),cil(.025,.03,.1,'#444',[-.11,.05,0]),cil(.025,.03,.1,'#444',[.11,.05,0])); }, o);
const cama = () => objeto('cama', () => grupo(cx(1.9,1.25,.14,'#8A5A34',[0,.62,-1.3]), cx(1.75,.45,2.3,'#F4E3C4',[0,.3,-.1]), cx(1.1,.2,.5,COR.creme,[0,.62,-.95],'pano'), cx(1.85,.42,1.45,COR.roxo,[0,.78,.42],'pano')), {});

CENAS.tranca = ({t,k,desde}) => { cenario.cozinha(); geladeira({x:.75,z:-1}); relogio({x:.45,z:.15,y:0,s:1.5,vira:-12,tomba:onda(t,9,5)}); tonho3({x:-.6,z:-.1,vira:18,t,olho:'feliz',bocaT:'riso',bD:80+onda(t,1.5,8),frenteD:25});
  camera3({de:[0,1.55,6.6],para:[.05,1.4,5.6],olha:[0,1.25,0],k,t}); const [x,y]=tela(.45,1.25,.15); return etiqueta('TRIIIM!',x,y,desde('despertador'),{cor:COR.vermelho,letra:COR.creme}); };
CENAS.dorme = ({t,k}) => { cenario.quarto(true); cama(); tonho3({x:0,y:.72,z:.55,inclina:-78,t,olho:'fechado',bocaT:'sorriso',bE:8,bD:8}); camera3({de:[.7,4.6,3.4],para:[.4,4.3,3],olha:[0,1.15,-.55],k,t});
  return [0,1,2].map(i=>{const q=(t*.5+i/3)%1; return `<g opacity="${1-q}">${texto('Z',700+q*140,1000-q*330,70+i*22,COR.creme)}</g>`;}).join(''); };
CENAS.treme = ({t,k,desde}) => { const a=desde('toca')>0?1:0; cenario.cozinha(); geladeira({x:onda(t,13,.03)*a*(1+k)+(desde('andando')>0?Math.sin(desde('andando')*4)*.4:0),z:-.4,tomba:onda(t,11,2.2)*a*(.5+k)}); camera3({de:[0,1.5,6],para:[0,1.35,4.9],olha:[0,1.15,-.4],k,t,treme:.02*a*k});
  return etiqueta('TRIIIM!',300,760,desde('toca'),{cor:COR.vermelho,letra:COR.creme})+etiqueta('NHEC NHEC',790,860,desde('andando'),{gira:4}); };
CENAS.corre = ({t,k}) => { cenario.cozinha(); geladeira({x:.8,z:-1.2,tomba:onda(t,11,2)}); caramelo3({x:entre(.7,-1.2,k),z:.5,vira:-62,s:1.25,t,corre:true,olho:'susto'}); camera3({de:[0,1.2,5.4],olha:[-.1,.95,0],t}); return ''; };
CENAS.parou = ({t,k,desde}) => { const q=desde('parou'), parou=q>0; cenario.quarto(true); cama(); vo3({x:0,y:.72,z:-.75,t,olho:parou?'susto':'fechado',bocaT:parou?'aberta':'reta',temChinelo:false,bE:parou?120:15,bD:parou?120:15,s:.85});
  geladeira({x:parou?1:1+clamp(-q*2)*1.6,z:.5,s:.85,vira:-18,tomba:onda(t,11,parou?4*Math.exp(-q*3):4)}); camera3({de:[.1,2.3,7.4],para:[.1,2.2,6.8],olha:[.2,1.6,0],k,t}); return etiqueta('TRIIIM!',790,800,q,{cor:COR.vermelho,letra:COR.creme}); };
CENAS.bronca = ({t,k,desde}) => { cenario.quarto(); vo3({x:-.45,z:0,vira:12,t,bocaT:'fala',s:1.1}); tonho3({x:.38,z:.45,vira:-25,s:.75,t,olho:'susto',olhar:-1}); camera3({de:[0,1.45,6],para:[0,1.4,5.4],olha:[0,1.35,0],k,t}); const [x,y]=tela(-.45,2,0); return balao(['QUEM MANDOU,','TONHO?'],x+60,y-190,desde('Quem'),{ponta:[-30,90]}); };

CAPA = () => { cenario.estudio('#E8632E'); relogio({x:.5,z:.3,s:1.7,vira:-18,tomba:-8}); tonho3({x:-.25,z:0,t:1,olho:'susto',bocaT:'aberta',bE:140,bD:95,vira:8}); camera3({de:[0,1.25,5.2],olha:[0,1.35,0]});
  return g('translate(540 330) rotate(-3)', texto('6 DA',0,-30,160,COR.creme), texto('MANHÃ',0,150,200,COR.amarelo)); };
