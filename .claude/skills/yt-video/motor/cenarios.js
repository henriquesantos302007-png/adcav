// Mais lugares para o 2D. Chão em y 1560, igual aos de desenho.js. t em segundos faz o lugar se mexer.
const nuvem = (x,y,s=1) => g(`translate(${x} ${y}) scale(${s})`, `<path d="M-120 30Q-150 -30 -80 -34Q-60 -96 10 -74Q70 -100 90 -36Q150 -30 120 30Z" fill="#fff" opacity=".85"/>`);
const passa = (t,vel,larguraTotal,x0=0) => ((x0+t*vel)%larguraTotal+larguraTotal)%larguraTotal;
Object.assign(fundo, {
  rua: (t,noite=false) => {
    const casa = (x,w,h,cor,i) => { const y=1420-h; let j='';
      for (let k=0;k<Math.floor(h/190)-(h>300?1:0);k++) for (const q of [.28,.72]) j+=ret(x+w*q-38,y+70+k*170,76,92,noite?((i+k+(q>.5))%3?'#FFD86B':'#3b3260'):'#BFE6F2',8,9);
      return ret(x,y,w,h+10,cor,6,11)+forma(`M${x-16} ${y+6}H${x+w+16}V${y-34}H${x-16}Z`,noite?'#5a3350':'#B4523A',10)+j; };
    const C = noite ? ['#6b4f86','#4f5b8f','#7a4f6d','#56708f'] : ['#F2B05E','#EE8E7A','#8CC9B0','#F4D58A'];
    return grad('f'+_n++,noite?'#231a3d':'#7CC8EA',noite?'#55407a':'#DDF3F2')+(noite?'<circle cx="860" cy="660" r="62" fill="#FFF1C4"/>':nuvem(passa(t,14,1400,200)-150,640,1.1)+nuvem(passa(t,9,1400,900)-150,780,.8))+
      casa(-50,300,560,C[0],0)+casa(262,270,390,C[1],1)+casa(544,290,620,C[2],2)+casa(846,300,440,C[3],3)+
      ret(352,1290,92,140,noite?'#3d2640':'#7A4526',8,10)+ret(908,1280,96,150,noite?'#3d2640':'#7A4526',8,10)+
      forma('M-60 1420H1140V1570H-60Z',noite?'#7d7394':'#CFC7B8',10)+[90,270,450,630,810,990].map(x=>risco(`M${x} 1424L${x-30} 1566`,5,noite?'#655b80':'#b0a795')).join('')+
      forma('M-60 1566H1140V1990H-60Z',noite?'#3c3654':'#6E6A78',10)+[0,1,2,3].map(i=>ret(i*320-40,1830,190,26,noite?'#b9a566':'#FFD95A',8,0)).join('')+
      risco('M1010 1560V1010Q1010 950 940 950',20,'#3a3546')+bola(926,962,30,noite?'#FFE9A0':'#E8E4DA',9,20)+(noite?'<path d="M900 980L760 1560H1080L952 980Z" fill="#FFE9A0" opacity=".16"/>':'');
  },
  escola: t => grad('f'+_n++,'#F5DDA6','#FBEFCF')+forma('M-60 1230H1140V1560H-60Z','#8CC3A6',0)+risco('M-60 1230H1140',10)+
    ret(130,700,820,440,'#A7693C',16)+ret(162,732,756,376,'#2F6B55',8,8)+risco('M220 850H520M220 930H430M600 1020L680 850L760 1020M630 960H730',9,'#EAF4EC')+ret(660,1124,90,18,'#fff',6,7)+
    bola(1010,640,54,'#fff',11)+risco(`M1010 640V604M1010 640L${1010+30*Math.sin(t*.5)} ${640-30*Math.cos(t*.5)}`,8)+
    forma('M-60 1560H1140V1990H-60Z','#D9A06B')+risco('M-60 1690H1140M-60 1830H1140',6,'#B97F4E')+
    [60,900].map(x=>risco(`M${x-50} 1420V1610M${x+150} 1420V1610`,16,'#6E7787')+ret(x-80,1380,260,50,'#E9B25C',12,11)).join('')+ret(70,1346,110,34,'#D9402B',6,8)+ret(84,1316,90,30,'#4FB3C6',6,8),
  mercado: t => { const prat = y => { let s=''; const cs=['#D9402B','#FFC229','#4FB3C6','#7BD65B','#F28C38','#C15A9B'];
      for (let i=0;i<13;i++) { const x=i*88-30, k=(i*7+y/10|0)%6, h=[110,84,124,96][(i+(y/215|0))%4]; s+= i%4===3 ? bola(x+36,y-h/2,36,cs[k],8,h/2) : ret(x,y-h,70,h,cs[k],10,8)+ret(x+10,y-h*.66,50,h*.3,'#FFF6E2',4,0); }
      return s+ret(-60,y,1200,26,'#E7E2D6',4,9)+[120,420,720,1000].map(x=>ret(x,y+2,74,32,'#FFF',4,6)+risco(`M${x+14} ${y+18}H${x+58}`,6,'#D9402B')).join(''); };
    return grad('f'+_n++,'#DCEBEA','#F7F5EA')+[200,660].map(x=>ret(x,566,260,26,'#FFFDE8',10,7)).join('')+forma('M-60 690H1140V1560H-60Z','#9FB6BE',10)+[880,1095,1310,1525].map(prat).join('')+
      forma('M-60 1560H1140V1990H-60Z','#EDE7DA')+[0,1,2,3,4,5,6].map(i=>risco(`M${i*200-60} 1990L${540+(i*200-600)*.7} 1564`,5,'#CFC7B6')).join('')+risco('M-60 1660H1140M-60 1800H1140',5,'#CFC7B6'); },
  praia: t => grad('f'+_n++,'#58BDE8','#CFF1F4')+bola(870,690,84,'#FFD95A',0)+bola(870,690,108,'#FFD95A33',0)+nuvem(passa(t,12,1400,380)-150,760)+
    forma('M-60 1130H1140V1560H-60Z','#2F9CC0',10)+[0,1,2].map(i=>risco(`M-120 ${1210+i*80}${Array.from({length:10},(_,k)=>`q70 ${k%2?34:-34} 140 0`).join('')}`,8,'#8AD6E6').replace('<path',`<path transform="translate(${onda(t,.18+i*.05,46)} 0)"`)).join('')+
    `<g transform="translate(0 ${onda(t,.22,16)})">${forma('M-60 1470Q120 1420 300 1466T660 1462T1140 1450V1620H-60Z','#F4FBF7',0)}</g>`+forma('M-60 1520Q240 1480 540 1516T1140 1506V1990H-60Z','#F2D79B',10)+
    [[180,1650],[700,1690],[930,1630],[420,1810],[860,1850]].map(([x,y])=>risco(`M${x} ${y}q24 -12 48 0`,6,'#D9B774')).join('')+
    risco('M960 1620L900 1130',18,'#F4EBD8')+forma('M690 1180Q760 940 930 940Q1090 960 1110 1140Q1000 1080 900 1130Q800 1110 690 1180Z','#D9402B')+forma('M810 1122Q830 980 930 940Q990 1000 990 1096Q940 1090 900 1130Q850 1106 810 1122Z','#FFF1D6',9),
  onibus: t => { const s=passa(t,520,1080), fora=[0,1,2,3].map(i=>{const x=((i*360-s)%1440+1440)%1440-260; return ret(x,900-(i%2)*70,250,520,['#F2B05E','#8CC9B0','#EE8E7A','#F4D58A'][i],6,9)+ret(x+50,960,60,70,'#BFE6F2',6,7)+ret(x+140,960,60,70,'#BFE6F2',6,7);}).join('');
    const janela=(x,w)=>ret(x,720,w,420,'none',34,16);
    return grad('f'+_n++,'#8FD2EE','#E4F5F2')+fora+`<path fill-rule="evenodd" fill="#F0D9A8" d="M-60 -60H1140V1600H-60ZM40 754Q40 720 74 720H476Q510 720 510 754V1106Q510 1140 476 1140H74Q40 1140 40 1106ZM570 754Q570 720 604 720H1006Q1040 720 1040 754V1106Q1040 1140 1006 1140H604Q570 1140 570 1106Z"/>`+janela(40,470)+janela(570,470)+
      `<path d="M110 1100L250 760M640 1100L780 760" stroke="#fff" stroke-width="26" opacity=".3"/>`+ret(-60,590,1200,24,'#AEB4BE',10,9)+[150,390,690,930].map((x,i)=>g(`translate(${x} 612) rotate(${onda(t+i*.13,1.1,7)})`,risco('M0 0V60',10,'#6b6f7a')+bola(0,84,24,'none',10))).join('')+
      risco('M540 600V1560',20,'#FFC229')+[40,600].map(x=>ret(x,1210,420,250,'#3F7FB5',34)+ret(x-14,1420,448,110,'#356B99',26)).join('')+forma('M-60 1560H1140V1990H-60Z','#6E6A78')+[1650,1740,1830].map(y=>risco(`M-60 ${y}H1140`,5,'#5b5766')).join(''); },
  banheiro: t => grad('f'+_n++,'#BFE3EE','#E8F6F6')+[640,760,880,1000,1120,1240,1360,1480].map(y=>risco(`M-60 ${y}H1140`,4,'#ffffffcc')).join('')+Array.from({length:10},(_,i)=>risco(`M${i*120} 560V1560`,4,'#ffffffcc')).join('')+
    ret(120,690,300,330,'#F7FBFC',150)+`<path d="M190 900L330 740M230 940L370 790" stroke="#BFE3EE" stroke-width="18" stroke-linecap="round"/>`+ret(90,1200,360,70,'#fff',26)+forma('M130 1270H410Q400 1360 320 1370H220Q140 1360 130 1270Z','#fff')+forma('M225 1370H315V1560H225Z','#EDF3F4')+risco('M270 1196V1140Q270 1116 320 1120',18,'#9AA6B2')+
    ret(780,1110,230,200,'#fff',20)+bola(895,1106,22,'#FFC229',8,12)+forma('M740 1330H1040Q1040 1470 950 1490V1570H830V1490Q740 1470 740 1330Z','#fff')+ret(724,1296,332,44,'#F4F7F7',20)+ret(560,1180,90,74,'#fff',10,9)+risco('M560 1216H650M560 1254V1320H644V1254',7,'#B9C4CC')+
    forma('M-60 1560H1140V1990H-60Z','#8FB8C6')+[0,1,2,3,4,5,6,7].map(i=>[0,1,2].map(j=>(i+j)%2?ret(i*150-60,1564+j*142,150,142,'#F2F8F8',0,0):'').join('')).join('')+risco('M-60 1560H1140',10)+forma('M400 1690Q560 1650 720 1690Q740 1760 560 1772Q380 1760 400 1690Z','#F28CA0',10),
});
