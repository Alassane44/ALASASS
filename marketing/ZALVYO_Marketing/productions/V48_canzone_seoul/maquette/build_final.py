# V48 montage final : 61 plans Muse + photo réelle de la barre + carte offre, sur la chanson Suno coupée
import subprocess, os
exec(open('shots48.py').read())
CL='../clips'; W='/tmp/claude-0/s/557009747189/scratchpad/m48/seg'; os.makedirs(W,exist_ok=True)
PHOTO='../../V34_mio_marito/images_cles/plan21.png'
# (début, fin) à garder dans le clip ; défaut = tout le clip
KEEP={1:(2.2,3.9), 43:(0.0,1.5), 59:(0.0,2.0)}
st=[s[1] for s in SH]+[END]
def dur(f): return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]))
segs=[]
for i,s in enumerate(SH):
    n=s[0]; d=round(st[i+1]-st[i],3); out=f'{W}/g{n:02d}.mp4'
    if s[5] in ('PHOTO','OFFRE'):
        fr=int(d*30)
        vf=f"scale=2160:3840:force_original_aspect_ratio=increase,crop=2160:3840,zoompan=z='1+0.12*on/{fr}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={fr}:s=1080x1920:fps=30"
        cmd=['ffmpeg','-nostdin','-loglevel','error','-y','-loop','1','-i',PHOTO,'-vf',vf,'-frames:v',str(fr),'-c:v','libx264','-pix_fmt','yuv420p','-an',out]
    else:
        f=f'{CL}/s{n:02d}.mp4'; a,b=KEEP.get(n,(0.0,dur(f))); cd=b-a
        sp=f'setpts=PTS*({d}/{cd}),' if cd<d else ''
        vf=f'{sp}scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30'
        cmd=['ffmpeg','-nostdin','-loglevel','error','-y','-ss',str(a),'-t',str(cd),'-i',f,'-vf',vf,'-t',str(d),'-c:v','libx264','-pix_fmt','yuv420p','-an',out]
    subprocess.run(cmd,check=True); segs.append(out)
open(f'{W}/list.txt','w').write(''.join(f"file '{x}'\n" for x in segs))
subprocess.run(['ffmpeg','-nostdin','-loglevel','error','-y','-f','concat','-safe','0','-i',f'{W}/list.txt','-c','copy',f'{W}/video.mp4'],check=True)
# sous-titres : paroles de la maquette validée + carte offre sur le dernier plan
ass=open('V48_maquette.ass').read()
t0=st[-2]-O
def ts(x): return f"{int(x//3600)}:{int(x%3600//60):02d}:{x%60:05.2f}"
e=ts(END-O+1)
ass+=f"Dialogue: 2,{ts(t0)},{e},OB,,0,0,0,,{{\\fad(300,0)}}2 + 2 GRATIS\n"
ass+=f"Dialogue: 2,{ts(t0+0.4)},{e},OS,,0,0,0,,{{\\fad(300,0)}}+ 3 REGALI\\NSpedizione gratuita\\N30 giorni soddisfatta o rimborsata\n"
ass+=f"Dialogue: 2,{ts(t0+1.0)},{e},CTA,,0,0,0,,{{\\fad(300,0)}}Link qui sotto ↓\n"
open('../V48_FINAL_sous_titres.ass','w').write(ass)
subprocess.run(['ffmpeg','-nostdin','-loglevel','error','-y','-i',f'{W}/video.mp4','-i','../musique/V48_chanson_suno_v1_coupee.mp3',
 '-vf','ass=../V48_FINAL_sous_titres.ass','-map','0:v','-map','1:a','-c:v','libx264','-crf','20','-preset','medium','-pix_fmt','yuv420p',
 '-c:a','aac','-b:a','192k','-shortest','../V48_FINAL_quello_che_ho_imparato_a_seoul.mp4'],check=True)
print('ok')
