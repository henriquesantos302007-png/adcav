draw=()=>{X.setTransform(1,0,0,1,0,0);X.globalAlpha=1;
X.fillStyle=rg(540,540,60,760,'#fff04a','#ff8a00','#ff1a5a','#7a00c8');X.fillRect(0,0,W,1080);
G(()=>{for(let i=0;i<18;i++){const a=i/18*T;poly([[540,560],[540+cos(a)*1100,560+sin(a)*1100],[540+cos(a+.17)*1100,560+sin(a+.17)*1100]],'rgba(255,255,160,.34)',0)}});
const corpo=()=>{
 G(()=>{X.translate(540,610);X.rotate(-.05);
 // páginas à direita e em baixo
 rr(-262,-268,590,610,30,'#fff3cf',18);for(let i=0;i<4;i++)ln([[300+i*0-i*9,-225],[300-i*9,300]],4,'#d8b878');for(let i=0;i<3;i++)ln([[-225,318-i*10],[290,318-i*10]],4,'#d8b878');
 // capa
 rr(-310,-300,580,600,46,lg(-310,-300,270,300,'#3ae0ff','#1466ff','#3a10c0'),20);
 rr(-310,-300,84,600,40,'#2408a0',16);for(const y of[-205,-60,95,215])ln([[-300,y],[-238,y]],15,'#ffd23a');
 for(const[x,y,a]of[[270,-300,0],[270,300,PI/2]])G(()=>{X.translate(x,y);X.rotate(a);sv('M4 -4 L-112 -4 Q-96 78 -4 112 L4 112Z','#ffd23a',13)});
 // boca
 sv('M-165 62 Q20 118 212 40 Q214 262 30 268 Q-150 262 -165 62Z','#3a0010',16);
 G(()=>{X.beginPath();X.clip(new Path2D('M-165 62 Q20 118 212 40 Q214 262 30 268 Q-150 262 -165 62Z'));
  for(let i=0;i<7;i++){const x=-158+i*54,y=62+28*sin((i+.5)/7*PI)-i*2;poly([[x,y-34],[x+54,y-34],[x+48,y+34],[x+27,y+62],[x+6,y+34]],'#fff8e0',8)}});
 // marcador = língua
 sv('M-8 196 Q40 170 92 192 L104 372 L52 336 L4 380Z','#ff1f4a',14);ln([[46,206],[52,318]],6,'#a80a2a');
 sv('M-165 62 Q20 118 212 40 Q214 262 30 268 Q-150 262 -165 62Z',0,0);
 // olhos
 for(const q of[-1,1]){const x=22+q*108;glow(x,-62,150,'rgba(255,240,80,.9)');G(()=>{X.translate(x,-62);X.rotate(q*-.30);sv('M-82 -34 Q0 -4 82 -34 Q78 70 0 74 Q-78 70 -82 -34Z'.replace(/^/,''),'#fff23a',15);el(-q*14,18,17,36,INK,0);el(-q*14-10,2,8,9,'#fff',0)});G(()=>{X.translate(x,-132);X.rotate(q*-.36);rr(-92,-20,184,38,18,INK,0)})}
 });
 // coroa
 G(()=>{X.translate(520,282);X.rotate(-.13);sv('M-236 74 L-274 -128 L-142 -38 L-84 -196 L0 -62 L84 -196 L142 -38 L274 -128 L236 74 Q0 112 -236 74Z',lg(0,-200,0,90,'#fff27a','#ffc21a','#ff8a00'),20);sv('M-236 74 Q0 112 236 74 L230 30 Q0 66 -230 30Z','#ffe14a',13);for(const[x,y,c]of[[-274,-136,'#ff1f5a'],[-84,-204,'#3ae0ff'],[84,-204,'#3ae0ff'],[274,-136,'#ff1f5a']])el(x,y,25,25,c,12);el(0,14,34,38,'#ff1f5a',12);el(-10,2,9,10,'#fff',0);for(const q of[-1,1])el(q*130,16,21,23,'#2de08a',11)})};
const m=mk(W,1080,corpo),o=mk(W,1080,()=>{for(let i=0;i<48;i++)X.drawImage(m,cos(i/48*T)*20,sin(i/48*T)*20);const d=X.getImageData(0,0,W,1080);for(let i=0;i<d.data.length;i+=4){const v=d.data[i+3]>225;d.data[i]=d.data[i+1]=d.data[i+2]=255;d.data[i+3]=v?255:0}X.putImageData(d,0,0)});
const z=.95;G(()=>{X.translate(540-540*z,545-540*z-8);X.scale(z,z);X.shadowColor='rgba(60,0,90,.7)';X.shadowBlur=60;X.drawImage(o,0,0);X.shadowBlur=0;X.drawImage(m,0,0)})};
