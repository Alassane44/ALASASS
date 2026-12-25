import json,subprocess
from PIL import Image,ImageDraw
V='/root/.claude/uploads/c42046e9-617a-5002-9e07-0aad1589c53e/8db8be49-1135530376065359_video_0.mp4'
p=json.load(open('plans.json')); Q=range(35,48); J=[]
for n in Q:
    for k,f in enumerate((.06,.36,.65,.93)): J.append(['ffmpeg','-v','error','-y','-ss',f'{p[n-1]+(p[n]-p[n-1])*f:.3f}','-i',V,'-frames:v','1','-vf','scale=198:352',f'm4_{n}_{k}.png'])
for i in range(0,len(J),6): [z.wait() for z in [subprocess.Popen(j) for j in J[i:i+6]]]
s=Image.new('RGB',(812*2,352*7),'white'); d=ImageDraw.Draw(s)
for i,n in enumerate(Q):
    for k in range(4): s.paste(Image.open(f'm4_{n}_{k}.png'),(i%2*812+k*198,i//2*352))
    d.text((i%2*812+6,i//2*352+6),str(n),fill='red',font_size=34)
s.save('mv4.jpg',quality=88)
