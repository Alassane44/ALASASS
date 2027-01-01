# Verifie que la musique va jusqu'au bout : niveau dans les creux de la voix, par tranche de 5 s, sur la video FINALE
# usage : python3 controle_musique.py video.mp4 ...
import subprocess as sp,numpy as np,sys
for f in sys.argv[1:]:
    x=np.frombuffer(sp.run(['ffmpeg','-v','error','-i',f,'-vn','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
    n=800;e=20*np.log10(np.sqrt((x[:len(x)//n*n].reshape(-1,n)**2).mean(1))+1e-6)
    c=[np.percentile(e[i:i+100],8) for i in range(0,len(e)-20,100)];med=np.median(c)
    bad=[f'{5*i}s' for i,v in enumerate(c) if v<med-12 or v<-50]
    print(f.split('/')[-1],'|',' '.join(f'{v:.0f}' for v in c),'|','TROU : '+','.join(bad) if bad else 'OK')
