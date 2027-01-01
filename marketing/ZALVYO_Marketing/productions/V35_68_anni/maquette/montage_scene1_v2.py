# Montage scène 1 v2 : voix d'origine Muse sur les plans parlés, voix off ElevenLabs de Rita sur les plans sans bouche visible,
# son d'origine Muse partout, petite musique, sous-titres (règle skill : 46 px sur 1080 -> 31 px sur 720, 2-5 mots).
import subprocess, os
NOMUS=os.environ.get('NOMUS')
import numpy as np
C='clips/v2/'
# (fichier, début, fin, voix off éventuelle, décalage voix off dans le plan, parlé?)
SH=[('S01_02',0.2,4.3,None,0,True),('S04',0.0,2.0,None,0,True),('S05_06',0.0,3.4,None,0,True),('T2_vendeuse',0.0,4.2,None,0,True),
    ('S08',0.0,2.2,None,0,False),('T1_panier',0.0,3.8,'P09',0.5,False),('S10',0.4,3.4,'P10',0.3,False),('T3_borne',0.0,4.0,None,0,False),
    ('S13',0.0,2.6,None,0,False),('S14',0.0,3.2,None,0,True),('S15',0.5,5.2,None,0,True),('S16',0.0,3.0,'P16',0.5,False),('S17',0.0,5.0,'P17',0.8,False)]
def vol(f,a,b):
    r=subprocess.run(['ffmpeg','-ss',str(a),'-t',str(b-a),'-i',f,'-af','volumedetect','-vn','-f','null','-'],capture_output=True,text=True).stderr
    return float([l for l in r.splitlines() if 'mean_volume' in l][0].split()[-2])
inp=[];fv=[];fa=[];t=0;vo=[]
for k,(n,a,b,v,o,sp) in enumerate(SH):
    inp+=['-ss',str(a),'-t',str(b-a),'-i',C+n+'.mp4']
    g=(-20 if sp else -34)-vol(C+n+'.mp4',a,b)
    fv.append(f'[{k}:v]scale=720:1280,setsar=1,fps=30[v{k}]')
    fa.append(f'[{k}:a]volume={g:.1f}dB,aformat=sample_rates=44100:channel_layouts=stereo,apad,atrim=0:{b-a:.2f}[a{k}]')
    if v: vo.append((v,t+o))
    t+=b-a
N=len(SH); END=t
for j,(v,s) in enumerate(vo):
    inp+=['-i',f'voix/v2/final/{v}.wav']; fa.append(f'[{N+j}:a]highpass=f=80,volume=-1dB,adelay={int(s*1000)}|{int(s*1000)},aformat=sample_rates=44100:channel_layouts=stereo[o{j}]')
inp+=['-i','sons/musique_V35.mp3']; M=N+len(vo)
fa.append(f'[{M}:a]atrim=0:{END:.2f},asetpts=PTS-STARTPTS,afade=t=in:d=0.6,afade=t=out:st={END-1.2:.2f}:d=1.2,volume={0 if NOMUS else 0.07},aformat=sample_rates=44100:channel_layouts=stereo[m]')
fl=';'.join(fv+fa)+';'+''.join(f'[v{k}]' for k in range(N))+f'concat=n={N}:v=1:a=0,subtitles=voix/v2/scene1.ass[v];'+''.join(f'[a{k}]' for k in range(N))+f'concat=n={N}:v=0:a=1[amb];[amb]'+''.join(f'[o{j}]' for j in range(len(vo)))+f'[m]amix=inputs={2+len(vo)}:normalize=0,loudnorm=I=-16:TP=-2[a]'
# sous-titres : temps calculés depuis les plans (parole mesurée par Whisper)
starts=[];x=0
for s in SH: starts.append(x); x+=s[2]-s[1]
idx={s[0]:i for i,s in enumerate(SH)}
def at(n,tc): return starts[idx[n]]+tc-SH[idx[n]][1]
SUB=[(at('S01_02',0.4),at('S01_02',1.4),'Scusi.'),(at('S01_02',1.6),at('S01_02',2.8),'Buongiorno!'),(at('S01_02',2.8),at('S01_02',4.1),'Posso aiutarla?'),
 (at('S04',0.2),at('S04',1.8),'Mi scusi...'),(at('S05_06',0.2),at('S05_06',1.5),'Vorrei comprare'),(at('S05_06',1.5),at('S05_06',3.3),'dei prodotti, ecco...'),
 (at('T2_vendeuse',0.0),at('T2_vendeuse',1.6),'Quelli per capelli maturi'),(at('T2_vendeuse',1.6),at('T2_vendeuse',2.7),'sono in fondo,'),(at('T2_vendeuse',2.7),at('T2_vendeuse',4.1),'vicino agli elastici.')]
for v,s in vo:
    txt={'P09':['In questo negozio','ho lasciato una fortuna.'],'P10':['Nessuno ha mai','dovuto convincermi.'],'P16':['Doveva avere la mia età.'],'P17':["Io, era un'ora","che nessuno mi guardava."]}[v]
    d=float(subprocess.run(['ffprobe','-v','0','-show_entries','format=duration','-of','csv=p=0',f'voix/v2/final/{v}.wav'],capture_output=True,text=True).stdout)
    step=d/len(txt)
    for i,tx in enumerate(txt): SUB.append((s+i*step,s+(i+1)*step,tx))
SUB+=[(at('S14',0.0),at('S14',0.9),'Signora,'),(at('S14',0.9),at('S14',3.1),'ma i suoi capelli... come fa?'),
 (at('S15',0.7),at('S15',2.6),'Io qui non ho più bisogno'),(at('S15',2.6),at('S15',3.7),'di niente, cara.'),(at('S15',3.8),at('S15',5.1),'Siamo qui per lei.')]
def ts(x): return f'{int(x//3600)}:{int(x%3600//60):02d}:{x%60:05.2f}'
ass="[Script Info]\nScriptType: v4.00+\nPlayResX: 720\nPlayResY: 1280\n\n[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\nStyle: S,DejaVu Sans,31,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,-1,0,0,0,100,100,0,0,1,2,0,2,20,20,512,1\n\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n"
for a,b,tx in sorted(SUB): ass+=f"Dialogue: 0,{ts(a)},{ts(b)},S,,0,0,0,,{tx}\n"
open('voix/v2/scene1.ass','w').write(ass)
subprocess.run(['ffmpeg','-v','error','-y']+inp+['-filter_complex',fl,'-map','[v]','-map','[a]','-c:v','libx264','-crf','19','-preset','fast','-c:a','aac','-b:a','192k',('apercu/V35v2_scene1_complete_sansmus.mp4' if NOMUS else 'apercu/V35v2_scene1_complete.mp4')],check=True)
print('durée %.1f s'%END)
