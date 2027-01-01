import * as B from './base.js'; import * as Ge from './gente.js'; import * as L from './lugares.js'; import {CENAS,CAPAS} from '../cenas.js';
const svg=document.getElementById('p'),T=await (await fetch('/tempo.json')).json(),limpo=s=>s.toLowerCase().normalize('NFD').replace(/[^a-z0-9]/g,'');
let sobre=[]; const F='font-family="Cinzel" font-weight="700"';
const txt=(s,x,y,tam,{cor='#fff3d6',op=1,anc='middle',esp=2}={})=>`<text x="${x}" y="${y}" text-anchor="${anc}" ${F} font-size="${tam}" letter-spacing="${esp}" fill="${cor}" opacity="${op}" stroke="#0a0710" stroke-opacity=".75" stroke-width="${tam*.09}" paint-order="stroke" stroke-linejoin="round">${s}</text>`;
// por cima do 3D: clarão, nome do personagem, texto
export const UI={flash:(a,cor='#fff')=>{if(a>0)sobre.push(`<rect width="1920" height="1080" fill="${cor}" opacity="${Math.min(1,a)}"/>`);},svg:s=>sobre.push(s),txt:(...a)=>sobre.push(txt(...a)),
  nome:(s,q,lado='e',dur=3.2)=>{if(q<=0||q>dur)return;const a=B.suave(q/.35)*B.suave((dur-q)/.4),x=lado==='e'?110:1810;sobre.push(`<g opacity="${a}" transform="translate(${(1-a)*(lado==='e'?-30:30)} 0)"><rect x="${lado==='e'?110:1610}" y="968" width="200" height="4" fill="#e9b93a"/>${txt(s,x,945,52,{anc:lado==='e'?'start':'end'})}</g>`);}};
const grava=()=>{svg.innerHTML=sobre.join('');sobre=[];};
window.quadro=t=>{const n=Math.max(0,T.planos.findLastIndex(p=>p.ini<=t)),p=T.planos[n],b=T.blocos.findLast(b=>b.de<=n),d=p.fim-p.ini,q=t-p.ini,tb=t-T.planos[b.de].ini;B.limpa();
  const desde=w=>{const x=p.palavras.find(a=>limpo(a[0])===limpo(w));if(!x)throw Error(p.id+': palavra não está na fala: '+w);return t-x[1];};
  if(!CENAS[p.id])throw Error('falta a cena '+p.id);CENAS[p.id]({t:q,T:t,d,k:q/d,desde,UI});B.desenha();
  if(b.titulo&&b.titulo!=='PAUSA'){const e=B.suave(tb/.35)*B.suave((2.7-tb)/.5);if(e>0){sobre.push(`<rect width="1920" height="1080" fill="#07050d" opacity="${.42*e}"/><g opacity="${e}" transform="translate(960 560) scale(${1+.05*tb})"><rect x="-230" y="62" width="460" height="4" fill="#e9b93a"/>${txt(b.titulo,0,20,b.titulo.length>8?130:190,{esp:8})}</g>`);}
    const s=B.suave((tb-2.7)/.5);if(s>0)sobre.push(`<g opacity="${s*.95}"><rect x="1596" y="54" width="262" height="86" rx="16" fill="#120d18" opacity=".62"/>${txt(b.titulo,1830,106,46,{anc:'end',esp:3})}<rect x="1700" y="122" width="130" height="3" fill="#e9b93a"/></g>`);}
  const fim=T.planos[n+1]&&T.blocos.some(x=>x.de===n+1)?B.suave(1-(p.fim-t)/.3):0,ini=n&&b.de===n?1-B.suave(q/.35):t<.5?1-t/.5:t>T.duracao-1?B.suave(t-T.duracao+1):0;const e=Math.max(fim,ini);if(e>0)sobre.push(`<rect width="1920" height="1080" fill="#05030a" opacity="${e}"/>`);grava();};
window.teste=s=>{B.limpa();new Function('B','G','L','UI','CAPAS',`with(B){with(G){with(L){${s}}}}`)({...B},{...Ge},{...L},UI,CAPAS);B.desenha();grava();};
await document.fonts.load('20px Cinzel');window.PRONTO=true;
