// node render.js teste <saida.jpg> "<js>"  |  quadros <pasta> <fps> <de> <ate>  |  provas <pasta> ids,... [k,k]
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const RAIZ=path.join(__dirname,'..'),SITE='http://palco.local/',[modo,...a]=process.argv.slice(2);
if(!fs.existsSync(path.join(RAIZ,'.lib/three')))throw Error('falta .lib: rodar montar.py preparar');
const html=`<!doctype html><meta charset=utf-8><style>@font-face{font-family:Cinzel;src:url(/motor/cinzel.woff2)}body{margin:0;background:#000;overflow:hidden}canvas,svg{position:absolute;left:0;top:0;width:1920px;height:1080px}</style><canvas id=c width=1920 height=1080></canvas><svg id=p viewBox="0 0 1920 1080"></svg>
<script type=importmap>{"imports":{"three":"/.lib/three/three.module.js","three/addons/":"/.lib/addons/"}}</script><script type=module src="/motor/palco.js"></script>`;
const MT={'.js':'text/javascript','.woff2':'font/woff2','.json':'application/json'};
async function abre(){const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']}),p=await b.newPage({viewport:{width:1920,height:1080}}),er=[];p.on('pageerror',e=>er.push(e.stack||e.message));p.on('console',m=>{if(m.type()==='error')er.push(m.text());});
  await p.route('**/*',r=>{const u=decodeURIComponent(new URL(r.request().url()).pathname);if(u==='/')return r.fulfill({contentType:'text/html',body:html});const f=path.join(RAIZ,u);return f.startsWith(RAIZ+path.sep)&&fs.existsSync(f)?r.fulfill({contentType:MT[path.extname(f)]||'application/octet-stream',body:fs.readFileSync(f)}):r.fulfill({status:u==='/favicon.ico'?204:404,body:''});});
  await p.goto(SITE);await p.waitForFunction(()=>window.PRONTO,null,{timeout:30000}).catch(()=>{throw Error(er.join('\n')||'não abriu');});p.ver=()=>{if(er.length)throw Error(er.slice(0,3).join('\n'));};p.ver();return{b,p};}
(async()=>{
  if(modo==='teste'){const{b,p}=await abre();await p.evaluate(s=>window.teste(s),a[1]);p.ver();await p.screenshot({path:a[0],type:'jpeg',quality:88});return b.close();}
  const T=JSON.parse(fs.readFileSync(path.join(RAIZ,'tempo.json'))),dir=a[0];fs.mkdirSync(dir,{recursive:true});let q=[];
  if(modo==='provas'){const ids=a[1]&&a[1]!=='todos'?a[1].split(','):T.planos.map(p=>p.id),ks=(a[2]||'.25,.8').split(',').map(Number);T.planos.forEach(p=>{if(ids.includes(p.id))ks.forEach((k,j)=>q.push([p.ini+(p.fim-p.ini)*k,`${String(T.planos.indexOf(p)).padStart(3,'0')}-${p.id}-${j}.jpg`]));});}
  else{const f=+a[1],de=+a[2]||0,ate=Math.min(+a[3]||1e9,Math.ceil(T.duracao*f));for(let i=de;i<ate;i++){const n=String(i).padStart(5,'0')+'.jpg';if(!fs.existsSync(path.join(dir,n)))q.push([i/f,n]);}}
  let i=0;const t0=Date.now(),falhas=[];
  await Promise.all(Array.from({length:Math.min(4,q.length)},async()=>{const{b,p}=await abre();for(let j;(j=i++)<q.length;){try{await p.evaluate(t=>window.quadro(t),q[j][0]);p.ver();}catch(e){falhas.push(q[j][1]+': '+e.message.split('\n').slice(0,3).join(' | '));if(modo!=='provas')throw Error(falhas[0]);continue;}
    const f=path.join(dir,q[j][1]);await p.screenshot({path:f+'.t.jpg',type:'jpeg',quality:modo==='provas'?80:93});fs.renameSync(f+'.t.jpg',f);if(modo!=='provas'&&j%500===0)console.log(j,'/',q.length,((Date.now()-t0)/1000).toFixed(0)+'s');}await b.close();}));
  console.log(q.length,'quadros',((Date.now()-t0)/1000).toFixed(1)+'s');if(falhas.length){console.error(falhas.join('\n'));process.exit(1);}
})().catch(e=>{console.error(e.message);process.exit(1);});
