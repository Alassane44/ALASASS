import subprocess, re, json, os
exec(open('shots.py').read().split('SH=[')[0])
src=open('shots.py').read()
starts=[float(m) for m in re.findall(r'^\((\d+),([\d.]+),', src, re.M) and [x[1] for x in re.findall(r'^\((\d+),([\d.]+),', src, re.M)]]
O=9.2; END=175.1
V='/home/user/ALASASS/marketing/ZALVYO_Marketing/productions/V34_mio_marito/v2/clips/'
old={1:'p03',2:'p04',4:'p06',5:'p07',10:'p11'}
P21='/home/user/ALASASS/marketing/ZALVYO_Marketing/productions/V34_mio_marito/images_cles/plan21.png'
def run(c): subprocess.run(c,check=True)
def dur(f): return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]))
segs=[]
for i,s in enumerate(starts):
    n=i+1; e=starts[i+1] if i+1<len(starts) else END; d=round(e-s,3)
    out=f'fin/s{n:02d}.mp4'
    base='scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920'
    if n in (44,45):
        fr=int(d*30)
        z0 = 1.0 if n==44 else 1.12
        vf=f"scale=2160:3840,zoompan=z='{z0}+0.12*on/{fr}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={fr}:s=1080x1920:fps=30"
        if n==45: vf+=",format=yuv420p"
        run(['ffmpeg','-nostdin','-loglevel','error','-y','-loop','1','-i',P21,'-vf',vf,'-t',str(d),'-an','-c:v','libx264','-pix_fmt','yuv420p','-r','30',out])
    else:
        f=V+old[n]+'.mp4' if n in old else V+f'final45/s{n:02d}.mp4'
        cd=dur(f); sp=f',setpts=PTS*{d/cd:.4f}' if cd<d else ''
        run(['ffmpeg','-nostdin','-loglevel','error','-y','-i',f,'-vf',base+sp+',fps=30','-t',str(d),'-an','-c:v','libx264','-pix_fmt','yuv420p','-r','30',out])
    segs.append(os.path.abspath(out))
open('fin/list.txt','w').write(''.join(f"file '{x}'\n" for x in segs))
print(len(segs), starts[-1]-O, END-O)
