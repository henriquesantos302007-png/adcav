import sys
sys.path.insert(0,'gs')
from gem import tts
L=[];c=[]
for l in open('/home/user/adcav/reino-narrado/voz/roteiros/oitavo-pedestal.txt'):
    l=l.strip()
    if l.startswith('#'):c.append(len(L))
    elif l:L.append(l)
B=[(0,c[1]),(c[1],c[4]),(c[4],len(L))]
v,i=sys.argv[1],int(sys.argv[2]);a,b=B[i];print(a,b);tts('\n\n'.join(L[a:b]),v,f'gs/b{i}-{v}.wav')
