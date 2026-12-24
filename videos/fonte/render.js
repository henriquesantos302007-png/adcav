const {chromium}=require('playwright'),fs=require('fs');
(async()=>{const fr=process.argv[2]=='list'?process.argv[3].split(',').map(Number):(([a,b])=>Array.from({length:b-a},(_,i)=>a+i))([+process.argv[3],+process.argv[4]]);
const b=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']}),p=await b.newPage();
p.on('console',m=>m.type()=='error'&&console.log(m.text()));p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto('http://localhost:8123/');await p.waitForFunction('window.ready',null,{timeout:30000});
const t0=Date.now();for(const n of fr){const f=`${process.env.OUT||'out'}/${String(n).padStart(4,'0')}.jpg`;fs.writeFileSync(f,Buffer.from((await p.evaluate(([t,f])=>window[f](t),[(n-1)/30,process.env.FN||'frame'])).split(',')[1],'base64'))}
console.log(fr.length,'frames',Date.now()-t0,'ms');await b.close()})()
