# V23 « La parrucchiera » : 34 plans Muse + photo réelle de la barre + carte offre, voix Elena + piano
import subprocess, os, json, re
exec(open('shots23.py').read())
END=120.6
CL='../clips'; W='/tmp/claude-0/s/557009747189/scratchpad/m23'; os.makedirs(W,exist_ok=True)
PHOTO='../../V34_mio_marito/images_cles/plan21.png'
TL=[(s[0],s[1]) for s in SH if s[3]!='OFFRE']
# fin : photo réelle / plan 26 (mousse ZALVYO) / photo réelle, sous la carte offre
TL+= [('P1',106.8),(26,110.8),('P2',113.6)]
st=[t for _,t in TL]+[END]
def dur(f): return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]))
segs=[]
for i,(n,t) in enumerate(TL):
    d=round(st[i+1]-t,3); out=f'{W}/g{i:02d}.mp4'
    if isinstance(n,str):
        fr=int(d*30); z="1+0.12*on/%d"%fr if n=='P1' else "1.12-0.12*on/%d"%fr
        vf=f"scale=2160:3840:force_original_aspect_ratio=increase,crop=2160:3840,zoompan=z='{z}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={fr}:s=1080x1920:fps=30"
        cmd=['ffmpeg','-nostdin','-loglevel','error','-y','-loop','1','-i',PHOTO,'-vf',vf,'-frames:v',str(fr),'-c:v','libx264','-pix_fmt','yuv420p','-an',out]
    else:
        f=f'{CL}/s{n:02d}.mp4'; cd=dur(f)
        sp=f'setpts=PTS*({d}/{cd}),' if cd<d else ''
        vf=f'{sp}scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30'
        cmd=['ffmpeg','-nostdin','-loglevel','error','-y','-i',f,'-vf',vf,'-t',str(d),'-c:v','libx264','-pix_fmt','yuv420p','-an',out]
    subprocess.run(cmd,check=True); segs.append(out)
open(f'{W}/list.txt','w').write(''.join(f"file '{x}'\n" for x in segs))
subprocess.run(['ffmpeg','-nostdin','-loglevel','error','-y','-f','concat','-safe','0','-i',f'{W}/list.txt','-c','copy',f'{W}/video.mp4'],check=True)

# sous-titres : mots de Whisper corrigés sur le texte du script, lignes courtes
FIX={'Anne':'Anni','silicone,':'siliconi,','pulisceзce':'pulisce','Paula':'Paola','Zalvio,':'Zalvyo,','li':'lì','a':None}
words=json.load(open('../voix/V23_mots.json'))['words']
W2=[]
for i,(a,b,w) in enumerate(words):
    if w=='a' and i+1<len(words) and words[i+1][2].startswith('Zalvio'): continue
    if w=='a' and i+1<len(words) and words[i+1][2]=='quello' and words[i-1][2]=='sopra': continue
    W2.append((a,b,FIX.get(w,w) if w in FIX and FIX[w] else w))
W2=[(a,b,w.replace('chiesto.','chiesto:').replace('Giulia,','«Giulia,').replace('corto?','corto?»')) for a,b,w in W2]
lines=[];cur=[]
for a,b,w in W2:
    cur.append((a,b,w)); txt=' '.join(x[2] for x in cur)
    if re.search(r'[.,?!:»]$',w) and len(txt)>12 or len(txt)>26:
        lines.append(cur);cur=[]
if cur: lines.append(cur)
def ts(x): return f"{int(x//3600)}:{int(x%3600//60):02d}:{x%60:05.2f}"
H=open('../../V48_canzone_seoul/maquette/V48_maquette.ass').read().split('[Events]')[0]
H=H.replace('Style: CTA','Style: H,DejaVu Sans,66,&H00FFFFFF,&H00FFFFFF,&H00694829,&H00694829,1,0,0,0,100,100,0,0,3,20,0,8,60,60,180,1\nStyle: CTA')
ev='[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n'
ev+=f"Dialogue: 1,0:00:00.00,{ts(END)},F,,0,0,0,,Storia di finzione · immagini generate con IA\n"
ev+=f"Dialogue: 2,0:00:00.00,0:00:09.05,H,,0,0,0,,Paola, 3 mesi fa\n"
ev+=f"Dialogue: 2,0:00:09.10,0:00:11.20,H,,0,0,0,,Paola, oggi\n"
for i,l in enumerate(lines):
    s=l[0][0]; e=min(l[-1][1]+0.25, lines[i+1][0][0]-0.02) if i+1<len(lines) else l[-1][1]+0.6
    if s>=106.7: continue   # la carte offre prend le relais
    ev+=f"Dialogue: 0,{ts(s)},{ts(e)},L,,0,0,0,,{' '.join(x[2] for x in l).replace(" '","'")}\n"
t0=106.8; e=ts(END)
ev+=f"Dialogue: 2,{ts(t0)},{e},OB,,0,0,0,,{{\\fad(300,0)}}2 + 2 GRATIS\n"
ev+=f"Dialogue: 2,{ts(t0+0.4)},{e},OS,,0,0,0,,{{\\fad(300,0)}}+ 3 REGALI\\NSpedizione gratuita\\N30 giorni soddisfatta o rimborsata\n"
ev+=f"Dialogue: 2,{ts(t0+1.0)},{e},CTA,,0,0,0,,{{\\fad(300,0)}}Link qui sotto ↓\n"
open('../V23_FINAL_sous_titres.ass','w').write(H+ev)
subprocess.run(['ffmpeg','-nostdin','-loglevel','error','-y','-i',f'{W}/video.mp4','-i','../voix/V23_IT_voix_elena.mp3','-i','../musique/V23_piano.mp3',
 '-filter_complex',f"[2:a]volume=0.16,afade=t=out:st={END-3}:d=3[m];[1:a]apad[v];[v][m]amix=inputs=2:duration=shortest:normalize=0[a]",
 '-vf','ass=../V23_FINAL_sous_titres.ass','-map','0:v','-map','[a]','-c:v','libx264','-crf','25','-preset','medium','-pix_fmt','yuv420p',
 '-c:a','aac','-b:a','160k','-t',str(END),'../V23_FINAL_la_parrucchiera.mp4'],check=True)
print('ok')
