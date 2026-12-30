// Capas 1080x1920. node capas.js <pasta>. O perfil corta em 3:4: tudo que importa fica entre y=240 e y=1680.
const {chromium}=require('playwright'),fs=require('fs'),path=require('path'),D=__dirname;
const b64=f=>fs.readFileSync(path.join(D,'fontes',f)).toString('base64');
const desenho=()=>{
 const PT=`<rect width="1080" height="1920" fill="url(#pontos)" opacity=".6"/>`;const txt=(ls,y0=430,sz=190)=>PT+ls.map(([t,c],i)=>TX(540,y0+i*sz*1.17,t,sz,c,`font-family="Anton" stroke="${INK}" stroke-width="34" paint-order="stroke" stroke-linejoin="round"`)).join('');
 const selo=n=>R(330,1590,420,76,AMB,8,12)+TX(540,1648,'EPISÓDIO '+n,54,INK,'font-family="Anton"');
 const chao=()=>P('M-100 1420H1180V2100H-100z','#4f3763',12)+[...Array(6)].map((_,i)=>LN(`M${-40+i*260} 1420l-160 700`,'#3b284c',9)).join('');
 const corredor=()=>grad(-100,-100,1280,2200,'#1a1546','#372a78')+azulejo(-100,1160,1280,270,'#1d2a66','#465aa8')+chao();
 const c1=()=>corredor()+[301,302,303].map((n,i)=>G(-8+i*372,60,1,porta(0,n,{y:560,cor:'#4a3576'}))).join('')+`<rect width="1080" height="1920" fill="#0a0626" opacity=".35"/>`+brilho(330,1130,760,.85)+
  G(690,1370,1.5,davi({luz:1,susto:1,medo:1,olhar:[-15,4],boca:'o'}).replace(/<rect x="-206".*?<\/text>/,''))+brilho(300,1000,430,.7)+
  G(300,1240,1.45,G(0,0,[1,-1],chave({et:false}))+LN('M-14 34Q-60 80 -70 120',INK,12)+LN('M-14 34Q-60 80 -70 120','#e8ddc4',5)+G(-70,112,1.35,P('M-70 26L-44 0H44L70 26V122H-70z','#f6ecd2',8)+C(0,20,9,INK)+TX(0,104,'304',76,'#a3182f','font-family="Anton"'),-6)+mao())+txt([['O 304',AMB],['NÃO EXISTE','#fff']])+selo(1);
 const c2=()=>corredor()+brilho(720,1020,1000,1)+R(480,625,240,795,'#ffdf8f',10)+P('M480 1420H1200V2000H300z','rgba(255,194,61,.5)',0)+armario(700,620)+[0,1].map(i=>{const d=`M${560+i*80} ${1330-i*70}q-46 -60 0 -120t0 -120t0 -120t0 -120`;return LN(d,'#b5701c',30)+LN(d,'#fff6dc',16)}).join('')+
  G(250,1370,1.38,davi({susto:1,medo:1,olhar:[16,0],boca:'medo'}).replace(/<rect x="-206".*?<\/text>/,''))+txt([['QUEM COZINHA','#fff'],['AÍ ATRÁS?',AMB]],430,176)+selo(2);
 const c3=()=>{const n=24,V=[...Array(n)].map((_,i)=>{const f=i<15,a=f?i/15*6.283:(i-15)/9*6.283+.3;return [540+(f?300:165)*Math.cos(a),1222+(f?84:44)*Math.sin(a),i]}).sort((a,b)=>a[1]-b[1]);
  return grad(-100,-100,1280,2200,'#1c1140','#6e3440')+brilho(540,1100,1000,1)+G(540,1180,1.3,davi({susto:1,medo:1,olhar:[0,14],boca:'o',luz:.6,suor:30}))+P('M-100 1450H1180V2100H-100z','#e9dcc2',12)+[...Array(7)].map((_,i)=>LN(`M${i*180} 1450l${(i-3)*50} 600`,'#c9484c',9,'opacity=".5"')).join('')+
  `<ellipse cx="540" cy="1510" rx="450" ry="74" fill="#cfd3ea" stroke="${INK}" stroke-width="12"/>`+P('M180 1220V1450Q540 1560 900 1450V1220z','#7a3b2a',13)+P('M180 1220V1300Q225 1390 270 1300Q315 1400 360 1310Q405 1420 450 1320Q495 1420 540 1320Q585 1420 630 1320Q675 1420 720 1310Q765 1400 810 1300Q855 1390 900 1300V1220z','#fff0e2',11)+`<ellipse cx="540" cy="1220" rx="360" ry="112" fill="#fff6ea" stroke="${INK}" stroke-width="12"/>`+V.map(([x,y,i])=>brilho(x,y-120,80,.5)+vela(x,y,96,i*.3,i)).join('')+txt([['ELE NÃO CONTOU',"#fff"],['PRA NINGUÉM',AMB]],410,160)+selo(3)};
 const base=quadro(0,[{texto:'x',ini:0,fim:1}]),defs=base.match(/<defs>.*?<\/defs>/s)[0];
 return [c1,c2,c3].map(f=>{_id=0;return `<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920" viewBox="0 0 1080 1920">${defs}${f()}</svg>`})};
(async()=>{const out=process.argv[2];fs.mkdirSync(out,{recursive:true});const br=await chromium.launch(),p=await br.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>{console.error(e.message);process.exit(1)});
 const js=['desenhos.js','comum.js','ep3.js'].map(f=>fs.readFileSync(path.join(D,f))).join('\n');
 await p.setContent(`<style>@font-face{font-family:Anton;src:url(data:font/ttf;base64,${b64('Anton-Regular.ttf')})}@font-face{font-family:CaveatBrush;src:url(data:font/ttf;base64,${b64('CaveatBrush-Regular.ttf')})}body{margin:0}svg{display:block}</style><div id=a></div><i style="font-family:Anton">a</i><i style="font-family:CaveatBrush">a</i><script>${js}\nEP.cenas=()=>[[0,2,()=>'']];const desenho=${desenho}</script>`);
 await p.evaluate(()=>document.fonts.ready);
 for(let i=0;i<3;i++){await p.evaluate(i=>{document.getElementById('a').innerHTML=desenho()[i]},i);await p.screenshot({path:`${out}/ep${i+1}.png`})}
 await br.close()})();
