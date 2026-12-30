# V23 v2 : voix off Flova, plans de Paola refaits, voix +10 %, coupes 2-3 s, sous-titres style Flova, musique entraînante
import subprocess, os, json, re
exec(open('shots23.py').read())
CUT=(8.75,11.15); SPD=1.1
def m(t): return round((t if t<CUT[0] else t-(CUT[1]-CUT[0]))/SPD,3)
W='/tmp/claude-0/s/557009747189/scratchpad/m23v2'; os.makedirs(W,exist_ok=True)
PHOTO='../../V34_mio_marito/images_cles/plan21.png'
def clip(n):
    f=f'../clips_v2/s{n:02d}.mp4'
    return f if os.path.exists(f) else f'../clips/s{n:02d}.mp4'
def dur(f): return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]))
# fenêtres utilisables par plan (début, fin) ; plusieurs = sous-plans enchaînés
WIN={18:[(0.0,1.3),(2.9,4.0)],29:[(1.2,4.0)]}
TL=[(s[0],m(s[1])) for s in SH if s[3]!='OFFRE' and s[0]!=3]
OFF=m(106.8); VEND=m(118.6); END=round(VEND+1.6,2)
TL+=[('P1',OFF),(26,OFF+3.4),('P2',OFF+6.2)]
st=[t for _,t in TL]+[END]
parts=[]  # (source, a, b, durée, zoom)
for i,(n,t) in enumerate(TL):
    d=round(st[i+1]-t,3)
    if isinstance(n,str): parts.append((n,0,0,d,0)); continue
    f=clip(n); L=dur(f); wins=WIN.get(n,[(0.0,L)])
    if len(wins)==2:
        d1=round(d/2,3); parts+= [(f,wins[0][0],wins[0][1],d1,0),(f,wins[1][0],wins[1][1],round(d-d1,3),0)]
    elif d>3.0 and n not in (21,22,23,24,26):   # coupe dynamique : 2e moitié recadrée plus serrée
        a,b=wins[0]; mid=a+(b-a)/2; d1=round(d/2,3)
        parts+= [(f,a,mid+0.3,d1,0),(f,mid,b,round(d-d1,3),1)]
    else:
        parts.append((f,wins[0][0],wins[0][1],d,0))
segs=[]
for k,(f,a,b,d,z) in enumerate(parts):
    out=f'{W}/g{k:03d}.mp4'
    if f in ('P1','P2'):
        fr=int(round(d*30)); zz="1+0.10*on/%d"%fr if f=='P1' else "1.10-0.10*on/%d"%fr
        vf=f"scale=2160:3840:force_original_aspect_ratio=increase,crop=2160:3840,zoompan=z='{zz}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={fr}:s=1080x1920:fps=30"
        cmd=['ffmpeg','-nostdin','-loglevel','error','-y','-loop','1','-i',PHOTO,'-vf',vf,'-frames:v',str(fr),'-c:v','libx264','-pix_fmt','yuv420p','-an',out]
    else:
        cd=b-a; sp=f'setpts=PTS*({d}/{cd}),' if cd<d else ''
        zc='scale=1350:2400,crop=1080:1920,' if z else ''
        vf=f'{sp}scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,{zc}fps=30'
        cmd=['ffmpeg','-nostdin','-loglevel','error','-y','-ss',str(a),'-t',str(cd),'-i',f,'-vf',vf,'-frames:v',str(int(round(d*30))),'-c:v','libx264','-pix_fmt','yuv420p','-an',out]
    subprocess.run(cmd,check=True); segs.append(out)
open(f'{W}/list.txt','w').write(''.join(f"file '{x}'\n" for x in segs))
subprocess.run(['ffmpeg','-nostdin','-loglevel','error','-y','-f','concat','-safe','0','-i',f'{W}/list.txt','-c','copy',f'{W}/video.mp4'],check=True)
# voix : sans « E questa è Paola oggi », +10 %
subprocess.run(['ffmpeg','-nostdin','-loglevel','error','-y','-i','../voix/V23_IT_voix_elena.mp3','-filter_complex',
 f"[0:a]atrim=0:{CUT[0]},asetpts=PTS-STARTPTS[a];[0:a]atrim={CUT[1]},asetpts=PTS-STARTPTS[b];[a][b]concat=n=2:v=0:a=1,atempo={SPD}[o]",
 '-map','[o]',f'{W}/voix.wav'],check=True)
# sous-titres style Flova : une ligne courte, texte noir sur boîte blanche
FIX={'Anne':'Anni','silicone,':'siliconi,','pulisceзce':'pulisce','Paula':'Paola','Zalvio,':'Zalvyo,','li':'lì'}
words=json.load(open('../voix/V23_mots.json'))['words']; W2=[]
for i,(a,b,w) in enumerate(words):
    if CUT[0]<=a<CUT[1]: continue
    if w=='a' and i+1<len(words) and words[i+1][2].startswith('Zalvio'): continue
    if w=='a' and words[i-1][2]=='sopra': continue
    w=FIX.get(w,w).replace('chiesto.','chiesto:').replace('Giulia,','«Giulia,').replace('corto?','corto?»')
    W2.append((m(a),m(b),w))
W2=[(x,y,('Faccio' if w=='faccio' else w)) for x,y,w in W2]
M=[]
for x,y,w in W2:
    if w.startswith("'") and M: M[-1]=(M[-1][0],y,M[-1][2]+w)
    else: M.append((x,y,w))
W2=M
import math
sents=[];cur=[]
for x in W2:
    cur.append(x)
    if re.search(r'[.?!»]$',x[2]) and not x[2].endswith('chiesto:'): sents.append(cur);cur=[]
if cur: sents.append(cur)
def L(ws): return len(' '.join(w[2] for w in ws))
def split(ws):
    if L(ws)<=24: return [ws]
    n=math.ceil(L(ws)/22); tgt=L(ws)/n
    # coupe préférée après une virgule proche de la cible
    best=None
    for i in range(1,len(ws)):
        l=L(ws[:i]); score=abs(l-tgt)-(6 if ws[i-1][2].endswith((',',':')) else 0)
        if best is None or score<best[0]: best=(score,i)
    i=best[1]; return split(ws[:i])+split(ws[i:])
lines=[l for st_ in sents for l in split(st_)]
def ts(x): return f"{int(x//3600)}:{int(x%3600//60):02d}:{x%60:05.2f}"
H=open('../../V48_canzone_seoul/maquette/V48_maquette.ass').read().split('[Events]')[0]
H=H.replace('Style: L,','Style: X,').replace('Style: F,','Style: L,DejaVu Sans,50,&H00000000,&H00000000,&H00FFFFFF,&H00FFFFFF,1,0,0,0,100,100,0,0,3,14,0,2,80,80,640,1\nStyle: F,')
ev='[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n'
ev+=f"Dialogue: 1,0:00:00.00,{ts(END)},F,,0,0,0,,Storia di finzione · immagini generate con IA\n"
for i,l in enumerate(lines):
    s=l[0][0]
    if s>=OFF-0.05: continue
    e=min(l[-1][1]+0.2, lines[i+1][0][0]-0.02) if i+1<len(lines) else l[-1][1]+0.5
    ev+=f"Dialogue: 0,{ts(s)},{ts(e)},L,,0,0,0,,{' '.join(x[2] for x in l).replace(chr(32)+chr(39),chr(39))}\n"
ev+=f"Dialogue: 2,{ts(OFF)},{ts(END)},OB,,0,0,0,,{{\\fad(250,0)}}2 + 2 GRATIS\n"
ev+=f"Dialogue: 2,{ts(OFF+0.3)},{ts(END)},OS,,0,0,0,,{{\\fad(250,0)}}+ 3 REGALI\\NSpedizione gratuita\\N30 giorni soddisfatta o rimborsata\n"
ev+=f"Dialogue: 2,{ts(OFF+0.8)},{ts(END)},CTA,,0,0,0,,{{\\fad(250,0)}}Link qui sotto ↓\n"
open('../V23_FINAL_sous_titres.ass','w').write(H+ev)
subprocess.run(['ffmpeg','-nostdin','-loglevel','error','-y','-i',f'{W}/video.mp4','-i',f'{W}/voix.wav','-i','../musique/V23_pop_dynamique.mp3',
 '-filter_complex',f"[2:a]volume=0.13,afade=t=out:st={END-2.5}:d=2.5[mu];[1:a]apad[v];[v][mu]amix=inputs=2:duration=shortest:normalize=0[a]",
 '-vf','ass=../V23_FINAL_sous_titres.ass','-map','0:v','-map','[a]','-c:v','libx264','-crf','24','-preset','medium','-pix_fmt','yuv420p',
 '-c:a','aac','-b:a','160k','-t',str(END),'../V23_FINAL_la_parrucchiera.mp4'],check=True)
import statistics; ds=[p[3] for p in parts]
print('END',END,'plans',len(parts),'durée moyenne',round(statistics.mean(ds),2),'max',max(ds))
