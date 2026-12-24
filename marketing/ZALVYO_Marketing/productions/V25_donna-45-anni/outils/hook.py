import subprocess,glob,sys
from PIL import Image,ImageDraw,ImageFont
F=sys.argv[1]; W,H=1080,1920
def sub(t,n):
    im=Image.new('RGBA',(W,H)); d=ImageDraw.Draw(im); f=ImageFont.truetype(F,46)
    b=d.multiline_textbbox((W/2,1290),t,font=f,anchor='mm',align='center',spacing=8)
    d.rounded_rectangle((b[0]-28,b[1]-20,b[2]+28,b[3]+20),20,fill='white')
    d.multiline_text((W/2,1290),t,font=f,anchor='mm',align='center',spacing=8,fill='#0E2347'); im.save(n)
def arrow(x,y,n):  # pointe en (x,y), vient du bas a droite
    im=Image.new('RGBA',(W,H)); d=ImageDraw.Draw(im); import math
    L=[(0,0),(100,-70),(100,-32),(250,-32),(250,32),(100,32),(100,70)]; a=math.radians(48)
    d.polygon([(x+p*math.cos(a)-q*math.sin(a),y+p*math.sin(a)+q*math.cos(a)) for p,q in L],fill='#E3120B'); im.save(n)
sub("Ecco cosa succede\na una donna di 45 anni",'t1.png'); sub("quando smette di dare\nla colpa alla genetica",'t2.png')
sub("e comincia a lavare la cute",'t3.png'); sub("con la barretta del\nrituale coreano Zalvyo.",'t4.png')
arrow(690,840,'a1.png'); arrow(600,560,'a2.png')
sc="scale=1080:1920:flags=lanczos,fps=30,setsar=1"
fc=(f"[0:v]trim=0:4.57,setpts=PTS-STARTPTS,{sc}[a];[1:v]trim=0:3.6,setpts=PTS-STARTPTS,{sc}[b];[a][b]concat=n=2[v0];"
"[v0][2]overlay=enable='between(t,0,1.4)'[v1];[v1][3]overlay=enable='between(t,4.57,5.15)'[v2];"
"[v2][4]overlay=enable='lt(t,2.4)'[v3];[v3][5]overlay=enable='between(t,2.4,4.57)'[v4];[v4][6]overlay=enable='between(t,4.57,6.2)'[v5];[v5][7]overlay=enable='gte(t,6.2)'[v]")
c=['ffmpeg','-v','error','-y','-i','v01.mp4','-i','v02.mp4']
for p in ['a1','a2','t1','t2','t3','t4']: c+=['-i',p+'.png']
subprocess.run(c+['-filter_complex',fc,'-map','[v]','-c:v','libx264','-crf','19','-preset','fast','-pix_fmt','yuv420p','-movflags','+faststart','hook_v1.mp4'],check=True)
