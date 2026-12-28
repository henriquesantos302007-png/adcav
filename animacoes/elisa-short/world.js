// Reaproveita as cenas do documentario. 'real' fica preto: o pos.py poe la o video verdadeiro.
import{T,cam}from'kit';import{shots as S}from'/elisa/world.js';
const s=new T.Scene(),c=cam(30,[0,0,5],[0,0,0]);
export const shots={...S,real:()=>[s,c]};
