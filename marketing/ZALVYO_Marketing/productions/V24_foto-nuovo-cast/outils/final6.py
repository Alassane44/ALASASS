import json,subprocess
S=json.load(open('subs.json')); d=json.load(open('../an/m/t6.json')); D0,t,T=d['D0'],d['t'],d['T']; O='/home/user/ALASASS/marketing/ZALVYO_Marketing/productions/V24_foto-nuovo-cast/final/'
X=[(a,b,f'png/{i}.png') for i,(a,b,_) in enumerate(S)]+[(D0+T['63'],D0+T['65'],'../an/m/tag1.png'),(D0+T['65'],D0+T['66'],'../an/m/tag2.png')]
I=['-i','../an/m/v2_1-66.mp4','-ss','19.42','-t','35','-i','mus.wav','-ss','114.7','-t',str(t),'-i','mus.wav']; g=''; p='0:v'
for i,(a,b,f) in enumerate(X):
    I+=['-i',f]; g+=f"[{p}][{i+3}:v]overlay=0:0:enable='gte(t,{a})*lt(t,{b})'[s{i}];"; p=f's{i}'
D=50.583; at=15.62; m='aresample=44100,highpass=f=70,lowpass=f=5000,volume=1.5dB'
g+=f"[{p}]split=2[v1][q];[q]crop=1080:1350:0:285[v2];[1:a]{m},afade=t=in:d=0.15,afade=t=out:st={D-at-.7:.2f}:d=0.7,adelay={int(at*1000)}:all=1,apad[m];[2:a]{m},afade=t=in:d=0.4,afade=t=out:st={t-1.2:.2f}:d=1.2,adelay={int(D0*1000)}:all=1,apad[n];[0:a][m][n]amix=inputs=3:normalize=0:duration=first,alimiter=limit=0.8:level=disabled,asplit=2[a1][a2]"
E=['-c:v','libx264','-preset','veryfast','-crf','20','-maxrate','5M','-bufsize','10M','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart']
subprocess.run(['ffmpeg','-v','error','-y',*I,'-filter_complex',g,'-map','[v1]','-map','[a1]',*E,O+'ZALVYO_Drama_Laura52_FotoCancellate_PapaEQui_V02_IT_9x16.mp4','-map','[v2]','-map','[a2]',*E,O+'ZALVYO_Drama_Laura52_FotoCancellate_PapaEQui_V02_IT_4x5.mp4'],check=True); print('fini')
