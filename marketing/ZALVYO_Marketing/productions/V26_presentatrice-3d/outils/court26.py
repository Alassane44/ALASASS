# V26 version courte : phrases choisies dans la version complete (memes images, meme voix), musique continue
import math,subprocess as sp,numpy as np,soundfile as sf
SEG=[(0,6.40),(16.27,19.62),(23.42,32.105),(73.38,82.98),(89.42,96.53),(115.34,135.3)]
F=[(math.ceil(a*30-1e-6),math.ceil(b*30-1e-6)) for a,b in SEG]; n=sum(b-a for a,b in F); D=n/30
x,sr=sf.read('v135.wav'); x=x.mean(1) if x.ndim>1 else x
def creux(t):
    if t<.05: return 0
    if t>len(x)/sr-.05: return len(x)
    w=int(.02*sr); return min(range(int((t-.12)*sr),int((t+.12)*sr),int(.004*sr)),key=lambda i:(x[max(0,i-w//2):i+w//2]**2).sum())
o=np.zeros(int(round(D*sr))); p=0
for a,b in F:
    ca,cb=creux(a/30),creux(b/30); s=x[ca:cb].copy(); f=int(.004*sr); s[:f]*=np.linspace(0,1,f); s[-f:]*=np.linspace(1,0,f)
    k=int(p/30*sr)+ca-int(a/30*sr); s=s[max(0,-k):]; k=max(0,k); s=s[:len(o)-k]; o[k:k+len(s)]+=s; print(round(p/30,2),'<-',a/30,b/30,'coupe',round(ca/sr,3),round(cb/sr,3)); p+=b-a
sf.write('vcorta.wav',o,sr); print('duree',D)
sp.run(f'ffmpeg -v error -y -i vcorta.wav -i m135.wav -filter_complex "[1]atrim=0:{D},volume=-1.2dB,afade=t=out:st={D-1}:d=1[m];[0]aformat=channel_layouts=stereo[v];[v][m]amix=2:normalize=0:duration=first" -c:a aac -b:a 192k scorta.m4a',shell=True,check=True)
sel='+'.join(f'between(n,{a},{b-1})' for a,b in F)
P=[sp.Popen(['ffmpeg','-v','error','-y','-i',src,'-i','scorta.m4a','-vf',f"select='{sel}',setpts=N/30/TB",'-map','0:v','-map','1:a','-r','30','-c:v','libx264','-crf','20','-preset','veryfast','-threads','2','-pix_fmt','yuv420p','-c:a','copy','-movflags','+faststart',out]) for src,out in (('all4_v.mp4','c26_9x16.mp4'),('c45_all.mp4','c26_4x5.mp4'))]
for q in P: assert q.wait()==0
