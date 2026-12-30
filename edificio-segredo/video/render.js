// node render.js <ep> amostra <pasta> t1 t2 ... | node render.js <ep> video <pasta-temp> <audio.wav> <saida.mp4>
const {chromium}=require('playwright'),fs=require('fs'),path=require('path'),{execFileSync}=require('child_process');
const D=__dirname,b64=f=>fs.readFileSync(path.join(D,'fontes',f)).toString('base64'),FPS=24,N=4,E=process.argv[2];
const T=JSON.parse(fs.readFileSync(path.join(D,`../audios/${E}.json`)));
const html=`<style>@font-face{font-family:Anton;src:url(data:font/ttf;base64,${b64('Anton-Regular.ttf')})}@font-face{font-family:CaveatBrush;src:url(data:font/ttf;base64,${b64('CaveatBrush-Regular.ttf')})}body{margin:0;background:#000}svg{display:block}</style><body><div id=a></div><i style="font-family:Anton">a</i><i style="font-family:CaveatBrush">a</i><script>${fs.readFileSync(D+'/desenhos.js')}\n${fs.readFileSync(D+'/comum.js')}\n${fs.readFileSync(D+`/${E}.js`)}</script>`;
(async()=>{const [modo,dir,...r]=process.argv.slice(3);fs.mkdirSync(dir,{recursive:true});const br=await chromium.launch();
 const nova=async()=>{const p=await br.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>{console.error(e.message);process.exit(1)});await p.setContent(html);await p.evaluate(()=>document.fonts.ready);return p};
 const foto=async(p,t,f)=>{await p.evaluate(([t,T])=>{document.getElementById('a').innerHTML=quadro(t,T)},[t,T]);await p.screenshot({path:f,type:'jpeg',quality:93})};
 if(modo=='amostra'){const p=await nova();for(const t of r)await foto(p,+t,`${dir}/a${(+t).toFixed(1).padStart(4,'0')}.jpg`)}
 else{const n=Math.round((T[T.length-1].fim+1.6)*FPS);await Promise.all([...Array(N)].map(async(_,w)=>{const p=await nova();for(let i=w;i<n;i+=N)await foto(p,i/FPS,`${dir}/f${String(i).padStart(5,'0')}.jpg`)}));
  execFileSync('ffmpeg',['-v','error','-y','-framerate',FPS,'-i',`${dir}/f%05d.jpg`,'-i',r[0],'-c:v','libx264','-preset','fast','-crf','19','-pix_fmt','yuv420p','-af','loudnorm=I=-15:TP=-1.5,aresample=44100,alimiter=limit=0.75:level=false','-ar','44100','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',r[1]]);console.log(n,'quadros')}
 await br.close()})();
