// Galo Trovao x Tatu Pedreira: animacao 3D original (ray marching em C++).
// g++ -O3 -march=native -ffast-math -fopenmp luta.cpp -o luta
// ./luta W H SPP f0 f1 passo pasta
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <algorithm>
#include <string>
using namespace std;
typedef float F;
struct V{F x,y,z;V(F a=0):x(a),y(a),z(a){}V(F a,F b,F c):x(a),y(b),z(c){}};
V operator+(V a,V b){return V(a.x+b.x,a.y+b.y,a.z+b.z);}V operator-(V a,V b){return V(a.x-b.x,a.y-b.y,a.z-b.z);}
V operator*(V a,V b){return V(a.x*b.x,a.y*b.y,a.z*b.z);}V operator*(V a,F s){return V(a.x*s,a.y*s,a.z*s);}V operator/(V a,V b){return V(a.x/b.x,a.y/b.y,a.z/b.z);}
F dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;}F len(V a){return sqrtf(dot(a,a));}V nrm(V a){return a*(1.f/max(len(a),1e-6f));}
V cross(V a,V b){return V(a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x);}
F cl(F x,F a=0,F b=1){return x<a?a:x>b?b:x;}F mix(F a,F b,F t){return a+(b-a)*t;}V mix(V a,V b,F t){return a+(b-a)*t;}
F ss(F a,F b,F x){F t=cl((x-a)/(b-a));return t*t*(3-2*t);}
F bump(F a,F m,F b,F x){return x<m?ss(a,m,x):1-ss(m,b,x);}
F h1(int n){n=(n<<13)^n;return ((n*(n*n*15731+789221)+1376312589)&0x7fffffff)/2147483648.f;}
F h3(int x,int y,int z){return h1(x*73+y*3571+z*24571);}
F noise(V p){int x=floorf(p.x),y=floorf(p.y),z=floorf(p.z);F a=p.x-x,b=p.y-y,c=p.z-z;a=a*a*(3-2*a);b=b*b*(3-2*b);c=c*c*(3-2*c);
 return mix(mix(mix(h3(x,y,z),h3(x+1,y,z),a),mix(h3(x,y+1,z),h3(x+1,y+1,z),a),b),mix(mix(h3(x,y,z+1),h3(x+1,y,z+1),a),mix(h3(x,y+1,z+1),h3(x+1,y+1,z+1),a),b),c);}
F fbm(V p){return .5f*noise(p)+.25f*noise(p*2.1f)+.13f*noise(p*4.3f)+.07f*noise(p*8.7f);}
F smin(F a,F b,F k){F h=max(k-fabsf(a-b),0.f)/k;return min(a,b)-h*h*k*.25f;}
F sph(V p,V c,F r){return len(p-c)-r;}
F ell(V p,V c,V r){p=p-c;F a=len(p/r),b=len(p/(r*r));return a*(a-1)/max(b,1e-5f);}
F cap(V p,V a,V b,F r1,F r2){V d=b-a;F t=cl(dot(p-a,d)/max(dot(d,d),1e-6f));return len(p-a-d*t)-mix(r1,r2,t);}
V rx(V p,F a){F c=cosf(a),s=sinf(a);return V(p.x,c*p.y-s*p.z,s*p.y+c*p.z);}
V ry(V p,F a){F c=cosf(a),s=sinf(a);return V(c*p.x+s*p.z,p.y,-s*p.x+c*p.z);}
V rz(V p,F a){F c=cosf(a),s=sinf(a);return V(c*p.x-s*p.y,s*p.x+c*p.y,p.z);}
// ---------------- pose: espaco local olha para +x, esquerda = +z
struct Pose{V pos;F yaw=0,pitch=0,sq=1;V hL,hR,fL,fR;F head=0,mouth=0,angry=1,dizzy=0,ball=0,roll=0,glow=0;};
struct Hit{F d;int m;V q;};
enum{GROUND,TEAL,CREAM,RED,YEL,EYE,GLOVE,TAIL,SHELL,TAN,CLAW,CACTUS,ROCK,SASH,DARK,FLOWER,BEAK};
void u(Hit&h,F d,int m,V q){if(d<h.d){h.d=d;h.m=m;h.q=q;}}
V elbow(V a,V b,F L,V hint){V d=b-a;F l=len(d);V m=(a+b)*.5f;if(l>=L)return m;V n=nrm(hint-d*(dot(hint,d)/max(l*l,1e-5f)));return m+n*sqrtf(L*L-l*l)*.5f;}
V toL(V p,const Pose&P){p=p-P.pos;p=ry(p,P.yaw);V c(0,.75f,0);p=rz(p-c,-P.pitch)+c;return p;}
void eyes(Hit&h,V q,V c,F r,F sep,const Pose&P){V m(q.x,q.y,fabsf(q.z));V e=c+V(0,0,sep);u(h,ell(m,e,V(r*.75f,r*1.15f,r)),EYE,V((q.x-c.x)/r,(q.y-c.y)/r,(m.z-sep)/r)+V(P.dizzy*100,0,0));
 // palpebra/sobrancelha
 V a=e+V(r*.55f,r*(1.45f-.75f*P.angry),-r*.9f),b=e+V(r*.15f,r*(1.15f+.55f*P.angry),r*1.05f);u(h,cap(m,a,b,r*.3f,r*.22f),DARK,q);}
Hit galo(V w,const Pose&P){Hit h{1e9f,0,V()};V q=toL(w,P);V c(0,.8f,0);F B=len(q-c)-1.05f;if(B>.5f){h.d=B+.05f;return h;}
 V b=q;b.y/=P.sq;b.x*=sqrtf(P.sq);b.z*=sqrtf(P.sq);
 F body=smin(ell(b,V(0,.78f,0),V(.33f,.36f,.3f)),cap(b,V(.02f,.98f,0),V(.07f,1.32f,0),.2f,.15f),.16f);
 u(h,body,TEAL,b);
 u(h,ell(b,V(.1f,.82f,0),V(.28f,.3f,.22f)),CREAM,b);
 // faixa de campeao na cintura
 {V s=b-V(0,.62f,0);F r=len(V(s.x,0,s.z*1.08f))-.295f;u(h,sqrtf(r*r+s.y*s.y*.35f)-.035f,SASH,b);u(h,ell(b,V(.32f,.63f,0),V(.045f,.085f,.1f)),YEL,b);}
 V k=rz(b-V(.09f,1.42f,0),-P.head);
 u(h,smin(sph(k,V(0,0,0),.225f),cap(k,V(0,-.02f,0),V(-.05f,-.25f,0),.2f,.21f),.1f),CREAM,k);
 {V z(k.x,k.y,fabsf(k.z));F cr=smin(smin(ell(k,V(.12f,.27f,0),V(.09f,.12f,.045f)),ell(k,V(-.02f,.31f,0),V(.1f,.17f,.05f)),.05f),ell(k,V(-.17f,.22f,0),V(.1f,.13f,.045f)),.05f);u(h,cr,RED,k);
 F o=P.mouth;u(h,cap(k,V(.17f,.0f+.02f*o,0),V(.4f,-.02f+.06f*o,0),.085f,.015f),BEAK,k);u(h,cap(k,V(.16f,-.07f-.03f*o,0),V(.31f,-.09f-.13f*o,0),.06f,.015f),BEAK,k);
 u(h,ell(z,V(.17f,-.2f,.04f),V(.045f,.09f,.035f)),RED,k);}
 eyes(h,k,V(.165f,.085f,0),.068f,.085f,P);
 for(int i=0;i<5;i++){F a=(i-2)*.32f;V d=nrm(V(-.75f,.75f+.12f*(2-abs(i-2)),a));V t=V(-.22f,.86f,a*.18f),m=t+d*.36f,e=m+V(-.26f,-.02f-.05f*abs(i-2),a*.3f);
  F f=smin(cap(b,t,m,.05f,.085f),cap(b,m,e,.085f,.02f),.05f);u(h,f,TAIL,V(i,b.y,b.z));}
 for(int s=-1;s<=1;s+=2){V S(.02f,1.0f,s*.25f),H=s>0?P.hL:P.hR;V d=H-S;F l=len(d);if(l>.66f)H=S+d*(.66f/l);V E=elbow(S,H,.68f,V(-.6f,-.5f,s*.6f));
  u(h,smin(cap(b,S,E,.1f,.085f),cap(b,E,H,.085f,.07f),.03f),TEAL,b);u(h,smin(sph(b,H,.12f),sph(b,H+V(.02f,.07f,-s*.05f),.055f),.04f),GLOVE,b);
  V T(0,.5f,s*.13f),G=s>0?P.fL:P.fR;V dd=G-T;l=len(dd);if(l>.68f)G=T+dd*(.68f/l);V K=elbow(T,G,.7f,V(.8f,.1f,s*.2f));
  u(h,ell(b,T,V(.14f,.16f,.12f)),TEAL,b);F lg=smin(cap(q,T,K,.06f,.042f),cap(q,K,G,.042f,.04f),.03f);
  for(int t=-1;t<=1;t++)lg=smin(lg,cap(q,G,G+V(.17f,-.02f,t*.09f),.04f,.025f),.03f);lg=smin(lg,cap(q,G,G+V(-.1f,-.02f,0),.035f,.02f),.03f);u(h,lg,YEL,q);}
 h.d*=.8f;return h;}
F bands(F a){F s=fabsf(sinf(a));return s*s;}
Hit tatu(V w,const Pose&P){Hit h{1e9f,0,V()};
 if(P.ball>.5f){V c=P.pos+V(0,.52f,0);F B=len(w-c)-.55f;if(B>.4f){h.d=B;return h;}V q=ry(w-c,P.yaw);q=rz(q,P.roll);F a=atan2f(q.y,q.x);
  F d=len(q*V(1,1,.95f))-.5f-.018f*(1-powf(fabsf(cosf(a*5)),14.f)*2)*cl(1.4f-fabsf(q.z)*2.4f);u(h,d,SHELL,V(a*5,q.y,q.z));
  u(h,cap(q,V(.35f,.33f,-.05f),V(.47f,.12f,.08f),.07f,.03f),TAN,q);h.d*=.75f;return h;}
 V q=toL(w,P);F B=len(q-V(.05f,.7f,0))-1.0f;if(B>.5f){h.d=B+.05f;return h;}
 V b=q;b.y/=P.sq;b.x*=sqrtf(P.sq);b.z*=sqrtf(P.sq);
 u(h,smin(ell(b,V(.05f,.66f,0),V(.36f,.42f,.36f)),ell(b,V(.08f,.98f,0),V(.24f,.2f,.28f)),.14f),TAN,b);
 {V s=b-V(-.1f,.76f,0);F an=atan2f(s.y,-s.x);F g=.02f*(1-powf(fabsf(cosf(an*4)),14.f)*2);F d=ell(s,V(),V(.45f,.55f,.46f))-g;d=max(d,s.x-.16f+.25f*s.y*.3f);u(h,d,SHELL,V(an*4,s.y,s.z));}
 V k=rz(b-V(.2f,1.2f,0),-P.head);
 F hd=smin(ell(k,V(0,0,0),V(.2f,.19f,.2f)),cap(k,V(.1f,-.04f,0),V(.36f,-.09f,0),.12f,.06f),.1f);u(h,hd,TAN,k);
 u(h,sph(k,V(.42f,-.08f,0),.045f),DARK,k);u(h,cap(k,V(.16f,-.15f-.02f*P.mouth,0),V(.3f,-.16f-.08f*P.mouth,0),.05f,.03f),TAN,k);
 u(h,max(ell(k,V(-.04f,.05f,0),V(.23f,.2f,.23f)),k.x-.03f),SHELL,V(k.x*18,k.y,k.z));
 {V z(k.x,k.y,fabsf(k.z));u(h,ell(rx(z-V(-.05f,.24f,.13f),.35f),V(),V(.035f,.15f,.07f)),RED,k);}
 eyes(h,k,V(.15f,.06f,0),.055f,.1f,P);
 u(h,cap(b,V(-.45f,.35f,0),V(-.85f,.14f,0),.09f,.025f),SHELL,V(b.x*25,b.y,b.z));
 for(int s=-1;s<=1;s+=2){V S(.1f,.95f,s*.32f),H=s>0?P.hL:P.hR;V d=H-S;F l=len(d);if(l>.62f)H=S+d*(.62f/l);V E=elbow(S,H,.64f,V(-.4f,-.6f,s*.6f));
  u(h,smin(cap(b,S,E,.12f,.11f),cap(b,E,H,.12f,.13f),.04f),TAN,b);u(h,smin(sph(b,H,.14f),ell(b,S+V(-.03f,.06f,0),V(.01f)),.01f),TAN,b);
  for(int t=-1;t<=1;t++)u(h,cap(b,H+V(.07f,.02f,t*.075f),H+V(.2f,-.02f,t*.09f),.042f,.012f),CLAW,b);
  u(h,ell(b,S+V(-.03f,.05f,s*.02f),V(.16f,.13f,.13f)),SHELL,V(b.y*25,b.y,b.z));
  V T(0,.36f,s*.2f),G=s>0?P.fL:P.fR;V dd=G-T;l=len(dd);if(l>.5f)G=T+dd*(.5f/l);u(h,cap(q,T,G+V(0,.06f,0),.16f,.12f),TAN,q);u(h,ell(q,G+V(.06f,.02f,0),V(.18f,.09f,.12f)),TAN,q);
  for(int t=-1;t<=1;t++)u(h,cap(q,G+V(.17f,0,t*.07f),G+V(.27f,-.02f,t*.08f),.035f,.012f),CLAW,q);}
 h.d*=.75f;return h;}
// ---------------- mundo
struct Spr{V p;F r;V c;F a;int k;int s;};struct Bolt{V a,b;F w;V c;int s;F i;};struct Rock{V p;F r;int s;};
struct World{Pose G,T;V ro,ta;F fov=1.f,roll=0;vector<Spr> sp;vector<Bolt> bo;vector<Rock> rk;F flash=0,lines=0,crater=0;V fcol=V(1,.95f,.8f);};
const V CP[4]={V(-6,0,-9),V(5.5f,0,-12),V(9,0,-5),V(-10,0,2)};
F gnd(V p,const World&W){F r=sqrtf(p.x*p.x+p.z*p.z);F g=.06f*(noise(V(p.x*.6f,0,p.z*.6f))-.5f)*cl(r*.4f-.6f)+.6f*ss(7,16,r)*noise(V(p.x*.2f,3,p.z*.2f));
 if(W.crater>0)g+=W.crater*(-.22f*expf(-r*r*.9f)+.15f*expf(-(r-1.9f)*(r-1.9f)*5)*(.6f+.8f*noise(p*4)));return g;}
Hit map(V p,const World&W){Hit h{1e9f,0,V()};if(p.y<3.5f||1){F d=(p.y-gnd(p,W))*.8f;u(h,d,GROUND,p);}
 Hit a=galo(p,W.G);if(a.d<h.d)h=a;a=tatu(p,W.T);if(a.d<h.d)h=a;
 for(int i=0;i<4;i++){V q=p-CP[i];F B=len(q-V(0,1.6f,0))-2.4f;if(B>.6f){if(B<h.d)h.d=B;continue;}F s=(i&1)?-1:1;q=ry(q,i*1.1f);
  F g=.03f*cosf(atan2f(q.z,q.x)*9);F c=cap(q,V(0,0,0),V(0,3.1f,0),.3f,.26f)-g;
  c=smin(c,smin(cap(q,V(0,1.2f,0),V(s*.85f,1.35f,0),.18f,.19f),cap(q,V(s*.85f,1.35f,0),V(s*.9f,2.4f,0),.19f,.16f),.12f),.12f);
  c=smin(c,smin(cap(q,V(0,1.7f,0),V(-s*.7f,1.85f,0),.16f,.17f),cap(q,V(-s*.7f,1.85f,0),V(-s*.72f,2.6f,0),.17f,.14f),.12f),.12f);u(h,c*.8f,CACTUS,q);u(h,sph(q,V(0,3.4f,0),.13f),FLOWER,q);}
 for(auto&r:W.rk){F B=len(p-r.p)-r.r;if(B>.25f){if(B<h.d)h.d=B;continue;}V q=p-r.p;F d=max(B,max(fabsf(dot(q,nrm(V(1,.5f*(r.s%3),.3f)))),fabsf(dot(q,nrm(V(-.3f,1,.4f*(r.s%2))))))-r.r*.68f);u(h,d*.6f,ROCK,q);}
 return h;}
const V SUN=nrm(V(-.55f,.5f,.62f));const V SUND=nrm(V(-.25f,.17f,-1));
V sky(V d){F t=cl(d.y*1.5f);V c=mix(V(1.05f,.5f,.2f),V(.55f,.2f,.38f),ss(0,.45f,t));c=mix(c,V(.13f,.1f,.32f),ss(.35f,1,t));F s=dot(d,SUND);c=mix(c,V(1.5f,.95f,.45f),ss(.985f,.987f,s));c=c+V(1,.45f,.12f)*(.45f*powf(cl(s),14));
 F cd=fbm(V(d.x*3/(d.y+.25f),d.y*9,d.z*3));c=mix(c,V(1.1f,.5f,.35f),.55f*ss(.5f,.7f,cd)*ss(0,.12f,d.y));
 F a=atan2f(d.x,-d.z);F mz=.07f*ss(.42f,.5f,noise(V(a*2.6f+7,0,0)))+.025f*noise(V(a*9,2,0));if(d.y<mz)c=V(.42f,.17f,.22f);return c;}
V alb(const Hit&h,V p,const Pose*P){V q=h.q;F n=fbm(q*22);switch(h.m){
 case GROUND:{F r=fbm(p*1.3f),cr=1e9f,c2=1e9f;V g=p*1.5f;int X=floorf(g.x),Z=floorf(g.z);for(int i=-1;i<2;i++)for(int j=-1;j<2;j++){F ox=X+i+h1((X+i)*131+(Z+j)*717),oz=Z+j+h1((X+i)*919+(Z+j)*37+5);F d=hypotf(g.x-ox,g.z-oz);if(d<cr){c2=cr;cr=d;}else if(d<c2)c2=d;}
  V c=mix(V(.42f,.17f,.08f),V(.62f,.3f,.14f),r*1.2f);return c*mix(.5f,1,ss(.0f,.07f,c2-cr));}
 case TEAL:return mix(V(.02f,.3f,.38f),V(.05f,.5f,.52f),n*1.3f);case CREAM:return mix(V(.8f,.62f,.4f),V(.95f,.83f,.62f),n*1.4f);
 case RED:return V(.75f,.09f,.16f)*(.7f+.5f*n);case YEL:return V(.95f,.6f,.08f);case BEAK:return V(1,.62f,.1f);
 case EYE:{bool dz=q.x>50;if(dz){F r=hypotf(q.y,q.z),a=atan2f(q.y,q.z);return sinf(r*11+a)>0?V(.05f):V(.95f);}F r=hypotf(q.y*.9f+.05f,q.z+.18f);if(q.x<0)return V(.95f);F gl=hypotf(q.y-.28f,q.z+.02f);if(gl<.17f)return V(1.6f);return r<.52f?V(.03f,.02f,.03f):V(.95f);}
 case GLOVE:return V(.38f,.12f,.6f)*(.7f+.6f*n);case SASH:return V(.4f,.12f,.62f)*(.7f+.6f*n);
 case TAIL:{const V c[3]={V(.38f,.12f,.6f),V(.04f,.5f,.5f),V(.85f,.16f,.2f)};return c[int(q.x+.5f)%3]*(.7f+.6f*n);}
 case SHELL:{F g=1-powf(fabsf(cosf(q.x)),10.f);return mix(V(.07f,.05f,.08f),mix(V(.2f,.21f,.3f),V(.33f,.33f,.43f),n*1.3f),g);}
 case TAN:return mix(V(.48f,.2f,.1f),V(.68f,.33f,.17f),n*1.4f);case CLAW:return V(.93f,.88f,.75f);case CACTUS:return mix(V(.08f,.26f,.14f),V(.2f,.42f,.2f),n);
 case ROCK:return mix(V(.2f,.1f,.08f),V(.42f,.23f,.15f),fbm(q*5)*1.3f);case FLOWER:return V(1,.35f,.5f);}return V(.05f,.03f,.05f);}
F march(V o,V d,const World&W,F tm,Hit&h){F t=.02f;for(int i=0;i<130;i++){V p=o+d*t;h=map(p,W);if(h.d<.0008f*t+.0006f)return t;t+=h.d;if(t>tm)break;}return -1;}
F shadow(V o,V d,const World&W){F r=1,t=.04f;for(int i=0;i<36;i++){F h=map(o+d*t,W).d;r=min(r,9*h/t);if(r<.02f)return 0;t+=cl(h,.03f,.6f);if(t>7)break;}return cl(r);}
V tone(V c){auto f=[](F x){x=max(x,0.f);return cl((x*(2.51f*x+.03f))/(x*(2.43f*x+.59f)+.14f));};return V(f(c.x),f(c.y),f(c.z));}
V render(V o,V d,const World&W,F&T){Hit h;T=march(o,d,W,45,h);V c;V glowc;
 if(T<0){c=sky(d);T=60;}else{V p=o+d*T;F e=.0012f*max(T*.4f,1.f);Hit x;V n;const V K[4]={V(1,-1,-1),V(-1,-1,1),V(-1,1,-1),V(1,1,1)};for(int i=0;i<4;i++)n=n+K[i]*map(p+K[i]*e,W).d;n=nrm(n);
  V a=alb(h,p,0);bool felt=h.m!=EYE&&h.m!=BEAK&&h.m!=CLAW&&h.m!=GROUND&&h.m!=DARK;
  V bq=(h.m==SHELL||h.m==TAIL)?p*1.f:h.q;F bs=h.m==GROUND?14:h.m==ROCK?9:70;F ba=h.m==GROUND?.5f:felt?.38f:.0f;if(ba>0){F n0=noise(bq*bs);n=nrm(n+V(noise(bq*bs+V(7.7f))-.5f,n0-.5f,noise(bq*bs+V(3.1f))-.5f)*ba);}
  F sh=shadow(p+n*.01f,SUN,W),df=cl(dot(n,SUN));F ao=1;for(int i=1;i<4;i++){F q=.08f*i;ao-=(q-map(p+n*q,W).d)*1.1f/i;}ao=cl(ao,.15f,1);
  V L=V(2.6f,1.95f,1.35f)*(df*sh)+V(.42f,.36f,.58f)*((.55f+.45f*n.y)*ao)+V(.55f,.27f,.14f)*(cl(.4f-.6f*n.y)*ao);
  F rim=powf(1-cl(-dot(n,d)),3);V bk=nrm(V(-.2f,.35f,-1));L=L+V(1.8f,.8f,.35f)*(rim*ao*(h.m==GROUND?.05f:cl(.35f+dot(n,bk))));
  if(felt)L=L+V(.35f,.3f,.3f)*rim;
  for(auto&b:W.bo){V m=(b.a+b.b)*.5f-p;F r2=dot(m,m);L=L+b.c*(b.i*.5f*cl(.4f+.6f*dot(n,nrm(m)))/(.4f+r2));}
  c=a*L;if(!felt&&h.m!=GROUND){V H=nrm(SUN-d);c=c+V(.9f)*(powf(cl(dot(n,H)),60)*sh);}
  c=mix(c,V(.95f,.45f,.24f),1-expf(-max(T-4,0.f)*.035f));}
 for(auto&b:W.bo){V ab=b.b-b.a;int N=9;V pr=b.a;V s1=nrm(cross(ab,V(.3f,1,.2f))),s2=nrm(cross(ab,s1));F L=len(ab);
  for(int i=1;i<=N;i++){F t=F(i)/N;F j=i==N?0:.16f*L;V q=b.a+ab*t+s1*((h1(b.s*31+i)-.5f)*j)+s2*((h1(b.s*57+i*3)-.5f)*j);
   V v=q-pr,w=o-pr;F A=dot(v,v),B=dot(v,d),D=dot(v,w),E=dot(d,w),dn=A-B*B;F sc=dn>1e-6f?cl((D-B*E)/dn):0;F tc=max(sc*B-E,0.f);F ds=len(w+d*tc-v*sc);if(tc<T+.1f){F g=b.w/(ds+b.w*.35f);c=c+(b.c*(.06f*g*g)+V(1)*(.5f*expf(-ds*ds/(b.w*b.w*.35f))))*b.i;}pr=q;}}
 return c;}
void sprites(V o,V d,F T,const World&W,V&c){for(auto&s:W.sp){V v=s.p-o;F t=dot(v,d);if(t<.15f)continue;V e=d*t-v;F r=len(e)/s.r;if(r>1.6f)continue;
  if(s.k==0){if(r>1)continue;F n=fbm(e*(2.2f/s.r)+V(s.s*5.3f));F a=s.a*ss(1,.25f,r+.7f*(n-.45f));a*=cl((T-t+s.r*.5f)/(s.r));F lt=.75f+.5f*cl(dot(e*(1/s.r),SUN)+.3f*n);c=mix(c,s.c*lt,cl(a));}
  else if(s.k==1){if(t>T+.6f)continue;V rt=nrm(cross(d,V(0,1,0)));F x=dot(e,rt),y=e.y;F an=atan2f(y,x)+s.s;F sp=.45f+.55f*powf(fabsf(cosf(an*4+sinf(an*3))),4);F k=r/sp;if(k<1)c=mix(c,k<.62f?V(3,2.8f,2):s.c*2.2f,s.a);}
  else{if(t>T)continue;V rt=nrm(cross(d,V(0,1,0)));F an=atan2f(e.y,dot(e,rt));F sp=mix(.42f,1.f,fabsf(fmodf(fabsf(an+s.s+9.42f)*5/6.2832f,1.f)*2-1));if(r<sp)c=mix(c,s.c,s.a);}}}
// ---------------- coreografia (24 fps, 14 s)
V jit(F t,F a,int s){return V(noise(V(t*13,s,0))-.5f,noise(V(t*13,s,5))-.5f,noise(V(t*13,s,9))-.5f)*(a*2);}
void stance(Pose&P,F t,bool g,F ph){F b=.03f*sinf(t*7+ph);P.sq=1+b;if(g){P.hL=V(.42f,1.08f+b,.2f);P.hR=V(.24f,1.0f-b,-.2f);P.fL=V(.18f,.05f,.2f);P.fR=V(-.2f,.05f,-.2f);}else{P.hL=V(.5f,.98f+b,.3f);P.hR=V(.38f,.82f-b,-.32f);P.fL=V(.12f,.06f,.26f);P.fR=V(-.12f,.06f,-.26f);}}
void run(Pose&P,F t,F lift){F a=t*24;P.fL=V(.32f*sinf(a),.05f+lift*cl(cosf(a)),.13f);P.fR=V(-.32f*sinf(a),.05f+lift*cl(-cosf(a)),-.13f);}
void dust(World&W,V p,F age,int n,F sz,F sp,int seed,F life){if(age<0||age>life)return;F k=age/life;for(int i=0;i<n;i++){F a=6.283f*h1(seed*91+i),v=(.4f+.6f*h1(seed*17+i*7))*sp*(1-expf(-age*4))/1.f;W.sp.push_back({p+V(cosf(a)*v,.12f+sz*.4f+h1(seed+i*3)*.5f*v+age*.12f,sinf(a)*v),sz*(.5f+.8f*k+.4f*h1(i+seed)),V(.95f,.6f,.36f),.75f*(1-k)*(1-k*.3f),0,seed+i});}}
void star(World&W,V p,F age,F r,int s){if(age<0||age>.14f)return;W.sp.push_back({p,r*(.6f+age*5),V(1,.55f,.08f),1,1,s});}
void aura(World&W,V p,F i,int fr,int seed,V col,int n){for(int k=0;k<n;k++){int s=fr/2*37+k*11+seed;F a=6.283f*h1(s),b=a+1.2f*(h1(s+1)-.2f);F r=.55f+.25f*h1(s+2);V A=p+V(cosf(a)*r,.2f+1.5f*h1(s+3),sinf(a)*r),B=p+V(cosf(b)*r*1.25f,.2f+1.6f*h1(s+4),sinf(b)*r*1.25f);W.bo.push_back({A,B,.028f,col,s,i*1.3f});}}
World scene(F t){World W;Pose&G=W.G,&T=W.T;int fr=(int)floorf(t*24);G.yaw=0;T.yaw=M_PI;G.pos=V(-1.1f,0,0);T.pos=V(1.1f,0,0);stance(G,t,1,0);stance(T,t,0,1.4f);
 const V EL(.45f,.75f,1.6f);F shake=0;W.fov=1.15f;
 V mid(0,.8f,0);
 if(t<2.0f){F k=ss(0,2,t);W.ro=mix(V(-3.2f,.5f,2.9f),V(-2.75f,.7f,2.6f),k);W.ta=V(-.05f,.85f,0);W.fov=1.25f;}
 else if(t<2.9f){F k=t-2;G.head=-.05f;G.mouth=bump(2.25f,2.5f,2.8f,t);W.ro=V(.3f-.12f*k,1.15f,1.0f-.12f*k);W.ta=V(-1.02f,1.3f,0);W.fov=1.2f;G.angry=1;if(t>2.45f)aura(W,G.pos,.5f,fr,3,EL,3);}
 else if(t<3.8f){F k=t-2.9f;T.mouth=bump(3.1f,3.4f,3.7f,t);T.hL=V(.42f,.98f,.12f);T.hR=mix(V(.55f,.95f,-.35f),V(.44f,.98f,-.1f),bump(3.05f,3.2f,3.35f,t));W.ro=V(-.45f+.1f*k,1.1f,1.35f-.12f*k);W.ta=V(.9f,1.02f,0);W.fov=1.2f;star(W,V(.62f,1.0f,.15f),t-3.2f,.2f,2);}
 else if(t<6.0f){ // corrida e troca de golpes
  F k=ss(3.8f,4.35f,t);k=k*k;G.pos.x=mix(-2.0f,-.5f,k);T.pos.x=mix(2.0f,.52f,k);
  if(t<4.35f){run(G,t,.3f);run(T,t+.1f,.2f);G.pitch=-.3f;T.pitch=-.22f;G.hR=V(-.3f,1.05f,-.35f);T.hR=V(-.2f,1.f,-.4f);for(int i=0;i<5;i++){dust(W,V(mix(-2.6f,-.5f,i/5.f),0,0),t-3.85f-i*.1f,3,.26f,.4f,20+i,.7f);dust(W,V(mix(2.6f,.5f,i/5.f),0,0),t-3.85f-i*.1f,3,.28f,.4f,40+i,.7f);}}
  else{ // golpes alternados
   F hs[6]={4.45f,4.7f,4.93f,5.14f,5.33f,5.62f};for(int i=0;i<6;i++){F p=bump(hs[i]-.12f,hs[i],hs[i]+.16f,t);bool g=i%2==0;Pose&A=g?G:T,&D=g?T:G;V tg=V(.95f,g?1.12f:1.2f,0);if(i==5){A.hL=mix(A.hL,V(.6f,1.5f,.1f),p);A.pitch+=.25f*p;}
     else{V&H=(i/2)%2?A.hL:A.hR;H=mix(H,tg,p);A.pitch-=.2f*p;}
     F r=bump(hs[i]-.02f,hs[i]+.05f,hs[i]+.25f,t);D.pitch+=.3f*r;D.head+=.35f*r;D.sq*=1-.12f*r;D.mouth=max(D.mouth,r);D.angry=min(D.angry,1-1.2f*r);
     star(W,V(g?.32f:-.3f,g?1.18f:1.35f,.25f),t-hs[i],.3f+.05f*i,i);shake+=.05f*r;}
   F f=t-5.62f;if(f>0){G.pos=V(-.5f-2.4f*f,max(0.f,2.6f*f-5.6f*f*f),0);G.pitch=6.283f*ss(0,.4f,f);G.fL=V(.1f,.12f,.15f);G.fR=V(.1f,.12f,-.15f);}
   shake+=.01f;W.lines=.35f*bump(5.55f,5.65f,5.85f,t);}
  F a=mix(1.05f,1.45f,ss(3.8f,6,t));F R=mix(4.4f,3.1f,ss(3.9f,4.4f,t));W.ta=V(G.pos.x*.25f+T.pos.x*.25f,.95f,0);W.ro=W.ta+V(-cosf(a)*R,.15f+.25f*(t-3.8f)*.4f,sinf(a)*R);W.fov=1.2f;}
 else if(t<8.05f){ // tatu vira bola
  F k=t-6;G.pos=V(-1.3f,0,0);T.pos=V(1.4f,0,0);
  if(k<.35f){F s=ss(0,.3f,k);T.sq=1-.35f*s;T.pos.y=.3f*sinf(s*3.14f);T.head=-.8f*s;}
  else{T.ball=1;if(k<.8f){T.roll=(k-.35f)*(k-.35f)*60;T.pos.y=.02f*fabsf(sinf(k*60));dust(W,V(1.95f,0,0),fmodf(k,.12f),5,.25f,.8f,60+int(k/.12f),.35f);}
   else{F m=(k-.8f)/.6f;T.roll=12+(k-.8f)*26;T.pos.x=1.5f-4.2f*cl(m);if(m>1)T.pos.x=-2.7f-(m-1)*.8f;for(int i=0;i<7;i++)dust(W,V(1.6f-i*.65f,0,0),k-.82f-i*.09f,3,.3f,.35f,80+i,.7f);}}
  F j=(k-1.0f)/.85f;if(j>0){j=cl(j);G.pos=V(mix(-1.3f,.5f,j),1.75f*4*j*(1-j)*(j<.5f?1:1),0);G.pitch=-6.283f*ss(.1f,.85f,j);G.fL=V(.18f,.25f,.13f);G.fR=V(.1f,.22f,-.13f);G.hL=V(.1f,1.15f,.75f);G.hR=V(.1f,1.15f,-.75f);G.angry=.4f;}
  else if(k>.75f){F s=ss(.75f,.98f,k);G.sq=1-.22f*s;}
  W.ta=V(mix(.05f,-.3f,ss(.8f,1.4f,k)),1.0f+.35f*bump(.95f,1.4f,1.95f,k),0);W.ro=V(-.9f+.4f*k,.5f,4.9f);W.fov=1.45f;shake=k>.35f&&k<1.5f?.02f:0;}
 else if(t<10.0f){ // carga de poder
  F k=ss(8.05f,9.7f,t);G.pos=V(-1.05f,0,0);T.pos=V(1.05f,0,0);G.hL=mix(G.hL,V(-.1f,1.5f,.55f),k);G.hR=mix(G.hR,V(-.1f,1.5f,-.55f),k);T.hL=V(.1f,1.4f,.6f);T.hR=V(.1f,1.4f,-.6f);G.mouth=T.mouth=.4f+.6f*k;G.head=T.head=.25f*k;
  aura(W,G.pos,.45f+.7f*k,fr,5,EL,3+int(5*k));if(t>8.7f&&(fr/3)%2==0)W.bo.push_back({V(-1.7f,5,-.6f),V(-1.05f,1.7f,0),.05f,EL,fr/3,1.6f});
  for(int i=0;i<9;i++){F a=i*.698f+t*1.6f,r=.75f+.25f*h1(i);F up=ss(8.1f+.07f*i,8.9f+.07f*i,t);W.rk.push_back({T.pos+V(cosf(a)*r,-.15f+up*(.5f+1.5f*h1(i+40))+.05f*sinf(t*5+i),sinf(a)*r),.08f+.1f*h1(i+9),i});}
  dust(W,G.pos,fmodf(t,.5f),6,.22f,1.f,int(t/.5f)*3+1,.5f);dust(W,T.pos,fmodf(t+.2f,.5f),7,.26f,1.f,int((t+.2f)/.5f)*3+2,.5f);
  W.ta=V(0,1.15f,0);W.ro=mix(V(-2.4f,.35f,3.6f),V(2.1f,.4f,3.7f),ss(8,10,t));W.fov=1.25f;shake=.03f*k;}
 else if(t<11.1f){ // choque final
  F k=cl((t-10)/.5f);k=k*k;G.pos=V(mix(-1.75f,-.62f,k),.35f*sinf(k*3.14f),0);T.pos=V(mix(1.75f,.62f,k),.2f*sinf(k*3.14f),0);G.pitch=-.45f;T.pitch=-.35f;run(G,t,.2f);run(T,t,.2f);G.hR=V(.95f,1.15f,-.02f);T.hL=V(.95f,1.12f,.02f);G.hL=V(-.3f,1,.35f);T.hR=V(-.3f,1,-.35f);G.mouth=T.mouth=1;
  F c=ss(10.45f,10.55f,t);aura(W,G.pos,1,fr,5,EL,6);for(int i=0;i<8;i++){F a=i*.785f+t*3;W.rk.push_back({T.pos+V(.3f+cosf(a)*.7f,.3f+1.3f*h1(i+40),sinf(a)*.7f),.08f+.08f*h1(i+9),i});}
  if(c>0){for(int i=0;i<7;i++){int s=fr*13+i;F a=6.283f*h1(s);W.bo.push_back({V(0,1.1f,.05f),V(cosf(a)*1.7f,1.1f+sinf(a)*1.6f,.3f),.035f,i%2?EL:V(1.7f,.7f,.2f),s,1.1f});}W.sp.push_back({V(0,1.1f,.3f),.35f+.25f*c+.06f*(fr%2),V(1,.6f,.15f),1,1,fr});}
  W.lines=.6f*ss(10,10.3f,t);W.flash=ss(10.78f,11.05f,t);shake=.03f+.09f*c;W.ta=V(0,1,0);W.ro=mix(V(-.7f,.55f,4.2f),V(-.3f,.6f,3.0f),ss(10,10.9f,t));W.fov=1.25f;}
 else{ // poeira baixa: empate
  F k=t-11.1f;W.flash=1-ss(0,.45f,k);W.crater=1;F f=ss(12.55f,12.8f,t);G.pos=V(-.62f,-.38f,.1f);T.pos=V(.62f,-.27f,.1f);G.yaw=1.2f;T.yaw=1.95f;
  F sw=.12f*sinf(t*3.1f);G.pitch=.22f+sw*.5f;T.pitch=.2f-sw*.5f;G.head=sw;T.head=-sw;G.dizzy=T.dizzy=1;G.angry=T.angry=-.2f;G.mouth=T.mouth=.5f;
  G.fL=V(.55f,.42f,.2f);G.fR=V(.55f,.42f,-.2f);T.fL=V(.42f,.3f,.26f);T.fR=V(.42f,.3f,-.26f);G.hL=V(.1f,.5f,.42f);G.hR=V(.1f,.5f,-.42f);T.hL=V(.2f,.5f,.52f);T.hR=V(.2f,.5f,-.52f);
  // aperto: soquinho de paz
  G.hL=mix(G.hL,V(.25f,.85f,.75f),0);
  F wv=ss(12.5f,12.9f,t);G.hR=mix(G.hR,V(.25f,1.35f+.07f*sinf(t*14),-.5f),wv);
  for(int g=0;g<2;g++)for(int i=0;i<4;i++){F a=t*3.4f+i*1.571f;V c=g?V(.62f,1.4f,.3f):V(-.62f,1.62f,.25f);W.sp.push_back({c+V(cosf(a)*.34f,.05f*sinf(a*2),sinf(a)*.34f),.085f,V(1.7f,1.15f,.15f),1,2,i});}
  dust(W,V(),k+.15f,26,.75f,2.6f,200,2.3f);for(int i=0;i<10;i++){F a=i*.7f+.2f;F r=1.7f+.6f*h1(i+77);W.rk.push_back({V(cosf(a)*r,.08f+max(0.f,1.8f*h1(i)+1.5f*k-6*k*k),sinf(a)*r*.8f-.4f),.1f+.12f*h1(i+9),i});}
  W.ta=V(0,.78f,0);W.ro=mix(V(.3f,1.3f,3.9f),V(0,1.05f,3.3f),ss(11.1f,13.8f,t));W.fov=1.2f;shake=.06f*(1-ss(0,.6f,k));}
 W.ro=W.ro+jit(t,shake,1);W.ta=W.ta+jit(t,shake,2);W.roll=jit(t,shake,3).x;return W;}
int main(int c,char**v){int W=atoi(v[1]),H=atoi(v[2]),S=atoi(v[3]),f0=atoi(v[4]),f1=atoi(v[5]),st=atoi(v[6]);string dir=v[7];
 for(int f=f0;f<f1;f+=st){vector<World> ws;for(int s=0;s<S;s++)ws.push_back(scene((f+.5f*s/S)/24.f));vector<V> im(W*H);
 #pragma omp parallel for schedule(dynamic,4)
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){V a;F px=(x+.5f-W*.5f)/(H*.5f),py=(H*.5f-y-.5f)/(H*.5f);for(int s=0;s<S;s++){const World&w=ws[s];F jx=(s+.5f)/S-.5f,jy=fmodf((s+.5f)*.618f+.25f,1.f)-.5f;F X=px+jx*2/H,Y=py+jy*2/H;
   V fw=nrm(w.ta-w.ro),r=nrm(cross(fw,V(0,1,0))),up=cross(r,fw);F cr=cosf(w.roll),sr=sinf(w.roll);F X2=X*cr-Y*sr,Y2=X*sr+Y*cr;F k=w.fov*.6f;V d=nrm(fw+r*(X2*k)+up*(Y2*k));F T;V q=render(w.ro,d,w,T);sprites(w.ro,d,T,w,q);
   if(w.lines>0){F an=atan2f(py,px);F R=hypotf(px*1.4f,py);F n=h1(int((an+4)*38)*7+f/2*991);if(n>.55f)q=mix(q,V(2,1.8f,1.4f),w.lines*ss(.62f+.3f*h1(int(n*9999)),1.15f,R));}
   q=mix(q,V(3.2f,3,2.5f),w.flash);{V z=tone(q*.5f);F l=dot(z,V(.3f,.59f,.11f));z=mix(V(l),z,1.22f);a=a+V(cl(z.x),cl(z.y),cl(z.z));};}a=a*(1.f/S);F vg=1-.22f*cl(hypotf(px*1.2f,py)-.55f);im[y*W+x]=a*vg;}
 char nm[512];snprintf(nm,512,"%s/f%04d.ppm",dir.c_str(),f);FILE*o=fopen(nm,"wb");fprintf(o,"P6\n%d %d\n255\n",W,H);vector<unsigned char> b(W*H*3);for(int i=0;i<W*H;i++){F g=(h1(i+f*7919)-.5f)*.012f;b[i*3]=cl(powf(cl(im[i].x),1/2.0f)+g)*255;b[i*3+1]=cl(powf(cl(im[i].y),1/2.0f)+g)*255;b[i*3+2]=cl(powf(cl(im[i].z),1/2.0f)+g)*255;}fwrite(b.data(),1,b.size(),o);fclose(o);}
}
