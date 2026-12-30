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

enum{WAX=1,CLOAK,FACE,EYE,SCARF,HAND,BOOT,METAL,FLAME,STONE,WALL,BEAM,ROOF,WIN,GROUND};
F T_=0;int st=0;struct Pv{V p;F s=1,yaw=0,hy=0,hp=0,hr=0,lid=1,brow=0,wide=1;V hR{.40f,.62f,.16f},hL{-.40f,.62f,.16f};int c=0;}P[3];int nP=1;bool town=true;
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
  V f=e-TIP-V(0,.13f,0);f.x-=.05f*f.y*sinf(T_*7)+.03f*sinf(T_*11+f.y*14)*max(f.y+.05f,0.f);F fr=.085f*(1-.55f*ss(-.02f,.2f,f.y));F fl=ell(f-V(0,-.03f,0),{fr,.095f,fr});fl=smin(fl,capt(f,{0,.0f,0},{.012f,.20f+.02f*sinf(T_*13),0},.065f,.008f),.05f);U(h,fl*.8f,FLAME);
  V c{.108f,1.115f,.232f};V v=A-c;F ey=ell(v,{.066f*a.wide,.098f*a.wide,.034f});F top=v.y-(.098f*a.wide*a.lid)-a.brow*(v.x);ey=max(ey,top);U(h,ey,EYE);}
 U(hh,h.d*a.s,h.m+i*20);}
H map(V p,bool det=false){H h{60,0};F gy=0;{F x=p.x/.30f,z=p.z/.24f;F rw=floorf(z);x+=.5f*((int)rw&1);F fx=x-floorf(x)-.5f,fz=z-rw-.5f;F rd=max(0.f,1-2.1f*sqrtf(fx*fx*fx*fx*4+fz*fz*fz*fz*4));gy=.035f*rd+.012f*hs(floorf(x),rw,2);}U(h,(p.y-gy+.03f)*.8f,GROUND);
 if(town)for(int s=-1;s<2;s+=2)for(int k=0;k<4;k++){F z0=-1.8f-k*2.5f;V c{p.x-s*(2.35f+.1f*hs(k,s,1)),p.y,p.z-z0};F Ht=1.35f+.35f*hs(k,s+3,4);F b=box(c-V(0,Ht,0),{1.05f,Ht,1.18f},.02f);b=min(b,box(c-V(-s*.12f,Ht*1.42f,0),{1.05f,Ht*.58f,1.18f},.02f));if(b>.5f){U(h,b-.35f+0*.1f>.2f?b-.3f:b,WALL);}else{U(h,b,WALL);F X=-s*c.x;/*face para a rua*/F fx=X-1.17f;F bm=60;if(true){F gz=c.z/.59f;F dz=fabsf(gz-roundf(gz))*.59f;bm=max(max(dz-.05f,fabsf(fx)-.035f),fabsf(c.y-Ht*1.42f)-Ht*.6f);bm=min(bm,max(max(fabsf(fx)-.045f,fabsf(fabsf(c.y-Ht*1.42f)-Ht*.57f)-.06f),fabsf(c.z)-1.2f));F fz=fabsf(c.z)-1.2f;F dx=fabsf(c.x/.55f-roundf(c.x/.55f))*.55f;bm=min(bm,max(max(dx-.05f,fabsf(fz)-.035f),fabsf(c.y-Ht*1.42f)-Ht*.6f));}U(h,bm,BEAM);
   V wn{X-1.17f,c.y-Ht*1.45f,fabsf(c.z)-.56f};if((int)(hs(k,s+1,8)*3)!=0||k==1)U(h,box(wn,{.03f,.20f,.15f},.01f),WIN);}
   F ry_=c.y-2*Ht-.0f;U(h,max((ry_+(fabsf(c.z)-0.f)*1.05f-1.25f)*.68f,max(fabsf(c.x)-1.35f,-ry_-.05f)),ROOF);}
 for(int i=0;i<nP;i++)pavio(i,p,h);return h;}
V nor(V p,F e){const F k=.5773f;V a{k,-k,-k},b{-k,-k,k},c{-k,k,-k},d{k,k,k};return nrm(a*map(p+a*e,true).d+b*map(p+b*e,true).d+c*map(p+c*e,true).d+d*map(p+d*e,true).d);}
F sha(V p,V l,F mx,F k){F r=1,t=.03f;for(int i=0;i<26&&t<mx;i++){F d=map(p+l*t).d;if(d<.0015f)return 0;r=min(r,k*d/t);t+=cl(d,.025f,.5f);}return cl(r);}
F ao(V p,V n){F o=0,s=1;for(int i=1;i<=4;i++){F h=.045f*i;o+=(h-map(p+n*h).d)*s;s*=.7f;}return cl(1-2.6f*o);}


V sky(V d){F y=d.y;V c=town?mix(V(.10f,.085f,.17f),V(.012f,.016f,.05f),cl(y*1.5f)):mix(V(.030f,.026f,.055f),V(.010f,.010f,.024f),cl(y*1.2f+.4f));if(town){V m=nrm({-.16f,.42f,-.9f});F k=dot(d,m);c=c+V(.9f,.88f,.8f)*(ss(.9938f,.9945f,k)*(.7f+.35f*noi(d*24)))+V(.3f,.28f,.42f)*powf(cl(k),40)*.5f;V s=d*120;F h=hs(floorf(s.x),floorf(s.y),floorf(s.z));if(h>.996f){V f{s.x-floorf(s.x)-.5f,s.y-floorf(s.y)-.5f,s.z-floorf(s.z)-.5f};c=c+V(.9f,.9f,1)*ss(.32f,.05f,len(f))*.7f;}}return c;}
V render(V o,V d){F t=.02f,mx=town?40:12;H h{0,0};bool hit=false;V gl_;for(int i=0;i<170;i++){h=map(o+d*t);if(h.d<.0008f*t+.0004f){hit=true;break;}t+=h.d*.85f;if(t>mx)break;}
 V halo;for(int i=0;i<nP;i++){V f=flameW(P[i])-o;F b=dot(f,d);if(b>0&&b<t+.4f){F q=len(f-d*b)/P[i].s;halo=halo+FC[P[i].c]*(.55f*expf(-q*q*26)+.16f*expf(-q*3.2f));}}
 V S=sky(d);if(!hit)return S+halo;V p=o+d*t,n=nor(p,max(.0012f,.0009f*t));int pi=0,m=h.m;if(m>20){pi=(m-1)/20;m-=pi*20;}const Pv&A=P[pi];V a;F sp=.08f,gl=18,em=0;V v=d*-1;V q=loc(A,p);
 switch(m){case WAX:sp=.35f;gl=30;a=V(.86f,.74f,.55f)*(.9f+.12f*noi(q*14));break;case CLOAK:sp=.10f;a=V(.085f,.075f,.19f)*(.8f+.4f*noi(q*60));if(q.y<.26f)a=mix(a,V(.33f,.22f,.07f),ss(.03f,.02f,fabsf(q.y-.235f-.012f*sinf(atan2f(q.x,q.z)*26))));break;case FACE:a={.010f,.008f,.014f};sp=.02f;break;case EYE:{em=1;V e=hed(A,q);F k=ss(.12f,.0f,fabsf(e.y-1.115f));a=mix(V(1.5f,1.0f,.5f),V(2.3f,2.0f,1.4f),k);a=mix(a,a*FC[A.c]*1.7f,.35f);break;}
  case SCARF:a=V(.50f,.27f,.045f)*(.7f+.45f*noi(q*V(90,30,90)));break;case HAND:sp=.3f;a=V(.80f,.68f,.50f);break;case BOOT:sp=.2f;a={.13f,.075f,.045f};break;case METAL:sp=1.2f;gl=40;a={.60f,.42f,.12f};break;
  case FLAME:{em=1;V e=hed(A,q)-TIP;F k=cl(e.y/.30f);V c=FC[A.c];a=mix(V(1.f,.9f,.7f)*1.4f+c*1.6f,c*2.1f,ss(.12f,.55f,k));if(A.c)a=mix(a,c*2.0f,.55f);break;}
  case GROUND:sp=.45f;gl=26;a=mix(V(.13f,.12f,.14f),V(.24f,.21f,.21f),hs(floorf(p.x/.30f+.5f*((int)floorf(p.z/.24f)&1)),floorf(p.z/.24f),1))*(.6f+.5f*fbm(p*6));break;case WALL:a=V(.50f,.43f,.35f)*(.55f+.55f*fbm(p*2.4f));break;case BEAM:a=V(.10f,.06f,.04f)*(.7f+.5f*noi(p*20));break;case ROOF:a=V(.23f,.10f,.08f)*(.55f+.5f*fabsf(sinf(p.y*16)))*(.7f+.5f*noi(p*9));break;case WIN:em=1;a=V(1.5f,.75f,.22f)*(.75f+.3f*noi(p*5));break;}
 V c;if(em>=1)c=a;else{F O=ao(p,n);c=a*mix(V(.05f,.04f,.05f),V(.11f,.12f,.21f),n.y*.5f+.5f)*(O*1.6f);auto L=[&](V l,V col,F s,F w=0){F nl=max((dot(n,l)+w)/(1+w),0.f);V hv=nrm(l+v);c=c+a*col*(nl*s)+col*(sp*powf(max(dot(n,hv),0.f),gl)*s*nl);};
 V ml=nrm({-.5f,.75f,-.45f});L(ml,V(.40f,.45f,.75f)*1.2f,sha(p+n*.012f,ml,7,10));
 for(int i=0;i<nP;i++){V f=flameW(P[i])+V(0,.03f,.0f)-p;F dd=len(f);V l=f*(1/dd);F s=dd<.20f*P[i].s?1:sha(p+n*.012f,l,dd-.17f*P[i].s,5);F W=m==WAX?.5f:0;L(l,FC[P[i].c]*(2.5f/(.22f+dd*dd)),s,W);if(m==WAX&&i==pi)c=c+a*FC[A.c]*(1.9f*expf(-dd*3.6f));}
 V kp{1.5f,2.2f,4.2f};kp=kp+V(0,0,0);V f=kp-p;F dd=len(f);V l=f*(1/dd);L(l,V(1.f,.85f,.8f)*(town?9.f:11.f)*(1/(.5f+dd*dd)),sha(p+n*.012f,l,min(dd,6.f),7));
 F fr=powf(1-max(dot(n,v),0.f),3.f);if(m<=METAL&&m!=FACE)c=c+(V(.28f,.30f,.60f)+FC[A.c]*.15f)*(fr*O*.7f);}
 F k=1-expf(-max(0.f,t-4)*.055f);if(town)c=mix(c,V(.085f,.075f,.15f),k);return c+halo;}
void pose(Pv&a,int c){a.c=c;if(c==0){a.hR={.44f,1.05f,.20f};a.hL={-.38f,.52f,.16f};a.lid=.95f;a.hr=-.07f;}if(c==1){a.lid=.50f;a.brow=.75f;a.hp=-.08f;a.hR={.34f,.78f,.42f};a.hL={-.42f,.50f,.10f};}if(c==2){a.lid=1;a.wide=1.15f;a.hr=.17f;a.hR={.25f,.84f,.33f};a.hL={-.38f,.50f,.14f};}}
int main(int c,char**v){int W=atoi(v[1]),Hh=atoi(v[2]);string md=v[3];T_=1.3f;vector<unsigned char>o(W*Hh*3);V cu{0,1,0};
 if(md=="heroi"){pose(P[0],0);P[0].yaw=-.12f;camP={.35f,.75f,3.9f};camT={0,1.02f,0};fov=46;exp_=.62f;}else{town=false;nP=3;for(int i=0;i<3;i++){static const int ord[3]={1,0,2};pose(P[i],ord[i]);P[i].p={(i-1)*1.35f,0,0};P[i].yaw=(1-i)*.10f;}camP={0,1.15f,6.2f};camT={0,1.0f,0};fov=26;exp_=.62f;}
 V fw=nrm(camT-camP),rt=nrm(cross(fw,cu)),uu=cross(rt,fw);F k=tanf(fov*.5f*3.14159f/180);
 #pragma omp parallel for schedule(dynamic,4)
 for(int y=0;y<Hh;y++)for(int x=0;x<W;x++){V s;for(int q=0;q<4;q++){F X=(x+(q&1?.75f:.25f)-W*.5f)/(Hh*.5f)*k,Y=-(y+(q&2?.75f:.25f)-Hh*.5f)/(Hh*.5f)*k;V cc=render(camP,nrm(fw+rt*X+uu*Y))*exp_;auto tm=[](F a){a=max(min(a,9.f),0.f);a=(a*(2.51f*a+.03f))/(a*(2.43f*a+.59f)+.14f);return cl(powf(a,1/2.2f));};s=s+V(tm(cc.x),tm(cc.y),tm(cc.z))*.25f;}unsigned char*p=&o[(y*W+x)*3];p[0]=s.x*255;p[1]=s.y*255;p[2]=s.z*255;}
 fwrite(o.data(),1,o.size(),stdout);}
