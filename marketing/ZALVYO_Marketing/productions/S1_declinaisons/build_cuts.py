# Semaine 1 · déclinaisons C01-C10 : versions courtes de V48 et V34 (fichier 29, bloc C)
import subprocess, sys
P='/home/user/ALASASS/marketing/ZALVYO_Marketing/productions'
V48=f'{P}/V48_canzone_seoul/V48_FINAL_quello_che_ho_imparato_a_seoul.mp4'
V34=f'{P}/V34_mio_marito/v2/V34v2_FINAL_qualcosa_di_diverso.mp4'
CUTS=[
('S1_C01_CHIT_seoul-invidia_V48',V48,[(0,10.0),(84.0,104.8),(163.7,169.8),(176.7,187.1)],"A Seoul, tutte con\\Ncapelli da invidiare"),
('S1_C02_CHIT_extension_V48',V48,[(14.9,25.0),(90.3,104.8),(163.7,169.8),(176.7,185.0)],"«Hai messo le extension?»\\NNo."),
('S1_C03_CHIT_genetica_V48',V48,[(4.0,10.0),(62.2,72.2),(90.3,104.8),(163.7,169.8),(176.7,185.0)],"E non era la genetica"),
('S1_C04_CHIT_prima-la-cute_V48',V48,[(90.3,104.8),(111.5,128.6),(163.7,169.8),(176.7,185.0)],"Prima la cute.\\NPoi il resto."),
('S1_C05_CHIT_mia-madre_V48',V48,[(67.7,84.0),(90.3,104.8),(148.5,158.5),(176.7,185.0)],"Anche mia madre\\Nli aveva fini"),
('S1_C06_CHIT_18-anni_V34',V34,[(0,12.3),(64.1,72.4),(85.2,97.1),(143.7,158.0)],"Dopo 18 anni\\Ndi matrimonio…"),
('S1_C07_CHIT_sieri_V34',V34,[(38.0,49.4),(85.2,104.9),(143.7,158.0)],"Rosmarino, sieri…\\Ne niente cambiava"),
('S1_C08_CHIT_non-colpa-mia_V34',V34,[(12.3,28.4),(64.1,72.4),(85.2,97.1),(143.7,156.0)],"Non era colpa mia.\\NEra la mia cute."),
('S1_C09_CHIT_qualcosa-diverso_V34',V34,[(0,12.3),(85.2,97.1),(124.1,135.8),(143.7,156.0)],"Poi un giorno ha notato\\Nqualcosa di diverso"),
('S1_C10_CHIT_60-secondi_V34',V34,[(85.2,104.9),(111.8,124.1),(143.7,156.0)],"60 secondi,\\N2-3 volte a settimana"),
]
HDR="""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: H,DejaVu Sans,66,&H00FFFFFF,&H00FFFFFF,&H00694829,&H00694829,1,0,0,0,100,100,0,0,3,20,0,8,60,60,180,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
only=sys.argv[1:]
for name,src,win,hook in CUTS:
    if only and name not in only: continue
    T='/tmp/claude-0/s/557009747189/scratchpad/dec/w'; import os; os.makedirs(T,exist_ok=True)
    n=len(win); parts=[]
    for i,(a,b) in enumerate(win):
        d=b-a; fo=0.12 if i<n-1 else 0.8; out=f'{T}/{name}_{i}.mp4'
        subprocess.run(['ffmpeg','-nostdin','-loglevel','error','-y','-ss',str(a),'-i',src,'-t',f'{d:.3f}',
            '-af',f'afade=t=in:d=0.08,afade=t=out:st={d-fo:.2f}:d={fo}','-c:v','libx264','-crf','18','-preset','veryfast',
            '-pix_fmt','yuv420p','-r','30','-c:a','aac','-ar','48000','-b:a','192k',out],check=True); parts.append(out)
    open(f'{T}/{name}.txt','w').write(''.join(f"file '{p}'\n" for p in parts))
    open(f'{name}.ass','w').write(HDR+f"Dialogue: 2,0:00:00.00,0:00:03.00,H,,0,0,0,,{{\\fad(150,250)}}{hook}\n")
    subprocess.run(['ffmpeg','-nostdin','-loglevel','error','-y','-f','concat','-safe','0','-i',f'{T}/{name}.txt','-vf',f'ass={name}.ass',
        '-c:v','libx264','-crf','23','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-movflags','+faststart',f'{name}.mp4'],check=True)
    print(name, round(sum(b-a for a,b in win),1),'s')
