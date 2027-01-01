# Musique complete (76 s) a partir du morceau de 38 s : raccords sur la mesure, recales sur la forme d'onde
import numpy as np,subprocess as sp,wave
R=48000;x=np.frombuffer(sp.run(['ffmpeg','-v','error','-i','musique/V28_musique_108.mp3','-ac','2','-ar',str(R),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2)
m=x.mean(1);B=60/108*4
best=None
for bars in(14,15,16):                       # longueur de boucle : la plus ressemblante, hors fondu de fin
    L0=round(bars*B*R)
    for src in(0,1,2,4):
        s=round(src*B*R)
        a=m[s:s+R*2]
        if s+L0+R>34.3*R: continue
        for d in range(-1200,1201,8):
            b=m[s+L0+d:s+L0+d+R*2];n=min(len(a),len(b));n=min(n,int(34.5*R)-(s+L0+d))
            if n<R*.5:continue
            c=float(np.dot(a[:n:4],b[:n:4])/np.sqrt(np.dot(a[:n:4],a[:n:4])*np.dot(b[:n:4],b[:n:4])))
            if best is None or c>best[0]:best=(c,bars,src,s,s+L0+d)
c,bars,src,s,e=best;print('raccord: ressemblance %.2f, %d mesures, reprise a %.2f s, coupe a %.2f s'%(c,bars,s/R,e/R))
f=int(.04*R);u=np.linspace(0,1,f)[:,None];o=x[:e+f].copy()
while len(o)<77*R:
    o[-f:]=o[-f:]*(1-u)+x[s:s+f]*u;o=np.vstack([o,x[s+f:e+f]])
w=wave.open('musique/V28_musique_complete.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(R);w.writeframes((np.clip(o[:77*R],-1,1)*32767).astype('<i2').tobytes());w.close()
