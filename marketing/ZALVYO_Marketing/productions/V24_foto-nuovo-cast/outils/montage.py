import subprocess as sp,json,os
from concurrent.futures import ThreadPoolExecutor
V='/home/user/ALASASS/marketing/ZALVYO_Marketing/productions/V24_foto-nuovo-cast/'; C=V+'clips/plan_'; os.makedirs('m',exist_ok=True)
def ff(*a): sp.run(['ffmpeg','-v','error','-y',*map(str,a)],check=True)
F='scale=1080:1920:flags=lanczos,unsharp=5:5:0.35,setsar=1,fps=24,format=yuv420p'
X=['-c:v','libx264','-preset','veryfast','-crf','17','-an']
# narration sans vides
ff('-ss','0','-t','5.6','-i',V+'voix/voix_sofia-narration_prise1.mp3','-ac',1,'-ar',44100,'m/n0.wav')
N=json.load(open('../win/voix_sofia-narration_prise1.json')); e=next(w[2] for w in N if w[0].endswith('.'))
ff('-i','m/n0.wav','-t',e+.12,'-af','silenceremove=start_periods=1:start_threshold=-42dB:stop_periods=-1:stop_duration=0.16:stop_threshold=-42dB','m/n.wav')
nd=float(sp.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0','m/n.wav'],capture_output=True,text=True).stdout)
q=lambda x:round(x*24)/24
rew=q(1.125); d9=q((nd+.1-rew)*.52); d10=q(nd+.1-rew-d9)
# plan, [(debut, fin, vitesse)], voix [(ref_a,ref_z,muse_a,muse_z)]
P=[('01',[(.42,3.21,1)],[(.567,1.818,.547,1.735),(2.011,2.781,2.306,3.086)]),
('02',[(.5,3.25,1)],[]),('03',[(.29,2.125,1)],[(.592,1.354,.687,1.507)]),('04',[(1.5,3.375,1)],[]),
('NOIR',[(0,1.25,1)],[]),('06',[(.25,2.5,1)],[]),
('07',[(.55,1.83,1),(1.83,2.58,2.5),(2.58,4.12,1)],[(.563,1.039,.710,1.212),(1.155,1.355,1.515,1.783),(1.534,1.96,2.637,3.117)]),
('REW',[(0,rew,1)],'N'),('09',[(.6,.6+d9,1)],[]),('10',[(1.7,1.7+d10,1)],[]),
('11',[(.46,2.71,1)],[(.609,2.447,.587,2.559)]),('12',[(.62,2.58,1)],[(.627,2.244,.765,2.44)]),
('13',[(.58,2.33,1)],[(.619,1.679,.718,1.857)]),('14',[(2.1,3.85,1)],[])]
def vid(p):
    k,S,_=p; o=f'm/v{k}.mp4'
    if k=='NOIR': ff('-f','lavfi','-i','color=black:s=1080x1920:r=24','-frames:v',30,'-pix_fmt','yuv420p',*X,o); return
    if k=='REW':
        n=round(rew*24); z=n//4+1; I=[];g=''
        for i,c in enumerate(['06','04','03','01']):
            I+=['-ss',.3 if c!='04' else 1.2,'-t',1.6,'-i',C+c+'.mp4']; g+=f'[{i}:v]reverse,setpts=PTS/4,{F},trim=end_frame={z},setpts=PTS-STARTPTS[r{i}];'
        g+="[r0][r1][r2][r3]concat=n=4,rgbashift=rh=-9:bh=9,noise=alls=16:allf=t,eq=saturation=.8:contrast=1.05,drawgrid=w=0:h=6:t=2:c=black@0.22,drawbox=y='mod(n*47\\,1900)':h=36:w=iw:c=white@0.16:t=fill,drawtext=font='DejaVu Sans Mono':text='◀◀ REW':fontsize=64:fontcolor=white@0.92:x=80:y=230,format=yuv420p"
        g=g.replace("drawbox=y='mod(n*47\\,1900)'","drawbox=y=560"); ff(*I,'-filter_complex',g,'-frames:v',n,*X,o); return
    g=''.join(f'[0:v]trim={a}:{b},setpts=(PTS-STARTPTS)/{s}[p{i}];' for i,(a,b,s) in enumerate(S))+''.join(f'[p{i}]' for i in range(len(S)))+f'concat=n={len(S)},{F}'
    ff('-i',C+k+'.mp4','-filter_complex',g,*X,o)
with ThreadPoolExecutor(3) as ex: list(ex.map(vid,P))
nf=lambda f:int(sp.run(['ffprobe','-v','error','-select_streams','v','-count_packets','-show_entries','stream=nb_read_packets','-of','csv=p=0',f],capture_output=True,text=True).stdout.strip().strip(','))
def m2t(S,t):
    o=0
    for a,b,s in S:
        if t<=b+1e-6: return o+max(0,t-a)/s
        o+=(b-a)/s
I=[];g='';n=0;t=0;L=[]
def add(f,ss,d,tempo,at):
    global g,n
    I.extend(['-ss',max(0,ss),'-t',d,'-i',f]); g+=f"[{n}:a]aresample=44100,aformat=channel_layouts=mono,atempo={tempo:.4f},afade=t=in:d=0.01,areverse,afade=t=in:d=0.02,areverse,adelay={round(at*1000)}:all=1[a{n}];"; n+=1
for k,S,W in P:
    d=nf(f'm/v{k}.mp4')/24; L.append((k,round(t,3),round(d,3)))
    if W=='N': add('m/n.wav',0,nd,1,t)
    else:
        for a,z,c,e2 in W:
            r=max(.86,(z-a)/(e2-c)); add(f'up/a{k}.mp3',a-.03,z-a+.09,r,t+m2t(S,c)-.03/r); print(k,'tempo',round(r,2))
    t+=d
nv=n; sal=next(x[1] for x in L if x[0]=='09')
I+=['-stream_loop',-1,'-t',sal,'-i',C+'06.mp4','-stream_loop',-1,'-t',t-sal,'-i',C+'10.mp4']
g+=f"[{n}:a]aresample=44100,aformat=channel_layouts=mono,volume=17dB,afade=t=out:st={sal-.3}:d=0.3[e1];[{n+1}:a]aresample=44100,aformat=channel_layouts=mono,volume=20dB,afade=t=in:d=0.2,adelay={round(sal*1000)}:all=1[e2];"
g+=''.join(f'[a{i}]' for i in range(nv))+f'amix=inputs={nv}:normalize=0:duration=longest,loudnorm=I=-16:TP=-1.5:LRA=9,aresample=44100[vo];[vo][e1][e2]amix=inputs=3:normalize=0:duration=longest,alimiter=limit=0.85,apad[out]'
ff(*I,'-filter_complex',g,'-map','[out]','-t',t,'-ac',2,'-ar',44100,'m/son.wav')
open('m/l.txt','w').write(''.join(f"file 'v{p[0]}.mp4'\n" for p in P))
O=V+'final/debut_plans_1-14_v1.mp4'; os.makedirs(V+'final',exist_ok=True)
ff('-f','concat','-i','m/l.txt','-i','m/son.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart','-t',t,O)
print(L,round(t,2),'narration',round(nd,2)); print(sp.run(['ffprobe','-v','error','-show_entries','stream=codec_type,width,height,duration:format=size','-of','csv=p=0',O],capture_output=True,text=True).stdout)
