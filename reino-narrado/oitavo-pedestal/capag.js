draw=()=>{X.setTransform(1,0,0,1,0,0);X.globalAlpha=1;ceu('#3a0030','#e0204a','#ff9a1a','#ffe45a');rays(960,420,'rgba(255,250,190,.42)',1,24);
// dois mundos a chocar
for(const[x,c,d]of[[90,'#1fb0c8','#0a3a5a'],[1830,'#ff6a2a','#5a1020']]){glow(x,210,430,'rgba(255,255,220,.7)');G(()=>{X.beginPath();X.arc(x,210,270,0,T);X.clip();X.fillStyle=rg(x+(x<900?90:-90),150,30,340,'#fff2b0',c,d);X.fillRect(x-280,-70,560,560);for(let i=0;i<8;i++)el(x-220+R(i+x)*440,R(i+3)*430,40+R(i)*60,18+R(i+2)*24,'rgba(0,0,0,.2)',0)});X.beginPath();X.arc(x,210,270,0,T);X.lineWidth=14;X.strokeStyle=INK;X.stroke()}
ht(.1);racha(960,330,900,1,21,1.1);cacos(960,360,.55,46);
glow(960,430,620,'rgba(190,245,255,.95)');
G(()=>{X.translate(960,1610);X.scale(2.85,2.85);fig('rei',0,0,1,{air:1,L:[-215,-395],R:[215,-395],h:{m:'a',b:1}},1)});
cidV2();
[['mare',230,1.45,{R:[120,-420],L:[-110,-250]}],['bigorna',1690,1.45,{L:[-130,-420],R:[110,-250]}],['farol',610,1.2,{R:[90,-430],L:[-100,-230]}],['vespera',1310,1.2,{L:[-90,-430],R:[100,-240]}]].forEach(([n,x,s,o],i)=>{glow(x,860,230,'rgba(255,240,170,.6)');fig(n,x,1190,s,{...o,h:{m:'a',b:1}},i)});
X.fillStyle=rg(960,500,760,1250,'rgba(0,0,0,0)','rgba(30,0,20,.5)');X.fillRect(0,0,W,H)};
const cidV2=()=>{X.fillStyle=lg(0,720,0,1080,'rgba(60,0,40,0)','rgba(40,0,30,.9)');X.fillRect(0,720,W,400)};
