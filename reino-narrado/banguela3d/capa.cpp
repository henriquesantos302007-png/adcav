// Banguela do livro em 3D: dragões e cenas originais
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
enum{SKIN=1,HAIR,EYE,SHIRT,ARMS,HELM,HORN,BOOT,BELT,WOOD,PAPER,COVER,CANDLE,FLAME,GRASS,ROCK,SEA,HUT,ROOF,WIN,MOUTH,CLOUD,STEM,BK=60,DR=100};
struct Dr{bool on=false;V p;F s=1,yaw=0,pit=0,hy=0,hp=0,hr=0,mo=0,lid=.7f,brow=0,fl=0,ad=0;bool teeth=false;V look{0,0,1};int col=0;}dr[3];
int shot;F T_,u,D;F ts[40];
bool fBoy,fGround,fSea,fTable,fOpen,fClosed,fBooks,fHuts,fCloud,ride;
V dP;F bs,dYaw,leanX,hYaw,hPit,hRol,lid,brow,browUp,mou;V look,hR,hL;
F shoreZ,seaY,drop_,bAng,pull;V camP,camT,camU;F fov,exp_;V keyP,keyC,sunD,sunC;F keyI,sunI;int kind;
struct H{F d;int m;};inline void U(H&h,F d,int m){if(d<h.d){h.d=d;h.m=m;}}
V bL(V w){return rx(ry(w-dP,dYaw)*(1/bs),leanX);}
V headL(V p){V q=p-V(0,1.2f,0);q=ry(q,hYaw);q=rx(q,hPit);q=rz(q,hRol);return q+V(0,1.2f,0);}
void boy(V w,H&hh){F bd=len(w-dP-V(0,.95f*bs,0))-1.25f*bs;if(bd>.3f){U(hh,bd,SHIRT);return;}V b=bL(w);H h{50,0};
 F bo=ell(b-V(0,.76f,0),{.23f,.40f,.18f});bo=smin(bo,cap(b,{-.15f,1.02f,0},{.15f,1.02f,0},.085f),.1f);F sk=max(ell(b-V(0,.52f,0),{.30f,.26f,.25f}),b.y-.62f);bo=smin(bo,sk,.05f);U(h,bo,SHIRT);
 {F r=l2(b.x/.262f,b.z/.21f);U(h,max(fabsf(r-1.f)*.2f-.018f,fabsf(b.y-.66f)-.035f),BELT);U(h,box(b-V(0,.66f,.21f),{.045f,.045f,.02f},.01f),HELM);}
 F fur=l2(l2(b.x/1.25f,b.z)-.14f,b.y-1.06f)-.06f;fur+=.018f*sinf(b.x*50+b.y*30)*sinf(b.z*45);U(h,fur*.8f,HAIR+0*BELT);
 if(!ride)for(int i=0;i<2;i++){F s=i?1:-1;U(h,cap(b,{s*.1f,.4f,0},{s*.105f,.08f,0},.075f),BELT);F bt=smin(cyl(b-V(s*.105f,.15f,0),.10f,.12f,.03f),ell(b-V(s*.11f,.055f,.07f),{.095f,.065f,.16f}),.04f);U(h,bt,BOOT);}
 for(int i=0;i<2;i++){F s=i?1:-1;V sh{s*.2f,1.0f,0},ha=i?hR:hL;V md=(sh+ha)*.5f;F Ln=len(ha-sh),bend=sqrtf(max(.02f,.30f*.30f-Ln*Ln*.25f));V e=md+nrm(V(s*.75f,-.75f,-.25f))*bend;
  U(h,smin(cap(b,sh,e,.066f),cap(b,e,e+(ha-e)*.5f,.066f),.03f),SHIRT);U(h,cap(b,e+(ha-e)*.45f,ha,.04f),ARMS);V d=nrm(ha-e);F hd=ell(b-(ha+d*.045f),{.052f,.05f,.056f});for(int k=0;k<4;k++)hd=smin(hd,cap(b,ha+d*.06f+V((k-1.5f)*.025f,0,0),ha+d*.115f+V((k-1.5f)*.028f,-.025f,.01f),.0145f),.01f);hd=smin(hd,cap(b,ha+d*.03f,ha+d*.08f+V(-s*.06f,.025f,.01f),.016f),.012f);U(h,hd,ARMS);}
 V q=headL(b);F bh=len(q-V(0,1.5f,0))-.5f;if(bh>.12f)U(h,bh,SKIN);else{V a{fabsf(q.x),q.y,q.z};
  F hd=ell(q-V(0,1.45f,0),{.225f,.235f,.215f});hd=smin(hd,ell(q-V(0,1.31f,.04f),{.15f,.12f,.15f}),.07f);hd=smin(hd,cap(q,{0,1.05f,-.02f},{0,1.25f,0},.065f),.04f);hd=smin(hd,ell(a-V(.09f,1.375f,.15f),{.07f,.05f,.055f}),.04f);hd=smin(hd,ell(q-V(0,1.405f,.232f),{.028f,.028f,.036f}),.02f);hd=smin(hd,ell(a-V(.228f,1.42f,-.01f),{.03f,.06f,.04f}),.015f);
  hd=max(hd,-(len(a-V(.09f,1.475f,.185f))-.066f));F mo=ell(q-V(0,1.30f-.02f*mou,.185f),{.052f+.012f*mou,.008f+.062f*mou,.055f});hd=max(hd,-(mo-.004f));U(h,hd,SKIN);U(h,mo+.008f,MOUTH);
  F hr=ell(q-V(0,1.5f,-.05f),{.245f,.225f,.225f})+.008f*sinf(q.x*45+q.y*12)*sinf(q.y*28);hr=smin(hr,ell(a-V(.205f,1.4f,-.03f),{.05f,.14f,.09f}),.04f);for(int k=0;k<4;k++)hr=smin(hr,capt(q,{-.12f+k*.08f,1.62f,.15f},{-.14f+k*.085f,1.555f-.02f*(k&1),.232f},.045f,.012f),.02f);U(h,hr*.85f,HAIR);
  F ey=len(a-V(.09f,1.475f,.158f))-.068f;U(h,ey,EYE);F ld=len(a-V(.09f,1.475f,.158f))-.0745f;F lu=max(ld,-(q.y-(1.475f+lid*.07f)-(q.z-.158f)*.15f)),lb=max(ld,q.y-(1.475f-.05f));U(h,min(lu,lb),SKIN);
  F by=1.572f+browUp;U(h,cap(a,{.04f,by-brow*.03f,.218f},{.15f,by+brow*.02f-.01f,.165f},.0145f),HAIR);
  F he=max(ell(q-V(0,1.60f,-.045f),{.262f,.225f,.25f}),1.61f-q.y);U(h,he,HELM);V qb=q-V(0,1.615f,-.045f);U(h,l2(l2(qb.x/1.03f,qb.z)-.252f,qb.y)-.026f,BELT);
  F s1=smin(capt(a,{.22f,1.68f,-.05f},{.37f,1.74f,-.05f},.055f,.042f),capt(a,{.37f,1.74f,-.05f},{.43f,1.92f,-.03f},.042f,.006f),.03f);U(h,s1,HORN);}
 U(hh,h.d*bs,h.m);}
V dBody(const Dr&d,V w){V q=ry(w-d.p,d.yaw)*(1/d.s);return rx(q-V(0,.4f,0),d.pit)+V(0,.4f,0);}
V dHead(const Dr&d,V q){V e=q-V(0,.90f+.27f*d.ad,.04f+.20f*d.ad);e=ry(e,d.hy);e=rx(e,d.hp);return rz(e,d.hr)*(1/(1+.10f*d.ad));}
void dragon(int i,V w,H&hh){const Dr&d=dr[i];int M=DR+i*10;F R=1.05f+.85f*d.ad;F bd=len(w-d.p-V(0,.6f*d.s,0))-R*d.s;if(bd>.25f*d.s){U(hh,bd,M);return;}V q=dBody(d,w);H h{50,0};V a{fabsf(q.x),q.y,q.z};F ad=d.ad;
 F b=ell(q-V(0,.40f,0),{.235f,.29f,.23f});V nk{0,.80f+.27f*ad,.02f+.14f*ad};b=smin(b,capt(q,{0,.55f,-.02f*ad},nk,.11f+.10f*ad,.11f+.03f*ad),.12f);
 F sw=.25f*sinf(T_*2.2f+i);V t1{0,.2f,-.16f},t2{sw*.3f,.09f,-.44f-.1f*ad},t3{.2f+sw,.08f,-.68f-.25f*ad},t4{.36f+sw*1.6f,.17f,-.82f-.45f*ad};b=smin(b,capt(q,t1,t2,.125f,.085f),.08f);b=smin(b,capt(q,t2,t3,.085f,.05f),.03f);b=smin(b,capt(q,t3,t4,.05f,.022f),.02f);
 b=smin(b,ell(a-V(.175f,.17f,.05f),{.11f,.15f,.15f}),.05f);b=smin(b,ell(a-V(.185f,.045f,.15f),{.085f,.05f,.12f}),.03f);for(int k=-1;k<2;k++)b=smin(b,len(a-V(.185f+k*.05f,.04f,.255f))-.034f,.015f);
 b=smin(b,capt(a,{.19f,.52f,.08f},{.2f,.36f,.25f},.055f,.04f),.03f);if(ad>.5f)b+=.012f*(noi(q*22)-.5f);else b+=.003f*(noi(q*30)-.5f);U(h,b,M);
 U(h,ell(q-t4,{.075f,.06f,.03f}),M+4);for(int k=0;k<4;k++){V c{0,.70f-.15f*k+.1f*ad*(k==0),-.15f-.055f*k+(k==3?.04f:0)};U(h,capt(q,c,c+V(0,.05f,-.075f-.05f*ad),.035f,.004f),M+2);}
 // asas
 {F Lw=.50f+.95f*ad;V r=a-V(.10f,.60f,-.15f);r=ry(r,-.35f);r=rz(r,d.fl);F X=r.x/Lw,Y=r.y/Lw;F pl=max(max((Y-.7f*X)*.82f,(-.36f*.9f+ (Y-.0f)*1.f+ .74f*(X-.5f))*.8f),max(-(Y+.28f+.0f*X)*1.f-.0f-(.0f),-(X*.94f+Y*.17f)));pl=max(pl,-(Y+.28f*(1-.93f*X))*.95f);pl=max(pl,.10f-l2(X-.36f,Y+.27f));pl=max(pl,.10f-l2(X-.68f,Y+.18f));F me=max(pl*Lw,fabsf(r.z)-.008f);U(h,me*.7f,M+4);
  F bn=min(capt(r,{0,0,0},{.5f*Lw,.35f*Lw,0},.034f,.024f),capt(r,{.5f*Lw,.35f*Lw,0},{Lw,-.02f*Lw,0},.024f,.008f));bn=min(bn,capt(r,{.5f*Lw,.35f*Lw,0},{.52f*Lw,-.13f*Lw,0},.016f,.006f));U(h,bn,M);}
 // cabeça
 V e=dHead(d,q);F hk=1+.10f*ad;{V A{fabsf(e.x),e.y,e.z};F sn=.10f*ad;
  F c=ell(e,{.255f,.215f,.225f});c=smin(c,ell(e-V(0,-.045f,.19f+sn),{.165f,.095f,.17f+sn}),.08f);c=smin(c,ell(A-V(.15f,-.07f,.10f),{.09f,.07f,.09f}),.05f);c=smin(c,len(A-V(.055f,.02f,.325f+2*sn))-.032f,.025f);c=max(c,-(len(A-V(.058f,.028f,.355f+2*sn))-.016f));F er=.092f-.03f*ad;V ec{.128f,.055f,.155f};c=max(c,-(len(A-ec-V(0,0,.02f))-er));if(ad>.5f)c+=.010f*(noi(e*20)-.5f);
  V j=rx(e-V(0,-.085f,.02f),-d.mo*.62f);F jw=ell(j-V(0,-.045f,.15f+sn),{.14f,.052f,.17f+sn});
  F mi=ell(rx(e-V(0,-.10f,.02f),-d.mo*.31f)-V(0,0,.14f+sn),{.122f,.010f+.085f*d.mo,.155f+sn-.075f*cl(d.mo*2)});U(h,c,M);U(h,jw,M);U(h,mi,M+3);if(d.mo>.2f)U(h,ell(j-V(0,-.012f,.17f+sn),{.065f,.022f,.12f+sn}),M+6);
  if(d.teeth)for(int k=0;k<6;k++){F f=k*.27f;V tp{.125f*cosf(f*.95f-.0f),0,.13f+sn+(.17f+sn)*.86f*sinf(f)};U(h,capt(A,V(tp.x,-.10f,tp.z),V(tp.x,-.175f,tp.z+.008f),.02f,.003f),M+5);V jj{fabsf(j.x),j.y,j.z};U(h,capt(jj,V(tp.x*.85f,-.02f,tp.z*.9f),V(tp.x*.85f,.045f,tp.z*.9f),.017f,.003f),M+5);}
  U(h,len(A-ec)-er+.004f,M+1);F ld=len(A-ec)-er-.003f;F ly=ec.y+d.lid*er;F lu=max(ld,-(e.y-ly-(e.z-ec.z)*.12f-d.brow*(A.x-ec.x)*.8f)),lb=max(ld,e.y-(ec.y-er*.72f));U(h,min(lu,lb),M);
  F hn=smin(capt(A,{.12f,.17f,-.06f},{.17f+.05f*ad,.29f+.10f*ad,-.13f-.1f*ad},.042f,.028f),capt(A,{.17f+.05f*ad,.29f+.10f*ad,-.13f-.1f*ad},{.16f+.09f*ad,.37f+.26f*ad,-.10f-.16f*ad},.028f,.004f),.02f);U(h,hn,M+2);
  V f=rz(A-V(.23f,.02f,-.06f),.45f);f=ry(f,.6f);U(h,ell(f-V(.09f,0,0),{.12f,.055f,.014f})*.8f,M+4);}
 (void)hk;U(hh,h.d*d.s*.88f,h.m);}
F gnd(F x,F z){F y=.10f*noi({x*.9f,0,z*.9f})+.02f*noi({x*6,1,z*6});F k=ss(shoreZ,shoreZ-2.2f,z);return y-drop_*k;}
F wav(F x,F z){return .10f*sinf(x*.55f+T_*1.1f)+.07f*sinf(z*.8f-T_*1.4f+x*.3f)+.10f*(noi({x*.8f+T_*.3f,T_*.4f,z*.8f})-.5f);}
H map(V p,bool det=false){H h{60,0};
 if(fGround){F g=(p.y-gnd(p.x,p.z));if(det)g-=.02f*noi(p*V(38,10,38));U(h,g*.75f,GRASS);U(h,(ell(p-V(-2.3f,.05f,-1.2f),{.8f,.65f,.6f})-.07f*noi(p*4))*.8f,ROCK);U(h,(ell(p-V(2.6f,0,-1.9f),{1.f,.9f,.7f})-.07f*noi(p*4))*.8f,ROCK);}
 if(fSea)U(h,(p.y-seaY-wav(p.x,p.z)*(det?1:.7f))*.75f,SEA);
 if(fCloud){F cd=p.y+7-3.2f*noi({p.x*.16f+T_*.5f,0,p.z*.16f+T_*.9f})-1.3f*noi({p.x*.45f+T_*.8f,T_*.1f,p.z*.45f+T_*1.4f});U(h,cd*.75f,CLOUD);}
 if(fTable){U(h,p.y+.003f*(det?noi({p.x*3,1,p.z*40}):0),WOOD);
  for(int i=0;i<2;i++){V c=p-(shot==7||shot==10?V(i?1.45f:-1.5f,.5f,-.9f):V(i?1.35f:-1.25f,i?.55f:.4f,-.75f));F hh=i?.55f:.4f;U(h,cyl(c,.13f,hh,.03f)+.006f*sinf(atan2f(c.z,c.x)*7+c.y*3),CANDLE);U(h,ell(c-V(.01f*sinf(T_*13+i),hh+.13f,0),{.04f,.11f+.015f*sinf(T_*17+i*2),.04f}),FLAME);U(h,cyl(c+V(0,hh-.02f,0),.2f,.025f,.015f),HELM);}}
 if(fOpen){V a{fabsf(p.x),p.y,p.z};U(h,box(a-V(.63f,.025f,0),{.66f,.025f,.86f},.01f),COVER);F y=.10f+.055f*sinf(cl(a.x/.62f)*2.6f+.25f);F pg=max(max(a.x-.615f,fabsf(p.z)-.8f),max(p.y-y-.04f,.05f-p.y));if(det)pg+=.002f*sinf(p.y*420)*(p.y<y);U(h,pg*.8f,PAPER);}
 if(fClosed){U(h,box(p-V(0,.03f,0),{.64f,.03f,.88f},.012f),COVER);U(h,box(p-V(.02f,.075f,0),{.58f,.012f,.81f},.004f),PAPER);U(h,cap(p,{-.65f,.1f,-.86f},{-.65f,.1f,.86f},.085f),COVER);V c=rz(p-V(-.64f,.13f,0),bAng);U(h,box(c-V(.64f,.03f,0),{.64f,.028f,.88f},.012f),COVER);V k{fabsf(c.x-.66f),c.y,fabsf(c.z)};U(h,box(k-V(.56f,.05f,.80f),{.075f,.02f,.075f},.012f),HELM);}
 if(fBooks)for(int i=0;i<11;i++){F hh=.52f+.05f*sinf(i*2.3f);V c=p-V((i-5)*.235f,hh,i==10?pull:0);F bd=box(c,{.10f,hh,.36f},.03f);U(h,bd-(det?.006f*(fabsf(fabsf(c.y)-hh*.7f)<.03f):0),BK+i);}
 if(fHuts)for(int i=0;i<4;i++){V c=p-V((i&1?1:-1)*(i<2?1.05f:1.9f),gnd((i&1?1:-1)*1.5f,-.8f),i<2?.1f:-1.5f);c=ry(c,i*.7f-.8f);F sc=.55f;c=c*(1/sc);F bo=box(c-V(0,.42f,0),{.7f,.5f,.55f},.03f);U(h,bo*sc,HUT);F rf=max(fabsf(c.x)*.0f+(c.y-.72f)*.72f+fabsf(c.z)*.69f-.62f,max(fabsf(c.x)-.95f,.62f-c.y));U(h,rf*sc*.9f,ROOF);U(h,box(c-V(.3f,.5f,.55f),{.12f,.14f,.03f},.01f)*sc,WIN);U(h,box(c-V(-.25f,.35f,.55f),{.14f,.32f,.03f},.01f)*sc,BOOT);}
 for(int i=0;i<3;i++)if(dr[i].on)dragon(i,p,h);if(fBoy)boy(p,h);return h;}
V nor(V p,F e){const F k=.5773f;V a{k,-k,-k},b{-k,-k,k},c{-k,k,-k},d{k,k,k};return nrm(a*map(p+a*e,true).d+b*map(p+b*e,true).d+c*map(p+c*e,true).d+d*map(p+d*e,true).d);}
F sha(V p,V l,F mx,F k){F r=1,t=.03f;for(int i=0;i<26&&t<mx;i++){F d=map(p+l*t).d;if(d<.0015f)return 0;r=min(r,k*d/t);t+=cl(d,.025f,.5f);}return cl(r);}
F ao(V p,V n){F o=0,s=1;for(int i=1;i<=4;i++){F h=.045f*i;o+=(h-map(p+n*h).d)*s;s*=.7f;}return cl(1-2.6f*o);}

V sky(V d){F y=d.y;V c;if(kind==2)return V(.022f,.013f,.012f);if(kind==0){c=mix(V(1.05f,.42f,.16f),V(.42f,.17f,.26f),cl(y*3.2f+.05f));c=mix(c,V(.06f,.10f,.22f),cl(y*1.7f-.05f));c=c+V(1.2f,.55f,.15f)*powf(cl(dot(d,sunD)),18)*.6f;F f=fbm({d.x*5+T_*.03f,y*16,d.z*5});c=mix(c,V(.95f,.40f,.28f),ss(.52f,.75f,f)*.55f*ss(.6f,.05f,fabsf(y-.2f)));return c;}
 c=mix(V(.03f,.10f,.13f),V(.005f,.012f,.035f),cl(y*1.5f+.1f));V m=nrm({.30f,.36f,-.9f});F k=dot(d,m);if(kind==1){F md=ss(.9950f,.9957f,k);c=c+V(.85f,.95f,.9f)*(md*(.7f+.35f*noi(d*26)))+V(.2f,.4f,.45f)*powf(cl(k),50)*.6f;
 // aurora
 F ax=atan2f(d.x,-d.z);for(int i=0;i<2;i++){F b=.30f+.17f*i+.09f*sinf(ax*3.1f+T_*.25f+i*2)+.04f*sinf(ax*8-T_*.4f);F v=(y-b);F I=v>0?expf(-v*7.5f):expf(v*45);I*=.45f+.55f*noi({ax*16+T_*.5f,i*3.f,T_*.3f});c=c+mix(V(.05f,.75f,.38f),V(.22f,.25f,.75f),cl(v*4))*(I*.42f);}
 V s=d*130;F h=hs(floorf(s.x),floorf(s.y),floorf(s.z));if(h>.9965f&&!md){V f{s.x-floorf(s.x)-.5f,s.y-floorf(s.y)-.5f,s.z-floorf(s.z)-.5f};c=c+V(.8f,.9f,1)*ss(.32f,.05f,len(f))*.8f;}}return c;}
V dcol(int c,int part){static const V T[3][2]={{{.20f,.52f,.10f},{.74f,.76f,.36f}},{{.018f,.018f,.026f},{.045f,.042f,.055f}},{{.030f,.10f,.085f},{.30f,.36f,.22f}}};return T[c][part];}
V alb(int m,V p,V n,F&sp,F&gl,F&em){sp=.08f;gl=16;em=0;
 if(m>=DR){const Dr&d=dr[(m-DR)/10];int k=(m-DR)%10;V q=dBody(d,p);switch(k){
  case 0:{sp=d.col==1?.55f:.30f;gl=d.col==1?34:28;V c=dcol(d.col,0);V e=dHead(d,q);F bel=ss(.10f,.16f,q.z)*ss(.17f,.13f,fabsf(q.x))*ss(.76f,.70f,q.y)*ss(.12f,.2f,q.y);F ch=ss(-.10f,-.13f,e.y)*ss(.02f,.08f,e.z)*(len(e)<.62f);c=mix(c,dcol(d.col,1)*(.82f+.18f*(sinf(q.y*62)>-.6f)),cl(bel+ch*.8f));F sc=noi(q*26);c=c*(.78f+.42f*sc);if(d.col==0)c=mix(c,V(.10f,.32f,.07f),.7f*ss(.62f,.72f,noi(q*7.5f+V(3,1,2)))*(1-bel));return c;}
  case 1:{sp=1.2f;gl=130;V e=dHead(d,q);F s=e.x>0?1:-1;V c=nrm(e-V(s*.128f,.055f,.155f));F g=dot(c,nrm(d.look));V L=nrm(d.look),df=c-L*g;F sl=l2(df.x*2.1f,df.y*(d.ad>.5f?.75f:1.1f));if(sl<.36f)return{.004f,.004f,.004f};if(g>.62f){F k=ss(.62f,.97f,g);return d.col==0?mix(V(.45f,.22f,.02f),V(1.f,.72f,.12f),k):d.col==1?mix(V(.10f,.28f,.55f),V(.45f,.85f,1.f),k):mix(V(1.6f,.25f,.03f),V(2.6f,1.3f,.15f),k);}if(d.col==2){em=1.6f;return{.8f,.35f,.06f};}return{.88f,.88f,.80f};}
  case 2:sp=.35f;return d.col==1?V(.10f,.10f,.13f):V(.66f,.56f,.38f)*(.7f+.4f*noi(q*30));case 3:return V(.30f,.035f,.05f)*(d.mo>.2f?.45f:1.f);case 6:sp=.5f;return{.75f,.22f,.25f};case 5:sp=.4f;return{.85f,.80f,.62f};
  default:sp=.2f;return(d.col==1?V(.05f,.05f,.075f):d.col==0?V(.62f,.34f,.09f):V(.16f,.13f,.10f))*(.75f+.4f*noi(q*18));}}
 if(m>=BK){static const V B[11]={{.45f,.08f,.06f},{.07f,.2f,.38f},{.38f,.28f,.05f},{.09f,.27f,.12f},{.3f,.09f,.28f},{.42f,.18f,.05f},{.06f,.25f,.28f},{.35f,.05f,.1f},{.16f,.17f,.36f},{.3f,.24f,.12f},{.65f,.42f,.06f}};int i=m-BK;sp=.25f;F hh=.52f+.05f*sinf(i*2.3f);V c=B[i]*(.75f+.4f*noi(p*16));F y=fabsf(p.y-hh)/hh;if(fabsf(y-.7f)<.045f)c=V(.75f,.55f,.18f);if(i==10)em=.12f*pull;return c;}
 switch(m){case SKIN:case ARMS:{sp=.14f;gl=22;V c{.72f,.44f,.31f};if(m==SKIN){V q=headL(bL(p));F ck=expf(-powf((fabsf(q.x)-.125f)*12,2)-powf((q.y-1.375f)*14,2))*(q.z>0);c=mix(c,{.80f,.30f,.22f},ck*.5f);F fr=noi(q*V(95,95,1));c=mix(c,V(.42f,.2f,.1f),ss(.78f,.86f,fr)*.6f*(q.z>.14f&&q.y>1.35f&&q.y<1.43f));}return c;}
 case HAIR:sp=.16f;return V(.52f,.15f,.03f)*(.75f+.5f*noi(p*60));
 case EYE:{sp=1.1f;gl=140;V q=headL(bL(p));F s=q.x>0?1:-1;V e=nrm(q-V(s*.09f,1.475f,.158f));F k=dot(e,nrm(look));if(k>.968f)return{.004f,.004f,.004f};if(k>.88f)return mix(V(.04f,.16f,.08f),V(.16f,.42f,.2f),ss(.96f,.88f,k));return{.9f,.89f,.86f};}
 case SHIRT:return V(.33f,.12f,.07f)*(.8f+.35f*noi(p*55));case HELM:sp=.9f;gl=40;return V(.27f,.26f,.25f)*(.7f+.5f*noi(p*18));case HORN:sp=.3f;return V(.78f,.70f,.54f)*(.7f+.4f*noi(p*25));case BOOT:return{.12f,.07f,.045f};case BELT:return V(.19f,.11f,.06f)*(.7f+.6f*noi(p*30));
 case WOOD:{F g=fbm({p.x*2.2f,p.y*3,p.z*20});V c=mix(V(.13f,.06f,.03f),V(.30f,.15f,.07f),g);F pl=p.z/.62f+.3f,f=pl-floorf(pl);c=c*(f<.02f?.3f:1);sp=.2f;return c;}
 case PAPER:{V c=V(.88f,.78f,.58f)*(.82f+.24f*fbm(p*7));if(fOpen&&n.y>.6f){F r=p.z/.085f,f=r-floorf(r);F ln=noi({p.x*26+floorf(r)*7,floorf(r)*3.f,0});if(f<.32f&&ln>.32f&&fabsf(p.z)<.66f&&fabsf(p.x)>.09f&&fabsf(p.x)<.53f)c=c*.42f;}return c;}
 case COVER:{sp=.3f;return V(.36f,.075f,.045f)*(.65f+.6f*fbm(p*9));}case CANDLE:em=.30f;return{.85f,.72f,.48f};case FLAME:em=1;return{4.f,2.1f,.6f};
 case GRASS:{V c=mix(V(.10f,.17f,.045f),V(.25f,.27f,.08f),fbm(p*2.2f))*(.65f+.6f*noi(p*V(40,8,40)));F k=ss(.85f,.6f,n.y);c=mix(c,V(.17f,.15f,.14f),k);if(kind==1)c=mix(c,V(.20f,.19f,.18f)*(.7f+.5f*noi(p*14)),.75f);return c;}
 case ROCK:return V(.19f,.18f,.18f)*(.5f+.9f*fbm(p*5));case HUT:return V(.26f,.15f,.08f)*(.6f+.5f*noi({p.x*3,p.y*30,p.z*3}));case ROOF:return V(.30f,.22f,.10f)*(.5f+.7f*noi({p.x*40,p.y*8,p.z*8}));case WIN:em=1;return V(2.6f,1.2f,.35f);case MOUTH:sp=0;return{.10f,.015f,.02f};case CLOUD:return{.42f,.52f,.62f};}return{1,0,1};}
V render(V o,V d){bool far_=kind!=2;F t=.02f,mx=far_?110:14;H h{0,0};bool hit=false;for(int i=0;i<(far_?170:120);i++){h=map(o+d*t);if(h.d<.0009f*t+.0004f){hit=true;break;}t+=h.d*.95f;if(t>mx)break;}
 V S=sky(d);if(!hit)return S;V p=o+d*t,n=nor(p,max(.0012f,.0009f*t));F sp,gl,em;V v=d*-1;V c;
 V hz=kind==0?V(.62f,.27f,.17f):kind==1?V(.022f,.075f,.09f):V(.03f,.016f,.012f);
 if(h.m==SEA){F fr=.04f+.96f*powf(1-max(dot(n,v),0.f),5);V r=d-n*(2*dot(d,n));r.y=fabsf(r.y);V deep=kind==0?V(.05f,.06f,.09f):V(.006f,.03f,.04f);c=mix(deep,sky(nrm(r)),fr*.85f);V hv=nrm(sunD+v);c=c+sunC*(powf(max(dot(n,hv),0.f),160)*1.2f*sunI);F nd=map(p+V(0,.18f,0)).d;if(nd<.12f)c=c+V(.25f,.35f,.35f)*(1-nd/.12f)*.5f;}
 else{V a=alb(h.m,p,n,sp,gl,em);if(em>=1)c=a;else{F A=ao(p,n);V am=kind==0?mix(V(.10f,.055f,.04f),V(.17f,.15f,.24f),n.y*.5f+.5f):kind==1?mix(V(.012f,.022f,.025f),V(.05f,.115f,.12f),n.y*.5f+.5f):mix(V(.045f,.026f,.02f),V(.04f,.038f,.055f),n.y*.5f+.5f);c=a*am*(A*1.6f);
 auto L=[&](V l,V col,F s){F w=(h.m==SKIN||h.m==ARMS)?.22f:(h.m>=DR&&(h.m%10==4))?.25f:0;F nl=max((dot(n,l)+w)/(1+w),0.f);V hv=nrm(l+v);c=c+a*col*(nl*s)+col*(sp*powf(max(dot(n,hv),0.f),gl)*s*nl);};
 if(sunI>0){F s=dot(n,sunD)>-.25f?sha(p+n*.012f,sunD,far_?9:5,10)*sunI:0;L(sunD,sunC,s);}
 if(keyI>0){V q=keyP-p;F dd=len(q);V l=q*(1/dd);F s=sha(p+n*.012f,l,min(dd-.05f,8.f),6)*keyI;L(l,keyC*(1/(.4f+dd*dd)),s);}
 if(kind==2)for(int i=0;i<2;i++){V q=(shot==7||shot==10?V(i?1.45f:-1.5f,1.2f,-.9f):V(i?1.35f:-1.25f,i?1.35f:1.0f,-.75f))-p;F dd=len(q);V l=q*(1/dd);F s=dd<.28f?1.f:sha(p+n*.012f,l,dd-.26f,7);L(l,V(2.9f,1.35f,.45f)*(1/(.6f+dd*dd)),s*(.92f+.06f*sinf(T_*11+i*2)));}
 F fr=powf(1-max(dot(n,v),0.f),3.2f);V rim=kind==0?V(.85f,.38f,.2f):kind==1?V(.10f,.40f,.32f):V(.30f,.20f,.16f);if(h.m<=BELT||h.m>=DR)c=c+rim*(fr*A*.65f);if(em>0)c=c+a*em;}}
 F k=1-expf(-max(0.f,t-4)*(kind==0?.016f:kind==1?.020f:.05f));if(fCloud)k=1-expf(-t*.014f);return mix(c,hz,k);}
F lerp(F a,F b,F k){return a+(b-a)*k;}F io(F k){k=cl(k);return k*k*(3-2*k);}F bk(F k){k=cl(k)-1;return 1+2.7f*k*k*k+1.7f*k*k;}bool blink(F t){return fmodf(t,2.9f)>2.76f;}
const int NS=16;enum{POP=NS,MINU,OPEN_,REACT,EYES,DUST};
Dr mini(V p,F s){Dr d;d.on=true;d.p=p;d.s=s;d.fl=.25f+.12f*sinf(T_*5);d.lid=.75f;return d;}
Dr big(V p,F s,int col){Dr d;d.on=true;d.p=p;d.s=s;d.ad=1;d.col=col;d.fl=-.25f+.1f*sinf(T_*1.6f);d.lid=.5f;d.brow=.55f;return d;}
void scene(F t){T_=t;int i=NS-1;while(i>0&&t<ts[i])i--;F s=ts[i];u=t-s;F dur=(i<NS-1?ts[i+1]:D)-s,k=u/dur;shot=i;
 fBoy=fGround=fSea=fTable=fOpen=fClosed=fBooks=fHuts=fCloud=ride=false;for(auto&d:dr)d=Dr();bs=.8f;dP={};dYaw=leanX=hYaw=hPit=hRol=brow=browUp=mou=0;lid=.75f;look={0,0,1};hR={.26f,.55f,.1f};hL={-.26f,.55f,.1f};shoreZ=-3;seaY=-3;drop_=6;bAng=0;pull=0;camU={0,1,0};fov=44;exp_=.72f;keyI=0;kind=0;
 auto dusk=[&]{kind=0;fGround=fSea=true;sunD=nrm({-.55f,.30f,-.78f});sunC={2.3f,1.05f,.45f};sunI=1;keyC={5.f,4.2f,3.6f};keyP={1.6f,2.6f,3.4f};keyI=1.15f;};
 auto night=[&]{kind=1;fGround=fSea=true;shoreZ=-.9f;seaY=-.35f;drop_=2.2f;sunD=nrm({.30f,.42f,-.85f});sunC={.45f,.75f,.75f};sunI=1.1f;keyC={2.0f,2.6f,2.3f};keyP={-1.6f,2.2f,3.2f};keyI=1.3f;exp_=1.25f;};
 auto tab=[&]{kind=2;fTable=true;sunI=0;keyC={2.0f,1.5f,1.1f};keyP={.3f,2.4f,2.6f};keyI=1.0f;exp_=1.15f;};
 if(getenv("CAPA")){night();shot=11;fHuts=false;dr[0]=mini({.02f,.08f,1.15f},.60f);auto&d=dr[0];d.lid=.98f;d.fl=.35f;d.mo=.30f;d.look=nrm({0,.03f,1});d.hr=.10f;dr[2]=big({0,-7.6f,-8.6f},8.4f,2);auto&g=dr[2];g.lid=.40f;g.brow=.95f;g.hp=-.30f;g.look=nrm({0,-.12f,1});g.fl=-1.1f;g.teeth=true;g.mo=.22f;camP={0,.55f,4.0f};camT={0,1.42f,.3f};fov=50;exp_=1.45f;return;}
 switch(i){
 case 0:{night();dr[1]=big({0,.05f,-.6f},1.5f,1);auto&d=dr[1];d.hy=.35f*sinf(t*.9f);d.hp=-.30f;d.fl=lerp(-.9f,.25f,io(u/.9f));d.look=nrm({0,-.12f,1});d.lid=.7f;camP={lerp(.7f,.3f,k),.55f,lerp(4.9f,4.2f,k)};camT={0,1.55f,-.6f};fov=46;break;}
 case 1:{dusk();dr[0]=mini({0,.09f,.3f},.8f);auto&d=dr[0];d.hr=.22f*io(u/.4f);d.look=nrm({.05f,.05f,1});d.lid=blink(t+1.2f)?-.9f:.95f;camP={.25f,.75f,lerp(2.75f,2.45f,k)};camT={0,.60f,.3f};fov=40;break;}
 case 2:{dusk();fBoy=true;dP={-.28f,.06f,-.15f};dYaw=-.25f;look=nrm({.35f,-.75f,1});hPit=-.28f;hYaw=-.25f;lid=.7f;brow=-.7f;browUp=.015f;hR={.30f,.62f,.12f};hL={-.30f,.62f,.12f};dr[0]=mini({.42f,.09f,.45f},.42f);auto&d=dr[0];d.yaw=.35f;d.hp=.45f;d.fl=.3f+.5f*sinf(t*16);d.p.y+=.05f*fabsf(sinf(t*8));d.look=nrm({-.3f,.3f,1});camP={.35f,1.0f,lerp(3.7f,3.4f,k)};camT={.02f,.70f,.1f};fov=44;break;}
 case 3:{tab();fOpen=true;F a=io(u/(ts[MINU]-s)),z=io((t-ts[MINU]+.1f)/.8f);F g=bk((t-ts[POP]+.05f)/.35f);if(t>ts[POP]-.05f){dr[0]=mini({0,.13f,-.05f},max(.02f,.62f*g));auto&d=dr[0];d.fl=.2f+.45f*sinf(t*13)*(1-z);d.hy=.25f*sinf(t*1.6f);d.lid=blink(t)?-.9f:.9f;d.mo=.35f*(1-z);}camP=mix(mix(V(.75f,2.1f,1.9f),V(.25f,1.25f,2.0f),a),V(.0f,1.75f,3.7f),z);camT=mix(V(0,.25f,0),V(0,.48f,-.1f),max(a,z));fov=46;break;}
 case 4:{dusk();fBoy=true;dP={0,.06f,-.1f};hPit=-.22f;look=nrm({0,-.45f,1});lid=.95f;browUp=.02f;brow=-.5f;mou=.25f;hR={.17f,.80f,.42f};hL={-.17f,.80f,.42f};F q=io(u/.35f);dr[0]=mini({0,lerp(.25f,.62f,q),.30f},.40f);auto&d=dr[0];d.fl=.25f+.4f*sinf(t*15);d.hy=.4f*sinf(t*4);d.lid=.95f;camP={.25f,1.05f,lerp(3.0f,2.7f,k)};camT={0,.86f,.1f};fov=40;break;}
 case 5:{dusk();dr[0]=mini({0,.09f,.2f},.9f);auto&d=dr[0];d.mo=lerp(.1f,1.15f,bk((u-.35f)/.3f));d.hp=.10f;d.lid=lerp(.9f,.35f,io((u-.35f)/.3f));d.brow=-.3f;d.look=nrm({0,.1f,1});d.fl=.4f;camP={.12f,.78f,lerp(2.1f,1.65f,io(k*1.3f))};camT={0,.80f,.3f};fov=38;break;}
 case 6:{dusk();fBoy=true;dP={-.42f,.06f,-.25f};dYaw=-.45f;look=nrm({.2f,-.5f,1});hPit=-.12f;brow=1;mou=.35f+.25f*sinf(t*11);lid=.8f;hR={.30f,.95f+.04f*sinf(t*10),.48f};hL={-.30f,.65f,.02f};dr[0]=mini({.42f,.09f,.40f},.62f);auto&d=dr[0];F w=io((u-.35f)/.35f);d.yaw=.35f+(-.95f)*w;d.hp=.25f*w;d.hy=-.3f*w;d.lid=lerp(.7f,-.95f,w);d.fl=.55f;camP={.03f,.95f,lerp(4.1f,3.8f,k)};camT={.03f,.70f,.1f};fov=42;break;}
 case 7:{tab();fClosed=true;bAng=-2.95f*io((t-ts[OPEN_]+.1f)/.6f)*-1;camP={.02f,3.35f,.0f};camT={.02f,0,-.0001f};camU={0,0,-1};fov=42;keyP={.7f,2.3f,-.5f};break;}
 case 8:{dusk();fBoy=true;dP={-.50f,.06f,-.15f};F r=t>ts[REACT]-.05f?1:0;dYaw=-.75f;look=nrm({.1f,-.35f,1});hPit=-.10f;brow=lerp(1.2f,-.8f,r);browUp=.02f*r;mou=r?.08f:.95f+.08f*sinf(t*30);lid=r?.6f:.45f;F sh=r?0:.006f*sinf(t*70);dP.x+=sh;hR={.24f,r?.6f:1.12f,r?.12f:.36f};hL={-.24f,r?.6f:1.12f,r?.12f:.36f};dr[0]=mini({.42f,.09f,.40f},.62f);auto&d=dr[0];d.yaw=.10f;d.lid=r?(u-(ts[REACT]-s)>.25f&&u-(ts[REACT]-s)<.45f?-.9f:.25f):.30f;d.brow=0;d.fl=r?.5f:.2f;d.hr=r?-.18f:0;d.hy=r?0:-.35f;d.mo=r?.0f:.0f;d.look=r?V(0,0,1):nrm({-.5f,.2f,1});camP={-.02f,1.0f,lerp(4.3f,4.0f,k)};camT={-.05f,.76f,.1f};fov=42;break;}
 case 9:{night();fGround=fSea=false;fCloud=true;fBoy=ride=true;F bob=.12f*sinf(t*2.4f);dr[1]=big({0,.2f+bob,0},1.35f,1);auto&d=dr[1];d.yaw=.66f+.1f*sinf(t*.8f);d.pit=-1.02f;d.hp=.80f;d.hy=-.35f;d.fl=-.05f+.55f*sinf(t*4.4f);d.lid=.6f;d.look={0,0,1};bs=.62f;dYaw=d.yaw;V bk_{sinf(-d.yaw)*0,.0f,0};(void)bk_;dP={-.02f,.62f+bob,-.02f};leanX=-.18f;hR={.16f,.78f,.40f};hL={-.16f,.78f,.40f};mou=.35f;lid=1;browUp=.02f;brow=-.5f;camP={lerp(-.5f,.2f,k),lerp(1.3f,1.9f,k),lerp(6.6f,6.0f,k)};camT={.42f,.55f,.3f};fov=46;sunI=1.5f;keyP={-2,2.5f,4.5f};keyC={4.f,4.6f,4.8f};break;}
 case 10:{tab();fBooks=true;pull=.42f*io((u-dur*.55f)/.5f);F a=io(u/(dur*.62f));camP=mix(V(-1.35f,1.05f,2.3f),V(1.05f,.95f,2.35f),a);camT=mix(V(-.95f,.55f,0),V(1.12f,.55f,.1f),a);fov=44;keyP={1.2f,1.1f,1.5f};keyC={3.2f,2.1f,.8f};keyI=.35f+.6f*pull;break;}
 case 11:{night();dr[0]=mini({0,.08f,.55f},.62f);auto&d=dr[0];d.lid=blink(t+.7f)?-.9f:.8f;d.hy=.15f*sinf(t);d.look=nrm({0,.05f,1});F e=io((t-ts[EYES]+.1f)/.5f);dr[2]=big({0,lerp(-10.8f,-7.2f,io(k*1.15f)),-9.5f},8.2f,2);auto&g=dr[2];g.lid=lerp(-.95f,.45f,e);g.hp=-.22f;g.look=nrm({0,-.05f,1});g.fl=-1.1f;camP={.0f,.62f,lerp(3.5f,3.9f,io(k))};camT={0,lerp(.72f,1.35f,io(k)),.3f};fov=48;break;}
 case 12:{night();dr[0]=mini({-.35f,.08f,.75f},.42f);auto&d=dr[0];d.yaw=3.3f;d.hp=.35f;dr[2]=big({0,lerp(-7.2f,-3.6f,io(k*1.2f)),-10.5f},8.2f,2);auto&g=dr[2];g.lid=.55f;g.hp=-.45f;g.hy=.12f*sinf(t*.8f);g.look=nrm({0,-.25f,1});g.fl=lerp(-1.1f,.1f,io(k*1.2f));g.teeth=true;g.mo=.15f;camP={.6f,.55f,lerp(5.2f,5.8f,k)};camT={.0f,2.6f,-2};fov=60;break;}
 case 13:{night();fHuts=true;dr[2]=big({0,lerp(-4.2f,-3.7f,k),-8.2f},8.2f,2);auto&g=dr[2];g.mo=lerp(.1f,1.0f,io((u-.7f)/.6f));g.teeth=true;g.lid=.42f;g.brow=.9f;g.hp=-.62f;g.hy=.15f*sinf(t*1.1f);g.look=nrm({0,-.2f,1});g.fl=.05f+.12f*sinf(t*2);F q=.018f*sinf(t*38)*(u>.7f);camP={-.3f+q,1.15f,lerp(5.0f,4.4f,k)};camT={0,lerp(2.5f,2.9f,k),-3};fov=66;keyP={0,1.2f,2.4f};keyC={2.6f,1.6f,.8f};break;}
 case 14:{night();dr[0]=mini({0,.08f,.55f},.8f);auto&d=dr[0];F e=io((u-.9f)/.4f);d.lid=blink(t)?-.9f:lerp(.45f,.95f,e);d.brow=lerp(-.6f,0,e);d.mo=.45f*e;d.hr=.2f*e;d.fl=.2f+.4f*sinf(t*12)*e;d.look={0,.04f,1};dr[2]=big({1.6f,-6.3f,-8.5f},7.6f,2);auto&g=dr[2];g.lid=.45f;g.brow=-.35f;g.hp=-.25f;g.hy=.1f;g.look=nrm({-.15f,-.2f,1});g.fl=-1.1f;camP={.2f,.72f,lerp(3.1f,2.7f,k)};camT={0,.78f,.4f};fov=46;break;}
 default:{dusk();dr[1]=big({-.60f,.05f,-.55f},.78f,1);auto&b=dr[1];b.yaw=.12f;b.fl=-1.15f+.08f*sinf(t*2);b.lid=.6f;b.look={.05f,-.05f,1};dr[0]=mini({.48f,.08f,.35f},.72f);auto&d=dr[0];d.yaw=-.1f;d.lid=blink(t)?-.9f:.9f;d.hr=.12f*sinf(t*2);d.fl=.3f+.2f*sinf(t*8);if(t>ts[DUST]-.05f){d.p.y+=.12f*fabsf(sinf((t-ts[DUST])*7));d.mo=.5f;}camP={-.02f,.85f,lerp(4.35f,4.1f,k)};camT={-.02f,.80f,0};fov=42;break;}}
 if(fBoy&&blink(t+.5f)&&lid>.5f)lid=-.9f;}
int main(int c,char**v){int W=atoi(v[2]),Hh=atoi(v[3]);F fps=atof(v[4]);FILE*f=fopen(v[1],"r");if(fscanf(f,"%f",&D)!=1)return 1;for(int i=0;i<NS+6;i++)if(fscanf(f,"%f",&ts[i])!=1)return 2;fclose(f);
 bool stills=string(v[5])=="s";vector<F> tt;if(stills)for(int i=6;i<c;i++)tt.push_back(atof(v[i]));else{int a=atoi(v[6]),b=atoi(v[7]);for(int i=a;i<b;i++)tt.push_back((i+.5f)/fps);}
vector<unsigned char>o(W*Hh*3);for(F t:tt){scene(t);{static int ps=-1;static float pb=-9;bool same=shot==7&&ps==7&&bAng==pb;ps=shot;pb=bAng;if(same){fwrite(o.data(),1,o.size(),stdout);fflush(stdout);continue;}}V fw=nrm(camT-camP),up=camU;V rt=nrm(cross(fw,up)),uu=cross(rt,fw);F k=tanf(fov*.5f*3.14159f/180);
  static vector<V> A(W*Hh);auto smp=[&](F x,F y){F X=(x-W*.5f)/(Hh*.5f)*k,Y=-(y-Hh*.5f)/(Hh*.5f)*k;V c=render(camP,nrm(fw+rt*X+uu*Y))*(exp_*1.02f);auto tm=[](F a){a=max(min(a,9.f),0.f);a=(a*(2.51f*a+.03f))/(a*(2.43f*a+.59f)+.14f);return cl(powf(a,1/2.2f));};return V(tm(c.x),tm(c.y),tm(c.z));};
  #pragma omp parallel for schedule(dynamic,4)
  for(int y=0;y<Hh;y++)for(int x=0;x<W;x++)A[y*W+x]=smp(x+.5f,y+.5f);
  #pragma omp parallel for schedule(dynamic,4)
  for(int y=0;y<Hh;y++)for(int x=0;x<W;x++){V c=A[y*W+x];F e=0;for(int q=0;q<4;q++){int X=min(max(x+(q==0)-(q==1),0),W-1),Y=min(max(y+(q==2)-(q==3),0),Hh-1);V g=A[Y*W+X]-c;e=max(e,max(fabsf(g.x),max(fabsf(g.y),fabsf(g.z))));}
   if(e>.10f)c=(c+smp(x+.2f,y+.3f)+smp(x+.8f,y+.7f))*(1/3.f);unsigned char*p=&o[(y*W+x)*3];p[0]=c.x*255;p[1]=c.y*255;p[2]=c.z*255;}
  fwrite(o.data(),1,o.size(),stdout);fflush(stdout);}}
