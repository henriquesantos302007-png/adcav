// node render.js <pasta> video|capa|provas   (chamado por video.py)
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
const [pasta, modo] = process.argv.slice(2), FPS = 30, N = Math.min(4, require('os').cpus().length);
(async () => {
  const tempo = modo === 'capa' ? {cenas:[],legendas:[]} : JSON.parse(fs.readFileSync(path.join(pasta,'tempo.json')));
  const html = `<style>@font-face{font-family:Lilita;src:url(data:font/woff2;base64,${fs.readFileSync(path.join(__dirname,'lilita.woff2')).toString('base64')})}body{margin:0}</style>
<svg id="p" width="1080" height="1920" viewBox="0 0 1080 1920"></svg><script>const TEMPO=${JSON.stringify(tempo).replace(/</g,'\\u003c')};const PROVAS=${modo==='provas'};const CENAS={};let CAPA;</script>
<script>${fs.readFileSync(path.join(__dirname,'desenho.js'))}</script><script>${fs.readFileSync(path.join(pasta,'cenas.js'))}</script>`;
  const abre = async b => { const p = await b.newPage({viewport:{width:1080,height:1920}}); const erros=[]; p.on('pageerror',e=>erros.push(e.message));
    await p.setContent(html); await p.evaluate(()=>document.fonts.load('20px Lilita')); if (erros.length) throw Error(erros.join('\n')); return p; };
  if (modo === 'capa') {
    const b = await chromium.launch(), p = await abre(b); await p.evaluate(()=>capa()); await p.screenshot({path:path.join(pasta,'capa.png')}); await b.close(); return;
  }
  const dir = path.join(pasta, modo === 'provas' ? '.provas' : '.quadros'); fs.rmSync(dir,{recursive:true,force:true}); fs.mkdirSync(dir);
  // provas: dois quadros por cena, para revisar antes de gastar tempo no vídeo todo
  const tempos = modo === 'provas' ? tempo.cenas.flatMap(c=>[.3,.9].map(k=>c.ini+(c.fim-c.ini)*k)) : Array.from({length:Math.ceil(tempo.duracao*FPS)},(_,i)=>i/FPS);
  await Promise.all(Array.from({length:N},async (_,w) => {
    const b = await chromium.launch(), p = await abre(b);
    for (let i=w;i<tempos.length;i+=N) { await p.evaluate(t=>quadro(t),tempos[i]); await p.screenshot({path:path.join(dir,String(i).padStart(5,'0')+'.jpg'),quality:modo==='provas'?80:94,type:'jpeg'}); }
    await b.close();
  }));
  console.log(tempos.length,'quadros');
})().catch(e=>{console.error(e.message);process.exit(1)});
