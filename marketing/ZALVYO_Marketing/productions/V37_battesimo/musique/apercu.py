# Aperçu voix + musique (gratuit). Musique : piano de V34 (ElevenLabs Music, libre), niveau calé comme l'original Flova V15.
import subprocess as sp,numpy as np,librosa,os
d=os.path.dirname(os.path.abspath(__file__));src=d+'/../../V34_mio_marito/musique/V34_musique_piano.mp3';v=d+'/../voix/V37_voix_gianluigi_prise1.mp3'
sr=44100
def ld(f,af='anull'): return np.frombuffer(sp.run(['ffmpeg','-v','error','-i',f,'-af',af,'-ac','2','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2).copy()
m=ld(src);V=ld(v,'loudnorm=I=-16:TP=-1.5:LRA=7')
y=librosa.resample(m.mean(1),orig_sr=sr,target_sr=11025);_,b=librosa.beat.beat_track(y=y,sr=11025,start_bpm=78,tightness=200);b=librosa.frames_to_time(b,sr=11025)
pas=np.polyfit(np.arange(len(b)),b,1)[0];print('tempo',60/pas)
# coupe d'un nombre entier de mesures, raccord choisi ou les notes se ressemblent le plus
D=len(V)/sr+1.5;lev=librosa.feature.rms(y=y,hop_length=512)[0];fin=np.where(lev>lev.max()*.02)[0][-1]*512/11025
C=librosa.feature.chroma_cqt(y=y,sr=11025,hop_length=512);ft=11025/512;best=None
for mes in range(8,36):
    L=mes*4*pas
    if not(-1.5<fin-L-D<26): continue
    for t in b[(b>fin-L-D+12)&(b<110)]:
        i,j,w=int(t*ft),int((t+L)*ft),int(3*ft)
        if j+w>=C.shape[1]: continue
        s=(C[:,i-w:i+w]*C[:,j-w:j+w]).sum()/np.sqrt((C[:,i-w:i+w]**2).sum()*(C[:,j-w:j+w]**2).sum())-abs(np.log(lev[i-w:i+w].mean()/lev[j-w:j+w].mean()))*.15
        if best is None or s>best[0]: best=(s,t,L,mes)
s,t,L,mes=best;print('raccord a %.2f s, %d mesures retirees, ressemblance %.2f, fin musique %.1f, voix %.1f'%(t,mes,s,fin-L,len(V)/sr))
x=int(.35*sr);i,j=int(t*sr),int((t+L)*sr);r=np.sqrt(np.linspace(0,1,x))[:,None]
M=np.vstack([m[:i-x//2],m[i-x//2:i-x//2+x]*r[::-1]+m[j-x//2:j-x//2+x]*r,m[j-x//2+x:]]);d0=max(0,fin-L-D);d0=b[np.argmin(abs(b-d0))]-.05 if d0>1 else 0;M=M[int(d0*sr):];f0=int(.8*sr) if d0 else 1;M[:f0]*=np.linspace(0,1,f0)[:,None];print('depart',round(d0,1));n=int(D*sr)+int(1.5*sr);M=np.vstack([M,np.zeros((max(0,n-len(M)),2),np.float32)])[:n]
# debut trop faible remonte doucement : gain lent
w=sr;e=np.array([np.sqrt((M[k:k+4*w]**2).mean())+1e-5 for k in range(0,n,w)]);g=np.clip((np.median(e)/e)**.7,.5,4.5);g[-4:]=g[-5];g=np.interp(np.arange(n),np.arange(len(g))*w,g)[:,None];M=M*g
VV=np.zeros((n,2),np.float32);VV[:len(V)]=V
act=np.abs(V).mean(1)>.02;rv=20*np.log10(np.sqrt((V[act]**2).mean()));rm=20*np.log10(np.sqrt((M[:len(V)]**2).mean()))
ecart=19;M*=10**((rv-ecart-rm)/20);out=VV+M
print('ecart voix/musique',ecart,'crete',np.abs(out).max())
sp.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(sr),'-ac','2','-i','-','-af','alimiter=limit=0.89:level=false','-b:a','192k',d+'/V37_apercu_voix_musique.mp3'],input=out.astype(np.float32).tobytes())
