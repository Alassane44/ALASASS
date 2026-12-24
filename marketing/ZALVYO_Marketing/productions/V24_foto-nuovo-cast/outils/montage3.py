import subprocess as sp,json,numpy as np
from concurrent.futures import ThreadPoolExecutor
V='/home/user/ALASASS/marketing/ZALVYO_Marketing/productions/V24_foto-nuovo-cast/'; C=V+'clips/plan_'
def ff(*a): sp.run(['ffmpeg','-v','error','-y',*map(str,a)],check=True)
def pr(f): return float(sp.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
F='scale=1080:1920:flags=lanczos,unsharp=5:5:0.35,setsar=1,fps=24,format=yuv420p'
cut='silenceremove=start_periods=1:start_threshold=-42dB:stop_periods=-1:stop_duration=0.16:stop_threshold=-42dB'
def voix(o,src,a,z): ff('-ss',a,'-t',z-a,'-i',V+f'voix/voix_{src}_prise1.mp3','-af',cut,'-ac',1,'-ar',44100,o); return pr(o)
n=voix('m/n23.wav','sofia-narration',23.4,26.98); vd=voix('m/o25.wav','sofia',9.08,11.3); er=voix('m/o28.wav','sofia',15.05,16.7); us=voix('m/o34.wav','sofia',24.02,25.0)
print('voix off',[round(x,2) for x in(n,vd,er,us)])
# plan, clip, entree, duree
q=lambda x:round(x*24)/24
P=[('23','23',.25,q(n+.22)),('24','24',.42,q(1.88)),('25','25',.95,q(max(vd+.25,2.4))),('26','26',.40,q(2.95)),('27','27',.38,q(2.66)),('28','28',0,q(2.1)),('29','29',.56,q(1.95)),('30','28',3.55,q(1.05)),
('31','31',.26,q(2.80)),('32','32',.35,q(.80)),('33','31',3.22,q(1.36)),('34','34',1.25,q(us+.2)),('35','35',.20,q(3.54)),('36','34',2.36,q(2.95))]
def vid(p):
    k,c,a,d=p; ff('-ss',a,'-i',C+c+'.mp4','-vf',F,'-frames:v',round(d*24),'-c:v','libx264','-preset','veryfast','-crf','17','-an',f'm/w{k}.mp4')
with ThreadPoolExecutor(3) as ex: list(ex.map(vid,P))
T={};E={};t=0
for k,c,a,d in P: T[k]=t;E[k]=a;t+=d; assert a+d<=pr(C+c+'.mp4')+.01,(k,a+d)
at=lambda k,x:T[k]+x-E[k]    # instant du clip -> instant du bloc
A=[('m/n23.wav',0,n,T['23']+.10,1),('up/a24.mp3',.51,2.05,at('24',.55),.967),('m/o25.wav',0,vd,T['25']+.10,1),('up/a26.mp3',.56,3.3,at('26',.49),.992),('up/a27.mp3',.51,2.9,at('27',.50),.98),
('m/o28.wav',0,er,T['28']-.02,er/1.46 if er>1.46 else 1),('up/a28.mp3',1.60,2.0,at('28',1.53),1),('up/a29.mp3',.86,2.4,at('29',.69),.92),('up/a28.mp3',3.89,4.5,at('30',3.79),.93),('up/a31.mp3',.45,3.16,at('31',.35),1.036),('up/a31.mp3',3.43,4.6,at('33',3.33),1.03),
('m/o34.wav',0,us,T['34']+.06,1),('up/a35.mp3',.64,1.76,at('35',.30),.935),('up/a35.mp3',2.0,2.52,at('35',1.95),.88),('up/a35.mp3',2.60,3.33,at('35',2.89),.94),('up/a34.mp3',2.41,3.53,at('36',2.49),.96),('up/a34.mp3',3.60,4.62,at('36',3.95),.91)]
def rms(f,a,z):
    x=np.frombuffer(sp.run(['ffmpeg','-v','error','-ss',str(a),'-t',str(z-a),'-i',f,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32); r=(x[:len(x)//320*320].reshape(-1,320)**2).mean(1); return 10*np.log10(r[r>r.max()/300].mean())
I=[];g='';W=[]
for i,(f,a,z,s,r) in enumerate(A):
    G=-19-rms(f,a,z); d=(z-a)/r; W.append((round(s,2),round(s+d,2)))
    I+=['-ss',a,'-t',z-a,'-i',f]; g+=f'[{i}:a]aresample=44100,aformat=channel_layouts=mono,atempo={r},volume={G:.2f}dB,afade=t=in:d=0.01,afade=t=out:st={d-.03:.3f}:d=0.03,adelay={round(max(s,0)*1000)}:all=1[a{i}];'
b=len(A)
# ambiance : bruit de magasin continu pris dans le plan 25 (sans parole) + pas du plan 23
I+=['-stream_loop',-1,'-ss',.3,'-t',t,'-i',C+'25.mp4','-ss',E['23'],'-t',P[0][3],'-i',C+'23.mp4']
g+=f"[{b}:a]aresample=44100,aformat=channel_layouts=mono,volume=12dB,afade=t=in:d=0.1[e0];[{b+1}:a]aresample=44100,aformat=channel_layouts=mono,volume=4dB,afade=t=out:st={P[0][3]-.15}:d=0.15[e1];"
m=len(A)
g+=''.join(f'[a{i}]' for i in range(m))+f'amix=inputs={m}:normalize=0:duration=longest,loudnorm=I=-15.5:TP=-1.5:LRA=9,aresample=44100[vo];[vo][e0][e1]amix=inputs=3:normalize=0:duration=longest,alimiter=limit=0.85:level=disabled,apad[out]'
ff(*I,'-filter_complex',g,'-map','[out]','-t',t,'-ac',2,'-ar',44100,'m/son3.wav')
D0=50.583333; print('sonT',pr('m/sonT.wav'))
ff('-i','m/sonT.wav','-i','m/son3.wav','-filter_complex',f'[0:a]apad=whole_dur={D0}[x];[1:a]apad=whole_dur={t}[y];[x][y]concat=n=2:v=0:a=1','m/sonT3.wav')
open('m/l3.txt','w').write(open('m/l2.txt').read()+''.join(f"file 'w{p[0]}.mp4'\n" for p in P))
O='m/v1_1-36.mp4'
ff('-f','concat','-i','m/l3.txt','-i','m/sonT3.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','224k','-movflags','+faststart',O)
json.dump({'T':T,'W':W,'t':t},open('m/t3.json','w'))
print('bloc',round(t,2),'total',pr(O)); print([(k,round(D0+v,2)) for k,v in T.items()]); print('voix',[(round(D0+a,2),round(D0+b,2)) for a,b in W])
for a,b in zip(W,W[1:]): print(round(b[0]-a[1],2),end=' ')
