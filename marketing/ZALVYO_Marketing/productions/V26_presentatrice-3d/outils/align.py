# compare l'enveloppe de la voix du clip a celle du guide : decalage par morceaux
import sys,subprocess as sp,numpy as np
def env(f):
    x=np.frombuffer(sp.run(['ffmpeg','-v','error','-i',f,'-af','highpass=f=150,lowpass=f=4000','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
    e=np.log10((x[:len(x)//160*160].reshape(-1,160)**2).mean(1)+1e-7); return np.convolve(e,np.ones(3)/3,'same')
for k in sys.argv[1:]:
    a,b=env(f'a{k}.mp3'),env(f'c{k}.mp4'); print('clip',k,len(a)/100,len(b)/100)
    for s in range(0,len(a)-90,40):
        w=a[s:s+100]; best=max(((np.corrcoef(w,b[s+d:s+d+len(w)])[0,1],d) for d in range(-60,61) if s+d>=0 and s+d+len(w)<=len(b)),default=(0,0)); print(f'  {s/100:.1f}s decal {best[1]*10} ms corr {best[0]:.2f}')
