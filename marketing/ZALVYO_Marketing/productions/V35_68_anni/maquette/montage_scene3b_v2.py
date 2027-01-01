# Montage plans 39-71 v2 : voix d'origine Muse sur les plans parlés, voix off ElevenLabs en blocs continus (images coupées
# sur les fins de phrase). Sans musique : posée à l'assemblage complet. Sous-titres règle skill, calés par Whisper.
import subprocess,re,difflib,json,os,sys
import numpy as np
C='clips/v2/';V2='voix/v2/scene2/';V3='voix/v2/scene3b/'
CR43='crop=526:934:194:0,'   # sort du cadre l'objet tenu par Grazia
CR40='crop=420:746:60:10,'   # vue serrée sur la raie, sans le manteau
# (clip, début, fin, parlé, filtre image, vitesse)
SH=[('C39',0.6,3.55,1,'',1),('C40',0.4,3.1,0,CR40,1),('C41',0,6,0,'',1),('C42',0.45,6.03,1,'',1),('C43',0.2,5.0,1,CR43,1),('C44',0.05,4.85,1,'',1),
 ('C45',0.4,3.4,0,'',1),('C46',0.05,2.85,1,'',1),('C47',0,3.75,1,'',1),('C48',0.2,6.03,1,'',1),
 ('C49b',0.5,4.0,0,'',1),('C49',2.5,4.8,0,'',1),('C50',0.25,5.85,0,'',1),('C51',0.3,4.67,0,'',1),('C52',0.3,3.75,0,'',1),
 ('C53b',0.3,4.75,0,'',1),('C53',4.0,5.85,0,'',1),('C54',0.8,2.9,0,'',1),('C55',0.2,3.85,0,'',1),('C56',0.6,3.65,0,'',1),('C57',0.3,4.8,0,'',1),('C58',1.7,3.9,0,'',1),
 ('C59',0.7,3.4,0,'',1),('C60',0.1,3.4,1,'',1),('C61',0,3.05,1,'',1),('C62',0.35,4.15,1,'',1),('C63',0.45,3.9,1,'',1),('C64',0.7,2.7,0,'',1),('C65',0,3.2,1,'',1),('C66',0.8,3.3,0,'',1),
 ('C67',0.1,4.85,0,'',1),('C68',0.3,5.6,0,'',1),('C69',0.9,3.65,0,'',1),('C70',0.9,2.98,0,'',1),('C71',0.8,4.3,0,'',1)]
st={};t=0
for n,a,b,sp,f,v in SH: st[n]=t; t+=round((b-a)*v*30)/30
END=t
VO=[(V2+'Q40.mp3',st['C40']+0.05),(V2+'Q41.mp3',st['C40']+1.75),(V3+'blocA2.mp3',st['C49b']+1.6),(V3+'blocB.mp3',st['C53b']+0.1),(V3+'blocC.mp3',st['C67']+0.3)]
def dur(f): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
def vol(f,a,b):
    r=subprocess.run(['ffmpeg','-ss',str(a),'-t',str(b-a),'-i',f,'-af','volumedetect','-vn','-f','null','-'],capture_output=True,text=True).stderr
    return float([l for l in r.splitlines() if 'mean_volume' in l][0].split()[-2])
inp=[];fl=[]
for i,(n,a,b,sp,f,v) in enumerate(SH):
    inp+=['-ss',str(a),'-t',str(b-a),'-i',C+n+'.mp4']; d=round((b-a)*v*30)/30
    fl.append(f'[{i}:v]{f}scale=720:1280,setsar=1,setpts={v}*(PTS-STARTPTS),fps=30,tpad=stop_mode=clone:stop_duration=0.3,trim=end_frame={round(d*30)},setpts=PTS-STARTPTS[v{i}]')
    g=max(-30,min(30,(-20 if sp else -34)-vol(C+n+'.mp4',a,b)))
    fl.append(f'[{i}:a]volume={g:.1f}dB,aformat=sample_rates=44100:channel_layouts=stereo,apad,atrim=0:{d:.4f},afade=t=in:d=0.03,afade=t=out:st={d-0.04:.3f}:d=0.04[a{i}]')
N=len(SH);k=N;mix=''
for f,o in VO:
    inp+=['-i',f];D=int(o*1000);fl.append(f'[{k}:a]volume={-20-vol(f,0,dur(f)):.1f}dB,aformat=sample_rates=44100:channel_layouts=stereo,adelay={D}|{D}[o{k}]');mix+=f'[o{k}]';k+=1
for a,b in zip(VO,VO[1:]): assert a[1]+dur(a[0])<b[1]+.05,(a,b)
fl.append(''.join(f'[v{i}]' for i in range(N))+f'concat=n={N}:v=1:a=0,subtitles=voix/v2/scene3b.ass[v]')
fl.append(''.join(f'[a{i}]' for i in range(N))+f'concat=n={N}:v=0:a=1[amb]')
fl.append(f'[amb]{mix}amix=inputs={1+len(VO)}:normalize=0:duration=first,loudnorm=I=-16:TP=-2[a]')
# --- sous-titres : « / » = coupure
TX=[(C+'C39.mp4',st['C39']-0.6,'Perché resta / in superficie.'),(V2+'Q40.mp3',VO[0][1],'Abbassi la testa.'),
 (V2+'Q41.mp3',VO[1][1],"Vede? / Sotto c'è sebo, / residui, calcare. / E tutto quello che / ha in borsa / si posa sopra."),
 (C+'C42.mp4',st['C42']-0.45,'Io uso solo questa. / Una barretta coreana: / prima pulisce la radice.'),
 (C+'C43.mp4',st['C43']-0.2,'Una barretta? / Sono 400 franchi / che mi dicono / la stessa cosa.'),
 (C+'C44.mp4',st['C44']-0.05,'Io non le / prometto miracoli. / Le dico solo / cosa faccio io.'),
 (C+'C46.mp4',st['C46']-0.05,'Non posso / prendere la sua.'),
 (C+'C47.mp4',st['C47'],"Quando l'ho ordinata, / me ne hanno regalate / due in più."),
 (C+'C48.mp4',st['C48']-0.2,'La prenda. / Torni in questo negozio / fra qualche mese, / e guardi se stavolta / la vedono.'),
 (V3+'blocA2.mp3',VO[2][1],'La prima settimana, niente. / Stavo per smettere. / Ma per una volta, / i capelli / non erano unti. / La cute era leggera. / Sono andata / sul loro sito. / Ho letto gli ingredienti, / uno per uno. / Senza solfati, / senza siliconi.'),
 (V3+'blocB.mp3',VO[3][1],'Il gesto è semplice: / sessanta secondi / di massaggio / sotto la doccia, / due o tre volte / a settimana. / Si ispira a / un rituale coreano. / Erbe, acqua / e un massaggio. / Niente di più. / Qualche mese dopo, / mi sono riconosciuta. / Prima tutto restava / in superficie. / Adesso parto / dalla radice. / E ho capito perché.'),
 (C+'C60.mp4',st['C60']-0.1,'Buongiorno, benvenuta! / Posso aiutarla?'),(C+'C61.mp4',st['C61'],'Ma che capelli... / Qual è il suo segreto?'),
 (C+'C62.mp4',st['C62']-0.35,'Davvero, ho 24 anni / e non ho / i suoi capelli.'),(C+'C63.mp4',st['C63']-0.45,'I prodotti per / capelli maturi / non erano in fondo?'),
 (C+'C65.mp4',st['C65'],'No, grazie. / Ho già quello / che mi serve.'),
 (V3+'blocC.mp3',VO[4][1],'Se anche tu, / in questo momento, / ti senti invisibile... / Si chiama Zalvyo. / Adesso ne prendi due / e altre due / te le regalano, / con tre omaggi. / Spedizione gratuita, / e trenta giorni / per provarla / sui tuoi capelli, / o ti rimborsano. / Tocca / « Scopri di più » / qui sotto.')]
W='voix/v2/scene3b/mots.json'
if os.path.exists(W): words=json.load(open(W))
else:
    from faster_whisper import WhisperModel
    m=WhisperModel('medium',device='cpu',compute_type='int8');words={}
    for f,_,tx in TX:
        a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
        s,_i=m.transcribe(a,language='it',word_timestamps=True); words[f]=[(w.word,w.start,w.end) for g in s for w in g.words]
    json.dump(words,open(W,'w'))
nz=lambda s:re.findall(r'[a-zà-ù0-9]+',s.lower().replace('zalvio','zalvyo').replace('silicone','siliconi'))
ev=[]
for f,o,tx in TX:
    H=[(z,a,b) for w,a,b in words[f] for z in nz(w)]; ch=[x.strip() for x in tx.split('/')]
    R=[(z,i) for i,c in enumerate(ch) for z in nz(c)]
    sm=difflib.SequenceMatcher(None,[r[0] for r in R],[h[0] for h in H],autojunk=False); T={}
    for A,B,L in sm.get_matching_blocks():
        for q in range(L): T.setdefault(R[A+q][1],[]).append(H[B+q][1:])
    miss=[r for j,r in enumerate(R) if not any(A<=j<A+L for A,B,L in sm.get_matching_blocks())]
    if miss: print('mots non reconnus',f,miss,[h[0] for h in H])
    seg=[[T[i][0][0]+o,T[i][-1][1]+o,c] if i in T else [None,None,c] for i,c in enumerate(ch)]
    for i,s in enumerate(seg):
        if s[0] is None: s[0]=seg[i-1][1] if i else o; s[1]=seg[i+1][0] if i+1<len(seg) and seg[i+1][0] else s[0]+.8
    for i in range(len(seg)-1):
        if seg[i+1][0]-seg[i][1]<0.5: seg[i][1]=seg[i+1][0]
    ev+=seg
ON={'C39':.95,'C42':.75,'C43':.42,'C44':.25,'C46':.27,'C48':.42,'C60':.29,'C62':.51,'C63':.69} # début réel de la voix (silencedetect)
ain={x[0]:x[1] for x in SH}
for (f,o,tx) in TX:
    n=f[-7:-4]
    if n in ON: e=min((e for e in ev if abs(e[0]-o)<1.8 and e[2]==tx.split('/')[0].strip()),key=lambda e:e[0]); e[0]=max(e[0],st[n]+ON[n]-ain[n]-.03)
ev.sort(key=lambda e:e[0])
for a,b in zip(ev,ev[1:]): a[1]=min(a[1],b[0])
def ts(x): return f'{int(x//3600)}:{int(x%3600//60):02d}:{x%60:05.2f}'
ass=open('voix/v2/scene3a.ass').read().split('Dialogue:')[0]
for a,b,tx in ev: ass+=f"Dialogue: 0,{ts(max(a,0))},{ts(min(b,END))},S,,0,0,0,,{tx}\n"
open('voix/v2/scene3b.ass','w').write(ass)
subprocess.run(['ffmpeg','-v','error','-y']+inp+['-filter_complex',';'.join(fl),'-map','[v]','-map','[a]','-c:v','libx264','-crf','19','-preset','fast','-c:a','aac','-b:a','192k','apercu/V35v2_plans39_71_sansmus.mp4'],check=True)
print('durée %.2f'%END); [print(n,round(x,2),end=' ') for n,x in st.items()]; print()
for f,o in VO: print(f,round(o,2),round(o+dur(f),2))
