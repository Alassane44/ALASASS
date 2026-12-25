import subprocess
from PIL import Image,ImageDraw,ImageFont
W,H=1080,1920; F='../mus/Poppins-Bold.ttf'
def sub(t,n,Y=1290):
    im=Image.new('RGBA',(W,H)); d=ImageDraw.Draw(im); f=ImageFont.truetype(F,46)
    b=d.multiline_textbbox((W/2,Y),t,font=f,anchor='mm',align='center',spacing=8)
    d.rounded_rectangle((b[0]-28,b[1]-20,b[2]+28,b[3]+20),20,fill='white')
    d.multiline_text((W/2,Y),t,font=f,anchor='mm',align='center',spacing=8,fill='#0E2347'); im.save(n)
S=[("Lavaggio dopo lavaggio,\nl'acqua porta via",0,1.7),("quello che si era\naccumulato.",1.7,3.533),("E qui diventa interessante.",3.533,7.067),
("Dopo il primo giorno\nla cute è leggera e fresca.",7.067,10.4),("Una sensazione di pulito\nche non sentiva da tempo.",10.4,13.933),
("Dopo un mese è diventata\nun'abitudine:",13.933,16),("sessanta secondi sotto\nla doccia, e via.",16,18.867),("Dopo tre mesi porta di nuovo\ni capelli sciolti.",18.867,21.4)]
for i,s in enumerate(S): sub(s[0],f'x{i}.png',1520 if i==5 else 1290)
# plan, debut, fin, duree a l'ecran (images fixes : None)
P=[(21,None,0,.867),(22,0,3.9,2.667),(23,0,3.8,3.533),(24,0,2,1.5),(25,0,.933,.933),(26,.3,2.9,1.833),(27,1.3,2.7,1.033),(28,1.3,3.2,1.567),
(30,2,3.2,1.1),(31,0.1,2.6,1.633),(32,1.45,3.9,2.2),(33,None,0,1.367),(34,1.2,2.5,1.1)]
c=['ffmpeg','-v','error','-y']; fc=''; E='fps=30,setsar=1,format=yuv420p'; nf=len(P)
for i,(n,a,b,d) in enumerate(P):
    k=round(d*30)
    if n==33:
        c+=['-loop','1','-framerate','30','-t','3','-i','plan_33.jpg']
        fc+=(f"[{i}:v]scale=760:1346:flags=lanczos,format=rgba,pad=796:1382:18:18:0x0E2347,pad=804:1390:4:4:black@0,rotate=(4-5*exp(-5*t))*PI/180:ow=rotw(4*PI/180):oh=roth(4*PI/180):c=black@0[c];"
             f"[{nf}:v][c]overlay=(W-w)/2:(H-h)/2:shortest=1,setpts=PTS-STARTPTS,{E},trim=end_frame={k}[p{i}];")
    elif a is None:
        c+=['-i',f'plan_{n}.jpg']; fc+=f"[{i}:v]scale=2160:3840:flags=lanczos,zoompan=z='1+0.05*on/{k}':x='(iw-iw/zoom)/2':y='(ih-ih/zoom)/2':d={k}:s=1080x1920:fps=30,{E},tpad=stop_mode=clone:stop=4,trim=end_frame={k}[p{i}];"
    else:
        c+=['-i',f'd_{n}.mp4']; fc+=f"[{i}:v]trim={a}:{b},setpts=(PTS-STARTPTS)*{d/(b-a):.5f},scale=1080:1920:flags=lanczos,{E},tpad=stop_mode=clone:stop=4,trim=end_frame={k}[p{i}];"
c+=['-loop','1','-framerate','30','-t','3','-i','fond.png']
fc+=''.join(f'[p{i}]' for i in range(nf))+f'concat=n={nf}[x0];'
for i,(t,a,b) in enumerate(S): c+=['-i',f'x{i}.png']; fc+=f"[x{i}][{nf+1+i}]overlay=enable='gte(t,{a})*lt(t,{b})'[x{i+1}];"
subprocess.run(c+['-filter_complex',fc.rstrip(';'),'-map',f'[x{len(S)}]','-c:v','libx264','-crf','19','-preset','veryfast','-pix_fmt','yuv420p','suite3.mp4'],check=True)
open('l3.txt','w').write("file hook_v1.mp4\nfile suite.mp4\nfile suite2.mp4\nfile suite3.mp4\n")
subprocess.run('ffmpeg -v error -y -f concat -i l3.txt -c:v libx264 -crf 23 -preset veryfast -pix_fmt yuv420p -movflags +faststart debut56.mp4',shell=True,check=True)
