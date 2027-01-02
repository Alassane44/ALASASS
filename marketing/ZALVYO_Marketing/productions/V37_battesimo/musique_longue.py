# Piano de V34 allonge a la duree voulue : on rejoue un passage d'un nombre entier de mesures, raccord la ou les notes se ressemblent le plus.
import subprocess as sp,numpy as np,librosa
def faire(FIN,sr):
    m=np.frombuffer(sp.run(['ffmpeg','-v','error','-i','../V34_mio_marito/musique/V34_musique_piano.mp3','-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
    y=librosa.resample(m,orig_sr=sr,target_sr=11025);_,b=librosa.beat.beat_track(y=y,sr=11025,start_bpm=78,tightness=200);b=librosa.frames_to_time(b,sr=11025);pas=np.polyfit(np.arange(len(b)),b,1)[0]
    R=librosa.feature.rms(y=y,hop_length=512)[0];ft=11025/512;fin=np.where(R>R.max()*.02)[0][-1]/ft-4.2;C=librosa.feature.chroma_cqt(y=y,sr=11025,hop_length=512);w=int(3*ft);best=None
    for mes in range(-20,40):   # fin du 1er passage t+L -> reprise a t
        L=mes*4*pas;D0=fin+L-FIN   # secondes coupees au debut
        if not(21<D0<48): continue
        for t in b[(b>35)&(b<130)]:
            i,j=int((t+L)*ft),int(t*ft)
            if i-w<0 or i+w>=C.shape[1] or t+L<D0+15: continue
            s=(C[:,i-w:i+w]*C[:,j-w:j+w]).sum()/np.sqrt((C[:,i-w:i+w]**2).sum()*(C[:,j-w:j+w]**2).sum())-abs(np.log(R[i-w:i+w].mean()/R[j-w:j+w].mean()))*.15
            if best is None or s>best[0]: best=(s,t,L,D0)
    s,t,L,D0=best;print('musique : raccord %.2f, reprise a %.1f s, %+.1f s, debut coupe %.1f s'%(s,t,L,D0))
    x=int(.35*sr);i,j=int((t+L)*sr),int(t*sr);r=np.sqrt(np.linspace(0,1,x));M=np.concatenate([m[:i-x//2],m[i-x//2:i-x//2+x]*r[::-1]+m[j-x//2:j-x//2+x]*r,m[j-x//2+x:]])
    M=M[max(0,int(D0*sr)):];k=int(.5*sr);M[:k]*=np.linspace(0,1,k);n=int((FIN+.02)*sr);M=np.concatenate([M,np.zeros(max(0,n-len(M)),np.float32)])[:n]
    e=np.array([np.sqrt((M[q:q+4*sr]**2).mean())+1e-5 for q in range(0,n,sr)]);g=np.clip((np.median(e)/e)**.85,.5,7);g[-7:]=np.minimum(g[-7:],g[-8]);M*=np.interp(np.arange(n),np.arange(len(g))*sr,g)
    c=int(.5*sr);M[-c:]*=np.linspace(1,.0,c);return M
