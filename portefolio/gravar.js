// Cria video.mp4 e capa.jpg a partir de video.html: node gravar.js
const {chromium}=require('playwright'),{spawn}=require('child_process');
(async()=>{const b=await chromium.launch(),n=4,F=24,N=8*F,out=[];
await Promise.all([...Array(n)].map(async(_,w)=>{const p=await b.newPage({viewport:{width:540,height:960},deviceScaleFactor:4/3});await p.goto('file://'+__dirname+'/video.html');await p.evaluate(()=>document.fonts.ready);
await p.evaluate(()=>Promise.all([document.fonts.load('100px Anton'),document.fonts.load('600 20px Inter')]));
for(let i=w;i<N;i+=n){await p.evaluate(t=>draw(t),i/F);out[i]=await p.screenshot({type:'jpeg',quality:95})}}));await b.close();
require('fs').writeFileSync(__dirname+'/capa.jpg',out[Math.round(3.9*F)]);
const f=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate',F,'-c:v','mjpeg','-i','-','-c:v','libx264','-pix_fmt','yuv420p','-crf','22','-movflags','+faststart',__dirname+'/video.mp4'],{stdio:['pipe','inherit','inherit']});
f.on('close',c=>console.log('ffmpeg',c));for(const x of out)f.stdin.write(x);f.stdin.end()})();
