# Coupe la chanson Suno d'Alass : voix des la 1re seconde, silences sans chant retires par mesures entieres (102 BPM)
import numpy as np,subprocess as sp,sys,json
src,out=sys.argv[1:3];R=48000;BAR=round(240/102.05*R)
x=np.frombuffer(sp.run(['ffmpeg','-v','error','-i',src,'-ac','2','-ar',str(R),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2);m=x.mean(1)
m8=m[:len(m)//8*8].reshape(-1,8).mean(1)
def choisir(a,b):                       # coupe [t, t+mesure] dans la zone sans voix, la ou les deux bords se ressemblent le plus
    best=None;w=R//8*3//10
    for t in np.arange(a,b-BAR/R+.0001,.02):
        for d in range(-120,121,4):
            i=int(t*R/8);j=i+BAR//8+d;u,v=m8[i-w//2:i+w//2],m8[j-w//2:j+w//2]
            c=float(u@v/np.sqrt((u@u)*(v@v)+1e-9))
            if best is None or c>best[0]:best=(c,i*8,j*8)
    return best
C=[choisir(*z) for z in((46.0,48.75),(59.5,62.4),(78.2,82.3),(116.0,118.95))]
for c,i,j in C:print('coupe %.2f -> %.2f ressemblance %.2f'%(i/R,j/R,c))
deb=int(9.45*R);f=int(.05*R);u=np.linspace(0,1,f)[:,None]**.5
o=x[deb:C[0][1]+f].copy();o[:f//2]*=np.linspace(0,1,f//2)[:,None]
for k,(c,i,j) in enumerate(C):
    e=(C[k+1][1]+f) if k+1<len(C) else int(148.6*R);n=x[j:e]
    o[-f:]=o[-f:]*(1-u**2)**.5+n[:f]*u;o=np.vstack([o,n[f:]])
k=int(1.5*R);o[-k:]*=np.linspace(1,0,k)[:,None]
p=sp.Popen(['ffmpeg','-v','error','-y','-f','f32le','-ac','2','-ar',str(R),'-i','-','-c:a','pcm_s16le',out],stdin=sp.PIPE);p.communicate(o.astype(np.float32).tobytes());print('duree',len(o)/R)
json.dump([[i/R,j/R] for _,i,j in C],open(out.replace('.wav','_coupes.json'),'w'))
