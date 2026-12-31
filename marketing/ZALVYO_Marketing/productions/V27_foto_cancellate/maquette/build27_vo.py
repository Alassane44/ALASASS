# V27 v3 « Le foto cancellate » : UNE voix off (Chiara raconte), ElevenLabs Rossana, posée sur les plans existants.
import json, subprocess, os, re, math
W = '/tmp/claude-0/s/557009747189/scratchpad/m27'; os.makedirs(W, exist_ok=True)
PHOTO = '../../V34_mio_marito/images_cles/plan21.png'
VO = '../voix/V27_voix_off_rossana.mp3'
WD = json.load(open('../voix/voix_off_mots_whisper.json'))
O = 0.8                      # la voix démarre à 0,8 s (musique seule avant)
VEND = 119.75 + O; END = round(VEND + 1.3, 2)
OFF = 105.5 + O              # « Si chiama Zalvyo » : carte offre
WIN = {'A7': (0, 2.6)}
T = [
 ('A3',-0.8),('A1',1.8),('A4',3.0),('A5',4.3),('A6',5.2),('A7',6.2),('B1',7.6),('B2',9.2),('B3',10.4),('B2b',12.0),('B4',13.6),
 ('C1',17.0),('C2',18.5),('A2',20.8),('D1',22.4),('D2',25.5),('D3',27.5),('D2b',29.6),('D4',31.2),('E5',33.2),('D5',35.2),
 ('E1',36.6),('E2',38.0),('E3',39.0),('E6',40.4),('E5b',44.3),('E7',46.5),('F1',47.9),('F4',49.5),('F6',50.8),
 ('F2',53.1),('F3',55.3),('F2b',57.6),('F3b',60.8),('F7',64.0),('F7b',66.2),('F5',67.8),('F6b',69.6),
 ('G1',70.6),('G2',72.6),('G3',74.9),('H1',75.9),('H1b',77.9),('H2',79.9),('H2b',82.0),('H3',83.6),('H4',85.4),('H4b',88.4),
 ('I1',91.1),('I2',92.7),('I3',95.3),('I3b',97.5),('I4',100.4),('I5',101.8),('I6',103.4),
 ('P1',105.5),('F5b',108.0),('F7',110.0),('P2',111.0),('I5b',114.0),('P1',116.5),
]
TL = [(n, round(max(0, t+O), 3)) for n, t in T]
st = [x[1] for x in TL] + [END]
def clip(n):
    base = n.rstrip('b') if n.endswith('b') and len(n) == 3 else n
    return f'../clips/{base}.mp4', base
def dur(f): return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]))
segs = []
for k, (n, t0) in enumerate(TL):
    d = round(st[k+1] - t0, 3); out = f'{W}/g{k:03d}.mp4'
    if n in ('P1', 'P2'):
        fr = int(round(d*30)); zz = "1+0.10*on/%d" % fr if n == 'P1' else "1.10-0.10*on/%d" % fr
        vf = f"scale=2160:3840:force_original_aspect_ratio=increase,crop=2160:3840,zoompan=z='{zz}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={fr}:s=1080x1920:fps=30"
        cmd = ['ffmpeg','-nostdin','-loglevel','error','-y','-loop','1','-i',PHOTO,'-vf',vf,'-frames:v',str(fr),'-c:v','libx264','-pix_fmt','yuv420p','-an',out]
    else:
        if n == 'XFOAM': f, base, a, b = XFOAM, 'XFOAM', 0, dur(XFOAM)
        else:
            f, base = clip(n); L0 = dur(f); a, b = WIN.get(base, (0, L0))
            if n.endswith('b') and len(n) == 3: a, b = (b - a)/2 + a - 0.2, b   # 2e passage : la fin du clip
        cd = b - a; sp = f'setpts=PTS*({d}/{cd}),' if cd < d else ''
        vf = f'{sp}scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30'
        cmd = ['ffmpeg','-nostdin','-loglevel','error','-y','-ss',str(a),'-t',str(cd),'-i',f,'-vf',vf,'-frames:v',str(int(round(d*30))),'-c:v','libx264','-pix_fmt','yuv420p','-an',out]
    subprocess.run(cmd, check=True); segs.append(out)
open(f'{W}/list.txt','w').write(''.join(f"file '{x}'\n" for x in segs))
subprocess.run(['ffmpeg','-nostdin','-loglevel','error','-y','-f','concat','-safe','0','-i',f'{W}/list.txt','-c','copy',f'{W}/video.mp4'], check=True)
# voix off
subprocess.run(['ffmpeg','-nostdin','-loglevel','error','-y','-i',VO,'-af',f'aresample=44100,adelay={int(O*1000)}|{int(O*1000)},apad,atrim=0:{END}',f'{W}/voix.wav'], check=True)
# sous-titres : minutage Whisper, orthographe corrigée sur le texte écrit
FIX = {'coreana':'coreana.','sul':'Sul','leggo':'leggo:','Nata':'nata','1960,':'1960.','bellissimi,':'bellissimi.','cuda':'cute',
       'superfice':'superficie','sola,':'sola.','perché':'Perché','lei?':'lei:','fermato,':'fermato.','dopo':'dopo,','detto,':'detto:'}
ws = []
for w in WD:
    t = w['w']
    if t == 'kon': continue
    if t.startswith("'") and ws: ws[-1] = (ws[-1][0], w['e'], ws[-1][2] + t); continue
    ws.append((w['s'], w['e'], FIX.get(t, t)))
def at(t0):
    return min(range(len(ws)), key=lambda i: abs(ws[i][0]-t0))
for t0, txt in [(29.76,None),(30.38,'anni.'),(35.38,'Non'),(31.4,'E'),(73.62,'ha'),(104.88,'lei.'),(50.84,'Quello'),(54.58,'radice.'),(96.44,"L'ha"),(97.76,'chiesto:'),(7.26,"n'era"),(104.14,"l'ha"),(14.18,'che'),(12.94,'casa,')]:
    if txt: i = at(t0); ws[i] = (ws[i][0], ws[i][1], txt)
i = at(7.34); del ws[i]                       # « se ne era » -> « se n'era »
ws = [(a+O, b+O, x) for a, b, x in ws if a < 105.4]
def Ltxt(ws): return len(' '.join(w[2] for w in ws))
def split(ws):
    if Ltxt(ws) <= 24: return [ws]
    n = math.ceil(Ltxt(ws)/22); tgt = Ltxt(ws)/n; best = None
    for i in range(1, len(ws)):
        sc = abs(Ltxt(ws[:i]) - tgt) - (6 if ws[i-1][2].endswith((',', ':', '.', '?')) else 0)
        if best is None or sc < best[0]: best = (sc, i)
    return split(ws[:best[1]]) + split(ws[best[1]:])
sents = []; cur = []
for w in ws:
    cur.append(w)
    if re.search(r'[.?!:]$', w[2]): sents.append(cur); cur = []
if cur: sents.append(cur)
SUB = [p for snt in sents for p in split(snt)]
def ts(x): return f"{int(x//3600)}:{int(x%3600//60):02d}:{x%60:05.2f}"
H = open('../../V48_canzone_seoul/maquette/V48_maquette.ass').read().split('[Events]')[0]
H = H.replace('Style: L,', 'Style: X,').replace('Style: F,', 'Style: L,DejaVu Sans,50,&H00000000,&H00000000,&H00FFFFFF,&H00FFFFFF,1,0,0,0,100,100,0,0,3,14,0,2,80,80,640,1\nStyle: F,')
ev = '[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n'
for i, sb in enumerate(SUB):
    a = sb[0][0]; b = sb[-1][1] + 0.25
    if i+1 < len(SUB): b = min(b, SUB[i+1][0][0] - 0.02)
    ev += f"Dialogue: 0,{ts(a)},{ts(b)},L,,0,0,0,,{' '.join(w[2] for w in sb)}\n"
ev += f"Dialogue: 2,{ts(OFF)},{ts(END)},OB,,0,0,0,,{{\\fad(250,0)}}2 + 2 GRATIS\n"
ev += f"Dialogue: 2,{ts(OFF+0.3)},{ts(END)},OS,,0,0,0,,{{\\fad(250,0)}}+ 3 REGALI\\NSpedizione gratuita\\N30 giorni soddisfatta o rimborsata\n"
ev += f"Dialogue: 2,{ts(OFF+0.8)},{ts(END)},CTA,,0,0,0,,{{\\fad(250,0)}}Link qui sotto ↓\n"
assert 'finzione' not in ev
open('../V27_FINAL_sous_titres.ass', 'w').write(H + ev)
subprocess.run(['ffmpeg','-nostdin','-loglevel','error','-y','-i',f'{W}/video.mp4','-i',f'{W}/voix.wav','-i','../musique/V27_musique_fond.mp3',
 '-filter_complex', f"[2:a]volume='if(lt(t,{O+0.2}),0.42,0.22)':eval=frame,afade=t=in:d=0.4,afade=t=out:st={END-2.5}:d=2.5[mu];[1:a]alimiter=limit=0.93[vo];[vo][mu]amix=inputs=2:duration=first:normalize=0[a]",
 '-vf','ass=../V27_FINAL_sous_titres.ass','-map','0:v','-map','[a]','-c:v','libx264','-crf','24','-preset','medium','-pix_fmt','yuv420p',
 '-c:a','aac','-b:a','160k','-t',str(END),'../V27_FINAL_le_foto_cancellate.mp4'], check=True)
ds = [st[k+1]-st[k] for k in range(len(TL))]
print('END', END, 'plans', len(TL), 'moy', round(sum(ds)/len(ds), 2), 'min', round(min(ds), 2), 'max', round(max(ds), 2))
