# Efeitos e percussao originais, sintetizados. uso: som.py voz.wav saida.wav
import numpy as np,wave,sys
R=44100;N=14*R;rng=np.random.default_rng(7);fx=np.zeros(N);dr=np.zeros(N)
w=wave.open(sys.argv[1]);v=np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768.
def add(b,t,x,g=1):
    i=int(t*R);x=x[:max(0,N-i)];b[i:i+len(x)]+=x*g
def T(d):return np.arange(int(d*R))/R
def lp(x,f):
    X=np.fft.rfft(x);q=np.fft.rfftfreq(len(x),1/R);return np.fft.irfft(X/(1+(q/f)**4),len(x))
def bp(x,a,b):return lp(x,b)-lp(x,a)
def noise(d):return rng.standard_normal(int(d*R))
def hit(g=1):
    t=T(.35);return g*(np.sin(2*np.pi*(55*t+9*(1-np.exp(-t*30))))*np.exp(-t*13)+.5*bp(noise(.35),300,4000)*np.exp(-t*45))
def whoosh(d,a,b):
    t=T(d);n=noise(d);e=np.sin(np.pi*t/d)**2;return (bp(n,a,(a+b)/2)*(1-t/d)+bp(n,(a+b)/2,b)*t/d)*e
def zap(d):
    t=T(d);g=np.repeat(rng.random(int(d*90)+1),R//90+1)[:len(t)]**3;return (bp(noise(d),1500,9000)*.8+.4*np.sign(np.sin(2*np.pi*110*t)))*g*np.exp(-t*2/d)
def drum(f,d=.3):
    t=T(d);return np.sin(2*np.pi*(f*t+f*.04*(1-np.exp(-t*35))))*np.exp(-t*12)
def shk():return bp(noise(.06),5000,12000)*np.exp(-T(.06)*60)
b=.25
for i in range(int(10.7/b)):
    t=i*b
    if t<3.75:
        if i%4==0:add(dr,t,drum(70,.5),.5)
    elif t<8:
        if i%8 in(0,3,6):add(dr,t,drum(72),.7)
        if i%8 in(2,5,7):add(dr,t,drum(150,.18),.35)
        add(dr,t,shk(),.18);add(dr,t+b/2,shk(),.1)
    elif t<10.4:
        add(dr,t,drum(80+(t-8)*25,.2),.25+.2*(t-8));add(dr,t+b/2,drum(80+(t-8)*25,.2),.15+.2*(t-8))
wind=bp(noise(14),200,900)*(.5+.3*np.sin(2*np.pi*.21*np.arange(N)/R));fx+=.05*wind
add(fx,2.42,zap(.45),.3);add(fx,3.2,hit(),.6);add(fx,3.8,whoosh(.6,300,3000),.5)
for i,h in enumerate([4.45,4.7,4.93,5.14,5.33,5.62]):add(fx,h-.13,whoosh(.16,800,5000),.3);add(fx,h,hit(),.65+.07*i)
add(fx,6.05,whoosh(.35,200,1500),.4)
t=T(1.7);add(fx,6.35,lp(noise(1.7),180)*(1+.6*np.sin(2*np.pi*(6*t+6*t*t)))*np.clip(t*2,0,1)*np.clip((1.7-t)*2,0,1),2.2)
add(fx,7.0,whoosh(.85,400,2500),.55);add(fx,7.86,hit(),.35)
t=T(2.7);add(fx,8.05,(np.sin(2*np.pi*(60*t+22*t*t))*.25+lp(noise(2.7),150)*1.3)*(t/2.7)**1.5,.9)
for k in np.arange(8.7,10,.25):add(fx,k,zap(.22),.35)
add(fx,10,whoosh(.55,400,5000),.7);add(fx,10.48,hit(),1.1);add(fx,10.5,zap(.55),.6)
t=T(2.4);add(fx,10.9,(lp(noise(2.4),220)*3*np.exp(-t*2)+np.sin(2*np.pi*(38*t+6*(1-np.exp(-t*9))))*np.exp(-t*2.2))*np.clip(t*60,0,1),1.0)
for k in np.arange(11.7,13.6,.32):
    t=T(.22);f=1500+500*rng.random();add(fx,k,np.sin(2*np.pi*(f*t+1800*t*t))*np.exp(-t*16),.09)
add(dr,13.3,drum(150,.2),.5);add(dr,13.45,drum(150,.2),.5);add(dr,13.65,drum(70,.35),.9)
vo=np.zeros(N)
for a,z,at in[(0,2.10,.6),(2.10,4.2,2.75),(4.28,5.62,8.25),(5.64,6.7,9.72),(6.9,7.78,11.75),(7.78,len(v)/R,12.85)]:
    s=v[int(a*R):int(z*R)].copy();n=300;s[:n]*=np.linspace(0,1,n);s[-n:]*=np.linspace(1,0,n);add(vo,at,s)
e=np.convolve(np.abs(vo),np.ones(4000)/4000,'same');duck=1-.6*np.clip(e*14,0,1)
m=(np.tanh(fx*.8)*.62+dr*.38)*duck+vo*(.8/np.abs(vo).max());m=np.tanh(m*1.1)/1.05;m[-2500:]*=np.linspace(1,0,2500);m*=.9/np.abs(m).max()
o=wave.open(sys.argv[2],'w');o.setnchannels(1);o.setsampwidth(2);o.setframerate(R);o.writeframes((m*32767).astype(np.int16).tobytes())
