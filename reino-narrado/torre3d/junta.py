
import subprocess,os
os.chdir('/tmp/claude-0/s/064421305076/scratchpad/torre');W,H=540,960;N=W*H*3
t=[float(x) for x in open('t.txt').read().split()];D=t[0];ts=t[1:15]+[D];nota=t[15]
G=[('g0.rgb',0,298),('g1.rgb',382,432),('g2.rgb',603,827)]
q=lambda x:max(0,int(-(-(x*15-.5)//1)))   # primeiro fotograma (a 15 fps) de cada plano
cuts=sorted(set([q(x) for x in ts]+[q(nota)]));segs=[];last=0
for a,b in zip(cuts,cuts[1:]):
    g=next((g for g in G if g[1]<=a<g[2]),None);segs.append((a,min(b,g[2]) if g else b,g,b))
P=[];L=[]
for k,(a,b,g,e) in enumerate(segs):
    f=f's{k}.mp4';L.append(f"file {f}")
    if g:
        d=open(g[0],'rb');d.seek((a-g[1])*N);raw=d.read((b-a)*N);last=raw[-N:];n=(e-a)*2
        vf=f'tpad=start=1:start_mode=clone:stop=3:stop_mode=clone,minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:vsbmc=1:scd=none,trim=start_frame=2,setpts=PTS-STARTPTS,tpad=stop=8:stop_mode=clone'
    else:raw=last;n=(e-a)*2;vf=f'loop={n}:1:0,fps=30'
    open(f's{k}.rgb','wb').write(raw)
    P.append(subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','15','-i',f's{k}.rgb','-vf',vf,'-frames:v',str(n),'-r','30','-c:v','libx264','-crf','10','-preset','fast','-g','10','-pix_fmt','yuv420p',f]))
    if len(P)%4==0:[p.wait() for p in P]
[p.wait() for p in P];open('l.txt','w').write('\n'.join(L))
subprocess.run('ffmpeg -v error -y -f concat -i l.txt -c copy bg.mp4',shell=True,check=True)
for k in range(len(segs)):os.remove(f's{k}.rgb')
print([(a,b) for a,b,_,_ in segs]);print(subprocess.run('ffprobe -v error -count_packets -show_entries stream=nb_read_packets,duration -of csv=p=0 bg.mp4',shell=True,capture_output=True,text=True).stdout)
