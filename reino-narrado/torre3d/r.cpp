// torre em 3D: distâncias (SDF), luz do forno, luar, sombras e nevoeiro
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
enum{SKIN=1,HAIR,CAPM,EYE,SHIRT,APRON,STONE,WOOD,FIRE,CLAY,ROPE,BASK,BREAD,PAPER,METAL,CLOUD,ROOF,DARK,MOUTH,CANDLE,FLAME,ARMS,CHAIN,QUILL,WIN};
// ---- estado da cena ----
int shot;F T_,u;static bool SEMP=getenv("SEMP")!=0;bool fRoom,fDavi,fBask,fExt,fTable,fTrap,fKnife,fShape,fNote,fFall,fRope,fPaper;
V dP;F dYaw,hYaw,hPit,hRol,lid,brow,browUp,mou,leanX;V look,hR,hL;V bP;F bRot,fallY,shapeY,ropeA,quX,quY;int nBread;
V camP,camT;F fov;V keyP,keyC;F keyI;F ovI=1,moonI=1,exp_=1;
struct H{F d;int m;};inline void U(H&h,F d,int m){if(d<h.d){h.d=d;h.m=m;}}
V headL(V p){V q=p-V(0,1.2f,0);q=ry(q,hYaw);q=rx(q,hPit);q=rz(q,hRol);return q+V(0,1.2f,0);}
void davi(V w,H&h){V p=ry(w-dP,dYaw);F bd=len(p-V(0,.95f,.05f))-1.15f;if(bd>.35f){U(h,bd,SHIRT);return;}
 V b=rx(p,leanX);
 F bo=ell(b-V(0,.78f,0),{.31f,.47f,.23f});bo=smin(bo,cap(b,{-.2f,1.06f,0},{.2f,1.06f,0},.105f),.12f);
 V ab=b;F ap=max(bo-.013f,max(-(ab.z-.02f),fabsf(ab.x)-(.13f+.12f*cl((1.05f-ab.y)*2.2f))));ap=max(ap,ab.y-1.03f);
 U(h,bo,SHIRT);U(h,ap,APRON);U(h,min(cap(b,{-.14f,1.1f,.08f},{-.11f,.95f,.2f},.018f),cap(b,{.14f,1.1f,.08f},{.11f,.95f,.2f},.018f)),APRON);
 for(int i=0;i<2;i++){F s=i?1:-1;U(h,cap(b,{s*.12f,.4f,0},{s*.13f,.06f,.0f},.1f),DARK);U(h,ell(b-V(s*.13f,.05f,.07f),{.1f,.07f,.16f}),HAIR);
  V sh{s*.27f,1.04f,0},ha=i?hR:hL;V md=(sh+ha)*.5f;F L=len(ha-sh),bend=sqrtf(max(.02f,.34f*.34f-L*L*.25f));V el=md+nrm(V(s*.75f,-.75f,-.25f))*bend;
  U(h,smin(cap(b,sh,el,.082f),cap(b,el,el+(ha-el)*.45f,.078f),.03f),SHIRT);U(h,cap(b,el+(ha-el)*.45f,ha,.047f),ARMS);
  V d=nrm(ha-el);F hd=ell(b-(ha+d*.05f),{.058f,.058f,.062f});for(int k=0;k<4;k++)hd=smin(hd,cap(b,ha+d*.07f+V((k-1.5f)*.028f,.0f,0),ha+d*.13f+V((k-1.5f)*.032f,-.03f,.01f),.0165f),.012f);hd=smin(hd,cap(b,ha+d*.03f,ha+d*.09f+V(-s*.07f,.02f,.01f),.018f),.015f);U(h,hd,ARMS);}
 V q=headL(b);F bh=len(q-V(0,1.45f,0))-.42f;if(bh>.15f){U(h,bh,SKIN);return;}
 F hd=ell(q-V(0,1.45f,0),{.225f,.245f,.225f});hd=smin(hd,ell(q-V(0,1.33f,.035f),{.175f,.15f,.165f}),.07f);hd=smin(hd,cap(q,{0,1.05f,-.02f},{0,1.25f,0},.085f),.04f);V a{fabsf(q.x),q.y,q.z};
 hd=smin(hd,ell(a-V(.075f,1.395f,.165f),{.07f,.05f,.06f}),.04f);hd=smin(hd,ell(q-V(0,1.415f,.245f),{.043f,.05f,.055f}),.025f);hd=smin(hd,ell(a-V(.03f,1.4f,.235f),{.025f,.022f,.03f}),.015f);hd=smin(hd,ell(a-V(.232f,1.43f,-.01f),{.03f,.062f,.045f}),.015f);
 F mo=ell(q-V(0,1.292f,.215f),{.05f,.012f+.045f*mou,.06f});
 // órbitas
 hd=max(hd,-(len(a-V(.088f,1.478f,.205f))-.058f));
 U(h,hd,SKIN);
 F be=ell(q-V(0,1.275f,.045f),{.185f,.15f,.185f});be=smin(be,cap(a,{.17f,1.3f,.04f},{.215f,1.45f,-.005f},.035f),.05f);be=max(be,-(ell(q-V(0,1.4f,.24f),{.13f,.085f,.12f})));be+=.006f*sinf(q.x*70+sinf(q.y*40))*sinf(q.y*50);
 be=min(be,cap(a,{.008f,1.345f,.262f},{.095f,1.322f,.215f},.024f)+.003f*sinf(a.x*140));be=max(be,-(mo-.006f));U(h,be*.85f,HAIR);U(h,max(mo,-(hd-.0f)*0-1),MOUTH);
 U(h,ell(q-V(0,1.51f,-.045f),{.237f,.225f,.218f})+.004f*sinf(q.x*60)*sinf(q.y*60),HAIR);
 F ey=len(a-V(.088f,1.478f,.178f))-.06f;U(h,ey,EYE);
 F ld=len(a-V(.088f,1.478f,.178f))-.0665f;F lu=max(ld,-(q.y-(1.478f+lid*.062f)-(q.z-.178f)*.15f)),lb=max(ld,q.y-(1.478f-.044f-.012f*max(lid-.6f,0.f)*3));U(h,min(lu,lb),SKIN);
 F by=1.548f+browUp*.8f;V b1{.045f,by-brow*.03f,.225f},b2{.15f,by+brow*.02f-.012f,.172f};U(h,cap(a,b1,b2,.0175f)+.003f*sinf(a.x*160),HAIR);
 F cp=ell(q-V(0,1.71f,-.06f),{.255f,.135f,.255f});cp=smin(cp,ell(q-V(.1f,1.785f,-.14f),{.17f,.09f,.16f}),.08f);cp+=.004f*sinf(q.x*24+q.z*13);U(h,cp,CAPM);V qb=rx(q-V(0,1.648f,-.035f),.2f);U(h,l2(cl(l2(qb.x,qb.z)-.232f,-.02f,.02f)-(l2(qb.x,qb.z)-.232f),max(fabsf(qb.y)-.035f,0.f))-.012f,CAPM);}
void basket(V w,H&h,bool det){V p=ry(w-bP,bRot);F bd=len(p-V(0,.12f,0))-.5f;if(bd>.2f){U(h,bd,BASK);return;}F r=l2(p.x,p.z),R=.235f+.16f*p.y;F an=atan2f(p.z,p.x);
 F o=max(r-R,fabsf(p.y-.1f)-.13f)*.9f,in=max(r-R+.03f,-(p.y+.0f));F d=max(o,-in);if(det||d<.03f)d+=.007f*sinf(an*26+3.14159f*floorf(p.y*26))*fabsf(sinf(p.y*82));U(h,d,BASK);
 U(h,tor(p-V(0,.235f,0),.272f,.021f)+.005f*sinf(an*40),BASK);V q{p.x,p.z,p.y-.22f};F t=max(l2(l2(q.x,q.z)-.26f,q.y)-.018f,-(p.y-.2f));U(h,t+.003f*sinf(p.y*70+p.x*50),BASK);
 if(fNote){V n=rz(rx(p-V(.0f,.235f,.03f),1.05f),.12f);U(h,box(n,{.125f,.006f+.0f,.16f},.004f)+.006f*sinf(n.x*9)*0,PAPER);}
 for(int i=0;i<nBread;i++)U(h,ell(ry(p-V((i%2?.09f:-.09f),.2f+.05f*(i/2),(i<2?.05f:-.08f)),i*1.3f),{.13f,.075f,.085f}),BREAD);}
F ropeX(F y,F A){return A*sinf(y*.28f+T_*5.2f)*ss(1.5f,-9,y);}
F stoneH(F a,F y,F R){F row=floorf(y/.42f),x=a*R/.8f+.5f*((int)row&1),c=floorf(x),fx=(x-c)*.8f,fy=y-row*.42f;F e=min(min(fx,.8f-fx),min(fy,.42f-fy));return ss(0,.05f,e)*.045f+.02f*noi({x*4,y*7,row});}
bool winHole(F x,F y,F&d){F q=max(fabsf(x)-.62f,max(.92f-y,y-1.9f));F a=l2(x,y-1.9f)-.62f;d=y>1.9f?a:q;return d<0;}
H map(V p,bool det=false){H h{50,0};F r=l2(p.x,p.z);
 if(fRoom){F wd;winHole(p.x,p.y,wd);F w=max(3.2f-r,r-3.75f);if(det&&w<.2f)w-=(r<3.45f?stoneH(atan2f(p.x,p.z),p.y,3.2f):0);F hole=p.z>0?max(wd,-10.f):50;w=max(w,-hole);U(h,w,STONE);
  // caixilho
  if(p.z>2.5f){F fr=max(fabsf(wd-.05f)-.06f,fabsf(p.z-3.16f)-.08f);U(h,fr-.01f,WOOD);U(h,box(p-V(0,.88f,3.35f),{.78f,.05f,.42f},.02f),WOOD);}
  U(h,p.y,WOOD);U(h,4.2f+.0f-p.y,WOOD);for(int i=-1;i<2;i++)U(h,box(p-V(i*1.8f,4.05f,0),{.12f,.16f,4},.02f),WOOD);
  // forno
  V o=ry(p-V(-1.75f,0,-1.95f),-.62f);F ob=len(o-V(0,.8f,0))-1.6f;if(ob<.3f){F dm=ell(o-V(0,.75f,0),{.98f,.95f,.85f});dm=smin(dm,cyl(o-V(0,.4f,0),.95f,.4f,.05f),.1f);dm=min(dm,cyl(o-V(0,2.4f,-.3f),.26f,1.6f,.02f));F ho=max(max(fabsf(o.x)-.36f,o.y-1.02f-.12f*cosf(o.x*4)),max(.62f-o.y,.05f-o.z));dm=max(dm,-ho);if(det)dm-=.012f*noi(o*9);U(h,dm,CLAY);
   F ar=max(max(fabsf(o.x)-.46f,o.y-1.14f-.12f*cosf(o.x*4)),max(.55f-o.y,max(o.z-.98f,.62f-o.z)));ar=max(ar,-max(fabsf(o.x)-.36f,o.y-1.02f-.12f*cosf(o.x*4)));U(h,ar,STONE);
   for(int i=0;i<3;i++)U(h,ell(o-V(-.2f+i*.2f,.72f+.05f*sinf(T_*9+i*2),.3f),{.12f,.17f+.06f*sinf(T_*11+i*3),.1f}),FIRE);U(h,box(o-V(0,.64f,.35f),{.34f,.03f,.3f},.01f),FIRE);}else U(h,ob,CLAY);
 }
 if(fTable){V q=p-V(1.55f,0,-1.5f);F tb=len(q-V(0,.4f,0))-1.6f;if(tb<.3f){U(h,box(q-V(0,.78f,0),{.95f,.045f,.62f},.02f)+(det?.004f*noi({q.x*3,1,q.z*40}):0),WOOD);for(int i=0;i<4;i++)U(h,box(q-V(i&1?.8f:-.8f,.37f,i&2?.48f:-.48f),{.06f,.37f,.06f},.02f),WOOD);
   if(!fPaper){U(h,ell(q-V(-.62f,.9f,-.2f),{.2f,.11f,.13f}),BREAD);U(h,ell(q-V(-.42f,.89f,-.42f),{.18f,.1f,.12f}),BREAD);}else{if(!SEMP)U(h,box(q-V(0,.828f,.0f),{.215f,.004f,.29f},.003f),PAPER);U(h,ell(q-V(-.25f,.9f,.5f),{.22f,.12f,.14f}),BREAD);}
   V c=q-V(fPaper?.30f:.7f,.9f,fPaper?-.36f:-.35f);U(h,cyl(c,.05f,.11f,.012f),CANDLE);U(h,ell(c-V(.006f*sinf(T_*13),.165f,0),{.018f,.05f+.008f*sinf(T_*17),.018f}),FLAME);U(h,cyl(c-V(0,-.1f,0),.1f,.012f,.008f),METAL);}else U(h,tb,WOOD);}
 if(fTrap){V q=p-V(.35f,0,.95f);U(h,box(q-V(0,.03f,0),{.6f,.05f,.5f},.015f),WOOD);for(int i=-1;i<2;i+=2)U(h,box(q-V(i*.4f,.085f,0),{.05f,.012f,.5f},.008f),METAL);
   for(int k=0;k<2;k++){V c=ry(q-V(0,.125f,0),k?.75f:-.75f);F X=cl(roundf(c.x/.1f),-6,6);V e=c-V(X*.1f,0,0);if((int)X&1)U(h,l2(l2(max(fabsf(e.x)-.035f,0.f),e.y)-.032f,e.z)-.0125f,CHAIN);else U(h,l2(l2(max(fabsf(e.x)-.035f,0.f),e.z)-.032f,e.y)-.0125f,CHAIN);}U(h,box(q-V(0,.16f,.0f),{.075f,.03f,.085f},.015f),METAL);U(h,l2(l2(q.x,q.z+.1f)-.05f,q.y-.16f)-.014f,CHAIN);}
 if(fRope){F X=shot==13?.27f+.004f*sinf(T_*40):ropeX(p.y,ropeA);F d=(l2(p.x-X,p.z-4.02f)-.026f);d+=.005f*sinf(p.y*60+atan2f(p.z-4.02f,p.x-X)*2);d=max(d,p.y-2.7f);if(shot==1)d=max(d,bP.y+.45f-p.y);U(h,d*.7f,ROPE);}
 if(fExt){F w=max(r-3.7f,p.y-4.2f);F wd;winHole(p.x,p.y,wd);
  if(w<.3f){w-=stoneH(atan2f(p.x,p.z),p.y,3.7f)*(det?1.3f:1.f)-.03f;}if(p.z>0)w=max(w,-max(wd,3.0f-p.z));U(h,w*.9f,STONE);if(p.z>0)U(h,max(wd+.02f,fabsf(p.z-3.05f)-.05f),WIN);
  F rr=r-(5.0f-(p.y-4.0f)*.62f);U(h,max(rr*.84f,3.95f-p.y),ROOF);U(h,cap(p,{0,2.75f,3.6f},{0,2.75f,4.25f},.07f),WOOD);U(h,box(p-V(0,.86f,3.8f),{.8f,.06f,.25f},.03f),STONE);
  // janelinhas mais abaixo
  F yy=p.y+10;F k=roundf(yy/11);if(k<=0){V q=p-V(k*0+((int)k&1?1.5f:-1.5f),-10+k*11,3.38f);U(h,box(q,{.3f,.55f,.28f},.05f),((int)k&1)?DARK:WIN);}
  F cd=p.y+46-5.5f*noi({p.x*.07f+T_*.05f,0,p.z*.07f})-2.2f*noi({p.x*.2f,T_*.08f,p.z*.2f});U(h,cd*.8f,CLOUD);}
 if(fShape){V q=p-V(ropeX(shapeY,ropeA)*1.05f,shapeY,4.1f);F bd=len(q)-1.5f;if(bd>.4f)U(h,bd,DARK);else{q=ry(q,T_*.9f);F w=.10f*sinf(T_*9+q.y*5);F a=ell(q-V(0,.35f,0),{.30f,.42f,.28f});a=smin(a,ell(q-V(.16f,-.25f,.05f),{.46f,.42f,.34f}),.16f);a=smin(a,ell(q-V(-.34f,-.12f,-.08f),{.26f,.5f,.2f}),.14f);
  a=smin(a,cap(q,{.35f,-.35f,0},{.85f,-.62f+w,.12f+w},.09f),.16f);a=smin(a,cap(q,{-.35f,-.4f,0},{-.62f,-.95f+w,-.15f-w},.08f),.16f);a+=.045f*sinf(q.x*11+q.y*4)*sinf(q.z*9+q.y*7)+.10f*(noi(q*3.1f)-.5f);U(h,a*.6f,DARK);}}
 if(fBask)basket(p,h,det);
 if(fDavi)davi(p,h);
 if(fFall)U(h,ell(rz(p-V(.75f,fallY,.9f),fallY*3),{.17f,.095f,.11f}),BREAD);
 if(fKnife){V q=ry(p-dP,dYaw);V k=q-(hR+V(-.02f,.02f,.1f));k=ry(k,1.0f);U(h,cap(k,{0,0,-.08f},{0,0,.05f},.022f),WOOD);U(h,max(box(k-V(0,.0f,.22f),{.007f,.045f,.17f},.002f),(k.z-.39f)+max(-k.y,-.045f)*1.2f)*.8f,METAL);}
 return h;}
V nor(V p,F e){const F k=.5773f;V a{k,-k,-k},b{-k,-k,k},c{-k,k,-k},d{k,k,k};return nrm(a*map(p+a*e,true).d+b*map(p+b*e,true).d+c*map(p+c*e,true).d+d*map(p+d*e,true).d);}
F sha(V p,V l,F mx,F k){F r=1,t=.03f;for(int i=0;i<26&&t<mx;i++){F d=map(p+l*t).d;if(d<.0015f)return 0;r=min(r,k*d/t);t+=cl(d,.025f,.5f);}return cl(r);}
F ao(V p,V n){F o=0,s=1;for(int i=1;i<=4;i++){F h=.045f*i;o+=(h-map(p+n*h).d)*s;s*=.7f;}return cl(1-2.6f*o);}
V sky(V d){F y=d.y;V c=mix({.035f,.06f,.15f},{.008f,.014f,.05f},cl(y*1.4f+.15f));c=c+V(.05f,.07f,.14f)*expf(-fabsf(y+.05f)*5);V m=nrm({-.32f,.30f,-.9f});F k=dot(d,m);
 F md=ss(.9955f,.9962f,k);c=c+V(.75f,.85f,1.f)*(md*(.75f+.35f*noi(d*26)))+V(.25f,.35f,.6f)*powf(max(k,0.f),60)*.7f+V(.1f,.15f,.3f)*powf(max(k,0.f),8)*.35f;
 V s=d*130;F h=hs(floorf(s.x),floorf(s.y),floorf(s.z));if(h>.9965f&&!md){V f{s.x-floorf(s.x)-.5f,s.y-floorf(s.y)-.5f,s.z-floorf(s.z)-.5f};c=c+V(.8f,.9f,1)*ss(.32f,.05f,len(f))*(.5f+.5f*sinf(T_*2+h*9000));}return c;}
V alb(int m,V p,V n,F&sp,F&gl,F&em){sp=.08f;gl=16;em=0;switch(m){
 case SKIN:case ARMS:{sp=.16f;gl=22;V c{.62f,.36f,.22f};if(m==SKIN){V q=headL(rx(ry(p-dP,dYaw),leanX));F ck=expf(-powf((fabsf(q.x)-.12f)*12,2)-powf((q.y-1.39f)*13,2))*(q.z>0);c=mix(c,{.72f,.27f,.18f},ck*.45f);F ns=expf(-dot(q-V(0,1.415f,.29f),q-V(0,1.415f,.29f))*260);c=mix(c,{.7f,.27f,.18f},ns*.4f);}return c;}
 case HAIR:sp=.14f;gl=12;return V(.075f,.04f,.025f)*(.8f+.5f*noi(p*60));case CAPM:return V(.83f,.78f,.68f)*(.9f+.12f*noi(p*30));
 case EYE:{sp=1.1f;gl=140;V q=headL(rx(ry(p-dP,dYaw),leanX));F s=q.x>0?1:-1;V e=nrm(q-V(s*.088f,1.478f,.178f));F k=dot(e,nrm(look));if(k>.972f)return{.004f,.004f,.004f};if(k>.905f)return mix(V(.09f,.045f,.018f),V(.30f,.16f,.05f),ss(.96f,.91f,k));if(k>.893f)return{.03f,.015f,.01f};return{.9f,.88f,.84f};}
 case SHIRT:return V(.17f,.24f,.30f)*(.85f+.3f*noi(p*55));case APRON:return V(.76f,.68f,.55f)*(.85f+.2f*noi(p*50))*(.8f+.3f*fbm(p*5));
 case STONE:{F a=atan2f(p.x,p.z),R=l2(p.x,p.z);F row=floorf(p.y/.42f),x=a*(R<3.45f?3.2f:3.7f)/.8f+.5f*((int)row&1);F v=hs(floorf(x),row,3);F h=stoneH(a,p.y,R<3.45f?3.2f:3.7f);V c=mix(V(.30f,.27f,.25f),V(.42f,.36f,.31f),v);c=c*(.55f+.45f*ss(.0f,.045f,h))*(.75f+.5f*fbm(p*3));return c;}
 case WOOD:{F g=fbm({p.x*22,p.y*3,p.z*2});V c=mix(V(.17f,.085f,.04f),V(.33f,.18f,.09f),g);if(p.y<.02f){F pl=p.x/.38f,f=pl-floorf(pl);c=c*(.75f+.4f*hs(floorf(pl),1,2))*(f<.03f||f>.97f?.3f:1);}sp=.12f;return c;}
 case CLAY:return mix(V(.42f,.2f,.12f),V(.6f,.34f,.2f),fbm(p*4))*(p.y>1.6f?.7f:1);case FIRE:em=1;return V(3.4f,1.15f,.22f)*(.8f+.4f*noi(p*12+V(0,-T_*5,0)));
 case ROPE:return V(.52f,.37f,.2f)*(.7f+.5f*noi(p*40));case BASK:sp=.14f;return V(.50f,.29f,.12f)*(.65f+.6f*noi(p*V(35,60,35)));
 case BREAD:{F f=fbm(p*7);sp=.15f;return mix(V(.42f,.17f,.05f),V(.78f,.47f,.2f),f*.8f+.25f*(n.y<.3f));}case PAPER:return V(.92f,.84f,.66f)*(.88f+.16f*fbm(p*9));
 case METAL:sp=1.2f;gl=60;return{.3f,.31f,.34f};case CHAIN:sp=.9f;gl=30;return{.16f,.15f,.15f};case CLOUD:return{.40f,.48f,.68f};case ROOF:{F k=sinf(p.y*9)*.5f+.5f;return V(.22f,.09f,.11f)*(.6f+.6f*k)*(.8f+.4f*noi(p*4));}
 case DARK:return shot==12?V(.055f,.05f,.075f):V(.03f,.028f,.035f);case MOUTH:return{.12f,.02f,.02f};case CANDLE:em=.35f;return{.9f,.75f,.5f};case FLAME:em=1;return{4.f,2.1f,.6f};case QUILL:return{.9f,.9f,.9f};case WIN:em=1;return V(1.9f,.95f,.3f)*(.8f+.2f*sinf(T_*7+p.y));}
 return{1,0,1};}
V render(V o,V d){F t=.02f,mx=fExt?150:16;H h{0,0};bool hit=false;for(int i=0;i<(fExt?190:110);i++){h=map(o+d*t);if(h.d<.0009f*t+.0004f){hit=true;break;}t+=h.d*.92f;if(t>mx)break;}
 V S=sky(d);if(!hit)return S;V p=o+d*t,n=nor(p,max(.0012f,.0009f*t));F sp,gl,em;V a=alb(h.m,p,n,sp,gl,em);V c;if(em>=1)c=a;else{F A=ao(p,n);V v=d*-1;
 V amb=fExt?mix(V(.035f,.045f,.09f),V(.10f,.13f,.24f),n.y*.5f+.5f):mix(V(.050f,.030f,.026f),V(.045f,.055f,.095f),n.y*.5f+.5f);c=a*amb*(A*1.5f);
 auto L=[&](V l,V col,F s){F nl=max(dot(n,l),0.f);F w=(h.m==SKIN||h.m==ARMS)?.22f:0;nl=max((dot(n,l)+w)/(1+w),0.f);V hv=nrm(l+v);V r=a*col*(nl*s);r=r+col*(sp*powf(max(dot(n,hv),0.f),gl)*s*nl);if(w)r=r+V(.5f,.08f,.03f)*col*(max(0.f,w-fabsf(dot(n,l)))*.35f*s);c=c+r;};
 V ml=nrm(fExt?V(-.55f,.5f,.75f):V(.12f,.42f,1.f));{F s=moonI*(dot(n,ml)>-.2f?sha(p+n*.01f,ml,fExt?14:5,14):0);L(ml,V(.34f,.48f,.9f)*(fExt?1.05f:1.1f),s);}
 if(fRoom&&ovI>0){V q=V(-1.15f,1.0f,-1.05f)-p;F dd=len(q);V l=q*(1/dd);F fl=.88f+.08f*sinf(T_*9)+.06f*sinf(T_*15.7f);F s=sha(p+n*.012f,l,dd-.1f,9)*fl*ovI;L(l,V(5.6f,2.25f,.68f)*(1/(1+dd*dd*.75f)),s);}
 if(keyI>0){V q=keyP-p;F dd=len(q);V l=q*(1/dd);F s=sha(p+n*.012f,l,dd-.05f,7)*keyI;L(l,keyC*(1/(.4f+dd*dd)),s);}
 F fr=powf(1-max(dot(n,v),0.f),3.2f);V rim=fExt?V(.10f,.15f,.3f):V(.20f,.27f,.5f);if(h.m<=APRON||h.m==ARMS||h.m==BREAD)c=c+rim*(fr*A*.75f);if(em>0)c=c+a*em;}
 if(fExt){F fy=p.y;F k=1-expf(-max(0.f,t-6)*.011f);k=max(k,ss(-14,-42,fy)*.88f);V fc=mix(V(.045f,.065f,.14f),V(.11f,.15f,.29f),ss(-20,-44,fy));c=mix(c,h.m==CLOUD?mix(c,fc,.35f):fc,h.m==CLOUD?1-expf(-t*.012f):k);if(h.m==CLOUD)c=mix(c,S,ss(60,150,t));}
 else c=mix(c,V(.06f,.035f,.03f),1-expf(-t*.03f));return c;}
F ts[20],D;
F lerp(F a,F b,F k){return a+(b-a)*k;}F io(F k){k=cl(k);return k*k*(3-2*k);}
bool blink(F t){F m=fmodf(t,2.7f);return m>2.55f;}
void scene(F t){T_=t;int i=13;while(i>0&&t<ts[i])i--;F s=ts[i];u=t-s;F dur=(i<13?ts[i+1]:D)-s;
 fRoom=fDavi=fBask=fExt=fTable=fTrap=fKnife=fShape=fNote=fFall=fRope=fPaper=false;dYaw=hYaw=hPit=hRol=leanX=0;lid=.55f;brow=0;browUp=0;mou=0;look={0,0,1};hR={.3f,.45f,.12f};hL={-.3f,.45f,.12f};nBread=0;bRot=.3f;ovI=moonI=1;keyI=0;exp_=1;ropeA=0;fov=48;shot=i;
 switch(i){
 case 0:{fRoom=fDavi=fBask=fNote=true;F k=io((u+.3f)/1.2f);dP={0,0,2.05f};leanX=-.10f;bP={0,lerp(.72f,.93f,k),3.12f};bRot=.35f+.12f*sinf(t*2.2f)*(1-k*.6f);F w=io((u-1.1f)/.5f);lid=lerp(.5f,1.15f,w);browUp=.03f*w;brow=-1.2f*w;mou=.55f*w;look=nrm({0,-.42f,1});hPit=.16f-.05f*w;hR={.26f,.93f,.52f};hL={-.26f,.93f,.52f};camP={lerp(.32f,.12f,u/dur),1.52f,lerp(4.75f,4.25f,u/dur)};camT={0,1.16f,2.2f};fov=52;keyP={.55f,1.42f,3.7f};keyC={1.1f,.85f,.68f};keyI=1.25f;break;}
 case 1:{fExt=fBask=fRope=true;F k=u/dur;nBread=4;bP={0,lerp(.6f,-13.5f,io(k*.98f)),4.02f};bRot=t*.4f;ropeA=0;camP=mix(V(7.5f,3.2f,17.f),V(4.6f,-6.5f,13.5f),io(k));camT=mix(V(0,2.6f,1),V(0,-13.5f,2.5f),io(k));fov=54;exp_=.62f;break;}
 case 2:{fRoom=fDavi=fTable=fTrap=true;F k=u/dur;dP={-.25f,0,-.25f};dYaw=.12f;hPit=.30f;hYaw=-.25f;look=nrm({.2f,-.5f,1});lid=.5f;brow=.4f;hR={.2f,.72f,.3f};hL={-.2f,.72f,.3f};camP=mix(V(1.05f,2.15f,2.72f),V(.85f,1.75f,2.5f),io(k));camT=mix(V(-.1f,.95f,-.1f),V(.12f,.55f,.35f),io(k));fov=58;keyP={1.2f,2.8f,2.2f};keyC={1.1f,1.0f,1.f};keyI=1.1f;break;}
 case 3:{fRoom=fTable=fBask=true;fNote=t>ts[14];bP={1.5f,.83f,-1.4f};bRot=.5f;F k=u/dur;camP=mix(V(1.35f,2.05f,-.45f),V(1.42f,1.72f,-.75f),io(k));camT={1.5f,.95f,-1.42f};fov=50;keyP={1.9f,2.0f,-.8f};keyC={1.5f,1.0f,.6f};keyI=1.1f;break;}
 case 4:case 6:case 7:case 8:{fTable=fPaper=true;fRoom=true;F z=i==4?lerp(1.12f,1.0f,u/dur):i==6?.86f:lerp(1.02f,.96f,u/dur);z=1.12f;camP={1.55f,.832f+z,-1.42f};camT={1.55f,0,-1.4201f};fov=50;keyP={1.85f,1.25f,-1.86f};keyC={2.1f,1.15f,.45f};keyI=.40f;ovI=.8f;moonI=.6f;break;}
 case 5:{fRoom=fDavi=true;dP={0,0,-.1f};F k=u/dur;F e=io((u-.15f)/.25f);lid=lerp(.5f,1.2f,e);browUp=.035f*e;brow=-1.3f*e;mou=.35f*e;F sd=sinf(floorf(u*1.7f)*2.4f)*.55f;look=nrm({u>.9f?sd:0,0,1});hYaw=u>.9f?-sd*.3f:0;camP=mix(V(.22f,1.5f,1.42f),V(.1f,1.48f,1.12f),io(k));camT={0,1.38f,0};fov=46;keyP={.8f,1.9f,1.2f};keyC={.55f,.7f,1.1f};keyI=1.2f;ovI=1.25f;break;}
 case 9:{fRoom=fDavi=true;F k=u/dur;dP={0,0,lerp(.2f,-.35f,io(k))};lid=1.1f;browUp=.03f;brow=-1.2f;look=nrm({0,-.1f,1});hRol=.06f;mou=.15f;hR={.24f,1.02f,.33f};hL={-.2f,.98f,.33f};camP={-.35f,1.2f,1.75f};camT={0,1.3f,0};fov=48;keyP={-.7f,.75f,1.1f};keyC={1.2f,.75f,.45f};keyI=.75f;break;}
 case 10:{fRoom=fDavi=fFall=fRope=true;F f=cl((u-.55f)/.38f);fallY=max(.1f,1.0f-f*f*.9f);F k=io((u-1.0f)/2.6f);dP={0,0,lerp(.35f,2.3f,k)};F st=sinf(t*8)*(k>0&&k<1);dP.y=fabsf(st)*.03f;hRol=st*.02f;leanX=lerp(0,-.16f,io((u-3.1f)/1.f));hPit=lerp(0,.28f,io((u-3.1f)/1.f));hR={.3f,lerp(.6f,.98f,k),lerp(.12f,.4f,k)};hL={-.3f,lerp(.6f,.98f,k),lerp(.12f,.4f,k)};camP=mix(V(.55f,1.75f,-2.5f),V(.3f,1.75f,-.1f),io(u/dur));camT=mix(V(.15f,1.15f,1.5f),V(0,1.45f,3.4f),io(u/dur));fov=56;keyI=0;moonI=1.6f;break;}
 case 11:case 12:{fExt=fRope=true;F a=i==11?u:t-ts[11];ropeA=.35f+.45f*io(a/2);camP={.35f*sinf(t*.7f),2.0f,5.0f-.0f*a};camT={0,-20,4.6f};fov=62;exp_=.60f;if(i==12){fShape=true;shapeY=lerp(-10.5f,-3.6f,u/dur);camP.x+=.05f*sinf(t*21);}break;}
 default:{fRoom=fDavi=fRope=fKnife=true;ropeA=0;dP={-.24f,0,2.55f};leanX=-.08f;lid=.95f;brow=.9f;browUp=.005f;mou=.1f;F tr=.006f*sinf(t*31);look=nrm({.35f,-.3f,1});hPit=.08f;hYaw=-.22f;hR={.24f+tr,1.02f,.74f};hL={-.22f,.93f,.6f};camP=mix(V(.25f,1.62f,6.1f),V(.2f,1.55f,5.6f),io(u/dur));camT={0,1.24f,3.0f};fov=38;keyP={.9f,2.1f,4.6f};keyC={.6f,.72f,1.1f};keyI=1.3f;break;}}
 if(blink(t)&&lid<.9f)lid=-.9f;}
int main(int c,char**v){int W=atoi(v[2]),Hh=atoi(v[3]);F fps=atof(v[4]);FILE*f=fopen(v[1],"r");fscanf(f,"%f",&D);for(int i=0;i<15;i++)fscanf(f,"%f",&ts[i]);fclose(f);
 bool stills=string(v[5])=="s";vector<F> tt;if(stills)for(int i=6;i<c;i++)tt.push_back(atof(v[i]));else{int a=atoi(v[6]),b=atoi(v[7]);for(int i=a;i<b;i++)tt.push_back((i+.5f)/fps);}
vector<unsigned char>o(W*Hh*3);for(F t:tt){scene(t);V fw=nrm(camT-camP),up=fabsf(fw.y)>.98f?((shot==11||shot==12)?V(0,0,1):V(0,0,-1)):V(0,1,0);V rt=nrm(cross(fw,up)),uu=cross(rt,fw);F k=tanf(fov*.5f*3.14159f/180);
  static vector<V> A(W*Hh);auto smp=[&](F x,F y){F X=(x-W*.5f)/(Hh*.5f)*k,Y=-(y-Hh*.5f)/(Hh*.5f)*k;V c=render(camP,nrm(fw+rt*X+uu*Y))*(exp_*1.02f);auto tm=[](F a){a=max(min(a,9.f),0.f);a=(a*(2.51f*a+.03f))/(a*(2.43f*a+.59f)+.14f);return cl(powf(a,1/2.2f));};return V(tm(c.x),tm(c.y),tm(c.z));};
  #pragma omp parallel for schedule(dynamic,4)
  for(int y=0;y<Hh;y++)for(int x=0;x<W;x++)A[y*W+x]=smp(x+.5f,y+.5f);
  #pragma omp parallel for schedule(dynamic,4)
  for(int y=0;y<Hh;y++)for(int x=0;x<W;x++){V c=A[y*W+x];F e=0;for(int q=0;q<4;q++){int X=min(max(x+(q==0)-(q==1),0),W-1),Y=min(max(y+(q==2)-(q==3),0),Hh-1);V g=A[Y*W+X]-c;e=max(e,max(fabsf(g.x),max(fabsf(g.y),fabsf(g.z))));}
   if(e>.10f)c=(c+smp(x+.2f,y+.3f)+smp(x+.8f,y+.7f))*(1/3.f);unsigned char*p=&o[(y*W+x)*3];p[0]=c.x*255;p[1]=c.y*255;p[2]=c.z*255;}
  fwrite(o.data(),1,o.size(),stdout);fflush(stdout);}}
