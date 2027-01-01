draw=()=>{X.setTransform(1,0,0,1,0,0);X.globalAlpha=1;ceu('#2a0a5a','#d8407a','#ffb84a');const px=1360,py=830,s=1.28;rays(px,430,'rgba(255,245,190,.45)',1,30);
for(const[n,x]of[['farol',170],['bigorna',500]]){ped(x,800,270);estatua(n,x,812,1.2,'grayscale(1) sepia(.15) brightness(1.1)',poses[n])}
ped(px,py-10,400);glow(px,440,560,'rgba(255,245,190,1)');glow(px,440,380,'rgba(255,250,220,1)');
const a=mk(1920,1080,()=>{fig('vespera',px,py+6,s,{air:1,L:[-98,-186],R:[110,-480]},1)});G(()=>{X.filter='brightness(0)';X.drawImage(a,0,0)});
const lx=px+110*s,ly=py+6-545*s;glow(lx,ly+50,150,'rgba(255,225,120,.9)');lant(lx,ly,1.5,1,.35);
head('iara',850,900,3.5,{m:'o',lx:.9,ly:-.9,b:-.9},1);ht(.07);X.fillStyle=rg(1150,500,700,1400,'rgba(0,0,0,0)','rgba(20,0,40,.55)');X.fillRect(0,0,W,H)};
