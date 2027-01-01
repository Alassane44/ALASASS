# Assemblage plans 1-71 : 4 parties sans musique + une seule musique continue (0,07), fondu final 2 s.
import subprocess
P=['apercu/V35v2_scene1_complete_sansmus.mp4','apercu/V35v2_scene2_complete_sansmus.mp4','apercu/V35v2_plans31_38_sansmus.mp4','apercu/V35v2_plans39_71_sansmus.mp4']
d=lambda f,s:float(subprocess.run(['ffprobe','-v','error','-select_streams',s,'-show_entries','stream=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout.split()[0])
D=[d(f,'v') for f in P];E=sum(D)
fl=''.join(f'[{i}:v]setpts=PTS-STARTPTS[v{i}];[{i}:a]aresample=44100,apad,atrim=0:{D[i]:.4f},asetpts=PTS-STARTPTS[a{i}];' for i in range(4))
fl+='[v0][a0][v1][a1][v2][a2][v3][a3]concat=n=4:v=1:a=1[v][s];'
# musique 210 s : raccord fondu de 4 s à 200 s, reprise à 60 s
fl+='[4:a]aresample=44100,asplit[p][q];[p]atrim=0:200,asetpts=PTS-STARTPTS[p1];[q]atrim=60:160,asetpts=PTS-STARTPTS[q1];[p1][q1]acrossfade=d=4:c1=qsin:c2=qsin[mm];'
fl+=f'[mm]atrim=0:{E:.3f},afade=t=in:d=0.6,afade=t=out:st={E-2:.3f}:d=2,volume=0.07,aformat=channel_layouts=stereo[m];[s][m]amix=inputs=2:normalize=0:duration=first,loudnorm=I=-16:TP=-2[a]'
subprocess.run(['ffmpeg','-v','error','-y']+sum([['-i',p] for p in P],[])+['-i','sons/musique_V35.mp3','-filter_complex',fl,'-map','[v]','-map','[a]','-c:v','libx264','-crf','20','-preset','fast','-pix_fmt','yuv420p','-c:a','aac','-ar','44100','-b:a','192k','-movflags','+faststart','apercu/V35v2_complete.mp4'],check=True)
print(D,E)
