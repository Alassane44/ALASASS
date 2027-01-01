# Montage plans 31-38 v2 (banc, suite) : voix d'origine Muse sur les plans parlés ; voix off ElevenLabs seulement
# quand la bouche de celle qui parle n'est pas à l'écran (Q32 sur C32, Q34 hors champ sur la fin de C33, Q38 sur C38).
# Sans musique ici : la musique continue est posée à l'assemblage complet. Sous-titres règle skill.
import subprocess
C='clips/v2/'; V='voix/v2/scene2/'
# (clip, début, fin, parlé à l'écran?, voix off, décalage voix off dans le plan)
SH=[('C31',0.0,3.5,True,None,0),('C32',0.0,5.0,False,'Q32',0.3),('C33',0.8,4.0,True,'Q34',3.35),('C35',0.0,1.8,True,None,0),
    ('C36',0.7,3.1,True,None,0),('C37',0.0,4.0,False,None,0),('C38',0.0,5.6,False,'Q38',0.4)]
def vol(f,a=None,b=None):
    c=['ffmpeg']+(['-ss',str(a),'-t',str(b-a)] if a is not None else [])+['-i',f,'-af','volumedetect','-vn','-f','null','-']
    r=subprocess.run(c,capture_output=True,text=True).stderr
    return float([l for l in r.splitlines() if 'mean_volume' in l][0].split()[-2])
inp=[];fv=[];fa=[];mix=[];k=0;t=0;starts=[]
for i,(n,a,b,sp,vo,off) in enumerate(SH):
    starts.append(t)
    inp+=['-ss',str(a),'-t',str(b-a),'-i',C+n+'.mp4']
    g=max(-30,min(30,(-20 if sp else -34)-vol(C+n+'.mp4',a,b)))
    fv.append(f'[{k}:v]scale=720:1280,setsar=1,fps=30[v{i}]')
    fa.append(f'[{k}:a]volume={g:.1f}dB,aformat=sample_rates=44100:channel_layouts=stereo,apad,atrim=0:{b-a:.2f}[a{i}]')
    k+=1
    if vo:
        inp+=['-i',V+vo+'.mp3']
        gv=-20-vol(V+vo+'.mp3'); d=int((t+off-a)*1000)
        fa.append(f'[{k}:a]volume={gv:.1f}dB,aformat=sample_rates=44100:channel_layouts=stereo,adelay={d}|{d}[o{i}]'); mix.append(f'[o{i}]')
        k+=1
    t+=b-a
N=len(SH); END=t
fl=';'.join(fv+fa)+';'+''.join(f'[v{i}]' for i in range(N))+f'concat=n={N}:v=1:a=0,subtitles=voix/v2/scene3a.ass[v];'
fl+=''.join(f'[a{i}]' for i in range(N))+f'concat=n={N}:v=0:a=1[amb];[amb]'+''.join(mix)+f'amix=inputs={1+len(mix)}:normalize=0:duration=first,loudnorm=I=-16:TP=-2[a]'
idx={s[0]:i for i,s in enumerate(SH)}
def at(n,tc): return starts[idx[n]]+tc-SH[idx[n]][1]
def vo(n,tc): return starts[idx[n]]+SH[idx[n]][5]-SH[idx[n]][1]+tc
# temps mesurés par Whisper (clips Muse) et sur les fichiers voix off
SUB=[(at('C31',0.0),at('C31',0.9),'Mi sono detta:'),(at('C31',1.5),at('C31',3.4),'è genetica, è così.'),
 (vo('C32',0.0),vo('C32',2.2),'Mia sorella ha 64 anni,'),(vo('C32',2.5),vo('C32',3.4),'e coi suoi capelli'),(vo('C32',3.4),vo('C32',4.6),'gliene danno 75.'),
 (at('C33',1.0),at('C33',3.3),'Allora è il parrucchiere?'),(vo('C33',0.15),vo('C33',1.35),'Macché.'),
 (at('C35',0.6),at('C35',1.5),'E allora?'),(at('C36',1.0),at('C36',2.9),"Cos'ha in quella borsa?"),
 (vo('C38',0.0),vo('C38',1.5),'Tutto questo fa effetto'),(vo('C38',1.5),vo('C38',2.3),'sul momento.'),(vo('C38',2.5),vo('C38',3.5),'Al primo shampoo,'),(vo('C38',3.5),vo('C38',4.95),'non resta niente.')]
def ts(x): return f'{int(x//3600)}:{int(x%3600//60):02d}:{x%60:05.2f}'
ass="[Script Info]\nScriptType: v4.00+\nPlayResX: 720\nPlayResY: 1280\n\n[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\nStyle: S,DejaVu Sans,31,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,-1,0,0,0,100,100,0,0,1,2,0,2,20,20,512,1\n\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n"
for a,b,tx in SUB: ass+=f"Dialogue: 0,{ts(a)},{ts(min(b,END))},S,,0,0,0,,{tx}\n"
open('voix/v2/scene3a.ass','w').write(ass)
subprocess.run(['ffmpeg','-v','error','-y']+inp+['-filter_complex',fl,'-map','[v]','-map','[a]','-c:v','libx264','-crf','19','-preset','fast','-c:a','aac','-b:a','192k','apercu/V35v2_plans31_38_sansmus.mp4'],check=True)
print('durée %.1f s'%END)
