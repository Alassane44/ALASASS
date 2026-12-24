import subprocess
from PIL import Image,ImageDraw,ImageFont
src=open('lot1.py').read().split('def carte')[0]; exec(src); fond().save('fond.png')
F='../mus/Poppins-Bold.ttf'
def sub(t,n):
    im=Image.new('RGBA',(W,H)); d=ImageDraw.Draw(im); f=ImageFont.truetype(F,46)
    b=d.multiline_textbbox((W/2,1290),t,font=f,anchor='mm',align='center',spacing=8)
    d.rounded_rectangle((b[0]-28,b[1]-20,b[2]+28,b[3]+20),20,fill='white')
    d.multiline_text((W/2,1290),t,font=f,anchor='mm',align='center',spacing=8,fill='#0E2347'); im.save(n)
S=[("con la barretta del\nrituale coreano Zalvyo.",0,1.567),("Dal primo lavaggio, la schiuma\nva dritta dove serve:",1.567,3.9),("sulla cute,\nnon sulle lunghezze.",3.9,6.3),
("Il massaggio aiuta a sciogliere\nil sebo e i residui",6.3,9.4),("che si accumulano\nalla base dei capelli.",9.4,11.4),("Il rosmarino e il tea tree,",11.4,12.2)]
for i,(t,a,b) in enumerate(S): sub(t,f'u{i}.png')
E='fps=30,setsar=1,format=yuv420p'
def seg(i,a,b,d): return f"[{i}:v]trim={a}:{b},setpts=(PTS-STARTPTS)*{d/(b-a):.5f}"
def carte(i,a,b,d,k): return (seg(i,a,b,d)+f",scale=760:1346:flags=lanczos,format=rgba,pad=796:1382:18:18:0x0E2347,pad=804:1390:4:4:black@0,rotate=(4-5*exp(-5*t))*PI/180:ow=rotw(4*PI/180):oh=roth(4*PI/180):c=black@0,fps=30[c{k}];"
  f"[{k}:v][c{k}]overlay=(W-w)/2:(H-h)/2:shortest=1,trim=0:{d},setpts=PTS-STARTPTS,{E}[p{i}];")
def plein(i,a,b,d): return seg(i,a,b,d)+f",scale=1080:1920:flags=lanczos,{E}[p{i}];"
fc=(plein(0,1.8,3.367,1.567)+carte(1,.4,3.3,1.833,7)+plein(2,0,1.833,1.833)+plein(3,0,1.067,1.067)+plein(4,.3,4,3.1)+carte(5,.6,3.2,2.0,8)+plein(6,0,.8,.8)
 +''.join(f'[p{i}]' for i in range(7))+"concat=n=7[x0];")
for i,(t,a,b) in enumerate(S): fc+=f"[x{i}][{9+i}]overlay=enable='gte(t,{a})*lt(t,{b})'[x{i+1}];"
c=['ffmpeg','-v','error','-y']
for f in ['a_02b','k_04','k_05','a_06','a_07','k_08']:
    pass
for f in ['a_02b','a_03','k_04','k_05','a_06','a_07','k_08']: c+=['-i',f+'.mp4']
for _ in 'ab': c+=['-loop','1','-framerate','30','-t','4','-i','fond.png']
for i in range(6): c+=['-i',f'u{i}.png']
subprocess.run(c+['-filter_complex',fc.rstrip(';'),'-map','[x6]','-c:v','libx264','-crf','19','-preset','fast','-pix_fmt','yuv420p','suite.mp4'],check=True)
open('l.txt','w').write("file hook_v1.mp4\nfile suite.mp4\n")
subprocess.run('ffmpeg -v error -y -f concat -i l.txt -c:v libx264 -crf 20 -preset fast -pix_fmt yuv420p -movflags +faststart debut20.mp4',shell=True,check=True)
