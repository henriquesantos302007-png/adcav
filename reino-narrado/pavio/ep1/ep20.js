['flautista','rato','pavio','mentir','vermelha','ratos','trezentos','data','trinta','voltaram','registro','rua','música','onde','maldição','múmia','cento'].forEach(w=>HOT.add(w));
const tag=(s,y,sz,k,bg,fg)=>{const p=bk(k);if(p>0)G(()=>{X.translate(540,y);X.scale(p,p);X.font=`900 ${sz}px M`;const w=X.measureText(s).width+90;rr(-w/2,-sz*.85,w,sz*1.7,26,bg);txt(s,0,5,sz,fg)})};
const btn=(s,x,y,w,c,k,r,sz=88)=>{const p=bk(k);if(p>0)G(()=>{X.translate(x,y);X.rotate(r);X.scale(p,p);rr(-w/2-12,-100,w+24,200,44,'#07090d');rr(-w/2,-88,w,176,36,c);txt(s,0,7,sz,'#fff')})};
window.PRONTO=Promise.resolve();
const lw=(k,j)=>LINES[k].words[j].s,cR='#c22a34',cO='#d8931a',cZ='#1f6fd0',cN='rgba(8,10,24,.9)';
const tg=(s,y,sz,t,a,b,bg,fg)=>{if(t>=a-.03&&t<b)tag(s,y,sz,P(t,a-.03,a+.2),bg,fg)};
const c0=lw(6,0)-.08,c1=lw(7,0)-.08;
const esc=(s,x,y,sz,c)=>{X.font=`900 ${sz}px M`;X.textAlign='center';X.textBaseline='alphabetic';X.fillStyle=c;X.fillText(s,x,y)};
const pop=(s,y,sz,c,t,a)=>{const g=P(t,a-.05,a+.16);if(g>0)G(()=>{const z=1.35-.35*eo(g);X.globalAlpha=Math.min(1,g*2);X.translate(540,y);X.scale(z,z);esc(s,0,0,sz,c)})};
draw=t=>{X.setTransform(1,0,0,1,0,0);X.globalAlpha=1;X.clearRect(0,0,W,H);
 if(t>=c0&&t<c1){X.fillStyle='#120b0a';X.fillRect(0,0,W,H);const pg=X.createRadialGradient(540,860,80,540,900,1050);pg.addColorStop(0,'#ecd6a4');pg.addColorStop(.6,'#c9a466');pg.addColorStop(1,'#5a3a1c');rr(70,190,940,1460,18,pg);
  G(()=>{X.strokeStyle='rgba(110,60,20,.55)';X.lineWidth=6;X.strokeRect(120,240,840,1360);X.lineWidth=2;X.strokeRect(138,258,804,1324);X.globalAlpha=.10;for(let i=0;i<16;i++){X.fillStyle='#3b2210';X.fillRect(190,330+i*76,700-((i*97)%180),8)}});
  esc('HAMELIN',540,430,118,'#3b2210');rr(330,470,420,7,3,'#7d1414');
  pop('26',815,420,'#7d1414',t,lw(6,6));pop('DE JUNHO',955,120,'#3b2210',t,lw(6,9));pop('1284',1165,250,'#7d1414',t,lw(6,12))}
 G(()=>{const g=X.createRadialGradient(540,860,620,540,960,1250);g.addColorStop(0,'rgba(0,0,0,0)');g.addColorStop(1,'rgba(0,0,0,.5)');X.fillStyle=g;X.fillRect(0,0,W,H)});
 X.fillStyle=lg(0,1180,0,1500,'rgba(0,0,0,0)','rgba(0,0,0,.40)');X.fillRect(0,1180,W,740);
 tg('MENTIRA',215,104,t,lw(2,0),lw(2,3)-.08,cR,'#fff');tg('VERDADE',215,104,t,lw(2,3),lw(2,7)-.08,cO,'#fff');tg('NINGUÉM SABE',215,92,t,lw(2,7),lw(3,0)-.08,cZ,'#fff');
 tg('DIZEM QUE...',215,92,t,lw(3,3),lw(4,0)-.08,cN,'#ffd98a');tg('MENTIRA',215,104,t,lw(5,0),lw(6,0)-.08,cR,'#fff');
 tg('130 CRIANÇAS',215,100,t,lw(7,3),lw(8,0)-.08,cN,'#ffd98a');tg('ESTÁ REGISTRADO',215,84,t,lw(8,3),lw(9,0)-.08,cO,'#fff');
 tg('NINGUÉM SABE',215,92,t,lw(11,0),lw(12,0)-.08,cZ,'#fff');
 if(t>=lw(12,0)-.08){btn('MENTIRA',285,240,470,cR,P(t,lw(12,6)-.05,lw(12,6)+.18),-.04,84);btn('VERDADE',795,240,470,cO,P(t,lw(12,8)-.05,lw(12,8)+.18),.04,84)}
 captions(t)};
