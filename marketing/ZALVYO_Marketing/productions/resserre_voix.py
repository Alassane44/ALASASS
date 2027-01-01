# Resserre les silences d'une voix off au rythme de l'original. usage : python3 resserre_voix.py entree.mp3 sortie.wav pause_max_s
import sys,subprocess,numpy as np,soundfile as sf
f,o,M=sys.argv[1],sys.argv[2],float(sys.argv[3]);sr=44100
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
h=sr//100;r=np.array([np.sqrt(np.mean(x[i:i+h]**2)) for i in range(0,len(x)-h,h)]);q=r<np.percentile(r,90)*10**(-float(sys.argv[4] if len(sys.argv)>4 else 36)/20)
out=[];i=0;c=int(.02*sr);last=0;n=0
while i<len(q):
    if q[i]:
        j=i
        while j<len(q) and q[j]:j+=1
        L=(j-i)/100
        if L>M:
            a=i*h+int(M*.6*sr);b=j*h-int(M*.4*sr)   # on garde la fin du mot et l'attaque du suivant
            out.append((last,a));last=b;n+=1
        i=j
    else:i+=1
out.append((last,len(x)));y=np.zeros(0,np.float32)
for a,b in out:
    s=x[a:b].copy()
    if len(y):
        k=np.linspace(0,1,c,dtype=np.float32);y[-c:]=y[-c:]*(1-k)+s[:c]*k;s=s[c:]
    y=np.concatenate([y,s])
sf.write(o,y,sr);print('%d pauses resserrees : %.1f s -> %.1f s'%(n,len(x)/sr,len(y)/sr))
