import subprocess as sp,os,json
from concurrent.futures import ThreadPoolExecutor
V='/home/user/ALASASS/marketing/ZALVYO_Marketing/productions/V24_foto-nuovo-cast/'; C=V+'clips/plan_'
def ff(*a): sp.run(['ffmpeg','-v','error','-y',*map(str,a)],check=True)
def pr(f): return float(sp.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
F='scale=1080:1920:flags=lanczos,unsharp=5:5:0.35,setsar=1,fps=24,format=yuv420p'
NB='hue=s=0,eq=contrast=1.10:brightness=-0.02,'
q=lambda x:round(x*24)/24
cut='silenceremove=start_periods=1:start_threshold=-42dB:stop_periods=-1:stop_duration=0.16:stop_threshold=-42dB'
def voix(o,src,a,z): ff('-ss',a,'-t',z-a,'-i',V+f'voix/voix_{src}_prise1.mp3','-af',cut,'-ac',1,'-ar',44100,o); return pr(o)
n=voix('m/s1.wav','sofia-narration',5.55,11.0),voix('m/s2.wav','sofia-narration',11.75,15.75),voix('m/s3a.wav','sofia-narration',16.05,20.75),voix('m/s3b.wav','sofia-narration',20.80,23.35),voix('m/la.wav','laura',4.05,7.95)
s1,s2,s3a,s3b,la=n; print('voix',[round(x,2) for x in n])
G=.12  # souffle entre deux phrases
d15=2.0; d16=q((s1+G+.1-d15)*.52); d17=q(s1+G+.1-d15-d16); d18=q(s2+G+.15)
r19=.918; fin19=2.002; ini19=.42; lag=.22
d19=q(fin19-ini19+lag+la+.15); d20=q((s3a+.1)*.54); d21=q(s3a+.1-d20); d22=q(s3b+.35)
P=[('15',.15,d15,1),('16',.25,d16,1),('17',.1,d17,1),('18',.3,d18,1),('19',ini19,d19,0),('20',.35,d20,0),('21',.1,d21,0),('22',.1,d22,0)]
def vid(p):
    k,a,d,nb=p; ff('-ss',a,'-i',C+k+'.mp4','-vf',(NB if nb else '')+F,'-frames:v',round(d*24),'-c:v','libx264','-preset','veryfast','-crf','17','-an',f'm/v{k}.mp4')
with ThreadPoolExecutor(3) as ex: list(ex.map(vid,P))
T={};t=0
for k,a,d,_ in P: T[k]=t; t+=d; assert a+d<=pr(C+k+'.mp4')+.01,(k,a+d)
print('plans',[(k,round(T[k],2),round(d,2)) for k,_,d,_ in P],'bloc',round(t,2))
A=[('m/s1.wav',.10,1),('m/s2.wav',T['18']+.08,1),('up/a19.mp3',None,r19),('m/la.wav',T['19']+fin19-ini19+lag,1),('m/s3a.wav',T['20']+.05,1),('m/s3b.wav',T['22']+.05,1)]
I=[];g=''
for i,(f,at,r) in enumerate(A):
    ex=''
    if at is None: I+=['-ss',.53,'-t',1.40]; at=T['19']+.5685-ini19-.03/r
    if f=='m/la.wav': ex='lowpass=f=3200,volume=0.8,'  # derriere la porte
    I+=['-i',f]; g+=f'[{i}:a]aresample=44100,aformat=channel_layouts=mono,atempo={r},{ex}afade=t=in:d=0.01,adelay={round(at*1000)}:all=1[a{i}];'
b=len(A); vol={'15':-6,'16':10,'17':-14,'18':22,'19':None,'20':22,'21':8,'22':22}; E=[]
for k,a,d,_ in P:
    if k=='19': src,ss,v=C+'10.mp4',0,20
    else: src,ss,v=C+k+'.mp4',a,vol[k]
    I+=['-stream_loop',-1,'-ss',ss,'-t',d,'-i',src]; g+=f"[{b}:a]aresample=44100,aformat=channel_layouts=mono,volume={v}dB,afade=t=in:d=0.08,afade=t=out:st={d-.08}:d=0.08,adelay={round(T[k]*1000)}:all=1[e{k}];"; E.append(f'[e{k}]'); b+=1
m=len(A)
g+=''.join(f'[a{i}]' for i in range(m))+f'amix=inputs={m}:normalize=0:duration=longest,loudnorm=I=-15.5:TP=-1.5:LRA=9,aresample=44100[vo];[vo]'+''.join(E)+f'amix=inputs={1+len(E)}:normalize=0:duration=longest,alimiter=limit=0.85,apad[out]'
ff(*I,'-filter_complex',g,'-map','[out]','-t',t,'-ac',2,'-ar',44100,'m/son2.wav')
ff('-i','m/son.wav','-i','m/son2.wav','-filter_complex',f'[0:a]apad=whole_dur=28.75[x];[1:a]apad=whole_dur={t}[y];[x][y]concat=n=2:v=0:a=1','m/sonT.wav')
open('m/l2.txt','w').write(open('m/l.txt').read()+''.join(f"file 'v{p[0]}.mp4'\n" for p in P))
O=V+'final/debut_plans_1-22_v1.mp4'
ff('-f','concat','-i','m/l2.txt','-i','m/sonT.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart',O)
print(sp.run(['ffprobe','-v','error','-show_entries','stream=codec_type,width,height,duration:format=size','-of','csv=p=0',O],capture_output=True,text=True).stdout)
sp.run(['ffmpeg','-v','error','-y','-ss','28.75','-i',O,'-vf','fps=2.2,scale=200:-2,tile=12x5','-frames:v','1','-q:v','3','m/pl.jpg'])
