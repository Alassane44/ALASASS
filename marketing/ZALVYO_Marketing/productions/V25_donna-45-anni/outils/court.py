# version courte : phrases choisies, meme voix, memes plans, aucune plante
import sys; A=sys.argv[1:]; sys.argv=['court','plan']
import subprocess,numpy as np,soundfile as sf
from concurrent.futures import ThreadPoolExecutor
import lot7_video as L, fin45 as F5
TT,END,SB,R=L.TT,L.END,L.SB,L.R
# (premier sous-titre, dernier, [(plan, decalage, images)])
C=[(0,3,[('1',0,164),('2a',0,100),('2b',0,43),('3',0,2)]),
(18,18,[('24',0,41),('25',0,25),('26',0,32)]),(20,21,[('30',0,34),('31',0,50),('32',0,67)]),(22,22,[('33',0,47),('34',0,38)]),
(24,24,[('36',0,22),('38s',0,57)]),(28,28,[('43',0,45),('44',0,26)]),(34,34,[('47',27,68)]),(35,35,[('50',0,42)]),
(36,36,[('51',0,26),('52',0,36),('53',0,19)]),(38,38,[('55',0,32),('56',0,17)]),(39,39,[('57',0,67)]),(40,42,[('site',0,183)]),
(43,43,[('61',0,25),('62',0,38)]),(46,46,[('67',0,END-TT[46])])]
C[0][2][2]=('2b',0,43) ; C[0][2].pop()          # pas de plan 3 (2 images seulement)
q=[r for r in R if str(r[0])=='38'][0]; q=('38s',)+tuple(q[1:7])+(57,)+tuple(q[8:]); L.go(q); F5.OFF['38s']=F5.OFF['38']; F5.g45(q)
x,sr=sf.read('voce_cut.wav'); x=x.mean(1) if x.ndim>1 else x
def creux(t):                                     # point le plus silencieux autour de la coupe
    if t<.05: return 0
    if t>len(x)/sr-.05: return len(x)
    w=int(.02*sr); c=range(int((t-.12)*sr),int((t+.12)*sr),int(.004*sr)); return min(c,key=lambda i:(x[max(0,i-w//2):i+w//2]**2).sum())
P=[];U=[];n=0; out=np.zeros(int(60*sr))
for a,b,pl in C:
    s=TT[a]; e=(TT+[END])[b+1]; d=e-s; k=sum(p[2] for p in pl)
    if k!=d: p=pl[-1]; pl[-1]=(p[0],p[1],p[2]+d-k)
    ca,cb=creux(s/30),creux(e/30); o=int(n/30*sr)+ca-int(s/30*sr); seg=x[ca:cb].copy(); f=int(.004*sr); seg[:f]*=np.linspace(0,1,f); seg[-f:]*=np.linspace(1,0,f)
    if o<0: seg=seg[-o:]; o=0
    out[o:o+len(seg)]+=seg
    U+=[(i,n+TT[i]-s) for i in range(a,b+1)]; P+=pl; n+=d
sf.write('voce_corta.wav',out[:int(n/30*sr)],sr); D=n/30
subprocess.run(['ffmpeg','-v','error','-y','-i','voce_corta.wav','-i','mus/mus.wav','-filter_complex',f"[0:a]highpass=f=70,loudnorm=I=-15:TP=-1.5:LRA=7,aresample=44100,aformat=channel_layouts=stereo,apad[v];[1:a]volume=-1dB,atrim=0:{D},afade=t=out:st={D-1.5}:d=1.5[m];[v][m]amix=inputs=2:duration=shortest:normalize=0,alimiter=limit=0.89:level=0[a]",'-map','[a]','mixc.wav'],check=True)
L.sub(SB[34][0],'gc34.png',1590)
def rend(v):
    pre,g,H,cr,out=('m_','g',1920,'',"corta_9x16.mp4") if v==9 else ('c_','h',1350,'crop=1080:1350:0:%d',"corta_4x5.mp4")
    I=[];f='';j=0
    for i,(p,o,k) in enumerate(P): I+=['-i',f'{pre}{p}.mp4']; f+=f"[{i}:v]trim=start_frame={o}:end_frame={o+k},setpts=N/30/TB,tpad=stop_mode=clone:stop=6,trim=end_frame={k},setsar=1,format=yuv420p[p{i}];"
    N=len(P); t=f'sc{v}.txt'
    nm=lambda i:'gc34.png' if (v==9 and i==34) else f'{g}{i}.png'
    open(t,'w').write(''.join(f"file {nm(i)}\nduration {((U[j+1][1] if j+1<len(U) else n)-s)/30:.6f}\n" for j,(i,s) in enumerate(U))+f'file {nm(U[-1][0])}\n')
    I+=['-i','fl.png','-i','fl2.png','-f','concat','-i',t,'-i','mixc.wav']; s2=164
    c1,c2=('crop=1080:1350:0:150','crop=1080:1350:0:110') if v==5 else('null','null')
    f+=''.join(f'[p{i}]' for i in range(N))+f"concat=n={N}:v=1,setpts=N/30/TB[v];[{N}]{c1}[a1];[{N+1}]{c2}[a2];[v][a1]overlay=enable='lt(n,42)'[a];[a][a2]overlay=enable='between(n,{s2},{s2+16})'[b];[{N+2}:v]fps=30,format=rgba[s];[b][s]overlay=eof_action=repeat,trim=end_frame={n},format=yuv420p[o]"
    subprocess.run(['ffmpeg','-v','error','-y']+I+['-filter_complex',f,'-map','[o]','-map',f'{N+3}:a','-r','30','-frames:v',str(n),'-c:v','libx264','-crf','20','-preset','veryfast','-c:a','aac','-b:a','192k','-movflags','+faststart',out],check=True)
with ThreadPoolExecutor(2) as e: list(e.map(rend,(9,5)))
print('images',n,'duree',round(D,2),P)
