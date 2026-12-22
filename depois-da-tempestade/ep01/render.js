// Uso: node render.js <pasta com timeline.json e mix.wav> <saida.mp4>   |   node render.js <pasta> --quadros 1.5,8 
const {chromium}=require('playwright'),fs=require('fs'),{spawn}=require('child_process'),path=require('path');
const [dir,out,ts]=process.argv.slice(2),TL=JSON.parse(fs.readFileSync(dir+'/timeline.json')),FPS=24,N=4;
const fim=TL.at(-1).start+TL.at(-1).dur;
(async()=>{const b=await chromium.launch();
 const nova=async()=>{const p=await b.newPage();p.on('pageerror',e=>{console.error(e);process.exit(1)});await p.setContent('<canvas width=1080 height=1920></canvas>');await p.addScriptTag({path:path.join(__dirname,'cenas.js')});await p.evaluate(()=>document.fonts.ready);return p};
 const foto=async(p,t)=>Buffer.from(await p.evaluate(([t,TL])=>{quadro(t,TL);return cv.toDataURL('image/jpeg',.94).split(',')[1]},[t,TL]),'base64');
 if(out=='--quadros'){const p=await nova();for(const t of ts.split(','))fs.writeFileSync(`${dir}/q_${t.padStart(5,'0')}.jpg`,await foto(p,+t));return b.close()}
 const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-c:v','mjpeg','-r',FPS,'-i','-','-i',dir+'/mix.wav','-c:v','libx264','-crf','20','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-ar','44100','-ac','2','-af','loudnorm=I=-15:TP=-1.5','-movflags','+faststart','-shortest',out],{stdio:['pipe','inherit','inherit']});
 const ps=await Promise.all(Array.from({length:N},nova)),total=Math.floor(fim*FPS);
 for(let i=0;i<total;i+=N)for(const f of await Promise.all(ps.map((p,j)=>i+j<total?foto(p,(i+j)/FPS):null)))if(f&&!ff.stdin.write(f))await new Promise(r=>ff.stdin.once('drain',r));
 ff.stdin.end();const cod=await new Promise(r=>ff.on('close',r));await b.close();process.exit(cod)})();
