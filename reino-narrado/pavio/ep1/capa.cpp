// Pavio, a personagem fixa do Reino Narrado (desenho original)
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <algorithm>
#include <string>
using namespace std;typedef float F;
struct V{F x,y,z;V(F a=0,F b=0,F c=0):x(a),y(b),z(c){}};
inline V operator+(V a,V b){return{a.x+b.x,a.y+b.y,a.z+b.z};}inline V operator-(V a,V b){return{a.x-b.x,a.y-b.y,a.z-b.z};}inline V operator*(V a,F s){return{a.x*s,a.y*s,a.z*s};}inline V operator*(V a,V b){return{a.x*b.x,a.y*b.y,a.z*b.z};}
inline F dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;}inline F len(V a){return sqrtf(dot(a,a));}inline V nrm(V a){return a*(1/(len(a)+1e-9f));}inline V cross(V a,V b){return{a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x};}
inline F cl(F x,F a=0,F b=1){return x<a?a:x>b?b:x;}inline F mix(F a,F b,F k){return a+(b-a)*k;}inline V mix(V a,V b,F k){return a+(b-a)*k;}inline F ss(F a,F b,F x){x=cl((x-a)/(b-a));return x*x*(3-2*x);}
inline F l2(F a,F b){return sqrtf(a*a+b*b);}
inline F smin(F a,F b,F k){F h=cl(.5f+.5f*(b-a)/k);return mix(b,a,h)-k*h*(1-h);}
inline F ell(V p,V r){F k0=len({p.x/r.x,p.y/r.y,p.z/r.z}),k1=len({p.x/(r.x*r.x),p.y/(r.y*r.y),p.z/(r.z*r.z)});return k0<1e-4f?-min(r.x,min(r.y,r.z)):k0*(k0-1)/k1;}
inline F cap(V p,V a,V b,F r){V pa=p-a,ba=b-a;F h=cl(dot(pa,ba)/dot(ba,ba));return len(pa-ba*h)-r;}
inline F box(V p,V b,F r){V q{fabsf(p.x)-b.x+r,fabsf(p.y)-b.y+r,fabsf(p.z)-b.z+r};return len({max(q.x,0.f),max(q.y,0.f),max(q.z,0.f)})+min(max(q.x,max(q.y,q.z)),0.f)-r;}
inline F cyl(V p,F r,F h,F k=0){F a=l2(p.x,p.z)-r+k,b=fabsf(p.y)-h+k;return min(max(a,b),0.f)+l2(max(a,0.f),max(b,0.f))-k;}
inline F tor(V p,F R,F r){return l2(l2(p.x,p.z)-R,p.y)-r;}
inline V ry(V p,F a){F c=cosf(a),s=sinf(a);return{c*p.x-s*p.z,p.y,s*p.x+c*p.z};}inline V rx(V p,F a){F c=cosf(a),s=sinf(a);return{p.x,c*p.y-s*p.z,s*p.y+c*p.z};}inline V rz(V p,F a){F c=cosf(a),s=sinf(a);return{c*p.x-s*p.y,s*p.x+c*p.y,p.z};}
inline F hs(int x,int y,int z){unsigned n=x*374761393u+y*668265263u+z*2147483647u;n=(n^(n>>13))*1274126177u;return((n^(n>>16))&0xffff)/65535.f;}
F noi(V p){int x=floorf(p.x),y=floorf(p.y),z=floorf(p.z);F a=p.x-x,b=p.y-y,c=p.z-z;a=a*a*(3-2*a);b=b*b*(3-2*b);c=c*c*(3-2*c);
 return mix(mix(mix(hs(x,y,z),hs(x+1,y,z),a),mix(hs(x,y+1,z),hs(x+1,y+1,z),a),b),mix(mix(hs(x,y,z+1),hs(x+1,y,z+1),a),mix(hs(x,y+1,z+1),hs(x+1,y+1,z+1),a),b),c);}
F fbm(V p){return .55f*noi(p)+.28f*noi(p*2.1f)+.17f*noi(p*4.3f);}

inline F capt(V p,V a,V b,F r1,F r2){V pa=p-a,ba=b-a;F h=cl(dot(pa,ba)/dot(ba,ba));return len(pa-ba*h)-mix(r1,r2,h);}

enum{WAX=1,CLOAK,FACE,EYE,SCARF,HAND,BOOT,METAL,FLAME,STONE,WALL,BEAM,ROOF,WIN,GROUND,X_=60,RAT,RATP,REYE,PSK,PRED,PYEL,PDK,HAT,FEA,FLU,KID,KSK,KHA,KLE,PEY,GOLD,BLUE,GEY,LET};
int shot;F u,D,ts[40];bool fRat,fPip,fKid,fSar,fFlu,fLet;F ratS=1,ratV=0,ratZ0,ratZ1,ratX=1,kidZ,sarO;V pipP;F pipY,pipW;
F T_=0;int st=0;struct Pv{V p;F s=1,yaw=0,hy=0,hp=0,hr=0,lid=1,brow=0,wide=1;V hR{.40f,.62f,.16f},hL{-.40f,.62f,.16f};int c=0;V fc{1,.5f,.08f};F fl=1;}P[3];int nP=1;static thread_local bool pri=false;bool town=true;F keyZ=0,keyI=1,fogD=.055f;
V camP,camT;F fov,exp_;const V FC[3]={{1.f,.50f,.08f},{1.f,.05f,.02f},{.06f,.34f,1.f}};
struct H{F d;int m;};inline void U(H&h,F d,int m){if(d<h.d){h.d=d;h.m=m;}}
inline V loc(const Pv&a,V w){return ry(w-a.p,a.yaw)*(1/a.s);}inline V hed(const Pv&a,V q){V e=q-V(0,.98f,0);e=ry(e,a.hy);e=rx(e,a.hp);return rz(e,a.hr)+V(0,.98f,0);}
const V TIP{.17f,1.80f,-.05f};
V flameW(const Pv&a){V e=TIP+V(0,.13f,0)-V(0,.98f,0);e=rz(e,-a.hr);e=rx(e,-a.hp);e=ry(e,-a.hy);return a.p+ry(e+V(0,.98f,0),-a.yaw)*a.s;}
void pavio(int i,V w,H&hh){const Pv&a=P[i];F bd=len(w-a.p-V(0,.95f*a.s,0))-1.25f*a.s;if(bd>.2f){U(hh,bd,CLOAK+i*20);return;}V q=loc(a,w);H h{9,0};F an=atan2f(q.x,q.z),r=l2(q.x,q.z);
 F y=q.y;F R=mix(.44f,.21f,ss(.0f,.95f,y))+.022f*sinf(an*9+.6f*sinf(an*3))*ss(.75f,.1f,y);F hem=.10f+.045f*sinf(an*7)+.03f*sinf(an*13+1);F ck=max(max(r-R,y-.98f),hem-y);ck=smin(ck,ell(q-V(0,.80f,0),{.27f,.18f,.22f}),.08f);U(h,ck*.75f,CLOAK);
 for(int s=-1;s<2;s+=2)U(h,smin(ell(q-V(s*.15f,.07f,.10f),{.105f,.07f,.17f}),cyl(q-V(s*.15f,.14f,.02f),.075f,.10f,.02f),.04f),BOOT);
 for(int k=0;k<2;k++){F s=k?1:-1;V sh{s*.20f,.80f,.02f},ha=k?a.hR:a.hL;V e=(sh+ha)*.5f+V(s*.05f,-.06f,-.02f);U(h,smin(capt(q,sh,e,.085f,.095f),capt(q,e,ha,.095f,.12f),.04f),CLOAK);V d=nrm(ha-e);V c=ha+d*.10f;F hd=len(q-c)-.072f;V sd=nrm(cross(d,V(0,0,1))+V(.001f,0,0));for(int f=-1;f<2;f++)hd=smin(hd,cap(q,c,c+d*.095f+sd*(f*.05f),.027f),.02f);hd=smin(hd,cap(q,c,c+sd*(s*-.075f)+d*.02f,.026f),.02f);U(h,hd,HAND);}
 {F t=l2(l2(q.x/1.08f,q.z)-.225f,(q.y-.86f)*.85f)-.075f;t+=.012f*sinf(an*14+q.y*30);U(h,t*.8f,SCARF);V k=q-V(-.15f,.66f,.255f);k=rz(k,.22f);k=rx(k,-.12f);U(h,box(k,{.075f,.20f,.028f},.02f)+.006f*sinf(k.y*45),SCARF);}
 {V k=q-V(.09f,.66f,.335f);k=rx(k,-.12f);F t=l2(l2(k.x,k.y)-.038f,k.z)-.012f;t=min(t,cap(k,{0,-.045f,0},{0,-.17f,0},.012f));t=min(t,box(k-V(.028f,-.155f,0),{.025f,.010f,.010f},.003f));t=min(t,box(k-V(.022f,-.120f,0),{.018f,.009f,.010f},.003f));U(h,t,METAL);U(h,cap(q,{.07f,.80f,.26f},{.09f,.70f,.33f},.006f),METAL);}
 V e=hed(a,q);{V A{fabsf(e.x),e.y,e.z};F hd=ell(e-V(0,1.14f,-.02f),{.365f,.335f,.345f});hd=smin(hd,ell(e-V(0,1.36f,-.06f),{.24f,.20f,.23f}),.10f);F op=ell(e-V(0,1.10f,.30f),{.255f,.235f,.26f});F rim=fabsf(op)-.03f;hd=max(hd,-op);F ed=max(l2(max(op,0.f),max(hd,0.f)),max(fabsf(op),fabsf(hd)));hd=smin(hd,ed-.034f,.03f);
  hd+=.006f*sinf(e.y*26+e.x*5)*ss(.0f,-.2f,e.z);(void)rim;U(h,hd*.85f,CLOAK);
  U(h,ell(e-V(0,1.11f,-.03f),{.305f,.28f,.27f}),FACE);
  F wx=ell(e-V(0,1.50f,-.06f),{.215f,.15f,.205f});wx=smin(wx,capt(e,{0,1.55f,-.07f},{.05f,1.70f,-.09f},.13f,.085f),.07f);wx=smin(wx,capt(e,{.05f,1.70f,-.09f},{.15f,1.77f,-.06f},.085f,.045f),.04f);
  static const F dr[7][3]={{.15f,.13f,1.27f},{-.13f,.16f,1.33f},{-.23f,.02f,1.20f},{.25f,-.05f,1.24f},{.04f,.205f,1.385f},{-.14f,-.24f,1.18f},{.12f,-.27f,1.25f}};
  for(auto&D:dr){V tp{D[0]*.72f,1.52f,D[1]*.72f-.04f},md{D[0]*1.08f,1.42f,D[1]*1.1f-.03f};F rr=l2(D[0],D[1]);V bt{D[0]/rr*.325f*sqrtf(max(.05f,1-powf((D[2]-1.14f)/.40f,2))),D[2],D[1]/rr*.335f*sqrtf(max(.05f,1-powf((D[2]-1.14f)/.40f,2)))-.02f};wx=smin(wx,capt(e,tp,md,.05f,.042f),.05f);wx=smin(wx,capt(e,md,bt,.036f,.030f),.03f);wx=smin(wx,len(e-bt)-.041f,.02f);}U(h,wx*.85f,WAX);
  U(h,cap(e,{.15f,1.77f,-.06f},{.18f,1.86f,-.05f},.014f),FACE);
  V f=(e-TIP-V(0,-.0f,0))*(1/a.fl)-V(0,.13f,0);f.x-=.05f*f.y*sinf(T_*7)+.03f*sinf(T_*11+f.y*14)*max(f.y+.05f,0.f);F fr=.085f*(1-.55f*ss(-.02f,.2f,f.y));F fl=ell(f-V(0,-.03f,0),{fr,.095f,fr});fl=smin(fl,capt(f,{0,.0f,0},{.012f,.20f+.02f*sinf(T_*13),0},.065f,.008f),.05f);U(h,fl*.8f*a.fl,FLAME);
  V c{.108f,1.115f,.232f};V v=A-c;F ey=ell(v,{.066f*a.wide,.098f*a.wide,.034f});F top=v.y-(.098f*a.wide*a.lid)-a.brow*(v.x);ey=max(ey,top);U(h,ey,EYE);}
 U(hh,h.d*a.s,h.m+i*20);}

void rats(V p,H&h){if(p.y>.8f){U(h,p.y-.35f,RAT);return;}F cx=.46f,cz=.60f;F z=p.z-T_*ratV;F iz=floorf(z/cz);F ox=.23f*((int)iz&1);F ix=floorf((p.x-ox)/cx);if(fabsf((ix+.5f)*cx+ox)>ratX){U(h,.14f,RAT);return;}F wz=(iz+.5f)*cz+T_*ratV;if(wz<ratZ0||wz>ratZ1||ratS<.03f||(fPip&&fabsf(wz-pipP.z)<.55f&&fabsf((ix+.5f)*cx+ox-pipP.x)<.5f)){U(h,.16f,RAT);return;}
 {F ex=.5f*cx-fabsf(p.x-ox-(ix+.5f)*cx),ez=.5f*cz-fabsf(z-(iz+.5f)*cz);if(pri)U(h,min(ex,ez)+.03f,RAT);}F a=hs(ix,iz,1),b=hs(ix,iz,2);V q{p.x-ox-(ix+.5f)*cx-(a-.5f)*.12f,p.y,z-(iz+.5f)*cz-(b-.5f)*.14f};q=ry(q,(a-.5f)*.5f);F S=ratS*(.92f+.25f*b);q=q*(1/S);F hop=.035f*fabsf(sinf(T_*(ratV?13:4)+a*20));q.y-=hop+.02f;V A{fabsf(q.x),q.y,q.z};
 F d=ell(q-V(0,.095f,-.05f),{.085f,.088f,.135f});d=smin(d,ell(q-V(0,.105f,.10f),{.058f,.056f,.085f}),.04f);d=smin(d,ell(q-V(0,.09f,.17f),{.024f,.022f,.035f}),.03f);d=min(d,ell(A-V(.045f,.165f,.065f),{.032f,.036f,.012f}));d=min(d,len(A-V(.05f,.022f,.05f))-.025f);d=min(d,len(A-V(.06f,.022f,-.11f))-.028f);U(h,d*S*.75f,RAT);
 F sw=.04f*sinf(T_*9+a*9);U(h,min(capt(q,{0,.07f,-.17f},{sw,.05f,-.28f},.016f,.010f),len(q-V(0,.092f,.207f))-.011f)*S*.8f,RATP);U(h,(len(A-V(.036f,.128f,.135f))-.014f)*S,REYE);}
void piper(V w,H&hh){V p=ry(w-pipP,pipY);F bd=len(p-V(0,1.25f,0))-1.55f;if(bd>.3f){U(hh,bd,PRED);return;}H h{9,0};F st_=sinf(T_*7)*pipW;V q=p-V(0,.04f*fabsf(cosf(T_*7))*pipW,0);
 F b=ell(q-V(0,1.18f,0),{.25f,.42f,.18f});b=smin(b,max(l2(q.x,q.z)-mix(.42f,.20f,ss(.62f,1.2f,q.y)),fabsf(q.y-.86f)-.24f)+.02f*sinf(atan2f(q.x,q.z)*8)*ss(1.f,.6f,q.y),.08f);b=smin(b,cap(q,{-.18f,1.45f,0},{.18f,1.45f,0},.09f),.08f);U(h,b*.8f,q.x>0?PRED:PYEL);
 for(int s=-1;s<2;s+=2){F f=st_*s;V k{s*.12f,.42f,.10f*f+.04f},ft{s*.13f,.07f+.07f*max(0.f,-f),.24f*f};U(h,min(capt(q,{s*.11f,.75f,0},k,.085f,.07f),capt(q,k,ft,.07f,.05f)),s>0?PYEL:PRED);U(h,capt(q,ft+V(0,-.02f,-.03f),ft+V(0,.0f,.20f),.06f,.02f),PDK);}
 V ha{.17f,1.60f,.40f},hb{.02f,1.655f,.33f};V sR{.24f,1.42f,0},sL{-.24f,1.42f,0},eR{.42f,1.22f,.20f},eL{-.38f,1.28f,.22f};U(h,smin(capt(q,sR,eR,.075f,.075f),capt(q,eR,ha,.075f,.055f),.03f),PYEL);U(h,smin(capt(q,sL,eL,.075f,.075f),capt(q,eL,hb,.075f,.055f),.03f),PRED);U(h,min(len(q-ha)-.062f,len(q-hb)-.062f),PSK);
 U(h,capt(q,{-.02f,1.70f,.20f},{.30f,1.60f,.62f},.018f,.034f),FLU);
 V e=q-V(0,1.74f,.02f);e=rz(e,.10f*sinf(T_*3.5f));F hd=ell(e,{.155f,.185f,.16f});hd=smin(hd,capt(e,{0,.0f,.13f},{0,-.03f,.24f},.035f,.022f),.03f);hd=smin(hd,capt(e,{0,-.12f,.08f},{0,-.17f,.15f},.05f,.025f),.04f);U(h,hd,PSK);V A{fabsf(e.x),e.y,e.z};U(h,cap(A,{.045f,.030f,.150f},{.085f,.050f,.130f},.017f),PEY);U(h,ell(A-V(.13f,-.03f,-.05f),{.05f,.17f,.12f}),PDK);
 V c=rx(e-V(0,.12f,0),-.12f);F br=l2(c.x/1.05f,c.z);U(h,max(fabsf(c.y+.04f*br)-.018f,br-.34f)*.8f,HAT);F cn=smin(capt(c,{0,.03f,0},{.02f,.30f,-.06f},.165f,.07f),capt(c,{.02f,.30f,-.06f},{.12f,.42f,-.18f},.07f,.02f),.03f);U(h,cn*.9f,HAT);V f=c-V(-.16f,.05f,-.02f);f=rz(f,-.35f);f=rx(f,.35f);U(h,ell(f-V(0,.24f,0),{.012f,.25f,.05f})*.7f,FEA);
 U(hh,h.d,h.m);}
void kids(V p,H&h){if(p.y>1.5f){U(h,p.y-1.2f,KID);return;}F cx=.62f,cz=.85f;F z=p.z-kidZ;F iz=floorf(z/cz);F ix=floorf(p.x/cx+.5f*((int)iz&1));F gx=(ix+.5f-.5f*((int)iz&1))*cx;if(fabsf(gx)>.98f||iz<-14||iz>-1){U(h,iz>=0?max(.2f,z*.7f):.22f,KID);return;}{F ex=.5f*cx-fabsf(p.x-gx),ez=.5f*cz-fabsf(z-(iz+.5f)*cz);if(pri)U(h,min(ex,ez)+.03f,KID);}F a=hs(ix,iz,5),b=hs(ix,iz,6);V q{p.x-gx-(a-.5f)*.12f,p.y,z-(iz+.5f)*cz-(b-.5f)*.16f};F S=.74f+.26f*a;q=q*(1/S);F ph=T_*8+a*20;q.y-=.03f*fabsf(sinf(ph));
 F ck=max(l2(q.x,q.z)-mix(.20f,.105f,ss(.22f,.70f,q.y)),max(q.y-.72f,.20f-q.y));ck=smin(ck,ell(q-V(0,.66f,0),{.13f,.09f,.10f}),.05f);F m=KID;U(h,ck*S*.75f,m);for(int s=-1;s<2;s+=2){F f=sinf(ph)*s;U(h,capt(q,{s*.06f,.26f,0},{s*.065f,.05f+.04f*max(0.f,f),-.11f*f},.045f,.045f)*S*.8f,KLE);U(h,capt(q,{s*.12f,.66f,0},{s*.20f,.45f,.10f*f},.045f,.035f)*S*.8f,m);}
 V e=q-V(0,.90f,0);U(h,ell(e,{.155f,.16f,.15f})*S*.8f,KSK);if(a>.45f)U(h,smin(ell(e-V(0,.03f,-.0f)-V(0,0,.03f),{.17f,.165f,.155f}),capt(e,{0,.05f,.05f},{0,-.14f-.1f*b,.10f},.12f,.07f),.04f)*S*.8f,KHA);else U(h,smin(ell(e-V(0,.02f,.03f),{.175f,.17f,.16f}),capt(e,{0,.12f,0},{0,.27f,.10f},.08f,.02f),.05f)*S*.8f,m);}
void sarc(V p,H&h){V q=p-V(.52f,0,-.75f);q=ry(q,-.18f);F bd=len(q-V(0,1.2f,0))-1.6f;if(bd>.3f){U(h,bd,GOLD);return;}F w=mix(.26f,.46f,ss(.0f,1.35f,q.y))*mix(1,.62f,ss(1.55f,1.95f,q.y));F b=max(l2(q.x/w,q.z/(.75f*w))-1,0.f);(void)b;F d=max((l2(q.x/w,q.z/(w*.72f))-1)*w*.7f,max(q.y-2.05f,.02f-q.y));
 V e=q-V(0,1.90f,.06f);F hd=ell(e,{.27f,.33f,.27f});V A{fabsf(e.x),e.y,e.z};F nem=smin(ell(e-V(0,.06f,-.05f),{.37f,.38f,.28f}),capt(A,{.28f,.0f,-.02f},{.33f,-.42f,.10f},.12f,.10f),.07f);bool st1=sinf(e.y*48)>0;U(h,d*.8f,(fabsf(q.y-1.1f)<.36f&&sinf(q.y*34)>0.2f)?BLUE:GOLD);U(h,nem*.8f,st1?GOLD:BLUE);
 V fz=e-V(0,-.03f,.13f);F fc=ell(fz,{.215f,.265f,.20f});fc=smin(fc,capt(fz,{0,.05f,.19f},{0,-.05f,.225f},.022f,.032f),.03f);U(h,fc,GOLD);U(h,capt(fz,{0,-.25f,.13f},{0,-.44f,.17f},.04f,.055f),BLUE);U(h,capt(e,{0,.30f,.20f},{0,.46f,.28f},.045f,.03f),GOLD);V B{fabsf(fz.x),fz.y,fz.z};U(h,ell(B-V(.085f,.045f,.175f),{.052f,.026f,.03f}),GEY);U(h,cap(B,{.04f,.095f,.185f},{.14f,.085f,.15f},.012f),BLUE);
 for(int s=-1;s<2;s+=2)U(h,capt(q,{s*.40f,1.42f,.15f},{-s*.12f,1.32f,.36f},.085f,.06f),GOLD);}
H map(V p,bool det=false){H h{60,0};F gy=0;{F x=p.x/.30f,z=p.z/.24f;F rw=floorf(z);x+=.5f*((int)rw&1);F fx=x-floorf(x)-.5f,fz=z-rw-.5f;F rd=max(0.f,1-2.1f*sqrtf(fx*fx*fx*fx*4+fz*fz*fz*fz*4));gy=.035f*rd+.012f*hs(floorf(x),rw,2);}U(h,(p.y-gy+.03f)*.8f,GROUND);
 if(town)for(int s=-1;s<2;s+=2)for(int k=0;k<5;k++){F z0=.7f-k*2.5f;V c{p.x-s*(2.35f+.1f*hs(k,s,1)),p.y,p.z-z0};F Ht=1.35f+.35f*hs(k,s+3,4);F b=box(c-V(0,Ht,0),{1.05f,Ht,1.18f},.02f);b=min(b,box(c-V(-s*.12f,Ht*1.42f,0),{1.05f,Ht*.58f,1.18f},.02f));if(b>.5f){U(h,b-.35f+0*.1f>.2f?b-.3f:b,WALL);}else{U(h,b,WALL);F X=-s*c.x;/*face para a rua*/F fx=X-1.17f;F bm=60;if(true){F gz=c.z/.59f;F dz=fabsf(gz-roundf(gz))*.59f;bm=max(max(max(dz-.05f,fabsf(fx)-.035f),fabsf(c.y-Ht*1.42f)-Ht*.6f),fabsf(c.z)-1.22f);bm=min(bm,max(max(fabsf(fx)-.045f,fabsf(fabsf(c.y-Ht*1.42f)-Ht*.57f)-.06f),fabsf(c.z)-1.2f));F fz=fabsf(c.z)-1.2f;F dx=fabsf(c.x/.55f-roundf(c.x/.55f))*.55f;bm=min(bm,max(max(max(dx-.05f,fabsf(fz)-.035f),fabsf(c.y-Ht*1.42f)-Ht*.6f),fabsf(c.x)-1.20f));}U(h,bm,BEAM);
   V wn{X-1.17f,c.y-Ht*1.45f,fabsf(c.z)-.56f};if((int)(hs(k,s+1,8)*3)!=0||k==1)U(h,box(wn,{.03f,.20f,.15f},.01f),WIN);}
   F ry_=c.y-2*Ht-.0f;U(h,max((ry_+(fabsf(c.z)-0.f)*1.05f-1.25f)*.68f,max(fabsf(c.x)-1.35f,-ry_-.05f)),ROOF);}
 for(int i=0;i<nP;i++)pavio(i,p,h);if(fRat)rats(p,h);if(fPip)piper(p,h);if(fKid)kids(p,h);if(fSar)sarc(p,h);
 if(fFlu){V q=p-V(.15f,.10f,.55f);q=ry(q,.5f);F d=capt(q,{-.45f,0,0},{.45f,0,0},.045f,.06f);for(int i=0;i<5;i++)d=max(d,-(len(q-V(-.25f+i*.12f,.05f,0))-.022f));U(h,d,FLU);}
 if(fLet){V q=p-V(-.80f,1.72f,-1.3f);U(h,min(box(q-V(0,.17f,0),{.17f,.045f,.04f},.012f),box(q-V(0,-.02f,0),{.045f,.19f,.04f},.012f)),LET);U(h,cap(q,{-.6f,.30f,0},{.12f,.30f,0},.018f),BEAM);U(h,cap(q,{0,.30f,0},{0,.2f,0},.008f),BEAM);}
 return h;}
V nor(V p,F e){const F k=.5773f;V a{k,-k,-k},b{-k,-k,k},c{-k,k,-k},d{k,k,k};return nrm(a*map(p+a*e,true).d+b*map(p+b*e,true).d+c*map(p+c*e,true).d+d*map(p+d*e,true).d);}
F sha(V p,V l,F mx,F k){F r=1,t=.03f;for(int i=0;i<26&&t<mx;i++){F d=map(p+l*t).d;if(d<.0015f)return 0;r=min(r,k*d/t);t+=cl(d,.025f,.5f);}return cl(r);}
F ao(V p,V n){F o=0,s=1;for(int i=1;i<=4;i++){F h=.045f*i;o+=(h-map(p+n*h).d)*s;s*=.7f;}return cl(1-2.6f*o);}


V sky(V d){F y=d.y;V c=town?mix(V(.05f,.20f,.11f),V(.006f,.045f,.03f),cl(y*1.5f)):mix(V(.030f,.026f,.055f),V(.010f,.010f,.024f),cl(y*1.2f+.4f));if(town){V m=nrm({-.16f,.42f,-.9f});F k=dot(d,m);c=c+V(.9f,.88f,.8f)*(ss(.9938f,.9945f,k)*(.7f+.35f*noi(d*24)))+V(.3f,.28f,.42f)*powf(cl(k),40)*.5f;V s=d*120;F h=hs(floorf(s.x),floorf(s.y),floorf(s.z));if(h>.996f){V f{s.x-floorf(s.x)-.5f,s.y-floorf(s.y)-.5f,s.z-floorf(s.z)-.5f};c=c+V(.9f,.9f,1)*ss(.32f,.05f,len(f))*.7f;}}return c;}
V render(V o,V d){F t=.02f,mx=town?40:12;H h{0,0};bool hit=false;V gl_;pri=true;for(int i=0;i<170;i++){h=map(o+d*t);if(h.d<.0008f*t+.0004f){hit=true;break;}t+=h.d*.85f;if(t>mx)break;}
 pri=false; V halo;for(int i=0;i<nP;i++){V f=flameW(P[i])-o;F b=dot(f,d);if(b>0&&b<t+.4f){F q=len(f-d*b)/P[i].s;halo=halo+P[i].fc*(.55f*expf(-q*q*26)+.16f*expf(-q*3.2f));}}
 V S=sky(d);if(!hit)return S+halo;V p=o+d*t,n=nor(p,max(.0012f,.0009f*t));int pi=0,m=h.m;if(m>20&&m<X_){pi=(m-1)/20;m-=pi*20;}const Pv&A=P[pi];V a;F sp=.08f,gl=18,em=0;V v=d*-1;V q=loc(A,p);
 switch(m){case WAX:sp=.35f;gl=30;a=V(.86f,.74f,.55f)*(.9f+.12f*noi(q*14));break;case CLOAK:sp=.10f;a=V(.085f,.075f,.19f)*(.8f+.4f*noi(q*60));if(q.y<.26f)a=mix(a,V(.33f,.22f,.07f),ss(.03f,.02f,fabsf(q.y-.235f-.012f*sinf(atan2f(q.x,q.z)*26))));break;case FACE:a={.010f,.008f,.014f};sp=.02f;break;case EYE:{em=1;V e=hed(A,q);F k=ss(.12f,.0f,fabsf(e.y-1.115f));a=mix(V(1.5f,1.0f,.5f),V(2.3f,2.0f,1.4f),k);a=mix(a,a*A.fc*1.7f,.35f);break;}
  case SCARF:a=V(.50f,.27f,.045f)*(.7f+.45f*noi(q*V(90,30,90)));break;case HAND:sp=.3f;a=V(.80f,.68f,.50f);break;case BOOT:sp=.2f;a={.13f,.075f,.045f};break;case METAL:sp=1.2f;gl=40;a={.60f,.42f,.12f};break;
  case FLAME:{em=1;V e=hed(A,q)-TIP;F k=cl(e.y/.30f);V c=A.fc;a=mix(V(1.f,.9f,.7f)*1.4f+c*1.6f,c*2.1f,ss(.12f,.55f,k));a=mix(a,c*2.0f,.55f*cl(1.3f-c.y*1.9f+c.z));break;}
  case GROUND:sp=.45f;gl=26;a=mix(V(.13f,.12f,.14f),V(.24f,.21f,.21f),hs(floorf(p.x/.30f+.5f*((int)floorf(p.z/.24f)&1)),floorf(p.z/.24f),1))*(.6f+.5f*fbm(p*6));break;case WALL:a=V(.50f,.43f,.35f)*(.55f+.55f*fbm(p*2.4f));break;case BEAM:a=V(.10f,.06f,.04f)*(.7f+.5f*noi(p*20));break;case ROOF:a=V(.23f,.10f,.08f)*(.55f+.5f*fabsf(sinf(p.y*16)))*(.7f+.5f*noi(p*9));break;case RAT:{F k=hs(floorf(p.x/.46f),floorf((p.z-T_*ratV)/.6f),9);sp=.15f;a=mix(V(.17f,.13f,.11f),V(.30f,.24f,.20f),k)*(.7f+.5f*noi(p*60));break;}case RATP:a={.55f,.28f,.26f};break;case PEY:em=1;a={1.6f,4.2f,.7f};break;case REYE:sp=1.2f;gl=60;em=.6f;a={.65f,.10f,.05f};break;case PSK:a={.62f,.42f,.30f};break;case PRED:a=V(.55f,.06f,.05f)*(.75f+.4f*noi(p*40));break;case PYEL:a=V(.70f,.46f,.06f)*(.75f+.4f*noi(p*40));break;case PDK:a={.07f,.05f,.045f};break;case HAT:a=V(.10f,.24f,.13f)*(.75f+.4f*noi(p*40));break;case FEA:a={.75f,.12f,.08f};break;case FLU:sp=.5f;a=V(.50f,.30f,.12f);break;
  case KID:{F iz=floorf((p.z-kidZ)/.85f),ix=floorf(p.x/.62f+.5f*((int)iz&1));static const V KC[6]={{.50f,.14f,.10f},{.12f,.27f,.45f},{.50f,.36f,.10f},{.17f,.36f,.19f},{.40f,.20f,.38f},{.52f,.48f,.40f}};a=KC[(int)(hs(ix,iz,7)*5.99f)]*(.75f+.4f*noi(p*40));break;}case KSK:a={.66f,.46f,.35f};break;case KHA:a=V(.30f,.16f,.07f)*(.7f+.5f*noi(p*V(50,8,50)));break;case KLE:a={.16f,.11f,.09f};break;
  case GOLD:sp=.9f;gl=30;a=V(.78f,.50f,.11f)*(.7f+.4f*fbm(p*7));break;case BLUE:sp=.5f;a={.04f,.13f,.34f};break;case GEY:{F g=cl((T_-ts[15+6])/.4f);em=g>.05f?1:0;a=mix(V(.04f,.04f,.05f),V(2.4f,.75f,.12f),g);break;}case LET:em=.10f;sp=.6f;a={.75f,.52f,.16f};break;
  case WIN:em=1;a=V(1.5f,.75f,.22f)*(.75f+.3f*noi(p*5));break;}
 V c;if(em>=1)c=a;else{F O=ao(p,n);c=a*mix(V(.05f,.04f,.05f),V(.11f,.12f,.21f),n.y*.5f+.5f)*(O*1.6f);auto L=[&](V l,V col,F s,F w=0){F nl=max((dot(n,l)+w)/(1+w),0.f);V hv=nrm(l+v);c=c+a*col*(nl*s)+col*(sp*powf(max(dot(n,hv),0.f),gl)*s*nl);};
 V ml=nrm({-.5f,.75f,-.45f});L(ml,V(.40f,.45f,.75f)*1.2f,sha(p+n*.012f,ml,7,10));
 for(int i=0;i<nP;i++){V f=flameW(P[i])+V(0,.03f,.0f)-p;F dd=len(f);V l=f*(1/dd);F s=(dd<.20f*P[i].s||(m>=PSK&&m<=FLU))?1:sha(p+n*.012f,l,dd-.17f*P[i].s,5);F W=m==WAX?.5f:0;L(l,P[i].fc*(2.5f/(.22f+dd*dd)),s,W);if(m==WAX&&i==pi)c=c+a*A.fc*(1.9f*expf(-dd*3.6f));}
 V kp{1.5f,2.6f,4.4f};kp=kp+V(0,0,keyZ);V f=kp-p;F dd=len(f);V l=f*(1/dd);L(l,V(1.f,.85f,.8f)*(town?9.f:11.f)*keyI*(1/(.5f+dd*dd)),(m>=PSK&&m<=FLU)?1.f:sha(p+n*.012f,l,min(dd,6.f),7));
 F fr=powf(1-max(dot(n,v),0.f),3.f);if((m<=METAL&&m!=FACE)||m>X_)c=c+(V(.28f,.30f,.60f)+A.fc*.15f)*(fr*O*.7f);}
 F k=1-expf(-max(0.f,t-4)*fogD);if(town)c=mix(c,V(.035f,.15f,.085f),k);return c+halo;}
F lerp(F a,F b,F k){return a+(b-a)*k;}F io(F k){k=cl(k);return k*k*(3-2*k);}F bk(F k){k=cl(k)-1;return 1+2.7f*k*k*k+1.7f*k*k;}
const int NS=15;enum{SOME=NS,DOU,AZU,VER,SUME,DOU2,VV,DD};
Pv pose(int c,F e){Pv a;a.c=c;a.fc=FC[c];if(c==0){a.hR=mix(V(.38f,.56f,.16f),V(.44f,1.05f,.20f),e);a.hr=-.07f*e;}if(c==1){a.lid=lerp(1,.50f,e);a.brow=.75f*e;a.hp=-.06f*e;a.hR=mix(V(.38f,.56f,.16f),V(.32f,.78f,.42f),e);}if(c==2){a.wide=1+.15f*e;a.hr=.17f*e;a.hR=mix(V(.38f,.56f,.16f),V(.25f,.84f,.33f),e);}
 a.p.y=.02f+.012f*sinf(T_*2.6f);a.hy=.06f*sinf(T_*1.3f);a.hL.y+=.03f*sinf(T_*2.1f);if(fmodf(T_+.6f,3.1f)>2.97f)a.lid=.08f;return a;}
void corr(Pv&a,V de,V para,F t0){F k=io((T_-t0)/.18f);a.fc=mix(de,para,k);a.fl=1+.75f*expf(-max(0.f,T_-t0)*4.5f)*(T_>t0);}
void scene(F t){T_=t;int i=NS-1;while(i>0&&t<ts[i])i--;shot=i;F s=ts[i],dur=(i<NS-1?ts[i+1]:D)-s;u=t-s;F k=u/dur;fRat=fPip=fKid=fSar=fFlu=fLet=false;town=true;nP=0;for(auto&a:P)a=Pv();ratS=1;ratV=0;ratX=1.0f;ratZ0=-9;ratZ1=2;pipY=0;pipW=1;exp_=.80f;keyZ=0;keyI=1;fogD=.055f;fov=48;
 switch(i){
 case 0:{fPip=fRat=true;pipP={0,0,-1.6f+u*.55f};ratV=.55f;ratZ1=pipP.z-.35f;ratS=1-io((t-ts[SOME])/.22f);camP={.75f,.62f,3.1f+u*.12f};camT={0,1.25f,-1.0f};fov=54;exp_=.95f;break;}
 case 1:{nP=1;F e=bk(u/.38f);P[0]=pose(0,io((u-.25f)/.4f));P[0].s=max(.05f,e);P[0].hR.x+=.05f*sinf(t*9);P[0].fl=lerp(1.8f,1,io(u/.7f));camP={.30f,.85f,lerp(4.1f,3.3f,io(k))};camT={0,1.02f,0};fov=44;break;}
 case 2:{nP=1;town=false;exp_=.66f;int c=t<ts[DOU]?1:t<ts[AZU]?0:2;F t0=c==1?s:c==0?ts[DOU]:ts[AZU];P[0]=pose(c,io((t-t0)/.25f));corr(P[0],c==1?FC[0]:c==0?FC[1]:FC[0],FC[c],t0);camP={.15f,1.35f,lerp(3.1f,2.6f,k)};camT={0,1.30f,0};fov=46;break;}
 case 3:{fRat=true;ratV=1.5f;ratZ1=1.9f;camP={lerp(-.35f,.3f,k),lerp(.42f,.85f,io(k)),2.9f};camT={0,lerp(.30f,.75f,io(k)),-2};fov=54;exp_=.95f;break;}
 case 4:{fPip=fRat=true;pipP={0,0,-1.1f+u*.6f};ratV=.6f;ratZ1=pipP.z-.35f;camP={lerp(-1.0f,-.6f,k),lerp(1.9f,1.6f,k),3.5f+u*.3f};camT={0,1.0f,-1.2f+u*.4f};fov=54;exp_=.95f;break;}
 case 5:{nP=1;town=false;exp_=.66f;bool v=t>ts[VER];P[0]=pose(v?1:0,v?io((t-ts[VER])/.2f):0);corr(P[0],FC[0],v?FC[1]:FC[0],ts[VER]);if(!v)P[0].hR={.30f,1.25f,.30f};camP={.1f,1.55f,lerp(2.7f,2.1f,io(k))};camT={.05f,1.52f,0};fov=46;break;}
 case 6:{fRat=true;nP=1;P[0]=pose(1,1);P[0].p={.55f,.02f,.1f};P[0].yaw=.28f;P[0].s=.95f;ratZ1=1.4f;ratX=1.0f;ratS=1-io((t-ts[SUME])/.5f);camP={-.25f,1.05f,lerp(4.0f,3.6f,k)};camT={.05f,.80f,-.3f};fov=50;break;}
 case 7:{town=false;camP={0,1,3};camT={0,1,0};break;}
 case 8:{fKid=fPip=true;pipY=3.14159f;kidZ=2.3f-u*.75f;pipP={0,0,-10.f-u*.6f};camP={lerp(.25f,-.1f,k),lerp(1.15f,1.75f,io(k)),4.0f};camT={0,.85f,-3};fov=52;exp_=1.f;fogD=.045f;break;}
 case 9:{fFlu=true;camP={.35f,.75f,lerp(2.7f,3.0f,k)};camT={0,.45f,-1.5f};fov=52;exp_=.85f;keyI=.6f;break;}
 case 10:{nP=1;bool v=t>ts[DOU2];P[0]=pose(0,v?io((t-ts[DOU2])/.25f):0);corr(P[0],FC[1],FC[0],v?ts[DOU2]:t);if(!v)P[0].fc=FC[1];camP={-.2f,1.25f,lerp(3.3f,2.9f,k)};camT={0,1.18f,0};fov=46;break;}
 case 11:{fLet=true;nP=1;P[0]=pose(0,0);P[0].p={.35f,.02f,-.6f-u*.25f};P[0].yaw=2.75f;P[0].hy=.35f*sinf(t*1.1f);P[0].hR={.38f,.60f,.1f};camP={.45f,1.35f,3.0f-u*.12f};camT={-.05f,1.15f,-1.8f};fov=52;exp_=.95f;break;}
 case 12:{nP=1;P[0]=pose(0,0);P[0].p={0,.02f,.4f};P[0].yaw=3.0f;camP={.55f,1.65f,lerp(3.4f,3.9f,k)};camT={0,1.15f,-2};fov=50;fogD=lerp(.08f,.20f,k);exp_=.95f;break;}
 case 13:{nP=1;P[0]=pose(2,io(u/.2f));corr(P[0],FC[0],FC[2],s);camP={.1f,1.45f,lerp(2.6f,2.3f,k)};camT={.02f,1.38f,0};fov=46;break;}
 default:{fSar=true;nP=1;town=false;exp_=.72f;bool a=t>ts[VV],b=t>ts[DD];P[0]=pose(b?0:a?1:2,b?io((t-ts[DD])/.2f):a?io((t-ts[VV])/.2f):.6f);corr(P[0],b?FC[1]:a?FC[2]:FC[2],b?FC[0]:a?FC[1]:FC[2],b?ts[DD]:a?ts[VV]:0);P[0].p={-.45f,.02f,.35f};P[0].yaw=-.22f;P[0].s=.86f;camP={-.02f,1.25f,lerp(4.5f,4.0f,io(k))};camT={.05f,1.15f,0};fov=46;break;}}
}
void capa(){fRat=fKid=fSar=fFlu=fLet=false;fPip=true;town=true;nP=1;T_=1.0f;P[0]=pose(2,1);P[0].fc=FC[2]*.75f;P[0].c=2;P[0].hr=.10f;P[0].wide=1.25f;P[0].lid=1;P[0].p={.03f,.02f,1.45f};P[0].s=.50f;P[0].hR={.34f,.95f,.30f};P[0].hL={-.34f,.95f,.30f};P[0].fl=1.15f;pipP={-.02f,0,.10f};pipW=0;camP={.0f,.62f,3.25f};camT={0,1.10f,0};fov=52;exp_=1.0f;keyI=.55f;fogD=.09f;}
int main(int c,char**v){int W=atoi(v[2]),Hh=atoi(v[3]);F fps=atof(v[4]);FILE*f=fopen(v[1],"r");if(fscanf(f,"%f",&D)!=1)return 1;for(int i=0;i<NS+8;i++)if(fscanf(f,"%f",&ts[i])!=1)return 2;fclose(f);bool st1=v[5][0]=='s';vector<F> tt;if(st1)for(int i=6;i<c;i++)tt.push_back(atof(v[i]));else for(int i=atoi(v[6]);i<atoi(v[7]);i++)tt.push_back((i+.5f)/fps);
 vector<unsigned char>o(W*Hh*3);vector<V>A(W*Hh);V cu{0,1,0};for(F t:tt){scene(t);if(getenv("CAPA"))capa();if(shot==7&&!st1){fill(o.begin(),o.end(),0);fwrite(o.data(),1,o.size(),stdout);continue;}V fw=nrm(camT-camP),rt=nrm(cross(fw,cu)),uu=cross(rt,fw);F k=tanf(fov*.5f*3.14159f/180);
  auto smp=[&](F x,F y){F X=(x-W*.5f)/(Hh*.5f)*k,Y=-(y-Hh*.5f)/(Hh*.5f)*k;V c=render(camP,nrm(fw+rt*X+uu*Y))*exp_;auto tm=[](F a){a=max(min(a,9.f),0.f);a=(a*(2.51f*a+.03f))/(a*(2.43f*a+.59f)+.14f);return cl(powf(a,1/2.2f));};return V(tm(c.x),tm(c.y),tm(c.z));};
  #pragma omp parallel for schedule(dynamic,4)
  for(int y=0;y<Hh;y++)for(int x=0;x<W;x++)A[y*W+x]=smp(x+.5f,y+.5f);
  #pragma omp parallel for schedule(dynamic,4)
  for(int y=0;y<Hh;y++)for(int x=0;x<W;x++){V c=A[y*W+x];F e=0;for(int q=0;q<4;q++){int X=min(max(x+(q==0)-(q==1),0),W-1),Y=min(max(y+(q==2)-(q==3),0),Hh-1);V g=A[Y*W+X]-c;e=max(e,max(fabsf(g.x),max(fabsf(g.y),fabsf(g.z))));}if(e>.10f)c=(c+smp(x+.2f,y+.3f)+smp(x+.8f,y+.7f))*(1/3.f);unsigned char*p=&o[(y*W+x)*3];p[0]=c.x*255;p[1]=c.y*255;p[2]=c.z*255;}
  fwrite(o.data(),1,o.size(),stdout);fflush(stdout);}}
