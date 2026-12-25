import subprocess
from PIL import Image,ImageDraw,ImageFont
W,H=1080,1920; F='../mus/Poppins-Bold.ttf'
def sub(t,n):
    im=Image.new('RGBA',(W,H)); d=ImageDraw.Draw(im); f=ImageFont.truetype(F,46)
    b=d.multiline_textbbox((W/2,1290),t,font=f,anchor='mm',align='center',spacing=8)
    d.rounded_rectangle((b[0]-28,b[1]-20,b[2]+28,b[3]+20),20,fill='white')
    d.multiline_text((W/2,1290),t,font=f,anchor='mm',align='center',spacing=8,fill='#0E2347'); im.save(n)
S=[("che tante donne\ngià conoscono,",0,2.4),("lasciano una sensazione\ndi freschezza",2.4,5.07),("proprio alle radici.",5.07,8.3),
("E con il ginseng,",8.3,9.9),("lavarsi i capelli diventa",9.9,12.1),("un piccolo momento\ntutto per lei.",12.1,15)]
for i,s in enumerate(S): sub(s[0],f'w{i}.png')
# fichier, debut, fin, duree a l'ecran
P=[('b_09',0.1,3.9,3.467),('b_10',0,1.1,1.1),('k_11',0,.5,.5),('k_12',0,.467,.467),('k_13',0,.933,.933),('k_14',0,1.067,1.067),('k_15',0,.767,.767),
('b_16',.4,2.8,2.4),('b_17',0,2.033,2.033),('b_17',2.9,3.4,.5),('k_19',0,.867,.867),('k_20',0,.7,.7)]
c=['ffmpeg','-v','error','-y']; fc=''
for i,(f,a,b,d) in enumerate(P):
    c+=['-i',f+'.mp4']
    fc+=f"[{i}:v]trim={a}:{b},setpts=(PTS-STARTPTS)*{d/(b-a):.5f},scale=1080:1920:flags=lanczos,fps=30,setsar=1,format=yuv420p,trim=0:{d}[p{i}];"
n=len(P); fc+=''.join(f'[p{i}]' for i in range(n))+f'concat=n={n}[x0];'
for i,(t,a,b) in enumerate(S): c+=['-i',f'w{i}.png']; fc+=f"[x{i}][{n+i}]overlay=enable='gte(t,{a})*lt(t,{b})'[x{i+1}];"
subprocess.run(c+['-filter_complex',fc.rstrip(';'),'-map',f'[x{len(S)}]','-c:v','libx264','-crf','19','-preset','fast','-pix_fmt','yuv420p','suite2.mp4'],check=True)
open('l2.txt','w').write("file hook_v1.mp4\nfile suite.mp4\nfile suite2.mp4\n")
subprocess.run('ffmpeg -v error -y -f concat -i l2.txt -c:v libx264 -crf 21 -preset fast -pix_fmt yuv420p -movflags +faststart debut35.mp4',shell=True,check=True)
