# Montage scène 2 v2 (banc) : voix d'origine Muse sur tous les plans parlés, son d'origine Muse partout,
# musique qui continue après la scène 1 (départ à 45,2 s), sous-titres règle skill (31 px sur 720, 2-5 mots).
import subprocess, os
NOMUS=os.environ.get('NOMUS')
C='clips/v2/'
# (fichier, début, fin, parlé?)
SH=[('B18',0.0,3.0,False),('B19',0.0,3.1,True),('B20',0.0,2.6,True),('B21',0.3,3.3,False),('B22',0.0,2.0,True),('B23',0.0,2.4,True),
    ('B24',0.0,2.0,True),('B25',0.5,3.6,True),('B26_27',0.0,3.0,False),('B28',0.0,5.9,True),('B29',0.0,4.1,True),('B30',0.0,7.4,True)]
MUS0=45.2
def vol(f,a,b):
    r=subprocess.run(['ffmpeg','-ss',str(a),'-t',str(b-a),'-i',f,'-af','volumedetect','-vn','-f','null','-'],capture_output=True,text=True).stderr
    return float([l for l in r.splitlines() if 'mean_volume' in l][0].split()[-2])
inp=[];fv=[];fa=[];t=0
for k,(n,a,b,sp) in enumerate(SH):
    inp+=['-ss',str(a),'-t',str(b-a),'-i',C+n+'.mp4']
    g=max(-30,min(30,(-20 if sp else -34)-vol(C+n+'.mp4',a,b)))
    fv.append(f'[{k}:v]scale=720:1280,setsar=1,fps=30[v{k}]')
    fa.append(f'[{k}:a]volume={g:.1f}dB,aformat=sample_rates=44100:channel_layouts=stereo,apad,atrim=0:{b-a:.2f}[a{k}]')
    t+=b-a
N=len(SH); END=t
inp+=['-ss',str(MUS0),'-i','sons/musique_V35.mp3']
fa.append(f'[{N}:a]atrim=0:{END:.2f},asetpts=PTS-STARTPTS,afade=t=out:st={END-1.0:.2f}:d=1.0,volume={0 if NOMUS else 0.07},aformat=sample_rates=44100:channel_layouts=stereo[m]')
fl=';'.join(fv+fa)+';'+''.join(f'[v{k}]' for k in range(N))+f'concat=n={N}:v=1:a=0,subtitles=voix/v2/scene2.ass[v];'+''.join(f'[a{k}]' for k in range(N))+f'concat=n={N}:v=0:a=1[amb];[amb][m]amix=inputs=2:normalize=0,loudnorm=I=-16:TP=-2[a]'
starts=[];x=0
for s in SH: starts.append(x); x+=s[2]-s[1]
idx={s[0]:i for i,s in enumerate(SH)}
def at(n,tc): return starts[idx[n]]+tc-SH[idx[n]][1]
# temps des mots mesurés par Whisper sur chaque clip
SUB=[('B19',0.0,1.0,'Scusi,'),('B19',1.0,3.0,'posso farle una domanda?'),('B20',0.0,1.6,'Si sieda.'),('B22',0.0,1.8,'Quanti anni ha?'),
 ('B23',0.0,2.3,'Sessantotto.'),('B24',0.0,1.8,'Non è vero...'),('B25',0.7,1.8,'Vuole vedere'),('B25',1.8,3.0,"la carta d'identità?"),
 ('B28',0.0,1.2,'Quattro anni fa.'),('B28',1.4,2.9,'Il periodo peggiore'),('B28',2.9,3.8,'della mia vita.'),('B28',4.0,5.8,'Mi vedevo la cute ovunque.'),
 ('B29',0.0,2.3,'Ma cosa fa di diverso?'),('B29',2.6,4.0,'Io ho provato di tutto.'),('B30',0.0,2.3,'Le fiale della farmacia,'),('B30',2.5,3.6,'le capsule,'),
 ('B30',3.7,5.0,"l'olio di rosmarino,"),('B30',5.0,7.3,'gli shampoo da trenta franchi...')]
def ts(x): return f'{int(x//3600)}:{int(x%3600//60):02d}:{x%60:05.2f}'
ass="[Script Info]\nScriptType: v4.00+\nPlayResX: 720\nPlayResY: 1280\n\n[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\nStyle: S,DejaVu Sans,31,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,-1,0,0,0,100,100,0,0,1,2,0,2,20,20,512,1\n\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n"
for n,a,b,tx in SUB:
    lo,hi=SH[idx[n]][1],SH[idx[n]][2]
    ass+=f"Dialogue: 0,{ts(at(n,max(a,lo)))},{ts(at(n,min(b,hi)))},S,,0,0,0,,{tx}\n"
open('voix/v2/scene2.ass','w').write(ass)
subprocess.run(['ffmpeg','-v','error','-y']+inp+['-filter_complex',fl,'-map','[v]','-map','[a]','-c:v','libx264','-crf','19','-preset','fast','-c:a','aac','-b:a','192k',('apercu/V35v2_scene2_complete_sansmus.mp4' if NOMUS else 'apercu/V35v2_scene2_complete.mp4')],check=True)
print('durée %.1f s'%END)
