// Animação 2D determinística: quadro(t) desenha o instante t (segundos) num canvas 1080x1920.
const W=1080,H=1920,INK='#241a24',TAU=Math.PI*2;
const cv=document.querySelector('canvas'),c=cv.getContext('2d');
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),mix=(a,b,k)=>a+(b-a)*k;
const ez=x=>{x=cl(x);return x*x*(3-2*x)},seg=(t,a,b)=>ez((t-a)/(b-a));
const rnd=n=>{const s=Math.sin(n*127.1+31.7)*43758.5453;return s-Math.floor(s)};
const S=Math.sin,C=Math.cos;
function at(x,y,s,r,f){c.save();c.translate(x,y);c.rotate(r||0);Array.isArray(s)?c.scale(...s):c.scale(s,s);f();c.restore()}
function path(d,fill,lw=5,ink=INK){const p=new Path2D(d);if(fill){c.fillStyle=fill;c.fill(p)}if(lw){c.strokeStyle=ink;c.lineWidth=lw;c.lineJoin=c.lineCap='round';c.stroke(p)}return p}
function el(x,y,rx,ry,fill,lw=5,ink=INK,r=0){c.beginPath();c.ellipse(x,y,rx,ry,r,0,TAU);if(fill){c.fillStyle=fill;c.fill()}if(lw){c.lineWidth=lw;c.strokeStyle=ink;c.stroke()}}
function box(x,y,w,h,fill,lw=5,r=4){c.beginPath();c.roundRect(x,y,w,h,r);if(fill){c.fillStyle=fill;c.fill()}if(lw){c.lineWidth=lw;c.strokeStyle=INK;c.stroke()}}
function grad(y0,y1,...cs){const g=c.createLinearGradient(0,y0,0,y1);cs.forEach((k,i)=>g.addColorStop(i/(cs.length-1),k));return g}
function glow(x,y,r,col,a=1){const g=c.createRadialGradient(x,y,0,x,y,r);g.addColorStop(0,col);g.addColorStop(1,'transparent');c.save();c.globalAlpha=a;c.globalCompositeOperation='screen';c.fillStyle=g;c.fillRect(x-r,y-r,2*r,2*r);c.restore()}
function tint(col,mode='multiply',a=1){c.save();c.globalCompositeOperation=mode;c.globalAlpha=a;c.fillStyle=col;c.fillRect(-W,-H,3*W,3*H);c.restore()}
function line(pts,w,col){c.beginPath();pts.forEach((p,i)=>i?c.lineTo(...p):c.moveTo(...p));c.lineWidth=w;c.strokeStyle=col;c.lineCap=c.lineJoin='round';c.stroke()}
function tubo(pts,w,col,sh){line(pts,w+10,INK);line(pts,w,col);if(sh){c.save();c.translate(w*.2,w*.1);line(pts,w*.45,sh);c.restore()}}
function ik(a,b,l1,l2,dir){let dx=b[0]-a[0],dy=b[1]-a[1],d=Math.hypot(dx,dy)||1,m=l1+l2-1;if(d>m){dx*=m/d;dy*=m/d;d=m}
 const k=Math.acos(cl((l1*l1+d*d-l2*l2)/(2*l1*d),-1,1))*dir+Math.atan2(dy,dx);return[a,[a[0]+C(k)*l1,a[1]+S(k)*l1],[a[0]+dx,a[1]+dy]]}

// ---------- personagens ----------
const TEO={skin:'#b8764c',skinS:'#8f5238',hair:'#33211f',hairL:'#6b4336',iris:'#8a4a1c',iris2:'#d08a3c',top:'#e0a02e',topS:'#b37420',leg:'#3d5570',legS:'#2b3d54',shoe:'#4f8a5b',tipo:'teo'};
const ROSA={skin:'#ad6c46',skinS:'#864b35',hair:'#2b1b1d',hairL:'#5d3a35',iris:'#5b3218',iris2:'#a06a38',top:'#a34a55',topS:'#7b3443',leg:'#57455e',legS:'#403247',shoe:'#5a4038',tipo:'rosa'};
const ANS={skin:'#9c5f40',skinS:'#754030',hair:'#2a1f22',hairL:'#54403c',iris:'#4a2c1a',iris2:'#8b5a34',top:'#6f8794',topS:'#536a79',leg:'#4b4a52',legS:'#36353d',shoe:'#4a3a35',tipo:'ans'};
const LIA={skin:'#bb7a50',skinS:'#93573b',hair:'#33211f',hairL:'#6b4336',iris:'#6b3a1a',iris2:'#c07f3c',top:'#58a59b',topS:'#3f7f7b',leg:'#e58b72',legS:'#bd6a58',shoe:'#e8d6b8',tipo:'lia'};
const CACHOS={teo:[[-84,-28,27],[-88,-66,34],[-66,-104,38],[-26,-124,40],[20,-128,42],[62,-108,38],[88,-70,33],[86,-30,25],[-54,-62,28],[-16,-76,31],[24,-70,29],[58,-60,26],[2,-100,45],[-46,-92,36],[50,-92,36]],
 rosa:[[-78,-46,26],[-56,-84,32],[-20,-102,34],[22,-102,34],[58,-82,32],[78,-44,24],[0,-84,40]],
 ans:[[-76,-54,22],[-58,-86,27],[-24,-104,30],[14,-106,30],[52,-90,28],[76,-56,22],[0,-88,36]],
 lia:[[-76,-46,24],[-58,-82,30],[-20,-100,33],[22,-100,33],[58,-80,30],[76,-44,24],[0,-80,38]]};
function nuvem(b,p){b.forEach(k=>el(k[0],k[1],k[2]+3,k[2]+3,INK,0));b.forEach(k=>el(k[0],k[1],k[2]-2,k[2]-2,p.hair,0));
 b.forEach((k,i)=>{c.beginPath();c.arc(k[0],k[1],k[2]*.58,3.5+i%3*.25,4.9+i%2*.3);c.lineWidth=4;c.lineCap='round';c.strokeStyle=p.hairL;c.stroke()})}
// o: lx,ly olhar (-1..1) | ab abertura | br sobrancelha (-1 triste, 1 decidido) | bo boca (-1..1) | fala | sujo | suor
function cabeca(p,o={}){const {lx=0,ly=0,ab=1,br=0,bo=0,fala=0,sujo=0,suor=0}=o,fx=lx*13,fy=ly*8;
 if(p.tipo=='lia')for(const s of[-1,1])nuvem([[s*96,-74,34],[s*122,-52,30],[s*106,-28,27]],p);
 if(p.tipo=='rosa')nuvem([[0,-146,34],[-20,-128,28],[22,-128,28]],p);
 if(p.tipo=='teo')nuvem([[-72,0,24],[72,0,24],[-70,-34,34],[70,-34,34]],p);
 for(const s of[-1,1]){el(s*86-fx*.5,14,15,21,p.skin,5);el(s*85-fx*.5,15,6,11,p.skinS,0)}
 const F=path('M-86,-30C-90,36-66,72-30,96Q0,114 30,96C66,72 90,36 86,-30C82,-122-82,-122-86,-30Z',p.skin,6);
 c.save();c.clip(F);c.fillStyle=p.skinS;c.fill(new Path2D('M-100,-110H100V-26Q62,-6 40,-30Q18,-6-8,-28Q-36,-4-58,-28Q-80,-8-100,-22Z'));
 c.globalAlpha=.55;c.fill(new Path2D('M100,-40Q62,50 20,112H110Z'));c.restore();
 if(p.tipo=='ans'){c.save();c.clip(F);c.fillStyle=p.hair;c.fill(new Path2D(`M-95,20Q-66,46-44,${50+fy}Q0,${34+fy} 44,${50+fy}Q66,46 95,20V120H-95Z`));c.restore()}
 el(-52+fx,48+fy,15,7,'rgba(226,92,70,.33)',0);el(52+fx,48+fy,15,7,'rgba(226,92,70,.33)',0);
 for(const s of[-1,1]){const x=s*40+fx,y=16+fy,g=p.tipo=='ans'?.72:p.tipo=='rosa'?.85:1,h=27*ab*g;
  if(ab>.14){c.save();c.beginPath();c.ellipse(x,y,23*(.9+g*.1),h,0,0,TAU);c.fillStyle='#fff8ee';c.fill();c.clip();
   const ix=x+lx*8,iy=y+ly*9+1;const gr=c.createLinearGradient(0,iy-23,0,iy+23);gr.addColorStop(0,INK);gr.addColorStop(.45,p.iris);gr.addColorStop(1,p.iris2);
   el(ix,iy,17,23*g,gr,3);el(ix,iy+1,7.5,11*g,'#170f16',0);el(ix-6,iy-10*g,6,7*g,'#fff',0);el(ix+7,iy+10*g,3.2,3.6,'#ffeccd',0);
   c.fillStyle='rgba(60,30,50,.3)';c.fillRect(x-30,y-h-2,60,10);c.restore();
   path(`M${x-s*22},${y-h*.35}Q${x-s*4},${y-h*1.22} ${x+s*24},${y-h*.28}l${s*7},${-6}`,null,7.5);
   path(`M${x-s*9},${y+h}Q${x+s*4},${y+h+3} ${x+s*15},${y+h*.76}`,null,3)}
  else path(`M${x-22},${y+3}Q${x},${y+15} ${x+23},${y+2}`,null,6.5);
  const by=y-41*g-(ab-1)*6;path(`M${x-s*22},${by+br*9}Q${x},${by-7+br*2} ${x+s*25},${by+5-br*6}`,null,p.tipo=='ans'?10:7,p.hair)}
 path(`M${3+fx*1.5},${44+fy*1.3}q5,6-3,9`,null,4,p.skinS);
 const my=73+fy*1.1,mx=fx*1.15;
 if(fala>.1)path(`M${mx-15},${my-3}Q${mx},${my-8} ${mx+15},${my-3}Q${mx+9},${my+4+fala*15} ${mx},${my+4+fala*15}Q${mx-9},${my+4+fala*15} ${mx-15},${my-3}Z`,'#7a2a32',4);
 else path(`M${mx-17},${my-bo*3}Q${mx},${my+bo*13} ${mx+17},${my-bo*5}`,null,5,p.tipo=='ans'?p.skin:INK);
 if(p.tipo=='teo'){at(58+fx*.8,60+fy,1,-.45,()=>{box(-17,-6,34,12,'#efd2a6',2.5,6);c.fillStyle='#c79f70';c.fillRect(-5,-4,10,8)})}
 if(sujo){c.globalAlpha=sujo;path(`M${-66+fx},${54+fy}l30,-9M${-60+fx},${65+fy}l28,-7`,null,8,'#3d3438');c.globalAlpha=1}
 nuvem(CACHOS[p.tipo],p);
 if(p.tipo=='rosa')path('M-90,-62Q0,-132 90,-62L86,-86Q0,-160-86,-86Z','#e4b04a',5);
 if(suor)path(`M-64,${-18+suor*50}q-11,18 0,22q11,-4 0,-22Z`,'#cfeaf5',3)}
function mao(x,y,p,r=17,faixa){el(x,y,r,r*.95,p.skin,5);if(faixa){box(x-r,y-6,r*2,13,'#f3ead9',3,5)}}
// figura inteira; origem = quadril; m1/m2 mãos, p1/p2 pés
function figura(p,o){const k=p.tipo=='ans'?1.12:p.tipo=='lia'?.92:1,lean=o.lean||0,resp=S((o.t||0)*2.2)*2,sy=-172*k+resp;
 const sh=[S(lean)*172*k,sy*C(lean)],R=a=>[sh[0]+a[0],sh[1]+a[1]];
 const o1=R([-56*k,26]),o2=R([56*k,26]),m1=o.m1||[-78*k,-6],m2=o.m2||[78*k,-6],p1=o.p1||[-34,236],p2=o.p2||[34,236];
 const perna=(q,x,d)=>{const j=ik([x,-4],q,122*k,122*k,d);tubo(j,42*k,p.leg,p.legS);
  if(p.tipo=='teo'){const a=j[2],b=j[1],m=[mix(a[0],b[0],.45),mix(a[1],b[1],.45)];tubo([m,a],44,p.shoe,'#3a6b47')}
  if(!(o.gesso&&x>0))at(j[2][0]+(o.dirPe||0)*12,j[2][1]+10,1,o.rpe||0,()=>path('M-26,14Q-28,-18 0,-18Q30,-16 34,14Z',p.shoe,5));
  else{tubo([j[1],j[2]],52,'#efe8da','#cfc7bb');el(j[2][0]+6,j[2][1],33,24,'#efe8da',5)}};
 const braco=(s,m,d,fx)=>{const j=ik(s,m,92*k,88*k,d);tubo(j,37*k,p.top,p.topS);mao(j[2][0],j[2][1],p,18*k,fx)};
 if(o.b1tras)braco(o1,m1,o.d1||1);
 if(!o.semPernas){perna(p1,-26*k,o.j1||1);perna(p2,26*k,o.j2||-1)}
 // tronco
 const t=[sh[0],sh[1]],w=66*k,b=p.tipo=='teo'?74:62*k;
 tubo([[t[0],t[1]+8],[t[0],t[1]-24]],36*k,p.skinS);
 const T=path(`M${t[0]-w},${t[1]+28}Q${t[0]-w+8},${t[1]-6} ${t[0]-24},${t[1]-8}H${t[0]+24}Q${t[0]+w-8},${t[1]-6} ${t[0]+w},${t[1]+28}L${b},22Q0,40 ${-b},22Z`,p.top,6);
 c.save();c.clip(T);c.globalAlpha=.85;c.fillStyle=p.topS;c.fill(new Path2D(`M${t[0]+w+10},${t[1]}Q${t[0]+20},${t[1]+90} 34,50H140Z`));c.globalAlpha=1;
 if(p.tipo=='teo'){line([[t[0],t[1]],[0,40]],4,INK);at(mix(t[0],0,.62)-36,mix(t[1],0,.62),1,-.1,()=>{box(-20,-20,40,42,'#4a9188',4);c.setLineDash([6,6]);line([[-13,-13],[13,-13],[13,15],[-13,15],[-13,-13]],2.5,'#d9f0e6');c.setLineDash([])});
  [.25,.5,.75].forEach(q=>el(mix(t[0],0,q)+12,mix(t[1],20,q),5,5,'#7b4a1d',2))}
 if(p.tipo=='lia')for(let i=0;i<4;i++)line([[-90,-150+i*46],[90,-150+i*46]],9,'#f2e3b5');
 c.restore();
 if(p.tipo=='teo')path(`M${t[0]-44},${t[1]-4}Q${t[0]},${t[1]+34} ${t[0]+44},${t[1]-4}Q${t[0]+34},${t[1]-26} ${t[0]},${t[1]-20}Q${t[0]-34},${t[1]-26} ${t[0]-44},${t[1]-4}Z`,p.topS,5);
 at(t[0]+(o.hx||0)+S(lean)*50,t[1]-104+(o.hy||0),p.tipo=='lia'?.98:.92,(o.hr||0)+lean*.4,()=>cabeca(p,o));
 if(!o.b1tras)braco(o1,m1,o.d1||1);braco(o2,m2,o.d2||-1,o.faixa)}
const pisca=(t,f=0)=>{const k=(t+f)%3.1;return k<.14?Math.abs(k-.07)/.07:1};

// ---------- objetos e cenário ----------
function roda(x,y,r,a,torta=0,col='#c9ced2'){at(x,y,[1-torta*.18,1],torta*.2,()=>{el(0,0,r,r,null,17);el(0,0,r,r,null,7,'#4b4650');el(0,0,r-12,r-12,null,4,col);
 for(let i=0;i<12;i++){if(torta&&i%4==1)continue;const q=a+i*TAU/12;line([[C(q)*8,S(q)*8],[C(q+.12)*(r-12),S(q+.12)*(r-12)]],2.6,col)}el(0,0,10,10,'#8d9298',4)})}
function bici(o={}){const {a=0,ped=0,q=0}=o,cor=q?'#a5544a':'#c9574a',A=[-128,0],B=[134,0],M=[-12,6],Se=[-52,-126],Di=[92,-120];
 roda(...A,78,a);roda(...B,78,a,q);
 for(const [u,v]of[[A,M],[A,Se],[M,Se],[M,Di],[Se,Di],[Di,B]])line([u,v],19,INK);
 for(const [u,v]of[[A,M],[A,Se],[M,Se],[M,Di],[Se,Di],[Di,B]])line([u,v],10,cor);
 line([Se,[-60,-152]],14,INK);path('M-98,-158Q-60,-176-22,-156Q-40,-144-74,-144Z','#4a3a3d',5);
 line([Di,[84,-166],[120,-172]],15,INK);line([[84,-166],[118,-172]],7,'#9aa0a6');
 if(q){line([[-128,16],[-60,52],[-20,30],[14,66]],5,'#55505a')}else{line([[-128,-14],[-12,-14]],4,'#55505a');line([[-128,14],[-12,24]],4,'#55505a')}
 el(...M,20,20,'#9aa0a6',5);line([[M[0]-C(ped)*34,M[1]-S(ped)*34],[M[0]+C(ped)*34,M[1]+S(ped)*34]],8,INK)}
function chuva(t,n=170,a=.5,v=1,inc=.16){c.save();c.lineCap='round';for(let i=0;i<n;i++){const z=.5+rnd(i),L=46*z,y=((rnd(i+500)*2200+t*2300*v*z)%2200)-140,x=rnd(i+900)*1500-120-y*inc;c.globalAlpha=a*z*.6;line([[x,y],[x-L*inc,y+L]],2.4*z,'#c3d9ec')}c.restore()}
function raio(t,ts){let f=0;for(const q of ts){const d=t-q;if(d>=0&&d<.45)f=Math.max(f,(d<.08||d>.14)?1-d/.45:.2)}return f}
const PAR=['#8f5a4e','#5f7c86','#a5845a','#6d6a8b','#7f9a7b','#b06f55','#8a7f77'];
function casa(x,y,w,h,i,luz,tv=0){box(x,y,w,h,PAR[i%7],5,2);c.save();c.globalAlpha=.25;c.fillStyle='#1c1430';c.fillRect(x+w*.68,y,w*.32,h);
 c.globalAlpha=.28;for(let k=0;k<4;k++){const u=x+8+rnd(i*9+k)*(w-50),v=y+14+rnd(i*7+k)*(h-24);c.strokeStyle=INK;c.lineWidth=3;c.strokeRect(u,v,24,10)}c.restore();
 const jx=x+w*.18,jy=y+h*.34,jw=w*.27,jh=h*.34;box(jx,jy,jw,jh,luz?'#ffd27a':'#34354f',5,2);line([[jx+jw/2,jy],[jx+jw/2,jy+jh]],4,INK);
 box(x+w*.6,y+h*.42,w*.24,h*.58,'#4b3a40',5,2);
 path(`M${x-16},${y+6}L${x+6},${y-26}H${x+w+4}L${x+w+18},${y+6}Z`,i%2?'#77716f':'#8b6a5c',5);for(let k=1;k<w/26;k++)line([[x+k*26-6,y-24],[x+k*26-12,y+3]],2.5,'rgba(30,20,30,.5)');
 if(luz)glow(jx+jw/2,jy+jh/2,w*.9,'rgba(255,176,80,.5)',.55)}
const MORRO=[];for(let r=0;r<8;r++)for(let i=0;i<=r*.8+2;i++){const n=Math.floor(r*.8+3),w=150+r*13;MORRO.push([540+(i-(n-1)/2)*(w+22)+(rnd(r*13+i)-.5)*34,640+r*138+(rnd(r*5+i)-.5)*46,w,118+r*9,r*7+i*3,rnd(r*31+i*3)>.45])}
function farol(t,noite){path('M500,600L512,372H568L580,600Z','#e9dfd0',6);c.fillStyle='#b8473f';c.fill(new Path2D('M506,486L509,430H571L574,486Z'));box(504,322,72,52,'#ffe9a8',6,3);path('M494,322Q540,262 586,322Z','#b8473f',6);
 if(noite)for(const s of[0,Math.PI]){const q=t*.8+s,l=C(q);c.save();c.globalCompositeOperation='screen';c.globalAlpha=.32*Math.abs(l)+.05;const g=c.createLinearGradient(540,0,540+l*900,0);g.addColorStop(0,'#fff0b0');g.addColorStop(1,'transparent');c.fillStyle=g;c.fill(new Path2D(`M540,348L${540+l*900},220V480Z`));c.restore()}
 if(noite)glow(540,348,150,'#ffe9a0',.8)}
function nuvens(t,col,y0=80,n=9){for(let i=0;i<n;i++){const x=((rnd(i+40)*1700+t*(14+i*3))%1700)-300,y=y0+rnd(i+70)*330,s=.8+rnd(i)*1.1;c.fillStyle=col;c.globalAlpha=.55;c.beginPath();for(const [a,b,r]of[[0,0,70],[70,-24,84],[150,-8,74],[215,12,52],[-54,18,46]]){c.moveTo(x+a*s+r*s,y+b*s);c.arc(x+a*s,y+b*s,r*s,0,TAU)}c.fill();c.globalAlpha=1}}
function morro(t,noite){path('M-60,2000V1240Q180,880 440,610Q540,560 640,610Q900,880 1140,1240V2000Z',noite?'#2a2c40':'#6f7a5c',6);farol(t,noite);MORRO.forEach(m=>casa(...m))}
function parede(t){c.fillStyle='#5d7d7c';c.fillRect(-300,-200,1700,1650);for(let i=-3;i<14;i++){c.fillStyle=i%2?'#648685':'#577573';c.fillRect(i*108,-200,104,1650);line([[i*108,-200],[i*108,1450]],3,'rgba(30,24,36,.45)')}
 for(let i=0;i<7;i++){c.save();c.globalAlpha=.25;c.fillStyle='#2b3a40';const x=rnd(i)*1080,l=200+rnd(i+4)*330;c.fill(new Path2D(`M${x-30},-20Q${x-20},${l*.6} ${x},${l}Q${x+24},${l*.5} ${x+36},-20Z`));c.restore()}
 c.fillStyle='#7a5444';c.fillRect(-300,1430,1700,700);for(let i=0;i<8;i++)line([[-300,1430+i*i*11],[1400,1430+i*i*11]],4,'rgba(40,22,26,.5)');line([[-300,1430],[1400,1430]],8,INK);
 c.fillStyle='#4b3a36';c.fillRect(-300,-200,1700,250);for(let i=0;i<9;i++)line([[i*140-40,-200],[i*140-70,50]],5,'#352626');line([[-300,50],[1400,50]],9,INK)}
function janela(x,y,w,h,t){box(x,y,w,h,'#222b47',9,3);c.save();c.beginPath();c.rect(x+4,y+4,w-8,h-8);c.clip();chuva(t,130,.55);c.restore();line([[x+w/2,y],[x+w/2,y+h]],9,'#8a6148');line([[x,y+h/2],[x+w,y+h/2]],9,'#8a6148');c.lineWidth=15;c.strokeStyle='#8a6148';c.strokeRect(x,y,w,h);c.lineWidth=4;c.strokeStyle=INK;c.strokeRect(x-9,y-9,w+18,h+18)}
function lampada(x,t){at(x,40,1,S(t*1.3)*.07,()=>{line([[0,0],[0,250]],6,INK);box(-13,244,26,30,'#6b5b55',4);el(0,296,27,31,'#fff0b8',5);glow(0,296,620,'rgba(255,180,84,.75)',.8)})}
function panela(x,y,col,cheio=.5){path(`M${x-70},${y-74}L${x-54},${y}Q${x},${y+14} ${x+54},${y}L${x+70},${y-74}Z`,col,6);path(`M${x+18},${y-60}L${x+16},${y}Q${x+40},${y+5} ${x+54},${y}L${x+70},${y-74}Z`,'rgba(20,15,40,.28)',0);el(x,y-74,70,17,'#3a4456',6);el(x,y-70,58,11,'#8fc0d6',0)}
function gota(x,y0,y1,t,f=0){const k=((t+f)%.9)/.9;if(k<.5){const u=k/.5,y=mix(y0,y1,u*u);path(`M${x},${y-16}q-9,16 0,22q9,-6 0,-22Z`,'#bfe2f2',3)}else{const u=(k-.5)/.5;c.save();c.globalAlpha=1-u;for(let i=-2;i<3;i++)el(x+i*24*u,y1-S(u*3.1)*(46-Math.abs(i)*10),5,6,'#d6eefa',0);el(x,y1,12+u*42,4+u*9,null,3,'#e6f6ff');c.restore()}}

// ---------- cenas (t = tempo na cena, d = duração, k = legendas) ----------
const CENAS=[
function(t,d){const f=raio(t,[.5,4.6]);at(540,900,1+t*.022,0,()=>at(-540,-900+t*7,1,0,()=>{c.fillStyle=grad(-100,1300,'#0f1430','#27345e','#4b5a83');c.fillRect(-300,-300,1700,2500);nuvens(t,'#1a2144');c.translate(0,210);morro(t,1);tint('#5b67a8','multiply',.42);MORRO.forEach(m=>m[5]&&glow(m[0]+m[2]*.32,m[1]+m[3]*.5,70,'#ffb95c',.8))}));
 chuva(t,230,.75);if(f)tint('#dfe8ff','screen',f*.7);
 const a=seg(t,.3,.9)*(1-seg(t,d-1.1,d-.6));if(a)titulo('DEPOIS DA','TEMPESTADE','Episódio 1: A goteira',a,210)},
function(t,d){at(540,860,1.06+t*.012,0,()=>at(-540,-860,1,0,()=>{parede(t);janela(90,440,280,350,t);lampada(660,t);
 const m=seg(t,1.7,2.6),X=mix(330,770,m);
 gota(330,60,1390,t,.45);gota(960,60,1440,t,.7);panela(960,1530,'#b8473f');if(m>.02)panela(330,1470,'#8a94a0');
 const w=m>0&&m<1?S(m*Math.PI*4):0,fx=mix(500,640,m);
 el(fx,1640,130,24,'rgba(20,10,25,.35)',0);
 at(fx,1310,1.32,0,()=>figura(TEO,{t,m1:[mix(-116,62,m),mix(-30,-70,m)],m2:[mix(70,150,m),mix(-20,-70,m)],d1:m<.5?1:-1,lx:mix(-.7,.75,m),ly:-.8*seg(t,.5,1)*(1-m)-.7*seg(t,2.8,3.3),ab:pisca(t,.4),br:-.3,bo:-.4,p1:[-34,236-Math.max(0,w)*30],p2:[34,236-Math.max(0,-w)*30]}));
 const px=fx+140,py=1300;if(m>.6)gota(px+5,60,py-60,t);if(m>.4)panela(px+5,py,'#d9b45a');
 }));tint('#8a7fc0','multiply',.35);glow(680,420,900,'rgba(255,170,80,.4)',.55)},
function(t,d,k){const a=seg(t,k[1][0]-.3,k[1][0]+.5),b=seg(t,k[2][0]-.3,k[2][0]+.5),e=seg(t,d-2.4,d-.6);
 const cx=mix(mix(mix(215,880,a),500,b),540,e),cy=mix(mix(mix(1040,1010,a),1390,b),1080,e),z=mix(mix(1.75,1.7,b),1.1,e);
 at(540,850,z,0,()=>at(-cx,-cy,1,0,()=>{parede(t);janela(420,400,240,300,t);lampada(520,t);
 // mãe na máquina
 at(290,1290,1.05,0,()=>figura(ROSA,{t,m1:[-50,-46],m2:[66+S(t*9)*5,-50],lx:.15,ly:.9,ab:pisca(t)*.75,br:-.5,bo:-.35,hy:8,p1:[-40,200],p2:[34,200]}));
 box(90,1262,420,26,'#8d5b3f',6);line([[120,1290],[110,1520]],20,INK);line([[480,1290],[490,1520]],20,INK);line([[120,1290],[110,1520]],10,'#6f452f');line([[480,1290],[490,1520]],10,'#6f452f');
 path('M330,1262V1236H372V1160H300Q270,1160 272,1186V1222H290V1190H330Z','#2f3a4d',6);box(368,1140,66,122,'#2f3a4d',6,8);el(434,1196,26,26,'#c79c4a',5);at(434,1196,1,t*11,()=>line([[-20,0],[20,0]],5,INK));line([[281,1222],[281,1240+S(t*26)*11]],5,'#dfe4e8');
 path(`M130,1262Q170,1232 240,1244Q300,1250 330,1262Q280,1282 230,1330Q170,1350 130,1262Z`,'#7fa7c9',5);
 // pai na cadeira
 box(716,1080,190,250,'#7c4f38',6,12);box(700,1318,220,28,'#8d5b3f',6);line([[716,1345],[706,1540]],16,INK);line([[904,1345],[914,1540]],16,INK);
 box(588,1430,96,110,'#6f452f',6);
 at(810,1300,1.05,0,()=>at(0,0,[-1,1],0,()=>figura(ANS,{t,gesso:1,p1:[-20,216],j1:-1,p2:[166,100],m1:[-44,-24],m2:[52,-22],lx:.35,ly:.9-seg(t,k[1][1]-1,k[1][1])*.5,hy:12,hr:.08,ab:pisca(t,1.2)*.8,br:-1,bo:-.5})));
 line([[968,1140],[986,1540]],18,INK);line([[968,1140],[986,1540]],9,'#a9764f');line([[934,1140],[1004,1134]],22,INK);line([[936,1140],[1002,1134]],11,'#c79c6a');
 // Lia desenhando
 el(500,1650,170,26,'rgba(20,10,25,.35)',0);
 at(500,1562,1,0,()=>{figura(LIA,{t,p1:[-96,66],p2:[96,66],j1:-1,j2:1,m1:[-70,20],m2:[34+S(t*7)*12,34+C(t*5)*5],lx:S(t*.7)*.1,ly:.55-seg(t,k[2][0]+2,k[2][0]+2.5)*.75,hr:S(t*1.6)*.05,ab:pisca(t,2),br:-.05,bo:1})});
 at(500,1650,1,-.04,()=>{box(-86,-46,172,80,'#fbf3df',5);path('M-34,16V-10L0,-32L34,-10V16Z','#f2a65a',4,'#c8553d');el(58,-24,10,10,'#f5c945',0);line([[-70,18],[70,18]],4,'#5aa06a')});
 }));tint('#8a7fc0','multiply',.3);glow(540,500,900,'rgba(255,170,80,.4)',.5)},
function(t,d){const f=raio(t,[.5,2.6,4.7]),sh=seg(t,.8,2)*7;at(540+S(t*41)*sh,960+C(t*37)*sh,1.05,0,()=>at(-540,-960,1,0,()=>{
 c.fillStyle=grad(0,1500,'#0d1230','#293360','#46527c');c.fillRect(-200,-200,1500,2400);nuvens(t*16,'#171d40',60,12);
 path('M-60,2000V1420Q500,1330 1140,1440V2000Z','#2b2d42',6);casa(-90,1130,240,300,3,0);casa(960,1150,240,300,1,1);
 path('M210,930L240,820H850L880,930Z','#33283a',7);for(let i=0;i<7;i++)line([[250+i*98,824],[230+i*105,930]],15,'#86604a');line([[232,874],[862,874]],13,'#86604a');
 glow(545,900,430,'rgba(255,180,90,.7)',.7*seg(t,1.4,2.6));
 box(240,926,610,520,'#8a685a',7,2);c.fillStyle='rgba(30,20,50,.3)';c.fillRect(690,930,156,512);
 for(let i=0;i<9;i++){c.strokeStyle='rgba(40,25,35,.4)';c.lineWidth=4;c.strokeRect(262+rnd(i)*500,960+rnd(i+8)*420,46,18)}
 box(640,1130,140,316,'#4e6f78',7);el(756,1300,8,8,'#e0b650',3);
 box(300,1050,280,220,'#ffcf78',9);c.save();c.beginPath();c.rect(305,1055,270,210);c.clip();
 at(392,1340,.82,0,()=>figura(TEO,{t,semPernas:1,lx:.2,ly:-1,ab:1.1,br:-.9,fala:.6*seg(t,1.3,1.6)}));at(500,1370,.74,0,()=>figura(LIA,{t,semPernas:1,m1:[-90,-90],lx:-.4,ly:-.8,ab:1.1,br:-1,bo:-.8}));c.restore();line([[440,1050],[440,1270]],8,'#6f452f');glow(440,1160,380,'rgba(255,176,80,.5)',.7);
 for(let i=0;i<6;i++){const vo=i>=2?cl((t-1.25-(5-i)*.42)/1.7,0,3):0,tr=vo==0?seg(t,.4,1.6)*Math.abs(S(t*19+i))*.09*(i>=2?1:.3):0,x=292+i*101,u=vo*vo;
  at(x+u*900,866-u*760-S(vo*3)*70,1,-tr+vo*(4+i*.6),()=>{path('M-54,62L-40,-56H52L60,62Z',i%2?'#9a7a68':'#8b8480',6);for(let q=-1;q<3;q++)line([[q*26-16,-50],[q*27-22,56]],3.5,'rgba(30,20,30,.55)')})}
 for(let i=0;i<14;i++){const u=((t*(.7+rnd(i)*.5)+rnd(i+3))%1);at(-100+u*1400,500+rnd(i+9)*900-u*260,1,t*9+i,()=>path('M-14,0Q0,-13 14,0Q0,11-14,0Z','#6d7a4b',3))}
 }));tint('#6b74b8','multiply',.33);chuva(t,280,.85,1.35,.5);if(f)tint('#e6edff','screen',f*.75)},
function(t,d,k){at(540,900,1.03+t*.013,0,()=>at(-540,-900,1,0,()=>{c.fillStyle='#8f6044';c.fillRect(-200,-200,1500,2400);for(let i=0;i<9;i++){c.fillStyle=i%2?'#96664a':'#875a40';c.fillRect(-200,i*235-100,1500,230);line([[-200,i*235-100],[1300,i*235-100]],5,'rgba(50,24,24,.6)');for(let j=0;j<3;j++)path(`M${rnd(i*3+j)*900},${i*235+20+j*40}q90,-14 200,4`,null,3,'rgba(60,30,28,.3)')}
 at(300,560,1,-.09,()=>{box(-190,-240,390,480,'#f4ead3',6);c.fillStyle=INK;c.font='900 48px Inter';c.textAlign='center';c.fillText('ALUGUEL',5,-160);for(let i=0;i<4;i++)line([[-140,-100+i*46],[150-i*30,-100+i*46]],7,'#b9ab94');c.fillStyle='#b8362f';c.font='900 76px Inter';c.fillText('480,00',5,160);c.font='800 34px Inter';c.fillText('ATRASADO',5,212)});
 at(775,540,1,.07,()=>{box(-190,-200,380,430,'#fbf5e4',6);for(let i=0;i<8;i++)line([[-170,-140+i*46],[170,-140+i*46]],3,'#a9c4d8');c.fillStyle='#34507a';c.font='italic 700 54px Inter';c.textAlign='center';['212,50','212,50','212,50'].forEach((s,i)=>{if(t>.9+i*1.05)c.fillText(s,0,-92+i*92)});if(t>k[1][0]){c.fillStyle='#b8362f';c.font='italic 800 46px Inter';c.fillText('faltam 267,50',0,190)}});
 const ph=cl((t-.4)/1.05,0,3),ida=ph>=3?1:(Math.floor(ph)%2?1-ez(ph%1):ez(ph%1));
 for(let i=0;i<3;i++)at(540+(i-1)*150,930+i%2*26,1,(i-1)*.12,()=>{box(-110,-52,220,104,['#8fb08a','#9fb4c6','#c9a07c'][i],5);el(0,0,31,31,'rgba(255,255,255,.4)',3);c.fillStyle=INK;c.font='800 34px Inter';c.textAlign='center';c.fillText(['50','100','50'][i],0,12)});
 const N=9;for(let i=0;i<N;i++){const u=ez(cl(ida*1.7-i/N*.7)),x=mix(190,700,u)+(i%3)*76,y=1100+Math.floor(i/3)*82+S(u*Math.PI)*-26;el(x+5,y+9,34,33,'rgba(30,15,20,.4)',0);el(x,y,34,33,i%2?'#d3a53c':'#b9bec2',5);el(x,y,23,22,null,3,'rgba(60,40,30,.5)')}
 const hx=mix(300,790,ida);for(const [x,y,s]of[[hx,1280,1],[mix(850,930,ida),1370,-1]])at(x,y,[s,1],-.16,()=>{tubo([[-20,560],[-4,120]],150,'#a34a55','#7b3443');for(const [a,b]of[[-56,-70],[-20,-104],[20,-104],[56,-74]])tubo([[a*.8,20],[a,b+S(t*8+a)*5]],30,ROSA.skin);tubo([[62,60],[104,0]],32,ROSA.skin);el(0,56,74,76,ROSA.skin,5);path('M-50,20L-46,60M-18,8V50M16,8V50M48,20L44,60',null,3,ROSA.skinS);c.save();c.globalAlpha=.8;el(44,72,20,46,ROSA.skinS,0);c.restore()})
 }));c.save();c.globalCompositeOperation='screen';c.globalAlpha=.3;c.fillStyle='#ffe2a8';for(const x of[80,520])c.fill(new Path2D(`M${x},-20H${x+280}L${x+760},1950H${x+440}Z`));c.restore();tint('#7f8fc0','multiply',.16)},
function(t,d,k){const v=seg(t,k[1][1]-.4,k[1][1]+.4);at(540,900,1.02+t*.018,0,()=>at(-540,-900,1,0,()=>{c.fillStyle='#38303f';c.fillRect(-200,-200,1500,2400);
 c.fillStyle=grad(0,1900,'#ffd99a','#f0a765');c.fillRect(-200,-200,330,2400);
 at(45,800,.9,0,()=>figura(ROSA,{t,semPernas:1,m1:[-40,-150],m2:[20,-265],d2:-1,ab:.02,br:-1,bo:-.7,hr:.13,hy:20}));tint('#f3b272','multiply',.25);
 at(620,1660,2.9,0,()=>figura(TEO,{t,semPernas:1,lx:mix(-.75,.05,v),ly:mix(.25,-.12,v),ab:pisca(t,1.6)*mix(.86,1,v),br:mix(-1,.95,v),bo:mix(-.8,-.15,v),hr:mix(-.07,0,v),hy:mix(8,0,v),m1:[-40,40],m2:[40,40]}));
 c.save();c.globalCompositeOperation='multiply';const g=c.createLinearGradient(330,0,1100,0);g.addColorStop(0,'rgba(255,255,255,0)');g.addColorStop(1,'#5a4f86');c.fillStyle=g;c.fillRect(160,-200,1200,2400);c.restore();
 box(120,-60,110,2100,'#6f4a3a',8);line([[146,-60],[146,2000]],5,'#93664d');line([[200,-60],[200,2000]],7,'#4d3230');
 glow(230,760,620,'rgba(255,190,110,.55)',.6)}))},
function(t,d,k){const z=seg(t,k[1][0]-.9,k[1][0]+.5);at(540,900,mix(1.03,1.38,z),0,()=>at(-mix(540,590,z),-mix(900,1330,z),1,0,()=>{c.fillStyle=grad(0,1200,'#8fb3c9','#cfdcd6','#f4e3c0');c.fillRect(-200,-200,1500,2400);nuvens(t,'#eef3ee',60,8);
 at(-60,160,.62,0,()=>{morro(t,0)});tint('#d8e4ea','screen',.22);
 casa(-60,900,330,430,1,0);casa(820,860,340,480,5,0);path('M-100,1330Q500,1290 1200,1340V2100H-100Z','#8a6b50',7);
 for(const [x,y,r]of[[220,1700,190],[860,1640,170],[600,1440,120]]){el(x,y,r,r*.2,'#a9c3cc',4,'#5e4a3c');line([[x-r*.5,y-5],[x+r*.1,y-8]],5,'#e8f3f3')}
 at(120,1450,1,.2,()=>path('M-90,40L-76,-40H84L96,40Z','#8b8480',6));at(960,1470,1,-.4,()=>path('M-80,40L-66,-40H74L86,40Z','#9a7a68',6));line([[330,1520],[520,1486]],18,INK);line([[330,1520],[520,1486]],9,'#a9764f');
 el(740,1520,240,44,'#6d523d',4,'#4c382c');at(740,1448,1.12,.16,()=>bici({q:1,a:.4}));path('M560,1534Q640,1500 730,1524Q820,1500 930,1540Q900,1578 740,1576Q590,1574 560,1534Z','#7a5d46',0);
 glow(790,1300,110,'#fff6d0',.6*Math.abs(S(t*2.4))*z);
 const w=seg(t,.2,3.4),X=mix(-160,330,w),q=t*8.5,an=w<1?1:0;el(X,1650,120,20,'rgba(40,20,25,.35)',0);
 at(X,1384-Math.abs(S(q))*8*an,1.1,0,()=>figura(TEO,{t,p1:[S(q)*62*an-22,236-Math.max(0,C(q))*36*an],p2:[-S(q)*62*an+22,236-Math.max(0,-C(q))*36*an],j1:-1,j2:-1,dirPe:1,m1:[-50-S(q)*46*an,-10],m2:[56+S(q)*46*an,-10],lx:.85,ly:mix(.1,.65,seg(t,3.2,3.8)),ab:pisca(t,.2)*mix(.85,1.12,z),br:mix(-.6,.1,z),bo:mix(-.6,.35,z)}))}));tint('#ffe6b8','multiply',.35)},
function(t,d,k){const c1=k[1][0]-.12,c2=k[2][0]-.12;
 const fundo=()=>{c.fillStyle='#4c4350';c.fillRect(-300,-200,1700,2400);for(let i=0;i<11;i++){c.fillStyle=i%2?'#544a56':'#473e4b';c.fillRect(i*110-60,-200,106,1700)}for(let i=0;i<5;i++){line([[190+i*170,360],[190+i*170,420]],5,INK);at(190+i*170,470,1,S(i)*.1,()=>{line([[0,-50],[0,60]],20,INK);line([[0,-50],[0,60]],10,['#9aa0a6','#c9574a','#9aa0a6','#d9b45a','#4a9188'][i])})}c.fillStyle='#6b4c3f';c.fillRect(-300,1500,1700,700);line([[-300,1500],[1400,1500]],8,INK);glow(860,560,900,'rgba(255,190,100,.6)',.6)};
 if(t<c1){at(540,900,1.04+t*.03,0,()=>at(-540,-900,1,0,()=>{fundo();el(620,1590,380,40,'rgba(20,10,20,.4)',0);at(720,1400,[1.25,-1.25],0,()=>bici({q:1,a:t*.6}));
  at(300,1440,1.25,0,()=>figura(TEO,{t,p1:[-60,120],p2:[80,120],j1:-1,j2:-1,lean:.12,m1:[120,-60],m2:[186+S(t*6)*10,-96+C(t*6)*14],lx:.8,ly:.35,ab:pisca(t,1),br:-.7,bo:-.7,hr:S(t*2)*.05}))}))}
 else if(t<c2){const u=t-c1,n=Math.floor(u/.42),e=(u%.42)/.42,ang=[-.5,.35,-.2,.6,-.45,.2,.5][n%7],tr=e>.62?S(e*60)*8:0;
  at(540+tr,900,1.15+(n%2)*.13,(n%2-.5)*.05,()=>at(-540,-900,1,0,()=>{fundo();roda(560,900,400,ang+ez(e*1.5)*.5,1);
   path(`M560,900Q${760+e*60},${1000+e*160} ${700+n*14},${1360+e*120}`,null,20);path(`M560,900Q${760+e*60},${1000+e*160} ${700+n*14},${1360+e*120}`,null,9,'#8d9298');
   at(700,1040,1,-.7+ez(e*1.4)*.75,()=>{line([[-150,0],[260,0]],50,INK);line([[-150,0],[260,0]],34,'#b9bec2');path('M-150,-44Q-226,-50-222,-12L-176,-14V14L-222,12Q-226,50-150,44Z','#b9bec2',8);tubo([[560,320],[290,60]],140,TEO.top,TEO.topS);el(250,10,86,74,TEO.skin,7);for(let i=0;i<4;i++)tubo([[190+i*36,-44],[186+i*36,34]],30,TEO.skin)});
   if(e>.62)for(let i=0;i<7;i++){const q=i*TAU/7,r=60+(e-.62)*300;line([[560+C(q)*r,900+S(q)*r],[560+C(q)*(r+50),900+S(q)*(r+50)]],11,'#ffd873')}}))}
 else{const u=t-c2,v=seg(u,.7,1.3);at(540,900,1.05+u*.03,0,()=>at(-540,-900,1,0,()=>{fundo();at(540,1600,2.65,0,()=>figura(TEO,{t,lx:mix(.5,0,v),ly:mix(.8,.25,v),ab:pisca(u,1.9)*.92,br:mix(-.9,1,v),bo:-.1,sujo:1,suor:.1+(u*.5)%1*.8,m1:[-28,-52],m2:[mix(100,34,v),-72],d2:-1,d1:1,faixa:u>.8?1:0}));
   if(u<.8)path(`M${mix(805,640,v)-26},1400l46,-22`,null,9,'#c5392f')}))}
 tint('#ffcf94','multiply',.28)},
function(t,d,k){const g0=k[1][0],g=Math.max(0,t-g0),a=g*g*2.2/(1+g*.24)+Math.min(0,S(t*5)*.03*(t<g0));const v=seg(t,g0+.8,g0+1.6);
 at(540,900,mix(1.12,1,v),0,()=>at(-540,-900,1,0,()=>{c.fillStyle=grad(0,1500,'#6d5a93','#e67e62','#ffc56b');c.fillRect(-200,-200,1500,2400);el(760,860,210,210,'#fff0b5',0);glow(760,860,900,'#ffb54d',.9);
 path('M-100,1180Q300,1120 560,1170T1200,1130V2100H-100Z','#7b4a5b',0);
 const h=seg(t,g0+.35,g0+1);
 at(520,1590+(1-h)*40,2.15,0,()=>figura(TEO,{t,semPernas:1,m1:[-116,60],m2:[122,50],lx:.05,ly:mix(.75,-.05,v),ab:pisca(t,.5)*mix(1,1.12,h)*(v>.9?.9:1),br:mix(.4,-.25,h),bo:mix(-.1,1.1,h),fala:h*.75,sujo:1}));
 const y=1420;c.save();c.shadowColor='rgba(40,10,30,.4)';c.shadowBlur=30;roda(540,y,370,a,0,'#ffe2b0');c.restore();
 if(g>1){c.save();c.globalAlpha=cl(g-1)*.5;for(let i=0;i<4;i++){c.beginPath();c.arc(540,y,110+i*62,a*.3+i*1.7,a*.3+i*1.7+1.8);c.lineWidth=9;c.strokeStyle='#fff0c8';c.stroke()}c.restore()}
 line([[540,y],[540,2050]],44,INK);line([[540,y],[540,2050]],28,'#c9574a');el(540,y,34,34,'#9aa0a6',7);
 for(let i=0;i<22;i++){const u=(t*.16+rnd(i))%1;c.globalAlpha=S(u*Math.PI)*.8*h;el(rnd(i+20)*1080+S(t+i)*24,1500-u*1300,5+rnd(i)*5,5+rnd(i)*5,'#ffe7a6',0)}c.globalAlpha=1}));tint('#ffb27a','multiply',.22)},
function(t,d){at(540,900,1.14-t*.02,0,()=>at(-540,-900,1,0,()=>{c.fillStyle=grad(0,1250,'#4c4a86','#c96a74','#ffb566','#ffe0a0');c.fillRect(-200,-200,1500,2400);nuvens(t,'#f0937a',120,8);el(330,1060,120,120,'#fff3c4',0);glow(330,1060,800,'#ffb54d',.85);
 c.fillStyle=grad(1120,1500,'#e98f63','#5f5786');c.fillRect(-200,1120,1500,900);for(let i=0;i<16;i++){const y=1135+i*22;line([[330-(14+i*6)-S(t*2+i)*14,y],[330+(14+i*6)+S(t*2.3+i)*14,y]],6,'rgba(255,236,176,.8)')}
 at(560,590,.62,0,()=>farol(t,1));path('M640,2000L830,960Q910,930 1000,960L1300,1300V2000Z','#4a3a5c',0);
 for(let i=0;i<7;i++)casa(780+(i%3)*118-Math.floor(i/3)*30,1010+Math.floor(i/3)*120,104,92,i,i%3!=1);
 const Y=x=>1660-x*.13;path(`M-200,${Y(-200)}L1300,${Y(1300)}V2200H-200Z`,'#3b2b40',7);for(let i=0;i<20;i++){const x=i*70-60;path(`M${x},${Y(x)+4}q6,-32 12,-2q8,-26 14,0`,'#3b2b40',4)}
 const X=mix(-60,600,cl(t/(d+.6))),pd=t*5.2;
 at(X,Y(X)-90,1.02,-.13,()=>{const M=[-12,6],P=s=>[M[0]+C(pd+s)*34,M[1]+S(pd+s)*34],hx=-52,hy=-182;
  const pe=s=>{const q=P(s);return[(q[0]-hx)/.82,(q[1]-hy-14)/.82]};
  at(hx,hy,.82,0,()=>{const j=ik([-10,-4],pe(Math.PI),122,122,-1);tubo(j,40,TEO.legS);tubo([[mix(j[2][0],j[1][0],.45),mix(j[2][1],j[1][1],.45)],j[2]],42,'#3a6b47')});
  bici({a:t*7,ped:pd});
  at(hx,hy,.82,0,()=>{const e=pe(0);figura(TEO,{t,lean:.26,p1:e,p2:e,j1:-1,j2:-1,dirPe:1,m1:[196,14],m2:[204,12],d1:-1,d2:-1,b1tras:1,lx:.9,ly:-.2,ab:pisca(t,.8),br:.3,bo:1,sujo:.6})})});
 }));tint('#ff9d7a','multiply',.25)},
function(t,d){c.fillStyle=grad(0,H,'#1b2145','#4c4a86','#c96a74');c.fillRect(0,0,W,H);for(let i=0;i<60;i++){c.globalAlpha=.4+.5*S(t*2+i);el(rnd(i)*W,rnd(i+99)*1000,2.6,2.6,'#fff',0)}c.globalAlpha=1;
 c.save();c.globalAlpha=.9;at(540,1370,1.7,0,()=>bici({a:t*2.4,ped:t*1.6}));c.restore();titulo('DEPOIS DA','TEMPESTADE','Episódio 2: A primeira entrega',seg(t,.1,.7),520)}];
function titulo(a,b,s,al,y){c.save();c.globalAlpha=al;c.textAlign='center';c.lineJoin='round';const w=(x,f,yy,col)=>{c.font=f;c.lineWidth=22;c.strokeStyle='#171329';c.strokeText(x,540,yy);c.fillStyle=col;c.fillText(x,540,yy)};
 w(a,'800 76px "Inter Display",Inter',y,'#f3ead9');w(b,'900 142px "Inter Display",Inter',y+140,'#f0b03c');w(s,'700 46px Inter',y+230,'#f3ead9');c.restore()}
function legenda(txt,a){c.save();c.globalAlpha=a;c.font='800 54px Inter';c.textAlign='center';c.lineJoin='round';const ls=[];let l='';for(const p of txt.split(' ')){if(c.measureText(l+p).width>860){ls.push(l.trim());l=''}l+=p+' '}ls.push(l.trim());
 ls.forEach((x,i)=>{const y=1560+(i-(ls.length-1)/2)*68;c.lineWidth=17;c.strokeStyle='#171329';c.strokeText(x,540,y);c.fillStyle='#fffaf0';c.fillText(x,540,y)});c.restore()}
function quadro(T,TL){let i=TL.findIndex(s=>T<s.start+s.dur);if(i<0)i=TL.length-1;const s=TL[i],t=T-s.start;c.setTransform(1,0,0,1,0,0);c.globalAlpha=1;c.globalCompositeOperation='source-over';c.clearRect(0,0,W,H);
 CENAS[i](t,s.dur,s.caps);
 const g=c.createRadialGradient(540,880,600,540,960,1250);g.addColorStop(0,'transparent');g.addColorStop(1,'rgba(18,10,34,.6)');c.fillStyle=g;c.fillRect(0,0,W,H);
 for(const [a,b,x]of s.caps)if(t>=a-.08&&t<b+.18)legenda(x,cl((t-a+.08)/.12));
 const f=Math.max(1-t/.22,1-(s.dur-t)/.22);if(f>0){c.fillStyle=`rgba(12,8,22,${cl(f)})`;c.fillRect(0,0,W,H)}}
