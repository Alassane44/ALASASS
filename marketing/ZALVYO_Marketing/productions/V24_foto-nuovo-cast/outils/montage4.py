import subprocess as sp,json,numpy as np
from concurrent.futures import ThreadPoolExecutor
V='/home/user/ALASASS/marketing/ZALVYO_Marketing/productions/V24_foto-nuovo-cast/'; C=V+'clips/plan_'
def ff(*a): sp.run(['ffmpeg','-v','error','-y',*map(str,a)],check=True)
def pr(f): return float(sp.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
F='scale=1080:1920:flags=lanczos,unsharp=5:5:0.35,setsar=1,fps=24,format=yuv420p'
cut='silenceremove=start_periods=1:start_threshold=-42dB:stop_periods=-1:stop_duration=0.16:stop_threshold=-42dB'
def voix(o,src,a,z): ff('-ss',a,'-t',z-a,'-i',V+f'voix/voix_{src}_prise1.mp3','-af',cut,'-ac',1,'-ar',44100,o); return pr(o)
io=voix('m/o40.wav','signora-han',10.78,12.6); ma=voix('m/o43.wav','signora-han',21.36,22.98); du=voix('m/o45.wav','signora-han',24.93,26.7)
print('voix off',[round(x,2) for x in(io,ma,du)])
q=lambda x:round(x*24)/24
P=[('36b','34',2.36,q(1.42)),('37','37',.30,q(1.30)),('38','38',2.15,q(.88)),('39','39',.74,q(4.06)),('40','40',.4,q(io+.22)),('41','41',.32,q(6.06)),('42','42',.64,q(2.46)),('43','43',1.0,q(ma+.16)),('44','44',.46,q(1.86)),
('45','40',2.75,q(du+.2)),('46','39',5.12,q(.8)),('47','47',.72,q(1.32)),('48','44',3.56,q(2.4))]
def vid(p):
    k,c,a,d=p; ff('-ss',a,'-i',C+c+'.mp4','-vf',F,'-frames:v',round(d*24),'-c:v','libx264','-preset','veryfast','-crf','17','-an',f'm/w{k}.mp4')
with ThreadPoolExecutor(3) as ex: list(ex.map(vid,P))
T={};E={};t=0
for k,c,a,d in P: T[k]=t;E[k]=a;t+=d; assert a+d<=pr(C+c+'.mp4')+.01,(k,a+d)
at=lambda k,x:T[k]+x-E[k]    # instant du clip -> instant du bloc
A=[('up/a34.mp3',2.41,3.53,at('36b',2.49),.96),('up/a34.mp3',3.60,4.62,T['37']+.08,1),('up/a39.mp3',.56,2.54,at('39',.46),.957),('up/a39.mp3',2.86,4.59,at('39',2.90),.977),('m/o40.wav',0,io,T['40']+.08,1),
('up/a41.mp3',.60,2.58,at('41',.42),.945),('up/a41.mp3',2.89,4.90,at('41',2.87),.98),('up/a41.mp3',5.15,6.08,at('41',5.21),.93),('up/a42.mp3',.72,2.80,at('42',.77),.94),('m/o43.wav',0,ma,T['43']+.05,1),
('up/a44.mp3',.52,1.23,at('44',.53),1),('up/a44.mp3',1.60,2.12,at('44',1.64),.98),('m/o45.wav',0,du,T['45']+.06,1),('up/a47.mp3',1.12,1.95,at('47',.88),.905),('up/a44.mp3',3.46,5.44,at('48',3.71),.952)]
def rms(f,a,z):
    x=np.frombuffer(sp.run(['ffmpeg','-v','error','-ss',str(a),'-t',str(z-a),'-i',f,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32); r=(x[:len(x)//320*320].reshape(-1,320)**2).mean(1); return 10*np.log10(r[r>r.max()/300].mean())
I=[];g='';W=[]
for i,(f,a,z,s,r) in enumerate(A):
    G=-19-rms(f,a,z); d=(z-a)/r; W.append((round(s,2),round(s+d,2)))
    I+=['-ss',a,'-t',z-a,'-i',f]; g+=f'[{i}:a]aresample=44100,aformat=channel_layouts=mono,atempo={r},volume={G:.2f}dB,afade=t=in:d=0.01,afade=t=out:st={d-.03:.3f}:d=0.03,adelay={round(max(s,0)*1000)}:all=1[a{i}];'
b=len(A)
# ambiance : bruit de magasin continu pris dans le plan 25 (sans parole) + pas du plan 23
I+=['-stream_loop',-1,'-ss',.3,'-t',t,'-i',C+'25.mp4']
g+=f"[{b}:a]aresample=44100,aformat=channel_layouts=mono,volume=12dB[e0];"
m=len(A)
g+=''.join(f'[a{i}]' for i in range(m))+f'amix=inputs={m}:normalize=0:duration=longest,loudnorm=I=-15.5:TP=-1.5:LRA=9,aresample=44100[vo];[vo][e0]amix=inputs=2:normalize=0:duration=longest,alimiter=limit=0.85:level=disabled,apad[out]'
ff(*I,'-filter_complex',g,'-map','[out]','-t',t,'-ac',2,'-ar',44100,'m/son4.wav')
D0=50.583333+28.375
ff('-i','m/sonT3.wav','-i','m/son4.wav','-filter_complex',f'[0:a]atrim=0:{D0},apad=whole_dur={D0}[x];[1:a]apad=whole_dur={t}[y];[x][y]concat=n=2:v=0:a=1','m/sonT4.wav')
L=[l for l in open('m/l3.txt') if 'w36.mp4' not in l]; open('m/l4.txt','w').write(''.join(L)+''.join(f"file 'w{p[0]}.mp4'\n" for p in P))
O='m/v1_1-48.mp4'
ff('-f','concat','-i','m/l4.txt','-i','m/sonT4.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','224k','-movflags','+faststart',O)
json.dump({'T':T,'W':W,'t':t,'D0':D0},open('m/t4.json','w'))
print('bloc',round(t,2),'total',pr(O)); print([(k,round(D0+v,2)) for k,v in T.items()]); print('voix',[(round(D0+a,2),round(D0+b,2)) for a,b in W])
print('silences',[round(b[0]-a[1],2) for a,b in zip(W,W[1:])])
