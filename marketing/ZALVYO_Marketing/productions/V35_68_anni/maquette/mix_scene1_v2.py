# Mix son scène 1 v2 : voix traitées (pièce), ambiances, bruitages calés sur l'action. Musique : piste à ajouter (MUSIC) quand validée.
import subprocess, json, os, sys
T=json.load(open('voix/v2/timing_scene1.json'))
VO={'P09','P10','P16','P17'}            # voix off de Rita : plus proche, moins de pièce
END=37.9; MUSIC=sys.argv[1] if len(sys.argv)>1 else None
inp=[]; f=[]; k=0
def add(path,t,chain):
    global k
    inp.extend(['-i',path]); f.append(f'[{k}:a]{chain},adelay={int(t*1000)}|{int(t*1000)},aformat=sample_rates=44100:channel_layouts=stereo[s{k}]'); k+=1
for n,t in T.items():
    if n in VO: ch='highpass=f=80,acompressor=threshold=-20dB:ratio=3:attack=5:release=80,aecho=0.9:0.6:18|31:0.06|0.04,volume=1.25'
    else:       ch='highpass=f=90,lowpass=f=11000,acompressor=threshold=-20dB:ratio=3:attack=5:release=80,aecho=0.85:0.75:35|62|95:0.14|0.09|0.05,volume=1.2'
    add(f'voix/v2/final/{n}.wav',t,ch)
add('sons/amb_magasin.mp3',0,'atrim=5:40.5,asetpts=PTS-STARTPTS,afade=t=out:st=33.5:d=1.5,volume=0.2')        # magasin 0-35 s
add('sons/amb_galerie.mp3',34.0,'atrim=10:14,asetpts=PTS-STARTPTS,afade=t=in:d=1,volume=0.28')                  # galerie après la porte
add('sons/pas_talons.mp3',11.1,'atrim=0:2.2,asetpts=PTS-STARTPTS,afade=t=out:st=1.8:d=0.4,volume=0.35')         # Rita s'éloigne dans l'allée
for t in (13.6,14.7,15.9): add('sons/flacon.mp3',t,'volume=0.5')                                                    # flacons dans le panier
add('sons/sac.mp3',19.2,'atrim=0:2,asetpts=PTS-STARTPTS,afade=t=out:st=1.6:d=0.4,volume=0.5')                    # mise en sac à la borne
add('sons/bip_terminal.mp3',21.6,'atrim=0:1.4,asetpts=PTS-STARTPTS,volume=0.45')                                  # paiement
add('sons/pas_talons.mp3',22.9,'atrim=4:6.4,asetpts=PTS-STARTPTS,afade=t=out:st=2:d=0.4,volume=0.4')            # Grazia entre
add('sons/porte.mp3',34.8,'atrim=0:2.5,asetpts=PTS-STARTPTS,afade=t=out:st=2.1:d=0.4,volume=0.5')               # Rita sort
if MUSIC: add(MUSIC,0,f'atrim=0:{END},asetpts=PTS-STARTPTS,afade=t=in:d=0.8,afade=t=out:st={END-1.5}:d=1.5,volume=0.11')
fl=';'.join(f)+';'+''.join(f'[s{i}]' for i in range(k))+f'amix=inputs={k}:normalize=0,atrim=0:{END},loudnorm=I=-16:TP=-2,alimiter=limit=0.84[a]'
os.makedirs('apercu',exist_ok=True)
subprocess.run(['ffmpeg','-v','error','-y']+inp+['-filter_complex',fl,'-map','[a]','voix/v2/scene1_mix.wav'],check=True)
subprocess.run(['ffmpeg','-v','error','-y','-t',str(END),'-i','original/Flova_V13_original.mp4','-i','voix/v2/scene1_mix.wav','-map','0:v','-map','1:a','-c:v','libx264','-crf','23','-preset','fast','-c:a','aac','-b:a','192k','apercu/V35v2_son_scene1_sur_timing_original.mp4'],check=True)
print('ok', 'avec musique' if MUSIC else 'sans musique')
