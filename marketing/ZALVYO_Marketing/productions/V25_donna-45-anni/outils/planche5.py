import subprocess,sys
from PIL import Image,ImageDraw
Q=[35,36,37,38,39,40,41,43,45,46,47]; J=[]
for n in Q: J.append(subprocess.Popen(['ffmpeg','-v','error','-y','-i',f'd_{n}.mp4','-vf',"fps=2,scale=225:400,tile=%dx1"%(10 if n in(41,43) else 8),'-frames:v','1',f'pl_{n}.png']))
[j.wait() for j in J]
for k,g in enumerate(([35,36,37,38],[39,40,45,46],[41,43,47])):
    s=Image.new('RGB',(2250 if k==2 else 1800,400*len(g))); d=ImageDraw.Draw(s)
    for i,n in enumerate(g): s.paste(Image.open(f'pl_{n}.png'),(0,400*i)); d.text((5,400*i),str(n),fill='red',font_size=34)
    s.save(f'pl{k}.jpg',quality=90)
