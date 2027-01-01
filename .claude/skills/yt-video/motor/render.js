// node render.js <pasta> video|capa|provas   (chamado por video.py)
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path'), os = require('os');
const { execFileSync } = require('child_process');
const [pasta, modo] = process.argv.slice(2), FPS = 30, N = Math.min(4, os.cpus().length), SITE = 'http://palco.local/';
const roteiro = JSON.parse(fs.readFileSync(path.join(pasta,'roteiro.json'))), visual = roteiro.visual || '2d';
if (!['2d','3d','realista'].includes(visual)) { console.error(`visual desconhecido: ${visual}`); process.exit(1); }

function three() { // baixado uma vez por máquina: são 2 MB que não precisam ir para o repositório
  const d = path.join(os.homedir(),'.cache/yt-video/three-0.188.0');
  if (!fs.existsSync(path.join(d,'package/build/three.module.js'))) {
    fs.mkdirSync(d,{recursive:true}); const tgz = execFileSync('npm',['pack','three@0.188.0','--silent'],{cwd:d}).toString().trim();
    execFileSync('tar',['xzf',tgz],{cwd:d});
  }
  return path.join(d,'package/build');
}
function clipes() { // vídeos da pasta clipes/ viram quadros a 30 por segundo
  const d = path.join(pasta,'clipes'), info = {}; if (!fs.existsSync(d)) return info;
  for (const f of fs.readdirSync(d).filter(f=>/\.(mp4|mov|webm)$/i.test(f))) {
    const s = path.join(pasta,'.clipes',f);
    if (!fs.existsSync(s) || fs.statSync(s).mtimeMs < fs.statSync(path.join(d,f)).mtimeMs) {
      const tmp = s+'.'+process.pid; fs.mkdirSync(tmp,{recursive:true}); // pasta à parte: capa e provas podem rodar juntas
      execFileSync('ffmpeg',['-v','error','-i',path.join(d,f),'-vf','fps=30,scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920','-q:v','3',path.join(tmp,'%05d.jpg')]);
      fs.rmSync(s,{recursive:true,force:true}); fs.renameSync(tmp,s);
    }
    info[f] = fs.readdirSync(s).length;
  }
  return info;
}
(async () => {
  const d3 = visual === '3d' ? three() : null, CL = clipes();
  const tempo = modo === 'capa' ? {cenas:[],legendas:[],volume:[]} : JSON.parse(fs.readFileSync(path.join(pasta,'tempo.json')));
  const html = `<!doctype html><meta charset="utf-8"><style>@font-face{font-family:Lilita;src:url(/motor/lilita.woff2)}body{margin:0;background:#000}canvas,svg{position:absolute;left:0;top:0;width:1080px;height:1920px}</style>
${d3?'<canvas id="c" width="1080" height="1920"></canvas><script type="importmap">{"imports":{"three":"/three/three.module.js"}}</script>':''}<svg id="p" viewBox="0 0 1080 1920"></svg>
<script>const TEMPO=${JSON.stringify(tempo).replace(/</g,'\\u003c')};const PROVAS=${modo==='provas'},VISUAL='${visual}',CLIPES=${JSON.stringify(CL)};const CENAS={};let CAPA;</script>
<script src="/motor/desenho.js"></script><script src="/motor/cenarios.js"></script>${d3?'<script type="module" src="/motor/tresd.js"></script><script type="module" src="/motor/cenarios3d.js"></script>':''}<script ${d3?'type="module"':''} src="/pasta/cenas.js"></script>`;
  const raiz = {motor:__dirname, three:d3, pasta}, tipo = {'.js':'text/javascript','.woff2':'font/woff2','.jpg':'image/jpeg','.jpeg':'image/jpeg','.png':'image/png','.webp':'image/webp'};
  const abre = async b => {
    const p = await b.newPage({viewport:{width:1080,height:1920}}), erros = [];
    p.on('pageerror',e=>erros.push(e.message)); p.on('response',r=>{ if (r.status()===404 && !/favicon/.test(r.url())) erros.push('arquivo não encontrado: '+r.url().replace(SITE,'')); });
    await p.route('**/*', r => {
      const u = decodeURIComponent(new URL(r.request().url()).pathname); if (u==='/') return r.fulfill({contentType:'text/html',body:html});
      const [,k,...resto] = u.split('/'), base = raiz[k], f = base && path.resolve(base,...resto);
      return f && f.startsWith(path.resolve(base)+path.sep) && fs.existsSync(f) ? r.fulfill({contentType:tipo[path.extname(f).toLowerCase()]||'application/octet-stream',body:fs.readFileSync(f)}) : r.fulfill({status:404,body:''});
    });
    await p.goto(SITE); await p.evaluate(()=>document.fonts.load('20px Lilita'));
    p.confere = () => { if (erros.length) throw Error([...new Set(erros)].join('\n')); }; p.confere(); return p;
  };
  // Espera as fotos do quadro carregarem antes de fotografar.
  const pinta = async (p,fn,a) => { await p.evaluate(fn,a); await p.evaluate(()=>Promise.all([...document.querySelectorAll('image')].map(i=>i.decode().catch(()=>{})))); p.confere(); };
  if (modo === 'capa') {
    const b = await chromium.launch(), p = await abre(b); await pinta(p,()=>capa()); await p.screenshot({path:path.join(pasta,'capa.png')}); await b.close(); return;
  }
  const dir = path.join(pasta, modo === 'provas' ? '.provas' : '.quadros'); fs.rmSync(dir,{recursive:true,force:true}); fs.mkdirSync(dir);
  // provas: dois quadros por cena, para revisar antes de gastar tempo no vídeo todo
  const tempos = modo === 'provas' ? tempo.cenas.flatMap(c=>[.3,.9].map(k=>c.ini+(c.fim-c.ini)*k)) : Array.from({length:Math.ceil(tempo.duracao*FPS)},(_,i)=>i/FPS);
  let prox = 0;
  await Promise.all(Array.from({length:N},async () => {
    const b = await chromium.launch(), p = await abre(b);
    for (let i; (i=prox++)<tempos.length;) { await pinta(p,t=>quadro(t),tempos[i]); await p.screenshot({path:path.join(dir,String(i).padStart(5,'0')+'.jpg'),quality:modo==='provas'?80:94,type:'jpeg'}); }
    await b.close();
  }));
  console.log(tempos.length,'quadros');
})().catch(e=>{console.error(e.message);process.exit(1)});
