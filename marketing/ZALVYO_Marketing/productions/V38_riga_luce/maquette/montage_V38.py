# V38 : une voix off continue (78,6 s), images coupées sur les fins de phrase, musique continue, bandeau offre à la fin.
import subprocess,json,re,sys
C='clips/';I='images_cles/plans/';VOIX='voix/V38_voix_valeria_prise1.mp3';MUS='../V23_parrucchiera/musique/V23_pop_dynamique.mp3'
END=80.0
CUT={'C7':3.05}  # après, elle s'éloigne et la raie ne se voit plus
# (source, entrée, instant où le plan se termine dans la vidéo, filtre) ; vitesse calculée si le clip est trop court
SH=[('C1',0,2.9),('C2',0.1,7.0),('C1',2.85,8.0),('C3',0.2,13.64),('C5',0.1,15.82),('C6',0.5,17.72),('C7',0.1,21.45),('K8',0,26.24),('C9',0,31.15),
    ('C10',0.05,35.08),('C11',0.3,38.3),('C12',0,39.62),('REAL',0,40.95),('C12',1.5,43.38),('C13',0.1,46.97),('K20',0,49.58),('C16',0,53.45),('C17',0.1,57.4),
    ('K20b',0,59.75),('C13z',0.2,62.0),('REALb',0,65.45),('K19s',0,67.65),('C19',0,74.9),('K20c',0,END)]
Z={'K8':('K8.jpg',1.0,1.12,.5,.55),'REAL':('barre.jpg',1.05,1.12,.5,.5),'K20':('K20.jpg',1.2,1.28,.5,.97),'K20b':('K20.jpg',1.5,1.36,.5,.8),'REALb':('barre.jpg',1.0,1.1,.5,.5),'K19s':('K19.jpg',1.25,1.32,.3,.62),'K20c':('K20.jpg',1.0,1.05,.5,.6)}
dur=lambda f:float(subprocess.run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout.split()[0])
inp=[];fl=[];t=0
for i,(n,a,e) in enumerate(SH):
    N=round(e*30)-round(t*30);d=N/30
    if n in Z:
        f,z0,z1,cx,cy=Z[n];inp+=['-loop','1','-framerate','30','-t',f'{d+.2:.3f}','-i',I+f]
        z=f'({z0}+({z1}-{z0})*on/{N})'
        fl.append(f"[{i}:v]scale=2160:3840:force_original_aspect_ratio=increase,crop=2160:3840,zoompan=z='{z}':x='(iw-iw/zoom)*{cx}':y='(ih-ih/zoom)*{cy}':d=1:s=720x1280:fps=30,setsar=1,trim=end_frame={N},setpts=PTS-STARTPTS[v{i}]")
        fl.append(f'anullsrc=r=44100:cl=stereo,atrim=0:{d:.4f}[a{i}]')
    else:
        cr='crop=540:960:180:190,' if n=='C13z' else '';cr+='eq=saturation=0.8:gamma=0.9,' if n.startswith('C13') else '';n=n.rstrip('z')
        L=CUT.get(n,dur(C+n+'.mp4'))-a-.04;v=max(1,d/L)
        if v>1: print(n,'ralenti x%.2f'%v)
        inp+=['-ss',str(a),'-t',f'{d/v+.1:.3f}','-i',C+n+'.mp4']
        fl.append(f'[{i}:v]{cr}scale=720:1280,setsar=1,setpts={v:.4f}*(PTS-STARTPTS),fps=30,tpad=stop_mode=clone:stop_duration=0.3,trim=end_frame={N},setpts=PTS-STARTPTS[v{i}]')
        fl.append(f'[{i}:a]aformat=sample_rates=44100:channel_layouts=stereo,volume=0.12,apad,atrim=0:{d:.4f},afade=t=in:d=0.04,afade=t=out:st={d-.05:.3f}:d=0.05[a{i}]')
    t=e
n=len(SH);inp+=['-i',VOIX,'-i',MUS]
fl.append(''.join(f'[v{i}]' for i in range(n))+f'concat=n={n}:v=1:a=0,subtitles=maquette/V38.ass[v]')
fl.append(''.join(f'[a{i}]' for i in range(n))+f'concat=n={n}:v=0:a=1[amb]')
fl.append(f'[{n}:a]aformat=sample_rates=44100:channel_layouts=stereo,loudnorm=I=-18:TP=-2,aresample=44100[vo]')
fl.append(f'[{n+1}:a]aformat=sample_rates=44100:channel_layouts=stereo,atrim=0:{END},loudnorm=I=-35:TP=-9,aresample=44100,afade=t=in:d=0.5,afade=t=out:st={END-2}:d=2[mu]')
fl.append('[amb][vo][mu]amix=inputs=3:normalize=0:duration=first,loudnorm=I=-16:TP=-2,aresample=44100[a]')
# sous-titres
TX="Chiara aveva cominciato / a spostare la riga. / Non per / cambiare pettinatura. / Per sfuggire / alla luce del bagno. / Ogni mattina / girava un po' la testa / davanti allo specchio, / cercando l'angolo / in cui il cuoio capelluto / si vedeva meno. / Si legava / i capelli più spesso. / Evitava / le foto dall'alto. / E quando usciva, / controllava la pettinatura / in ogni vetrina. / Aveva provato / shampoo volumizzanti, / polveri, sieri, / integratori. / Ma le radici / restavano pesanti, / e la riga sembrava / sempre la stessa. / Poi ha capito una cosa: / curare le lunghezze / non basta. / Anche il cuoio capelluto / ha bisogno / del suo rituale. / Ha cominciato a usare / la barretta Zalvyo / direttamente / sulle radici, / sotto la doccia. / Sessanta secondi / di massaggio, / due o tre volte / a settimana. / La sua routine / è diventata più semplice. / Le radici / più pulite, / più leggere. / E soprattutto, / ha ricominciato / a portare i capelli sciolti, / senza pensare / a nasconderli. / Zalvyo / non promette miracoli. / È un rituale / per il cuoio capelluto, / con dodici erbe, / ispirato alla / tradizione coreana. / Senza solfati / né siliconi. / Adesso ne compri due / e ne ricevi quattro, / più tre omaggi. / Spedizione gratuita, / e trenta giorni / per provarla: / se non ti convince, / ti rimborsiamo. / Guarda l'offerta / qui sotto."
import difflib
nz=lambda s:re.findall(r'[a-zà-ù0-9]+',s.lower().replace('zalvio','zalvyo').replace('silicone','siliconi'))
H=[(z,a,b) for w,a,b in json.load(open('voix/mots.json')) for z in nz(w)];ch=[x.strip() for x in TX.split('/')]
R=[(z,i) for i,c in enumerate(ch) for z in nz(c)];sm=difflib.SequenceMatcher(None,[r[0] for r in R],[h[0] for h in H],autojunk=False);T={};ok=set()
for A,B,L in sm.get_matching_blocks():
    for q in range(L): T.setdefault(R[A+q][1],[]).append(H[B+q][1:]);ok.add(A+q)
print('mots non reconnus',[R[j][0] for j in range(len(R)) if j not in ok])
ev=[[T[i][0][0],T[i][-1][1],c] for i,c in enumerate(ch)]
for a,b in zip(ev,ev[1:]):
    if b[0]-a[1]<.5: a[1]=b[0]
ev[-1][1]=END-.6
print('sous-titre le plus court',min((round(b-a,2),c) for a,b,c in ev))
ts=lambda x:f'{int(x//3600)}:{int(x%3600//60):02d}:{x%60:05.2f}'
ass=open('../V35_68_anni/voix/v2/scene3a.ass').read().split('Dialogue:')[0]
ass=ass.replace('[Events]','Style: B,DejaVu Sans,30,&H00FFFFFF,&H00FFFFFF,&H00694829,&H00694829,1,0,0,0,100,100,0,0,1,0,0,2,40,40,214,1\n\n[Events]',1)
for a,b,c in ev: ass+=f'Dialogue: 0,{ts(a)},{ts(b)},S,,0,0,{400 if a>65.4 else 0},,{c}\n'
# bandeau offre, bleu marine #294869 (BGR 694829), dans le bas de l'image
ass+=f'Dialogue: 1,{ts(67.9)},{ts(END)},O,,0,0,0,,{{\\an7\\pos(0,0)\\bord0\\fad(200,0)\\1c&H694829&\\p1}}m 0 920 l 720 920 720 1034 0 1034{{\\p0}}\n'
for a,b,c in ((67.9,71.7,'Ne compri 2, ne ricevi 4\\N+ 3 omaggi'),(71.75,76.95,'Spedizione gratuita\\N30 giorni soddisfatta o rimborsata'),(77.0,END,'Ne compri 2, ne ricevi 4\\N+ 3 omaggi')):
    ass+=f'Dialogue: 2,{ts(a)},{ts(b)},O,,0,0,0,,{{\\an5\\pos(360,977)}}{c}\n'
i0=ass.index('Style: B');ass=ass.replace('Style: B,','Style: O,',1)
open('maquette/V38.ass','w').write(ass)
if len(sys.argv)<2: subprocess.run(['ffmpeg','-v','error','-y']+inp+['-filter_complex',';'.join(fl),'-map','[v]','-map','[a]','-c:v','libx264','-crf','19','-preset','fast','-pix_fmt','yuv420p','-c:a','aac','-ar','44100','-b:a','192k','-movflags','+faststart','final/V38_la_riga_sotto_la_luce.mp4'],check=True)
