// Partes comuns: câmera, portaria, legendas e montagem do quadro. Cada episódio define EP.
const W=1080,H=1920;
const cam=(k,a,b,c,ox=540,oy=960,tx=0,ty=0)=>{const z=a+(b-a)*ez(k);return `<g transform="translate(${ox+tx*k} ${oy+ty*k}) scale(${z}) translate(${-ox} ${-oy})">${c}</g>`};
// cenas na ordem das falas; F = fim do vídeo
const seq=(T,fs)=>fs.map((f,k)=>[k?T[k].ini-.12:0,k<fs.length-1?T[k+1].ini-.12:T[T.length-1].fim+1.6,f]);
const pisca=t=>(t%3.1)>2.95;
function portaria(noite){const a=noite?'#141036':'#332c78',b=noite?'#241a54':'#5a3f9a';
 let s=grad(-200,-200,1480,1700,a,b)+azulejo(-200,1080,1480,700,noite?'#182054':'#2c3f8f',noite?'#3a4a92':'#6f8ce0');
 s+=R(640,330,400,470,'#3b2350',11)+R(620,300,440,40,'#5a3570',9);
 for(let r=0;r<4;r++)for(let c=0;c<3;c++){const x=664+c*122,y=358+r*108;s+=R(x,y,106,92,noite?'#160f33':'#23173f',6);if((r*3+c)%4!=1)s+=LN(`M${x+53} ${y+20}v34`,'#b98d3c',7)+C(x+53,y+24,11,'#b98d3c',4)}
 s+=P('M60 1080V520Q210 330 360 520V1080z',noite?'#0c1238':'#4b67c8',12)+LN('M210 425V1080M60 760H360',INK,10)+(noite?C(150,600,34,'#cfd9ff'):LN('M100 700L190 560M130 760L250 580','#a9c0ff',10,'opacity=".6"'));
 return s}
const mesa=(y=1430,c='#7a4634')=>R(-100,y,1280,700,c,12)+R(-100,y,1280,46,'#a0614a',9)+LN(`M-60 ${y+150}Q300 ${y+120} 620 ${y+160}T1140 ${y+140}M-60 ${y+320}Q420 ${y+280} 1140 ${y+330}`,'#5b3024',8);

// legendas: blocos curtos, tempo proporcional às letras
let EP;
function legendas(T){const out=[];T.forEach(l=>{const p=l.texto.split(' '),b=[];let c=[];p.forEach((w,i)=>{c.push(w);const s=c.join(' ');if(/[.,:!?]$/.test(w)||s.length>=15||(p[i+1]&&(s+' '+p[i+1]).length>21)){b.push(s);c=[]}});if(c.length)b.push(c.join(' '));
 for(let i=1;i<b.length;i++)if(b[i].length<5&&!/[.,:]$/.test(b[i-1])){b[i-1]+=' '+b[i];b.splice(i--,1)}
 if(l.pal){let n=0;const h=b.map((s,i)=>{const v=i?l.pal[n]:l.ini;n+=s.split(' ').length;return v});b.forEach((s,i)=>out.push([h[i],i==b.length-1?l.fim+.25:h[i+1],s.replace(/[.,:]$/,'').toUpperCase().replace('TREZENTOS E QUATRO','304')]));return}
 const w=b.map(s=>s.length+(/[.:]$/.test(s)?6:/,$/.test(s)?4:0)),tot=w.reduce((a,x)=>a+x,0)-(/[.:]$/.test(l.texto)?6:0);let t=l.ini;b.forEach((s,i)=>{const d=(l.fim-l.ini)*w[i]/tot;out.push([t,i==b.length-1?l.fim+.25:t+d,s.replace(/[.,:]$/,'').toUpperCase().replace('TREZENTOS E QUATRO','304')]);t+=d})});return out}
function quadro(t,T){_id=0;const cs=EP.cenas(T);let c=cs.find(c=>t<c[1])||cs[cs.length-1];const u=t-c[0],k=cl(u/(c[1]-c[0]));
 let s=c[2](k,u);
 s+=`<rect width="1080" height="1920" fill="url(#pontos)"/><rect width="1080" height="1920" fill="url(#vin)"/>`;
 if(u<.1&&t>.2)s+=`<rect width="1080" height="1920" fill="#fff" opacity="${.35*(1-u/.1)}"/>`;
 if(t<3)s+=`<g opacity="${ez((3-t)/.3)}">`+R(290,215,500,96,AMB,9,14)+TX(540,287,'A CHAVE DO 304 · EP. '+EP.n,50,INK,'font-family="Anton"')+'</g>';
 const lg=legendas(T).find(l=>t>=l[0]&&t<l[1]);
 const fc=ez((t-T[T.length-1].fim-.55)/.12);
 if(lg&&!fc){const a=.86+.14*ez((t-lg[0])/.09),h=EP.chaves.test(lg[2])||/304/.test(lg[2]);s+=G(540,1490,a,TX(0,0,lg[2],lg[2].length>17?88:104,h?AMB:'#fff',`font-family="Anton" stroke="${INK}" stroke-width="22" paint-order="stroke" stroke-linejoin="round"`))}
 if(fc)s+=`<rect width="1080" height="1920" fill="${INK}" opacity="${fc}"/><g opacity="${ez((t-T[T.length-1].fim-.65)/.2)}">`+TX(540,930,EP.fim[0],EP.fim[0].length>11?122:150,AMB,'font-family="Anton"')+TX(540,1030,EP.fim[1],84,'#fff','font-family="CaveatBrush"')+'</g>';
 return `<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920" viewBox="0 0 1080 1920"><defs><radialGradient id="vin" cx=".5" cy=".46" r=".75"><stop offset=".5" stop-color="#070418" stop-opacity="0"/><stop offset="1" stop-color="#070418" stop-opacity=".78"/></radialGradient><radialGradient id="pm" cx=".5" cy=".45" r=".72"><stop offset=".5" stop-color="#000"/><stop offset="1" stop-color="#fff"/></radialGradient><mask id="m"><rect width="1080" height="1920" fill="url(#pm)"/></mask><pattern id="pontos" width="16" height="16" patternUnits="userSpaceOnUse" patternTransform="rotate(35)"><circle cx="8" cy="8" r="2.6" fill="#0a0626" opacity=".28"/></pattern></defs>${s}</svg>`}
