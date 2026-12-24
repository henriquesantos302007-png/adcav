import natal as X,numpy as np,sys
from scipy.io import wavfile
from multiprocessing import Pool
X.BG,X.OUT,X.VOZ,X.DUR,X.JU='pr','prfin','voz3.mp3',20.5,(15.9,18.3)
X.E=X.env();X.MX=np.percentile(X.E,92)
X.C=[("GENTE,",[.08],.92),("PAPO SÉRIO.",[.96,1.28],2.12),("EU SOU O LUCAS",[2.16,2.32,2.427,2.48],2.78),("HENRIQUE,",[2.8],3.6),("E EU PRECISO",[3.627,3.68,3.92],4.34),("DE UM PRESENTE",[4.36,4.48,4.8],5.16),("NESSE NATAL.",[5.2,5.44],6.4),("OLHEI DEBAIXO",[6.453,6.64],7.06),("DA ÁRVORE,",[7.08,7.2],7.94),("E NÃO TEM NADA.",[7.96,8.08,8.36,8.613],9.31),("NEM UMA MEIA!",[9.333,9.6,9.84],10.6),("PODE SER SIMPLES,",[10.629,10.8,11.04],11.7),("PODE SER SURPRESA,",[11.72,12,12.2],13.0),("PODE SER ATÉ",[13.013,13.2,13.36],13.5),("UM PIX.",[13.52,13.84],14.26),("EU ACEITO TUDO!",[14.28,14.4,14.96],15.85),("FELIZ NATAL,",[15.886,16.04],16.66),("E NÃO ESQUECE",[16.68,16.8,16.96],17.34),("DE MIM, HEIN!",[17.36,17.52,17.84],18.6)]
X.POSE=[(0,'n'),(2.16,'c'),(3.65,'b'),(6.45,'s'),(8.0,'b'),(9.33,'c'),(10.63,'s'),(13.0,'b'),(14.28,'c'),(15.88,'b'),(16.7,'s'),(17.4,'c')]
X.TAGS=[('LUCAS HENRIQUE',2.48,6.2,172,72,X.G_),('0 PRESENTES',8.6,10.6,172,92,(255,84,104)),('ACEITO PRESENTES!',15.9,99,172,86,X.G_),('@citando._frases_',18.6,99,900,42,X.P_)]
def music():
    # We Wish You a Merry Christmas (dominio publico)
    sr=44100;x=np.zeros(int(sr*25));b=.4
    def note(m,t,vol,d=1.6):
        i=int(t*sr);tt=np.arange(int(d*sr))/sr;f=440*2**((m-69)/12);w=sum(a*np.sin(2*np.pi*f*h*tt)*np.exp(-tt*dc) for h,a,dc in((1,1,2.6),(2,.35,4),(4.1,.18,8)));w[:60]*=np.linspace(0,1,60);x[i:i+len(w)]+=w*vol
    t=.1
    for _ in 1,2:
        for j,c in enumerate([(48,64,67),(53,65,69),(50,66,69),(55,62,67),(52,64,68),(57,64,69),(53,62,67),(48,64,67)]):
            for k,m in enumerate(c):note(m,t+(1+j*3+k)*b,.25)
        for m,d in [(67,1),(72,1),(72,.5),(74,.5),(72,.5),(71,.5),(69,1),(69,1),(69,1),(74,1),(74,.5),(76,.5),(74,.5),(72,.5),(71,1),(67,1),(67,1),(76,1),(76,.5),(77,.5),(76,.5),(74,.5),(72,1),(69,1),(67,.5),(67,.5),(69,1),(74,1),(71,1),(72,2)]:note(m,t,.5);t+=d*b
    x/=abs(x).max();wavfile.write('mus3.wav',sr,(x*30000).astype(np.int16));print('musica',round(t,1))
if __name__=='__main__':
    music()
    with Pool(4) as p:p.map(X.go,list(map(int,sys.argv[1].split(','))) if len(sys.argv)>1 else range(1,int(X.FPS*X.DUR)+1),8)
