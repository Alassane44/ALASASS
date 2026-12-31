# V27 « Le foto cancellate » : montage. Voix par personnage (L01..L24) posées sur une timeline, plans calés dessus.
import json, subprocess, os, re
W = '/tmp/claude-0/s/557009747189/scratchpad/m27'; os.makedirs(W, exist_ok=True)
L = json.load(open('../voix/lignes.json'))
OLD = {l['n']: l['dur'] for l in json.load(open('../voix/v1_multilingual/lignes.json'))}
R = {l['n']: l['dur']/OLD[l['n']] for l in L}
PHOTO = '../../V34_mio_marito/images_cles/plan21.png'
FOAM = '../../V23_parrucchiera/clips/s26.mp4'   # animation mousse ZALVYO déjà validée
# pause avant chaque réplique (s). Petites pauses pour le rythme ; plus longues aux changements de scène.
GAP = {1:2.3, 2:0.25, 3:0.25, 4:0.9, 5:1.2, 6:0.3, 7:1.4, 8:0.4, 9:0.3, 10:0.25, 11:0.6, 12:0.4, 13:0.3,
       14:0.35, 15:0.4, 16:0.6, 17:0.3, 18:0.25, 19:1.6, 20:1.2, 21:0.3, 22:2.6, 23:1.0, 24:0.8}
t = 0.0; ST = {}
for l in L:
    t += GAP[l['n']]; ST[l['n']] = round(t, 3); t += l['dur']
VEND = round(t, 3); END = round(VEND + 1.3, 2)
def s(n): return ST[n]
def e(n): return round(ST[n] + L[n-1]['dur'], 3)
# (plan, début) ; fenêtre utile (a,b) dans le clip si besoin
WIN = {'B3': (0, 1.6), 'A7': (0, 2.6), 'F2': (1.2, 4.0)}
TL = [
 ('A1', 0), ('A3', 0.8), ('A2', 1.5), ('A4', s(1)), ('A5', s(2)), ('A6', s(3)), ('A7', e(3)+0.1),
 ('B1', s(4)), ('B2', s(4)+2.3*R[4]), ('B3', s(4)+5.6*R[4]), ('B4', s(4)+7.2*R[4]),
 ('C1', s(5)-0.8), ('C2', s(6)), ('C1b', s(6)+3.7),
 ('D1', s(7)-1.0), ('D2', s(8)), ('D3', s(8)+2.0*R[8]), ('D4', s(9)), ('D5', s(10)),
 ('E1', s(11)), ('E2', s(11)+2.4*R[11]), ('E3', s(11)+6.0*R[11]), ('E4', s(11)+8.4*R[11]), ('E3b', s(11)+12.0*R[11]),
 ('E5', s(12)), ('E2b', s(13)), ('E6', s(13)+2.2*R[13]), ('E7', s(14)),
 ('F1', s(15)), ('F2', s(15)+3.3*R[15]), ('F3', s(15)+6.6*R[15]), ('F4', s(15)+9.0*R[15]), ('F5', s(15)+12.4*R[15]),
 ('F6', s(15)+15.4*R[15]), ('F7', s(15)+18.2*R[15]), ('F6b', s(15)+21.0*R[15]),
 ('G1', s(16)), ('G2', s(17)), ('G3', s(18)),
 ('H1', s(19)-1.4), ('H2', s(19)+1.4*R[19]), ('H3', s(19)+3.6*R[19]),
 ('H4', s(20)-1.0), ('H5', s(21)),
 ('I1', e(21)+0.1), ('I2', s(22)-1.3), ('I3', s(22)+0.2*R[22]), ('I4', e(22)+0.1),
 ('I5', s(23)), ('I6', s(23)+3.2*R[23]),
 ('P1', s(24)), ('F5b', s(24)+4.2*R[24]), ('F7b', s(24)+7.0*R[24]), ('P2', s(24)+9.8*R[24]), ('I5b', s(24)+12.6*R[24]), ('P1', s(24)+15.0*R[24]),
]
TL.sort(key=lambda x: x[1])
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
        if n == 'FOAM': f, base, a, b = FOAM, 'FOAM', 0, dur(FOAM)
        else:
            f, base = clip(n); L0 = dur(f); a, b = WIN.get(base, (0, L0))
            if n.endswith('b') and len(n) == 3: a, b = (b - a)/2 + a - 0.2, b   # 2e passage : la fin du clip
        cd = b - a; sp = f'setpts=PTS*({d}/{cd}),' if cd < d else ''
        vf = f'{sp}scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30'
        cmd = ['ffmpeg','-nostdin','-loglevel','error','-y','-ss',str(a),'-t',str(cd),'-i',f,'-vf',vf,'-frames:v',str(int(round(d*30))),'-c:v','libx264','-pix_fmt','yuv420p','-an',out]
    subprocess.run(cmd, check=True); segs.append(out)
open(f'{W}/list.txt','w').write(''.join(f"file '{x}'\n" for x in segs))
subprocess.run(['ffmpeg','-nostdin','-loglevel','error','-y','-f','concat','-safe','0','-i',f'{W}/list.txt','-c','copy',f'{W}/video.mp4'], check=True)
# voix : chaque réplique posée à son temps
inp = []; flt = []
for i, l in enumerate(L):
    inp += ['-i', '../voix/' + l['file']]
    ms = int(ST[l['n']]*1000); flt.append(f'[{i}:a]aresample=44100,adelay={ms}|{ms}[v{i}]')
flt.append(''.join(f'[v{i}]' for i in range(len(L))) + f'amix=inputs={len(L)}:normalize=0:duration=longest,apad,atrim=0:{END}[o]')
subprocess.run(['ffmpeg','-nostdin','-loglevel','error','-y',*inp,'-filter_complex',';'.join(flt),'-map','[o]',f'{W}/voix.wav'], check=True)
# sous-titres style Flova : une ligne courte, texte noir sur boîte blanche
def words_of(l):
    if l['words']: return [(w['start'], w['end'], w['text']) for w in l['words'] if w['type'] == 'word']
    ws = l['text'].split(); tot = sum(len(w)+1 for w in ws); c = 0; out = []
    for w in ws:
        a = l['dur']*c/tot; c += len(w)+1; out.append((a, l['dur']*c/tot, w))
    return out
import math
def Ltxt(ws): return len(' '.join(w[2] for w in ws))
def split(ws):
    if Ltxt(ws) <= 24: return [ws]
    n = math.ceil(Ltxt(ws)/22); tgt = Ltxt(ws)/n; best = None
    for i in range(1, len(ws)):
        sc = abs(Ltxt(ws[:i]) - tgt) - (6 if ws[i-1][2].endswith((',', ':', '.', '?')) else 0)
        if best is None or sc < best[0]: best = (sc, i)
    return split(ws[:best[1]]) + split(ws[best[1]:])
SUB = []
for l in L:
    if l['n'] == 24: continue
    base = ST[l['n']]; ws = [(base+a, base+b, w) for a, b, w in words_of(l)]
    sents = []; cur = []
    for w in ws:
        cur.append(w)
        if re.search(r'[.?!]$', w[2]): sents.append(cur); cur = []
    if cur: sents.append(cur)
    for snt in sents: SUB += split(snt)
def ts(x): return f"{int(x//3600)}:{int(x%3600//60):02d}:{x%60:05.2f}"
H = open('../../V48_canzone_seoul/maquette/V48_maquette.ass').read().split('[Events]')[0]
H = H.replace('Style: L,', 'Style: X,').replace('Style: F,', 'Style: L,DejaVu Sans,50,&H00000000,&H00000000,&H00FFFFFF,&H00FFFFFF,1,0,0,0,100,100,0,0,3,14,0,2,80,80,640,1\nStyle: F,')
ev = '[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n'
for i, sb in enumerate(SUB):
    a = sb[0][0]; b = sb[-1][1] + 0.25
    if i+1 < len(SUB): b = min(b, SUB[i+1][0][0] - 0.02)
    txt = ' '.join(w[2] for w in sb).replace('millenovecentosessanta', '1960').replace('sessantasei', '66').replace('cinquantasei', '56').replace("quarant'anni", "40 anni").replace('Sessanta secondi', '60 secondi').replace('quindici', '15')
    ev += f"Dialogue: 0,{ts(a)},{ts(b)},L,,0,0,0,,{txt}\n"
OFF = s(24) + 0.2
ev += f"Dialogue: 2,{ts(OFF)},{ts(END)},OB,,0,0,0,,{{\\fad(250,0)}}2 + 2 GRATIS\n"
ev += f"Dialogue: 2,{ts(OFF+0.3)},{ts(END)},OS,,0,0,0,,{{\\fad(250,0)}}+ 3 REGALI\\NSpedizione gratuita\\N30 giorni soddisfatta o rimborsata\n"
ev += f"Dialogue: 2,{ts(OFF+0.8)},{ts(END)},CTA,,0,0,0,,{{\\fad(250,0)}}Link qui sotto ↓\n"
assert 'finzione' not in ev and 'IA' not in ev.split('\n')[0]
open('../V27_FINAL_sous_titres.ass', 'w').write(H + ev)
subprocess.run(['ffmpeg','-nostdin','-loglevel','error','-y','-i',f'{W}/video.mp4','-i',f'{W}/voix.wav','-i','../musique/V27_musique_fond.mp3',
 '-filter_complex', f"[2:a]volume='if(lt(t,2.1),0.42,0.22)':eval=frame,afade=t=in:d=0.4,afade=t=out:st={END-2.5}:d=2.5[mu];[1:a]volume=5.5dB,alimiter=limit=0.93,aecho=0.85:0.6:35|60:0.10|0.06[vo];[vo][mu]amix=inputs=2:duration=first:normalize=0[a]",
 '-vf','ass=../V27_FINAL_sous_titres.ass','-map','0:v','-map','[a]','-c:v','libx264','-crf','24','-preset','medium','-pix_fmt','yuv420p',
 '-c:a','aac','-b:a','160k','-t',str(END),'../V27_FINAL_le_foto_cancellate.mp4'], check=True)
ds = [st[k+1]-st[k] for k in range(len(TL))]
print('END', END, 'plans', len(TL), 'moy', round(sum(ds)/len(ds), 2), 'min', round(min(ds), 2), 'max', round(max(ds), 2))
